(() => {
  const video = document.getElementById('review-video');
  const frame = document.getElementById('player-frame');
  const playButton = document.getElementById('play-review');
  const message = document.getElementById('player-message');
  const list = document.getElementById('chapter-list');
  if (!video || !frame || !playButton || !message || !list) return;

  const chapters = Array.from(list.querySelectorAll('a[data-start]'));
  let activeIndex = -1;

  function updateChapter() {
    const current = Number.isFinite(video.currentTime) ? video.currentTime : 0;
    let nextIndex = 0;
    for (let i = 1; i < chapters.length; i += 1) {
      if (Number(chapters[i].dataset.start) > current) break;
      nextIndex = i;
    }
    if (nextIndex === activeIndex) return;
    chapters.forEach((link, index) => {
      const isActive = index === nextIndex;
      link.classList.toggle('is-active', isActive);
      if (isActive) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    });
    activeIndex = nextIndex;
  }

  async function playVideo() {
    message.hidden = true;
    try {
      await video.play();
    } catch {
      message.textContent = 'Playback could not start. Use the video controls or download the review cut.';
      message.hidden = false;
    }
  }

  frame.classList.add('is-ready');
  playButton.addEventListener('click', playVideo);
  video.addEventListener('play', () => frame.classList.add('has-started'));
  video.addEventListener('timeupdate', updateChapter);
  video.addEventListener('seeked', updateChapter);
  video.addEventListener('error', () => {
    message.textContent = 'The video could not be loaded. Try downloading the review cut above.';
    message.hidden = false;
  });
  list.addEventListener('click', (event) => {
    const link = event.target.closest('a[data-start]');
    if (!link || !list.contains(link) || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    video.currentTime = Number(link.dataset.start);
    updateChapter();
    playVideo();
    if (window.matchMedia('(max-width: 760px)').matches) {
      video.scrollIntoView({ behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'center' });
    }
  });
  updateChapter();
})();
