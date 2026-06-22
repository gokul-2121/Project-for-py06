/* ============================================
   AI Career Guidance - Main JavaScript
   ============================================ */

document.addEventListener('DOMContentLoaded', function () {

    // ---------- Mobile Navbar Toggle ----------
    const navToggle = document.querySelector('.navbar-toggle');
    const navMenu = document.querySelector('.navbar-nav');

    if (navToggle && navMenu) {
        navToggle.addEventListener('click', function () {
            navMenu.classList.toggle('active');
            const icon = navToggle.querySelector('i');
            if (icon) {
                icon.classList.toggle('fa-bars');
                icon.classList.toggle('fa-times');
            }
        });

        // Close menu when clicking a link
        navMenu.querySelectorAll('.nav-link').forEach(function (link) {
            link.addEventListener('click', function () {
                navMenu.classList.remove('active');
            });
        });
    }

    // ---------- Scroll Animations ----------
    const animateElements = document.querySelectorAll('.animate-on-scroll');

    if (animateElements.length > 0) {
        const observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add('visible');
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.15 });

        animateElements.forEach(function (el) {
            observer.observe(el);
        });
    }

    // ---------- Auto-dismiss Messages ----------
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function (alert) {
        setTimeout(function () {
            alert.style.opacity = '0';
            alert.style.transform = 'translateY(-10px)';
            setTimeout(function () {
                alert.remove();
            }, 300);
        }, 5000);
    });

    // ---------- Animated Counters ----------
    const counters = document.querySelectorAll('.stat-number');

    if (counters.length > 0) {
        const counterObserver = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    const target = parseInt(entry.target.getAttribute('data-target'));
                    const suffix = entry.target.getAttribute('data-suffix') || '';
                    animateCounter(entry.target, target, suffix);
                    counterObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.5 });

        counters.forEach(function (counter) {
            counterObserver.observe(counter);
        });
    }

    function animateCounter(element, target, suffix) {
        let current = 0;
        const increment = target / 60;
        const duration = 1500;
        const stepTime = duration / 60;

        function update() {
            current += increment;
            if (current >= target) {
                element.textContent = target + suffix;
                return;
            }
            element.textContent = Math.floor(current) + suffix;
            requestAnimationFrame(update);
        }

        setTimeout(update, 200);
    }

    // ---------- Milestone Toggle (AJAX) ----------
    document.querySelectorAll('.milestone-toggle').forEach(function (btn) {
        btn.addEventListener('click', function () {
            const milestoneId = this.getAttribute('data-milestone-id');
            const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]')?.value ||
                              getCookie('csrftoken');

            fetch('/roadmap/toggle-milestone/' + milestoneId + '/', {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrfToken,
                    'Content-Type': 'application/json',
                },
            })
            .then(function (response) { return response.json(); })
            .then(function (data) {
                if (data.status === 'ok') {
                    location.reload();
                }
            })
            .catch(function (error) {
                console.error('Error toggling milestone:', error);
            });
        });
    });

    // ---------- CSRF Cookie Helper ----------
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    // Make getCookie available globally for chatbot.js
    window.getCookie = getCookie;
});
