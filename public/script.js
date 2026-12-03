'use strict';
// Progressive enhancement: all content and navigation remain available without JS.
const menuToggle = document.getElementById('menu-toggle');
const navigation = document.getElementById('nav-links');
if (menuToggle && navigation) {
  document.documentElement.classList.add('menu-enabled');
  menuToggle.hidden = false;
  const mobileViewport = window.matchMedia('(max-width: 700px)');
  const setMenu = (open, returnFocus = false) => {
    menuToggle.setAttribute('aria-expanded', String(open));
    navigation.classList.toggle('is-open', open);
    if (returnFocus) menuToggle.focus();
  };
  menuToggle.addEventListener('click', () => setMenu(menuToggle.getAttribute('aria-expanded') !== 'true'));
  navigation.addEventListener('click', (event) => { if (event.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menuToggle.getAttribute('aria-expanded') === 'true') setMenu(false, true);
  });
  document.addEventListener('click', (event) => {
    if (mobileViewport.matches && !event.target.closest('.nav-shell')) setMenu(false);
  });
  mobileViewport.addEventListener('change', () => setMenu(false));
}
const projectToolbar = document.getElementById('project-toolbar');
const projectCards = [...document.querySelectorAll('.project-card[data-category]')];
const projectCount = document.getElementById('project-count');
const moreAppleWork = document.getElementById('more-apple-work');
if (projectToolbar && projectCards.length && projectCount) {
  projectToolbar.hidden = false;
  projectToolbar.addEventListener('click', (event) => {
    const button = event.target.closest('button[data-filter]');
    if (!button) return;
    const filter = button.dataset.filter;
    projectToolbar.querySelectorAll('button[data-filter]').forEach((item) => item.setAttribute('aria-pressed', String(item === button)));
    let count = 0;
    projectCards.forEach((card) => {
      card.hidden = filter !== 'all' && card.dataset.category !== filter;
      if (!card.hidden) count += 1;
    });
    if (moreAppleWork) moreAppleWork.hidden = filter !== 'all' && filter !== 'apple';
    projectCount.textContent = `${count} ${count === 1 ? 'project' : 'projects'}`;
  });
}
const year = document.getElementById('year');
if (year) year.textContent = String(new Date().getFullYear());
