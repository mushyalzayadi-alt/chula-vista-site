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
    const es = document.documentElement.lang === 'es';
    document.getElementById('gq').textContent = es ? 'Este sitio es solo para mayores de 21 años.' : 'Sorry, this site is for adults 21 and older.';
    document.getElementById('gt').textContent = es ? 'Puedes cerrar esta página.' : 'You can close this page.';
    document.getElementById('gb').remove();
  });
}
// Lets AI browser agents that support WebMCP read the store details directly.
{
  const ctx = document.modelContext || navigator.modelContext;
  if (ctx && ctx.registerTool) {
    try {
      const done = ctx.registerTool({
        name: 'get_store_info',
        description: 'Get the address, hours, phone number and directions link for Chula Vista Smoke & Market.',
        inputSchema: { type: 'object', properties: {} },
        execute: async () => ({ content: [{ type: 'text', text: 'Chula Vista Smoke & Market, 573 H St, Chula Vista, CA 91910. Open 24 hours, every day. Phone (619) 626-6548. 21+ with valid ID for age-restricted products. Directions: https://www.google.com/maps/dir/?api=1&destination=573+H+St%2C+Chula+Vista%2C+CA+91910. Stock changes, so call to confirm a product.' }] })
      });
      if (done && done.catch) done.catch(() => {});
    } catch (e) {}
  }
}
// Hides events the day after they end, so the list stays current between builds.
{
  const today = new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Los_Angeles', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
  document.querySelectorAll('[data-end]').forEach(e => { if (e.dataset.end < today) e.remove(); });
  document.querySelectorAll('[data-events]').forEach(s => { if (!s.querySelector('[data-end]')) s.remove(); });
}
// Google Analytics: page visits, plus taps on "Call" and "Directions". Ad features are off.
{
  const id = 'G-T98CH5DSLG', host = 'chulavistasmoke.com';
  if (location.hostname === host || location.hostname === 'www.' + host) {
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { dataLayer.push(arguments); };
    gtag('js', new Date());
    gtag('config', id, { allow_google_signals: false, allow_ad_personalization_signals: false });
    const s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
    document.head.appendChild(s);
    document.addEventListener('click', e => {
      const a = e.target.closest && e.target.closest('a[href]');
      if (!a) return;
      if (a.href.startsWith('tel:')) gtag('event', 'call_click');
      else if (/google\.[^/]+\/maps\/dir/.test(a.href)) gtag('event', 'directions_click');
    });
  }
}
