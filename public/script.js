'use strict';
// Content, native disclosures and navigation work without JavaScript.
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
  // Close before keyboard focus leaves the navigation so hidden links never retain focus.
  document.querySelector('.nav-shell').addEventListener('focusout', (event) => {
    if (mobileViewport.matches && !event.currentTarget.contains(event.relatedTarget)) setMenu(false);
  });
  mobileViewport.addEventListener('change', () => setMenu(false));
}
const year = document.getElementById('year');
if (year) year.textContent = String(new Date().getFullYear());
