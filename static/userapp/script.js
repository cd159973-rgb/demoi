/* ============================================
   SKILLCONNECT v2 — GLOBAL SCRIPT
   ============================================ */

// PRELOADER
window.addEventListener('load', () => {
  const pl = document.getElementById('preloader');
  if (pl) {
    setTimeout(() => {
      pl.style.opacity = '0';
      setTimeout(() => pl.remove(), 400);
    }, 500);
  }
});

// NAVBAR
const nav = document.querySelector('.sc-nav');
const scrollTop = document.querySelector('.scroll-top');
window.addEventListener('scroll', () => {
  if (nav) nav.classList.toggle('scrolled', window.scrollY > 40);
  if (scrollTop) scrollTop.classList.toggle('visible', window.scrollY > 300);
});

// SCROLL TOP
if (scrollTop) scrollTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));

// MOBILE NAV TOGGLE
const navToggle = document.querySelector('.nav-toggle');
const navLinks  = document.querySelector('.nav-links');
const navActions = document.querySelector('.nav-actions');
if (navToggle) {
  navToggle.addEventListener('click', () => {
    navLinks?.classList.toggle('open');
    navActions?.classList.toggle('open');
  });
}

// Close nav on link click (mobile)
document.querySelectorAll('.nav-links a').forEach(a => {
  a.addEventListener('click', () => {
    navLinks?.classList.remove('open');
    navActions?.classList.remove('open');
  });
});

// REVEAL ON SCROLL
const revealEls = document.querySelectorAll('.reveal, .reveal-left, .reveal-right, .reveal-scale');
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.classList.add('visible');
    }
  });
}, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
revealEls.forEach(el => observer.observe(el));

// COUNTER ANIMATION
function runCounter(el) {
  const target = parseInt(el.dataset.target || el.textContent);
  const suffix = el.dataset.suffix || '';
  const prefix = el.dataset.prefix || '';
  const duration = 1800;
  const start = performance.now();
  el.style.animation = 'count-up 0.4s ease both';

  function tick(now) {
    const pct = Math.min((now - start) / duration, 1);
    const ease = 1 - Math.pow(1 - pct, 3);
    el.textContent = prefix + Math.round(ease * target).toLocaleString('en-IN') + suffix;
    if (pct < 1) requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);
}

const counterObs = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting && !e.target.dataset.done) {
      e.target.dataset.done = '1';
      runCounter(e.target);
    }
  });
}, { threshold: 0.5 });
document.querySelectorAll('.counter').forEach(el => counterObs.observe(el));

// SERVICE FILTER
document.querySelectorAll('.cat-btn').forEach(btn => {
  btn.addEventListener('click', () => {
    btn.closest('[data-filter-group]')?.querySelectorAll('.cat-btn')
      .forEach(b => b.classList.remove('active'));
    btn.classList.add('active');

    const filter = btn.dataset.filter;
    document.querySelectorAll('.filter-item').forEach(item => {
      const show = filter === 'all' || item.dataset.cat === filter;
      item.style.display = show ? '' : 'none';
      if (show) {
        item.classList.remove('visible');
        setTimeout(() => item.classList.add('visible'), 50);
      }
    });
  });
});

// BOOKING OPTION SELECT
document.querySelectorAll('.booking-opt').forEach(opt => {
  opt.addEventListener('click', () => {
    const grp = opt.dataset.group;
    document.querySelectorAll(`.booking-opt[data-group="${grp}"]`)
      .forEach(o => o.classList.remove('selected'));
    opt.classList.add('selected');
  });
});

// PROGRESS STEPS
window.nextStep = function(n) {
  document.querySelectorAll('.book-step').forEach(s => s.style.display = 'none');
  const target = document.getElementById('bookStep' + n);
  if (target) { target.style.display = 'block'; target.classList.add('reveal'); setTimeout(() => target.classList.add('visible'), 50); }

  document.querySelectorAll('.prog-item').forEach((item, i) => {
    item.classList.remove('active', 'done');
    if (i + 1 < n) item.classList.add('done');
    if (i + 1 === n) item.classList.add('active');
  });
  window.scrollTo({ top: 200, behavior: 'smooth' });
};

// GENERIC FORM SUBMIT TOAST
document.querySelectorAll('form.toastable').forEach(form => {
  form.addEventListener('submit', e => {
    e.preventDefault();
    showToast('Submitted successfully! We\'ll be in touch soon.', 'success');
    form.reset();
  });
});

// TOAST
window.showToast = function(msg, type = 'success') {
  let wrap = document.querySelector('.toast-wrap');
  if (!wrap) {
    wrap = document.createElement('div');
    wrap.className = 'toast-wrap';
    wrap.style.cssText = 'position:fixed;bottom:28px;left:28px;z-index:9999;display:flex;flex-direction:column;gap:10px;';
    document.body.appendChild(wrap);
  }
  const t = document.createElement('div');
  t.style.cssText = `
    background:var(--white);border:1px solid var(--border);
    border-left:4px solid var(--gold);
    border-radius:var(--r);padding:14px 18px;
    box-shadow:var(--shadow-lg);
    display:flex;align-items:center;gap:10px;
    font-size:.88rem;font-family:var(--font-body);color:var(--text-dark);
    animation:fadeUp .35s ease both;max-width:300px;
  `;
  t.innerHTML = `<span style="color:var(--gold);font-size:1rem;">✦</span> ${msg}`;
  wrap.appendChild(t);
  setTimeout(() => { t.style.opacity = '0'; t.style.transform = 'translateY(8px)'; t.style.transition = '.25s'; setTimeout(() => t.remove(), 250); }, 3500);
};

// SMOOTH ANCHOR SCROLL
document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', e => {
    const target = document.querySelector(a.getAttribute('href'));
    if (target) { e.preventDefault(); target.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
});

console.log('✦ SkillConnect v2 ready');
