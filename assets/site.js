// Age check. The page itself is always in the HTML, so search engines can read it.
{
  const gate = document.getElementById('gate');
  let ok = false;
  try { ok = localStorage.getItem('age21') === 'yes'; } catch (e) {}
  const rest = [...document.body.children].filter(e => e !== gate && e.tagName !== 'SCRIPT');
  const show = on => {
    gate.hidden = !on;
    rest.forEach(e => { e.inert = on; });
    document.documentElement.style.overflow = on ? 'hidden' : '';
  };
  if (!ok) { show(true); document.getElementById('gy').focus(); }
  document.getElementById('gy').addEventListener('click', () => {
    try { localStorage.setItem('age21', 'yes'); } catch (e) {}
    show(false);
  });
  document.getElementById('gn').addEventListener('click', () => {
    document.getElementById('gq').textContent = 'Sorry, this site is for adults 21 and older.';
    document.getElementById('gt').textContent = 'You can close this page.';
    document.getElementById('gb').remove();
  });
}
