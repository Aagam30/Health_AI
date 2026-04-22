(function () {
  const root = document.documentElement;
  const KEY = 'healthai-theme';
  const saved = localStorage.getItem(KEY);
  if (saved) root.setAttribute('data-theme', saved);

  const btn = document.getElementById('themeToggle');
  function syncIcon() {
    if (!btn) return;
    const isLight = root.getAttribute('data-theme') === 'light';
    btn.innerHTML = isLight
      ? '<i class="fa-solid fa-sun"></i>'
      : '<i class="fa-solid fa-moon"></i>';
  }
  syncIcon();

  if (btn) {
    btn.addEventListener('click', () => {
      const next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      root.setAttribute('data-theme', next);
      localStorage.setItem(KEY, next);
      syncIcon();
    });
  }

  // Reveal risk bars after mount
  document.querySelectorAll('.risk-bar span').forEach((el) => {
    const w = el.style.width;
    el.style.width = '0%';
    requestAnimationFrame(() => setTimeout(() => (el.style.width = w), 80));
  });
})();
