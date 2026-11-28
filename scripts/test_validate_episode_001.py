#!/usr/bin/env python3
"""Mutation tests for the offline Episode 001 validator, in an isolated copy."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

with tempfile.TemporaryDirectory(prefix='episode-001-validator-') as directory:
    sandbox = Path(directory)
    shutil.copytree(ROOT/'production', sandbox/'production', ignore=shutil.ignore_patterns('*.mp4'))
    shutil.copytree(ROOT/'data', sandbox/'data')
    (sandbox/'scripts').mkdir()
    shutil.copy2(ROOT/'scripts/validate_episode_001.py', sandbox/'scripts/validate_episode_001.py')
    episode = sandbox/'production/episode-001'

    def validate():
        return subprocess.run([sys.executable, str(sandbox/'scripts/validate_episode_001.py'), '--skip-video'],
                              capture_output=True, text=True)

    baseline = validate()
    if baseline.returncode:
        raise SystemExit('Clean fixture failed:\n' + baseline.stdout + baseline.stderr)

    def check(label, edits, expected):
        originals = {path: path.read_bytes() for path in edits}
        try:
            for path, new_content in edits.items():
                path.write_text(new_content, encoding='utf-8')
            result = validate()
            if result.returncode == 0 or expected not in result.stdout:
                raise AssertionError(f'{label} was not rejected as expected:\n{result.stdout}{result.stderr}')
            print(f'OK: {label} rejected')
        finally:
            for path, content in originals.items():
                path.write_bytes(content)

    alias = sandbox/'production/episode-001-voiceover.txt'
    check('mismatched spoken alias', {alias: alias.read_text() + '\nExtra words.\n'}, 'Out-of-sync alias')

    beats = episode/'script/beats.json'
    check('stale narration source', {beats: beats.read_text() + ' '}, 'Narration timing is stale')

    subs = episode/'captions/captions.srt'
    subs_alias = episode/'captions.srt'
    malformed = re.sub(r'(00:00:00,000 --> )\d\d:\d\d:\d\d,\d{3}', r'\g<1>00:10:00,000', subs.read_text(), count=1)
    assert malformed != subs.read_text()
    check('caption out of bounds', {subs: malformed, subs_alias: malformed}, 'Overlapping/invalid caption 1')

    csvs = [episode/'footage/footage-list.csv', episode/'footage-list.csv', sandbox/'production/episode-001-footage-list.csv']
    changed = csvs[0].read_text().replace('NOT CLEARED / HUMAN REVIEW REQUIRED', 'CLEARED', 1)
    check('unsupported footage clearance', {p: changed for p in csvs}, 'Unexpected acquisition/rights claim')

    manifest = episode/'editing/shot-manifest.json'
    shots = json.loads(manifest.read_text())
    shots[1]['start_sample'] += 100
    check('shot gap', {manifest: json.dumps(shots)}, 'Shot gap/overlap')

    video = sandbox/'data/episode-001-video.json'
    info = json.loads(video.read_text())
    info['published'] = True
    check('unpublished metadata marked published', {video: json.dumps(info)}, 'Unpublished metadata must not claim a URL')

    final = validate()
    if final.returncode:
        raise SystemExit('Fixture did not restore cleanly:\n' + final.stdout + final.stderr)
    print('All six isolated mutation tests passed; original production files were not changed.')
