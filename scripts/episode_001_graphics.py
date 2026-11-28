#!/usr/bin/env python3
"""Original editorial graphics, not episode frames. Requires Pillow and DejaVu Sans."""
from __future__ import annotations
import json, math, random, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'production/episode-001/graphics'
FONT = Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
BOLD = Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
if not FONT.exists() or not BOLD.exists():
    raise SystemExit('Install DejaVu Sans or update the FONT/BOLD paths in episode_001_graphics.py')
C = {'bg':(8,15,25), 'white':(241,244,236), 'muted':(150,170,179), 'teal':(72,213,196), 'amber':(244,175,82), 'red':(239,95,80)}
def font(n, bold=False): return ImageFont.truetype(str(BOLD if bold else FONT), n)

def bg(w=1920,h=1080):
    im=Image.new('RGB',(w,h)); d=ImageDraw.Draw(im)
    for y in range(h):
        q=y/h
        d.line((0,y,w,y),fill=(int(6+8*q),int(14+10*q),int(24+11*q)))
    # Still, subtle lines; no borrowed texture or random animated noise.
    for x in range(0,w,120): d.line((x,0,x,h), fill=(20,31,42), width=1)
    for y in range(0,h,120): d.line((0,y,w,y), fill=(18,29,40), width=1)
    return im

def multiline(draw, xy, text, size=88, color=None, spacing=12, max_width=800):
    x,y=xy; f=font(size,True); lines=text.split('|')
    while max(draw.textbbox((0,0),line,font=f)[2] for line in lines)>max_width and size>35:
        size-=2; f=font(size,True)
    for line in lines:
        draw.text((x,y),line,font=f,fill=color or C['white'],stroke_width=0); y+=size+spacing
    return y

def box(draw, rect, fill, outline=None, radius=14, width=2):
    draw.rounded_rectangle(rect, radius=radius, fill=fill, outline=outline, width=width)

def motif(draw, kind, stage, accent):
    # All coordinates lie inside a self-contained 730 x 610 illustration panel.
    x,y=1100,155; w,h=700,590
    box(draw,(x,y,x+w,y+h),(12,27,37),(42,66,73),24,2)
    for i in range(1,6): draw.line((x+45,y+i*90,x+w-45,y+i*90),fill=(27,47,57),width=1)
    draw.text((x+42,y+32),'ORIGINAL DIAGRAM',font=font(22,True),fill=C['muted'])
    A=accent; light=(193,220,215); quiet=(69,108,111)
    if kind=='lab':
        for i in range(3):
            l=x+110+i*155; t=y+170
            draw.rounded_rectangle((l,t,l+105,t+245),radius=44,outline=light,width=6)
            draw.line((l-8,t,l+113,t),fill=light,width=7)
            draw.rectangle((l+8,t+156,l+97,t+205),fill=(31,83,84))
            if i==1:
                draw.ellipse((l+35,t+75,l+70,t+110),outline=A,width=5)
                draw.line((l+52,t+55,l+52,t+68),fill=A,width=4)
        draw.ellipse((x+200,y+220,x+510,y+520),outline=A,width=4)
        draw.line((x+502,y+490,x+576,y+554),fill=A,width=9)
    elif kind=='car':
        draw.rounded_rectangle((x+110,y+330,x+590,y+425),radius=22,outline=light,width=6)
        draw.polygon([(x+180,y+330),(x+245,y+245),(x+465,y+245),(x+520,y+330)],outline=light,width=6)
        for px in [x+205,x+495]:
            draw.ellipse((px-40,y+385,px+40,y+465),fill=(10,23,32),outline=light,width=6)
        draw.ellipse((x+450,y+260,x+485,y+295),fill=A)
        draw.ellipse((x+420,y+230,x+515,y+325),outline=A,width=3)
    elif kind=='grid':
        for i in range(7):
            col=i%4; row=i//4; bx=x+100+col*127; by=y+180+row*130
            box(draw,(bx,by,bx+94,by+94),(16,43,50),A if i<=stage+3 else quiet,9,4)
            draw.text((bx+30,by+17),str(i+1),font=font(42,True),fill=light)
        draw.text((x+110,y+480),'2008  /  2009',font=font(26,True),fill=A)
    elif kind in ('file','cut'):
        draw.rounded_rectangle((x+175,y+140,x+515,y+500),radius=12,outline=light,width=5)
        for i in range(5): draw.line((x+220,y+220+i*44,x+455-(i%2)*50,y+220+i*44),fill=quiet,width=7)
        box(draw,(x+350,y+320,x+545,y+405),(22,38,44),A,9,5)
        draw.text((x+375,y+337),'CUT' if kind=='cut' else ('REV' if stage else 'NOTE'),font=font(40,True),fill=A)
    elif kind=='split':
        draw.rectangle((x+130,y+175,x+338,y+465),outline=light,width=5)
        draw.rectangle((x+362,y+175,x+570,y+465),outline=light,width=5)
        draw.ellipse((x+190,y+225,x+270,y+305),outline=quiet,width=5)
        draw.ellipse((x+430,y+225,x+510,y+305),outline=quiet,width=5)
        draw.line((x+350,y+150,x+350,y+490),fill=A,width=8)
        draw.text((x+250,y+510),'INTENTIONAL SEAM',font=font(23,True),fill=A)
    elif kind=='paper':
        draw.polygon([(x+120,y+160),(x+370,y+190),(x+350,y+450),(x+100,y+420)],fill=(71,106,105),outline=light,width=4)
        draw.polygon([(x+180,y+205),(x+420,y+235),(x+400,y+490),(x+160,y+460)],fill=(170,137,92),outline=A,width=4)
        draw.line((x+430,y+335,x+555,y+335),fill=light,width=6)
        draw.polygon([(x+555,y+335),(x+531,y+322),(x+531,y+348)],fill=light)
        for dx in range(2):
            for dy in range(3): draw.rectangle((x+565+dx*37,y+262+dy*52,x+592+dx*37,y+300+dy*52),fill=A)
    elif kind=='timeline':
        draw.line((x+120,y+325,x+580,y+325),fill=quiet,width=8)
        for j,px in enumerate([x+165,x+535]):
            draw.ellipse((px-32,y+293,px+32,y+357),fill=(12,27,37),outline=A if stage>=j else light,width=6)
        draw.text((x+105,y+220),'THEN',font=font(27,True),fill=light)
        draw.text((x+485,y+220),'LATER',font=font(27,True),fill=light)
        draw.polygon([(x+578,y+325),(x+552,y+310),(x+552,y+340)],fill=A)
    elif kind=='tag':
        points=[(x+150,y+245),(x+390,y+155),(x+565,y+330),(x+330,y+515),(x+150,y+340)]
        draw.polygon(points,outline=light,width=6)
        draw.ellipse((x+202,y+257,x+245,y+300),outline=A,width=5)
        draw.line((x+248,y+282,x+305,y+282),fill=A,width=6)
        draw.text((x+285,y+310),'PET',font=font(55,True),fill=A)
    elif kind=='family':
        draw.line((x+350,y+220,x+350,y+320),fill=quiet,width=7)
        draw.line((x+210,y+320,x+490,y+320),fill=quiet,width=7)
        draw.line((x+210,y+320,x+210,y+385),fill=quiet,width=7)
        draw.line((x+490,y+320,x+490,y+385),fill=quiet,width=7)
        for px,py in [(x+350,y+205),(x+210,y+420),(x+490,y+420)]:
            draw.ellipse((px-47,py-47,px+47,py+47),fill=(19,54,58),outline=A,width=5)
        draw.text((x+275,y+510),'CONNECTIONS',font=font(26,True),fill=light)
    elif kind=='loop':
        draw.arc((x+155,y+145,x+545,y+535),20,305,fill=A,width=13)
        draw.polygon([(x+504,y+211),(x+558,y+194),(x+539,y+252)],fill=A)
        draw.text((x+247,y+285),'RESET',font=font(60,True),fill=light)
        draw.line((x+205,y+384,x+495,y+384),fill=quiet,width=5)
    elif kind=='clock':
        draw.ellipse((x+170,y+145,x+530,y+505),outline=light,width=7)
        for a in range(12):
            ang=2*math.pi*a/12; xx=x+350+145*math.sin(ang); yy=y+325-145*math.cos(ang)
            draw.ellipse((xx-4,yy-4,xx+4,yy+4),fill=A)
        draw.line((x+350,y+325,x+350,y+220),fill=A,width=9)
        draw.line((x+350,y+325,x+433,y+355),fill=A,width=9)
        draw.ellipse((x+338,y+313,x+362,y+337),fill=A)
    else:
        draw.ellipse((x+170,y+130,x+500,y+460),outline=A,width=9)
        draw.line((x+455,y+425,x+550,y+520),fill=A,width=18)
        draw.line((x+230,y+295,x+440,y+295),fill=quiet,width=4)
        draw.line((x+335,y+190,x+335,y+400),fill=quiet,width=4)
        draw.ellipse((x+303,y+263,x+367,y+327),outline=light,width=5)
    # A three-step cue makes changes visible without posing as real footage.
    for i in range(3):
        color=A if i==stage else (48,70,77)
        draw.rounded_rectangle((x+580+i*24,y+42,x+596+i*24,y+50),radius=3,fill=color)

def generate_cards():
    data=json.loads((ROOT/'production/episode-001/script/beats.json').read_text())
    cards=json.loads((OUT/'cards.json').read_text())
    target=OUT/'cards'; target.mkdir(parents=True,exist_ok=True)
    for sec in data['sections']:
        for stage,headline in enumerate(cards[sec['id']]):
            im=bg(); d=ImageDraw.Draw(im); accent=C['amber'] if sec['id'] in {'hook','outro'} else C['teal']
            d.rectangle((0,0,1920,10),fill=accent)
            d.text((88,46),'LIN4CRE',font=font(42,True),fill=C['white'])
            d.text((320,55),'EPISODE 001  /  FIELD NOTES',font=font(22,True),fill=C['muted'])
            d.text((1255,55),'REVIEW CUT  •  ORIGINAL GRAPHICS',font=font(21,True),fill=C['amber'])
            d.line((88,112,1832,112),fill=(62,79,86),width=2)
            number='INTRO' if sec['id']=='hook' else ('END NOTE' if sec['id']=='outro' else f"CASE {sec['number']:02d} / 15")
            d.text((90,163),number,font=font(26,True),fill=accent)
            d.text((90,210),sec['year'],font=font(30,True),fill=C['muted'])
            multiline(d,(85,285),headline,91,C['white'],17,850)
            d.rounded_rectangle((88,565,990,690),radius=12,fill=(15,32,42),outline=(49,75,79),width=2)
            d.text((112,585),sec['label'],font=font(27,True),fill=accent)
            ev=sec['evidence']
            if len(ev)>58: ev=ev[:55]+'…'
            d.text((112,634),ev,font=font(23),fill=C['white'])
            motif(d,sec['motif'],stage,accent)
            d.line((88,778,1832,778),fill=(62,79,86),width=2)
            d.text((89,795),'ILLUSTRATION  •  NOT EPISODE FOOTAGE',font=font(21,True),fill=C['muted'])
            d.text((1410,795),'SOURCES IN DESCRIPTION',font=font(20,True),fill=C['muted'])
            im.save(target/f"{sec['id']}-{stage+1}.png",optimize=True)
    return target

def thumbnail():
    im=bg(1280,720); d=ImageDraw.Draw(im)
    d.rectangle((0,0,1280,12),fill=C['amber'])
    # Abstract magnifier: no South Park character, screenshot or logo.
    d.ellipse((790,55,1190,455),fill=(14,39,47),outline=C['teal'],width=11)
    d.line((1090,370,1225,505),fill=C['teal'],width=27)
    d.ellipse((884,145,1098,360),outline=(78,122,121),width=5)
    d.line((990,170,990,337),fill=(78,122,121),width=3)
    d.line((905,252,1075,252),fill=(78,122,121),width=3)
    d.text((865,174),'?',font=font(135,True),fill=C['amber'])
    d.text((60,39),'LIN4CRE  /  EPISODE 001',font=font(24,True),fill=C['muted'])
    d.text((54,112),'SOUTH PARK',font=font(78,True),fill=C['white'])
    d.text((48,215),'15',font=font(200,True),fill=C['amber'],stroke_width=2,stroke_fill=(9,18,27))
    d.text((345,278),'HIDDEN',font=font(90,True),fill=C['white'])
    d.text((55,445),'SECRETS',font=font(133,True),fill=C['white'])
    d.rectangle((60,630,1220,634),fill=(73,97,99))
    d.text((62,650),'ORIGINAL ILLUSTRATION  •  INDEPENDENT FAN COMMENTARY',font=font(19,True),fill=C['muted'])
    (OUT/'thumbnail.png').parent.mkdir(parents=True,exist_ok=True)
    im.save(OUT/'thumbnail.png',optimize=True)
    (ROOT/'production/episode-001/publishing').mkdir(parents=True,exist_ok=True)
    im.save(ROOT/'production/episode-001/publishing/thumbnail.png',optimize=True)

if __name__=='__main__':
    print('Created cards in',generate_cards()); thumbnail(); print('Created thumbnail')
