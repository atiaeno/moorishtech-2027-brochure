// © Atia Hegazy — atiaeno.com
const hero = document.querySelector('.hero');
const button = hero.querySelector('.switch');
const label = button.querySelector('.txt');
const said = hero.querySelector('.said');

hero.querySelector('.souk').addEventListener('click', () => {
  const lit = hero.dataset.lit !== 'true';
  hero.dataset.lit = lit;
  button.setAttribute('aria-pressed', lit);
  label.textContent = lit ? 'محلك ضاوي دابا' : 'شعل الضو فمحلك';
  said.textContent = lit ? 'عام جديد، حضور جديد. هكا كيبان مشروعك ملي الناس يلقاوه.' : '';
});

// 3D objects lean towards the pointer; skipped for touch and reduced motion.
if (matchMedia('(hover:hover) and (prefers-reduced-motion:no-preference)').matches) {
  for (const card of document.querySelectorAll('.big article, .tools figure')) {
    card.addEventListener('pointermove', (e) => {
      const r = card.getBoundingClientRect();
      card.style.setProperty('--x', (((e.clientX - r.left) / r.width - 0.5) * 34).toFixed(1));
      card.style.setProperty('--y', ((0.5 - (e.clientY - r.top) / r.height) * 22).toFixed(1));
    });
    card.addEventListener('pointerleave', () => { card.style.setProperty('--x', 0); card.style.setProperty('--y', 0); });
  }
}
