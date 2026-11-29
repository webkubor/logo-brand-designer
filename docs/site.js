const search = document.querySelector('[data-case-search]');
if (search) {
  const cards = [...document.querySelectorAll('[data-case]')];
  const empty = document.querySelector('[data-search-empty]');
  search.addEventListener('input', () => {
    const terms = search.value.toLowerCase().trim().split(/\s+/);
    let count = 0;
    for (const card of cards) {
      const content = `${card.textContent} ${card.dataset.case}`.toLowerCase();
      card.hidden = !terms.every(term => content.includes(term));
      if (!card.hidden) count++;
    }
    empty.hidden = count > 0;
  });
}

const trends = document.querySelector('[data-trends]');
if (trends) {
  trends.addEventListener('submit', event => {
    event.preventDefault();
    const keyword = new FormData(trends).get('q').trim();
    if (!keyword) return;
    const url = new URL(trends.action);
    url.search = new URLSearchParams({ date: 'today 3-m', q: keyword });
    window.location.assign(url.href);
  });
}

const journey = document.querySelector('[data-journey]');
if (journey) {
  const controls = [...document.querySelectorAll('[data-preview-mode]')];
  for (const control of controls) {
    control.addEventListener('click', () => {
      journey.dataset.preview = control.dataset.previewMode;
      for (const button of controls) button.setAttribute('aria-pressed', String(button === control));
    });
  }
}
