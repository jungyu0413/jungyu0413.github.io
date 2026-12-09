// Play publication and research-interest videos only while they are on screen
const videos = document.querySelectorAll('.pub-thumb video, .interest-media video');
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

if (!reduceMotion) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(({ target, isIntersecting }) => {
      if (isIntersecting) {
        target.play().catch(() => {});
      } else {
        target.pause();
      }
    });
  }, { threshold: 0.25 });

  videos.forEach(video => observer.observe(video));
}

// Collapse long dated lists (News) to the most recent entries, with a toggle
document.querySelectorAll('.dated-list[data-visible]').forEach(list => {
  const limit = parseInt(list.dataset.visible, 10);
  const extra = Array.from(list.children).slice(limit);
  const button = list.nextElementSibling;
  if (!extra.length || !button || !button.classList.contains('list-toggle')) return;

  let expanded = false;
  const render = () => {
    extra.forEach(item => { item.hidden = !expanded; });
    button.textContent = expanded ? 'Show less' : `Show ${extra.length} more`;
    button.setAttribute('aria-expanded', String(expanded));
  };
  button.hidden = false;
  button.addEventListener('click', () => { expanded = !expanded; render(); });
  render();
});

// Publication filters (All / Under Review / Conference)
const filterButtons = document.querySelectorAll('.pub-filter');
const pubs = document.querySelectorAll('.pub[data-type]');
filterButtons.forEach(button => {
  button.addEventListener('click', () => {
    const filter = button.dataset.filter;
    filterButtons.forEach(b => {
      const active = b === button;
      b.classList.toggle('is-active', active);
      b.setAttribute('aria-pressed', String(active));
    });
    pubs.forEach(pub => { pub.hidden = filter !== 'all' && pub.dataset.type !== filter; });
  });
});
