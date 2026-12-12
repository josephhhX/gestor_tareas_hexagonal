const progressFill = document.getElementById('progress-fill');
progressFill.style.width = progressFill.dataset.percent + '%';

const theme = document.getElementById('theme');
function applyTheme(value) {
    document.documentElement.dataset.theme = value;
    theme.textContent = value === 'dark' ? '☀' : '☾';
}
try {
    applyTheme(localStorage.getItem('taskflow-theme') || 'light');
} catch (error) {
    applyTheme('light');
}
theme.addEventListener('click', () => {
    const value = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    applyTheme(value);
    try {
        localStorage.setItem('taskflow-theme', value);
    } catch (error) {
        // The theme still works when local storage is unavailable.
    }
});

const cards = [...document.querySelectorAll('[data-state]')];
const filters = document.querySelectorAll('[data-filter]');
filters.forEach(button => button.addEventListener('click', () => {
    filters.forEach(filter => {
        filter.classList.toggle('active', filter === button);
        filter.setAttribute('aria-pressed', String(filter === button));
    });
    let visible = 0;
    cards.forEach(card => {
        card.hidden = button.dataset.filter !== 'all' && card.dataset.state !== button.dataset.filter;
        if (!card.hidden) visible++;
    });
    document.getElementById('filtered-empty').hidden = cards.length === 0 || visible > 0;
}));
