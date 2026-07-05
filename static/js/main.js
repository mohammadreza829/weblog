/* ===== وبلاگ — اسکریپت اصلی نسخه ۲ ===== */
(function () {
  'use strict';

  /* ---------- تم تیره/روشن ---------- */
  var root = document.documentElement;

  function currentTheme() {
    return root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light';
  }

  function applyTheme(theme) {
    if (theme === 'dark') {
      root.setAttribute('data-theme', 'dark');
    } else {
      root.removeAttribute('data-theme');
    }
    document.querySelectorAll('[data-theme-icon]').forEach(function (el) {
      el.textContent = theme === 'dark' ? '\u2600\uFE0F' : '\uD83C\uDF19';
    });
  }

  applyTheme(currentTheme());

  document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var next = currentTheme() === 'dark' ? 'light' : 'dark';
      applyTheme(next);
      try {
        localStorage.setItem('theme', next);
      } catch (e) {
        /* ignore */
      }
    });
  });

  /* ---------- هدر هنگام اسکرول ---------- */
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () {
      header.classList.toggle('scrolled', window.scrollY > 10);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  /* ---------- منوی موبایل ---------- */
  document.querySelectorAll('[data-menu-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var nav = document.querySelector('.nav-links');
      if (nav) {
        nav.classList.toggle('open');
      }
    });
  });

  /* ---------- دراپ‌داون‌ها ---------- */
  document.querySelectorAll('[data-dropdown-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var dd = btn.closest('.dropdown');
      if (!dd) {
        return;
      }
      var wasOpen = dd.classList.contains('open');
      document.querySelectorAll('.dropdown.open').forEach(function (d) {
        d.classList.remove('open');
      });
      if (!wasOpen) {
        dd.classList.add('open');
      }
    });
  });

  document.addEventListener('click', function () {
    document.querySelectorAll('.dropdown.open').forEach(function (d) {
      d.classList.remove('open');
    });
    var nav = document.querySelector('.nav-links.open');
    if (nav) {
      nav.classList.remove('open');
    }
  });

  /* ---------- بستن و محو خودکار پیام‌ها ---------- */
  function dismissAlert(alert) {
    alert.classList.add('fade-out');
    setTimeout(function () {
      alert.remove();
    }, 650);
  }

  document.querySelectorAll('.messages .alert').forEach(function (alert) {
    var close = alert.querySelector('.close');
    if (close) {
      close.addEventListener('click', function () {
        dismissAlert(alert);
      });
    }
    setTimeout(function () {
      dismissAlert(alert);
    }, 6000);
  });

  /* ---------- ریویل هنگام اسکرول ---------- */
  var revealSelector = [
    '.card',
    '.section-head',
    '.page-head',
    '.ranked-item',
    '.table-wrap',
    '.empty-state',
    '.comment',
    '.notif-item',
    '.pagination'
  ].join(', ');

  var revealables = Array.prototype.slice.call(document.querySelectorAll(revealSelector));

  /* عناصر تودرتو را حذف کن تا دوبار انیمیت نشوند */
  revealables = revealables.filter(function (el) {
    var p = el.parentElement;
    while (p) {
      if (revealables.indexOf(p) !== -1) {
        return false;
      }
      p = p.parentElement;
    }
    return true;
  });

  if ('IntersectionObserver' in window && revealables.length) {
    var delayMap = {};
    revealables.forEach(function (el) {
      var parent = el.parentElement || document.body;
      var key = parent.tagName + (parent.className || '');
      if (!(key in delayMap)) {
        delayMap[key] = 0;
      }
      var d = Math.min(delayMap[key] * 0.08, 0.4);
      el.style.setProperty('--d', d.toFixed(2) + 's');
      delayMap[key] += 1;
      el.classList.add('reveal');
    });

    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('in');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.08, rootMargin: '0px 0px -30px 0px' });

    revealables.forEach(function (el) {
      io.observe(el);
    });
  }

  /* ---------- شمارندهٔ متحرک آمار ---------- */
  var faDigits = '\u06F0\u06F1\u06F2\u06F3\u06F4\u06F5\u06F6\u06F7\u06F8\u06F9';

  function toLatinDigits(str) {
    return str.replace(/[\u06F0-\u06F9]/g, function (ch) {
      return String(faDigits.indexOf(ch));
    });
  }

  function animateCounter(el) {
    var raw = toLatinDigits(el.textContent.trim()).replace(/[^0-9]/g, '');
    if (!raw) {
      return;
    }
    var target = parseInt(raw, 10);
    if (isNaN(target) || target <= 0) {
      return;
    }
    var usePersian = /[\u06F0-\u06F9]/.test(el.textContent);
    var start = null;
    var duration = Math.min(1600, 600 + target * 4);

    function fmt(n) {
      var s = String(n);
      if (usePersian) {
        s = s.replace(/[0-9]/g, function (ch) {
          return faDigits.charAt(parseInt(ch, 10));
        });
      }
      return s;
    }

    function step(ts) {
      if (start === null) {
        start = ts;
      }
      var p = Math.min((ts - start) / duration, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(Math.round(target * eased));
      if (p < 1) {
        requestAnimationFrame(step);
      }
    }

    requestAnimationFrame(step);
  }

  var counters = document.querySelectorAll('.hero-stats b, .stat-card .value');
  if ('IntersectionObserver' in window && counters.length) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          animateCounter(entry.target);
          cio.unobserve(entry.target);
        }
      });
    }, { threshold: 0.4 });

    counters.forEach(function (el) {
      /* فقط اگر متن خالص عددی باشد */
      var txt = toLatinDigits(el.textContent.trim());
      if (/^[0-9,]+$/.test(txt)) {
        cio.observe(el);
      }
    });
  }

  /* ---------- افکت ریپل دکمه‌ها ---------- */
  document.addEventListener('click', function (e) {
    var btn = e.target.closest('.btn');
    if (!btn) {
      return;
    }
    var rect = btn.getBoundingClientRect();
    var size = Math.max(rect.width, rect.height);
    var ripple = document.createElement('span');
    ripple.className = 'ripple';
    ripple.style.width = size + 'px';
    ripple.style.height = size + 'px';
    ripple.style.left = (e.clientX - rect.left - size / 2) + 'px';
    ripple.style.top = (e.clientY - rect.top - size / 2) + 'px';
    btn.appendChild(ripple);
    setTimeout(function () {
      ripple.remove();
    }, 700);
  });

  /* ---------- ظاهرشدن نرم تصاویر ---------- */
  document.querySelectorAll('img').forEach(function (img) {
    if (img.complete) {
      return;
    }
    img.style.opacity = '0';
    img.style.transition = 'opacity 0.6s ease';
    img.addEventListener('load', function () {
      img.style.opacity = '1';
    });
    img.addEventListener('error', function () {
      img.style.opacity = '1';
    });
  });
})();
