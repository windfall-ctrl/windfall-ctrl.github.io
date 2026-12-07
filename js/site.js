// ---- Contact settings ----
const WHATSAPP_NUMBER = "919667445102"; // international format, digits only

const waUrl = (text) => `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(text)}`;

// Pages can set <body data-service="SEO"> to tailor the WhatsApp message and form.
const pageService = document.body.dataset.service || "";
const DEFAULT_MSG = pageService
  ? `Hi Windfall, I'd like to know more about your ${pageService} service.`
  : "Hi Windfall, I'd like to know more about your services.";

document.querySelectorAll('.js-wa').forEach(a => {
  a.href = waUrl(DEFAULT_MSG); a.target = "_blank"; a.rel = "noopener";
});

// pricing buttons: open WhatsApp with the chosen plan
document.querySelectorAll('.js-wa-plan').forEach(a => {
  a.href = waUrl(`Hi Windfall, I'm interested in your ${a.dataset.plan}. Can we talk?`);
  a.target = "_blank"; a.rel = "noopener";
});

const form = document.getElementById('leadForm');
if (form) {
  if (pageService) {
    const want = document.body.dataset.option || pageService;
    const opt = [...form.service.options].find(o => o.text === want);
    if (opt) form.service.value = opt.value;
  }
  form.addEventListener('submit', e => {
    e.preventDefault();
    const f = e.target, name = f.name.value.trim();
    if (!name) { f.name.focus(); f.name.style.borderColor = '#C0504D'; return; }
    const lines = [
      `Hi Windfall, I'm ${name}${f.business.value ? ' from ' + f.business.value.trim() : ''}.`,
      `I'm interested in: ${f.service.value}.`,
      f.website.value ? `Website: ${f.website.value.trim()}` : '',
      f.message.value ? `\n${f.message.value.trim()}` : ''
    ].filter(Boolean);
    window.open(waUrl(lines.join('\n')), '_blank', 'noopener');
  });
}

// mobile menu
const nav = document.getElementById('nav'), menuBtn = document.getElementById('menuBtn');
if (nav && menuBtn) {
  menuBtn.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menuBtn.setAttribute('aria-expanded', open);
  });
  nav.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('open'); menuBtn.setAttribute('aria-expanded', false);
  }));
}

// scroll reveal
if ('IntersectionObserver' in window) {
  const io = new IntersectionObserver(es => es.forEach(en => {
    if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
  }), { threshold: .12, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));
} else {
  document.querySelectorAll('.reveal').forEach(el => el.classList.add('in'));
}

const yr = document.getElementById('yr');
if (yr) yr.textContent = new Date().getFullYear();
