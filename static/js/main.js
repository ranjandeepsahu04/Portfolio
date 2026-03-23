// ===== Theme Toggle (runs FIRST to avoid flash) =====
const htmlRoot = document.getElementById('htmlRoot');
const themeToggle = document.getElementById('themeToggle');
const THEME_KEY = 'portfolio-theme';

// Apply saved theme immediately (before paint)
const savedTheme = localStorage.getItem(THEME_KEY) || 'dark';
htmlRoot.setAttribute('data-theme', savedTheme);

const applyTheme = (theme) => {
    htmlRoot.setAttribute('data-theme', theme);
    localStorage.setItem(THEME_KEY, theme);
};

if (themeToggle) {
    themeToggle.addEventListener('click', () => {
        const current = htmlRoot.getAttribute('data-theme');
        const next = current === 'dark' ? 'light' : 'dark';
        applyTheme(next);

        // Animate the toggle with a small bounce
        const thumb = themeToggle.querySelector('.toggle-thumb');
        thumb.style.transform = 'scale(1.3)';
        setTimeout(() => { thumb.style.transform = ''; }, 200);
    });
}

// ===== Mobile Menu Toggle =====

const hamburger = document.getElementById('hamburger');
const navMenu = document.getElementById('navMenu');

if (hamburger) {
    hamburger.addEventListener('click', () => {
        hamburger.classList.toggle('active');
        navMenu.classList.toggle('active');
    });
}

// Close menu when clicking a nav link
document.querySelectorAll('.nav-link').forEach(link => {
    link.addEventListener('click', () => {
        if (hamburger) hamburger.classList.remove('active');
        if (navMenu) navMenu.classList.remove('active');
    });
});

// ===== Navbar scroll state =====
const navbar = document.getElementById('navbar');
if (navbar) {
    window.addEventListener('scroll', () => {
        if (window.scrollY > 30) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    }, { passive: true });
}

// ===== Back to Top Button =====
const backToTop = document.getElementById('backToTop');

if (backToTop) {
    window.addEventListener('scroll', () => {
        backToTop.classList.toggle('show', window.scrollY > 400);
    }, { passive: true });

    backToTop.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });
}

// ===== Active Navigation Link on Scroll =====
const sections = document.querySelectorAll('section[id]');
const navLinks = document.querySelectorAll('.nav-link');

const onScroll = () => {
    let current = '';
    sections.forEach(section => {
        const sectionTop = section.offsetTop - 100;
        if (window.scrollY >= sectionTop) {
            current = section.getAttribute('id');
        }
    });

    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === `#${current}`) {
            link.classList.add('active');
        }
    });
};

window.addEventListener('scroll', onScroll, { passive: true });

// ===== Scroll Reveal Animation =====
const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            revealObserver.unobserve(entry.target);
        }
    });
}, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

document.querySelectorAll('.reveal').forEach(el => revealObserver.observe(el));

// ===== Skill Bars — animate on scroll =====
const skillBars = document.querySelectorAll('.skill-progress');

const skillObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const bar = entry.target;
            const width = bar.getAttribute('data-width') || bar.style.width;
            bar.style.width = '0';
            requestAnimationFrame(() => {
                setTimeout(() => {
                    bar.style.width = width + (width.toString().includes('%') ? '' : '%');
                }, 150);
            });
            skillObserver.unobserve(bar);
        }
    });
}, { threshold: 0.3 });

skillBars.forEach(bar => {
    const width = bar.getAttribute('data-width');
    if (width) bar.style.width = '0%';
    skillObserver.observe(bar);
});

// ===== Hero Counter Animation =====
const animateCounter = (el, target, suffix = '+') => {
    let count = 0;
    const increment = Math.ceil(target / 40);
    const timer = setInterval(() => {
        count += increment;
        if (count >= target) {
            count = target;
            clearInterval(timer);
        }
        el.textContent = count + suffix;
    }, 40);
};

const initCounters = () => {
    const statProjects = document.getElementById('stat-projects');
    const statCerts = document.getElementById('stat-certs');
    const statSkills = document.getElementById('stat-skills');
    const totalProjects = document.getElementById('total-projects');
    const totalCerts = document.getElementById('total-certs');

    // Count skill bars present in DOM
    const skillCount = document.querySelectorAll('.skill-item').length;

    const pCount = totalProjects ? parseInt(totalProjects.textContent) || 0 : 0;
    const cCount = totalCerts ? parseInt(totalCerts.textContent) || 0 : 0;

    if (statProjects) animateCounter(statProjects, pCount || 5);
    if (statCerts) animateCounter(statCerts, cCount || 3);
    if (statSkills) animateCounter(statSkills, skillCount || 10);
};

// Run counters once hero section is visible
const heroSection = document.getElementById('home');
if (heroSection) {
    const heroObserver = new IntersectionObserver((entries) => {
        if (entries[0].isIntersecting) {
            initCounters();
            heroObserver.unobserve(heroSection);
        }
    }, { threshold: 0.2 });
    heroObserver.observe(heroSection);
}



// ===== Smooth scroll for anchor links =====
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            e.preventDefault();
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
});

// ===== Contact Form =====
const contactForm = document.getElementById('contactForm');

if (contactForm) {
    contactForm.addEventListener('submit', function (e) {
        const submitBtn = this.querySelector('button[type="submit"]');
        const icon = submitBtn.querySelector('i');

        // Show loading state
        submitBtn.disabled = true;
        icon.className = 'fas fa-spinner fa-spin';
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sending...';
        submitBtn.style.opacity = '0.8';

        // Allow natural form submission to Django view
        // The Django view will redirect back, so we just let it go
    });
}

// ===== Alert Messages =====
document.querySelectorAll('.close-alert').forEach(button => {
    button.addEventListener('click', function () {
        const alert = this.closest('.alert');
        alert.style.animation = 'slideIn 0.3s ease reverse';
        setTimeout(() => alert.remove(), 300);
    });
});

// Auto-dismiss alerts after 6 seconds
setTimeout(() => {
    document.querySelectorAll('.alert').forEach(alert => {
        alert.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        alert.style.opacity = '0';
        alert.style.transform = 'translateX(30px)';
        setTimeout(() => alert.remove(), 500);
    });
}, 6000);

// ===== Add slight stagger to grid cards =====
document.querySelectorAll('.projects-grid .project-card').forEach((card, i) => {
    card.style.transitionDelay = `${i * 80}ms`;
});

document.querySelectorAll('.certificates-grid .certificate-card').forEach((card, i) => {
    card.style.transitionDelay = `${i * 60}ms`;
});

// ===== Scroll Progress Bar =====
const scrollProgress = document.getElementById('scrollProgress');
if (scrollProgress) {
    window.addEventListener('scroll', () => {
        const scrollTop = window.scrollY;
        const docHeight = document.documentElement.scrollHeight - window.innerHeight;
        const pct = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
        scrollProgress.style.width = pct + '%';
    }, { passive: true });
}

// ===== Cursor Glow =====
const cursorGlow = document.getElementById('cursorGlow');
if (cursorGlow) {
    document.addEventListener('mousemove', (e) => {
        cursorGlow.style.left = e.clientX + 'px';
        cursorGlow.style.top = e.clientY + 'px';
    }, { passive: true });
}

// ===== Typewriter Effect =====
const typewriterEl = document.getElementById('typewriterText');
if (typewriterEl) {
    // Grab the initial text from Django template as first phrase
    const initialText = typewriterEl.textContent.trim();
    const phrases = [
        initialText,
        'Python Developer 🐍',
        'Data Scientist 📊',
        'Django Enthusiast ⚡',
        'ML Explorer 🤖',
    ].filter(Boolean);

    let phraseIdx = 0;
    let charIdx = 0;
    let isDeleting = false;
    let pauseTimer = null;

    const typeSpeed  = 65;
    const deleteSpeed = 35;
    const pauseAfterType = 2000;
    const pauseAfterDelete = 400;

    const tick = () => {
        const current = phrases[phraseIdx];
        if (!isDeleting) {
            typewriterEl.textContent = current.slice(0, charIdx + 1);
            charIdx++;
            if (charIdx === current.length) {
                isDeleting = true;
                pauseTimer = setTimeout(tick, pauseAfterType);
                return;
            }
        } else {
            typewriterEl.textContent = current.slice(0, charIdx - 1);
            charIdx--;
            if (charIdx === 0) {
                isDeleting = false;
                phraseIdx = (phraseIdx + 1) % phrases.length;
                pauseTimer = setTimeout(tick, pauseAfterDelete);
                return;
            }
        }
        pauseTimer = setTimeout(tick, isDeleting ? deleteSpeed : typeSpeed);
    };

    // Start after a short delay so hero animation settles
    setTimeout(tick, 1800);
}

// ===== Floating Particles in Hero =====
const heroParticles = document.getElementById('heroParticles');
if (heroParticles) {
    const colors = ['#a78bfa', '#06d6a0', '#ec4899', '#f59e0b'];
    for (let i = 0; i < 20; i++) {
        const p = document.createElement('div');
        p.className = 'hero-particle';
        p.style.left = Math.random() * 100 + '%';
        p.style.bottom = Math.random() * 30 + '%';
        p.style.background = colors[Math.floor(Math.random() * colors.length)];
        p.style.setProperty('--dur', (6 + Math.random() * 8) + 's');
        p.style.setProperty('--delay', (Math.random() * 6) + 's');
        p.style.width = p.style.height = (2 + Math.random() * 4) + 'px';
        heroParticles.appendChild(p);
    }
}

// ===== Button Ripple =====
document.querySelectorAll('.btn').forEach(btn => {
    btn.addEventListener('click', function (e) {
        const rect = this.getBoundingClientRect();
        const ripple = document.createElement('span');
        ripple.className = 'btn-ripple';
        ripple.style.left = (e.clientX - rect.left) + 'px';
        ripple.style.top  = (e.clientY - rect.top) + 'px';
        this.appendChild(ripple);
        setTimeout(() => ripple.remove(), 700);
    });
});

// ===== Skill Shimmer — add class after bar animates =====
document.querySelectorAll('.skill-progress').forEach(bar => {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                // Wait for width transition (1.2s) then add shimmer
                setTimeout(() => bar.classList.add('animated'), 1600);
                observer.unobserve(bar);
            }
        });
    }, { threshold: 0.3 });
    observer.observe(bar);
});