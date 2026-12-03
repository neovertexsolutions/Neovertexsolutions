/* ==========================================================================
   NeoVertex Solutions - Main JavaScript file (White Theme)
   Contains: Scroll Effects, Mobile Drawer Toggle, and Scroll Reveals
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {

    // --- 1. Navbar Scroll Effect ---
    const navbar = document.getElementById('navbar');
    const scrollThreshold = 50;

    function handleNavbarScroll() {
        if (window.scrollY > scrollThreshold) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    }
    
    window.addEventListener('scroll', handleNavbarScroll);
    handleNavbarScroll(); // Initial check


    // --- 2. Mobile Menu Toggle ---
    const mobileToggle = document.getElementById('mobile-toggle');
    const mobileDrawer = document.getElementById('mobile-drawer');
    const mobileLinks = document.querySelectorAll('.mobile-link');

    function toggleMobileMenu() {
        mobileToggle.classList.toggle('active');
        mobileDrawer.classList.toggle('active');
        
        // Prevent body scrolling when menu is open
        if (mobileDrawer.classList.contains('active')) {
            document.body.style.overflow = 'hidden';
        } else {
            document.body.style.overflow = '';
        }
    }

    if (mobileToggle && mobileDrawer) {
        mobileToggle.addEventListener('click', toggleMobileMenu);

        // Close menu when a link is clicked
        mobileLinks.forEach(link => {
            link.addEventListener('click', () => {
                mobileToggle.classList.remove('active');
                mobileDrawer.classList.remove('active');
                document.body.style.overflow = '';
            });
        });
    }


    // --- 3. Scroll Reveal Animations (Intersection Observer) ---
    const revealElements = document.querySelectorAll('.reveal');
    
    const revealObserverOption = {
        threshold: 0.1,
        rootMargin: '0px 0px -40px 0px'
    };

    const revealObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                observer.unobserve(entry.target); // Animates only once
            }
        });
    }, revealObserverOption);

    revealElements.forEach(el => revealObserver.observe(el));

    // --- 4. Blog “Load More” Button ---
    const showMoreButton = document.getElementById('show-more-posts');
    const hiddenPostCards = document.querySelectorAll('.hidden-post');

    if (showMoreButton && hiddenPostCards.length) {
        const setExpandedState = (expanded) => {
            hiddenPostCards.forEach(card => {
                card.classList.toggle('hidden-post', !expanded);
                if (expanded) card.classList.add('active');
            });
            showMoreButton.textContent = expanded ? 'Show Less Stories' : 'Read More Stories';
            showMoreButton.setAttribute('data-expanded', String(expanded));
        };

        showMoreButton.addEventListener('click', () => {
            const isExpanded = showMoreButton.getAttribute('data-expanded') === 'true';
            setExpandedState(!isExpanded);
        });

        const blogReadMoreLinks = document.querySelectorAll('.blog-grid .post-card .btn-outline');
        blogReadMoreLinks.forEach(link => {
            link.addEventListener('click', (event) => {
                event.preventDefault();
                const card = link.closest('.post-card');
                if (!card) return;

                const isOpen = card.classList.toggle('open');
                link.textContent = isOpen ? 'Show Less' : 'Read More';
                if (isOpen) {
                    card.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            });
        });
    }


    // --- 5. Font Changer Panel Logic ---
    const fontChangerToggle = document.getElementById('font-changer-toggle');
    const fontChangerPanel = document.getElementById('font-changer-panel');
    const fontChangerClose = document.getElementById('font-changer-close');
    const presetCards = document.querySelectorAll('.preset-card');

    const fontPresets = {
        'modern-tech': {
            heading: "'Outfit', sans-serif",
            body: "'Inter', sans-serif"
        },
        'elegant-editorial': {
            heading: "'Playfair Display', serif",
            body: "'Lora', serif"
        },
        'futuristic-minimal': {
            heading: "'Space Grotesk', sans-serif",
            body: "'Plus Jakarta Sans', sans-serif"
        },
        'avant-garde': {
            heading: "'Syne', sans-serif",
            body: "'Plus Jakarta Sans', sans-serif"
        },
        'corporate-classic': {
            heading: "'Plus Jakarta Sans', sans-serif",
            body: "'Inter', sans-serif"
        }
    };

    function toggleFontPanel() {
        fontChangerPanel.classList.toggle('active');
    }

    function closeFontPanel() {
        fontChangerPanel.classList.remove('active');
    }

    if (fontChangerToggle) {
        fontChangerToggle.addEventListener('click', (e) => {
            e.stopPropagation();
            toggleFontPanel();
        });
    }

    if (fontChangerClose) {
        fontChangerClose.addEventListener('click', (e) => {
            e.stopPropagation();
            closeFontPanel();
        });
    }

    // Close panel on outside click
    document.addEventListener('click', (e) => {
        if (fontChangerPanel && !fontChangerPanel.contains(e.target) && e.target !== fontChangerToggle) {
            closeFontPanel();
        }
    });

    function applyFontPreset(presetKey) {
        const fonts = fontPresets[presetKey];
        if (fonts) {
            document.documentElement.style.setProperty('--font-heading', fonts.heading);
            document.documentElement.style.setProperty('--font-display', fonts.heading);
            document.documentElement.style.setProperty('--font-primary', fonts.body);
            document.documentElement.style.setProperty('--font-body', fonts.body);
            
            presetCards.forEach(card => {
                if (card.getAttribute('data-preset') === presetKey) {
                    card.classList.add('active');
                } else {
                    card.classList.remove('active');
                }
            });

            localStorage.setItem('neovertex-font-preset', presetKey);
        }
    }

    presetCards.forEach(card => {
        card.addEventListener('click', () => {
            const presetKey = card.getAttribute('data-preset');
            applyFontPreset(presetKey);
        });
    });

    // Initial Font Setup
    const savedPreset = localStorage.getItem('neovertex-font-preset') || 'modern-tech';
    applyFontPreset(savedPreset);

    // --- 6. Render Team Members Dynamically ---
const teamMembers = [
    { name: "Binod Sharma", role: "Chief Executive Officer", image: "binod_sharma.png", seed: "Binod" }, 
    { name: "Abina Bhusal", role: "Front-end Developer", image: "abina_bhusal.jpg", seed: "Abina" },
    { name: "Ranjeet Khatri", role: "Android App Developer", image: "ranjeet_khatri.jpg", seed: "Ranjeet" },
    { name: "Krishna Bhandari", role: "Back-end Developer", image: "krishna_bhandari.jpg", seed: "Krishna" }
];

const teamGrid = document.getElementById('team-grid');
if (teamGrid && teamGrid.children.length === 0) {
    const renderMembers = (members) => members.map(member => `
        <div class="team-card">
            <div class="member-image-wrapper">
                <!-- Path yahan update kiya hai: /static/images/ -->
                <img src="/static/images/${member.image}" alt="${member.name}" class="member-img" onerror="this.src='https://api.dicebear.com/7.x/avataaars/svg?seed=${member.seed}'">
                
                <div class="member-socials-overlay">
                    <a href="#" class="member-social-link" aria-label="GitHub" target="_blank">
                            <svg width="18" height="18" fill="currentColor" viewBox="0 0 24 24"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
                        </a>
                        <a href="#" class="member-social-link" aria-label="LinkedIn" target="_blank">
                            <svg width="18" height="18" fill="currentColor" viewBox="0 0 24 24"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 01-2.063-2.065 2.064 2.064 0 112.063 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>
                        </a>
                        <a href="#" class="member-social-link" aria-label="Portfolio" target="_blank">
                            <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"></circle><line x1="2" y1="12" x2="22" y2="12"></line><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"></path></svg>
                        </a>
                </div>
            </div>
            <h4 class="member-name">${member.name}</h4>
            <span class="member-role">${member.role}</span>
        </div>
    `).join('');
    teamGrid.innerHTML = renderMembers(teamMembers);
}

    // --- 7. Portfolio Projects Data & Render ---
    const projects = [
        {
            title: "Mother Star Music",
            category: "website",
            desc: "Music streaming platform showcasing Nepali artists and playlists.",
            image: "https://images.unsplash.com/photo-1511671782779-c97d3d27a1d4?auto=format&fit=crop&w=600&q=80",
            link: "https://mothersstarmusic.com"
        },
        {
            title: "Sita Path Lab Management",
            category: "web app",
            desc: "Comprehensive laboratory management system for patient records, test results, and clinic operations.",
            image: "https://images.unsplash.com/photo-1579684385127-1ef15d508118?auto=format&fit=crop&w=600&q=80"
        }
    ];

    const portfolioGrid = document.getElementById('portfolio-grid');

    function renderProjects() {
        if (!portfolioGrid) return;
        
        portfolioGrid.innerHTML = projects.map(p => `
            <div class="portfolio-card reveal active">
                <div class="portfolio-img-wrapper">
                    <img src="${p.image}" alt="${p.title}" class="portfolio-img">
                </div>
                <div class="portfolio-info">
                    <span class="portfolio-tag">${p.category.toUpperCase()}</span>
                    <h4 class="portfolio-card-title">${p.title}</h4>
                    <p class="portfolio-card-desc">${p.desc}</p>
                    ${p.link ? `<a href="${p.link}" target="_blank" class="portfolio-card-link">Visit Site</a>` : ''}
                </div>
            </div>
        `).join('');
    }

    if (portfolioGrid && portfolioGrid.children.length === 0) {
        renderProjects();
    }

    // --- 8. Service Details Panel Logic ---
    const detailPanel = document.getElementById('service-detail-panel');
    const detailTitle = document.getElementById('detail-title');
    const detailSummary = document.getElementById('detail-summary');
    const detailDescription = document.getElementById('detail-description');
    const detailImage = document.getElementById('detail-image');
    const detailFeatures = document.getElementById('detail-features');
    const detailClose = document.getElementById('detail-close');
    const detailTabs = document.querySelectorAll('.detail-tab');
    const detailTriggers = document.querySelectorAll('.detail-trigger');

    if (detailImage) {
        detailImage.onerror = () => {
            detailImage.src = '/static/images/image.png';
        };
    }

    const serviceDetails = {
        'website-development': {
            title: 'Website Development',
            summary: 'NeoVertex Solutions is a leading web development and design company dedicated to building responsive, secure, and scalable digital solutions that drive real business growth.',
            description: 'We specialize in creating modern, high-performance websites tailored to the unique needs of startups, businesses, and organizations. From custom website development to intuitive user experiences, our team delivers professional web solutions that strengthen your brand, engage your audience, and help you achieve measurable results.',
            image: 'https://images.unsplash.com/photo-1498050108023-c5249f4df085?auto=format&fit=crop&w=900&q=80',
            features: [
                'Fully Responsive: Mobile-first design ensuring perfect experience on every device.',
                'SEO Optimized: Built with SEO best practices to help you rank higher.',
                'Easy to Manage: We use user-friendly CMS systems so you stay in control.'
            ]
        },
        'digital-marketing': {
            title: 'Digital Marketing',
            summary: 'Effective digital marketing that grows your audience, increases leads, and turns clicks into customers.',
            description: 'Our digital marketing service blends data-driven strategy with creative execution to boost your brand visibility, paid advertising performance, and customer engagement.',
            image: 'https://images.unsplash.com/photo-1504384308090-c894fdcc538d?auto=format&fit=crop&w=900&q=80',
            features: [
                'Targeted campaigns to drive measurable growth.',
                'SEO and content strategy to build long-term authority.',
                'Social media management that strengthens brand awareness.'
            ]
        },
        'graphics-design': {
            title: 'Graphics Designing',
            summary: 'Beautiful visual design and branding that make your business look polished, professional, and memorable.',
            description: 'Our graphics design service includes branding, logos, UI assets, and marketing collateral crafted to reinforce your identity and attract your ideal audience.',
            image: 'https://images.unsplash.com/photo-1515378791036-0648a3ef77b2?auto=format&fit=crop&w=900&q=80',
            features: [
                'Custom brand identity and logo creation.',
                'Visual marketing assets for social, print, and web.',
                'Design systems that keep your brand cohesive across channels.'
            ]
        },
        'video-editing': {
            title: 'Video Editing & Post Production',
            summary: 'Story-driven video production that elevates your brand message across digital campaigns.',
            description: 'From editing and motion graphics to sound design and color grading, we create polished videos that captivate audiences and support your marketing goals.',
            image: '/static/images/hero_office.jpg',
            features: [
                'Professional editing and post-production workflows.',
                'Dynamic visual effects and color correction.',
                'Storytelling-focused content for social and web.'
            ]
        },
        'seo-optimization': {
            title: 'Search Engine Optimization',
            summary: 'SEO services that increase organic traffic, improve ranking, and help potential customers discover your business.',
            description: 'We provide technical SEO, keyword research, and on-page optimizations that make your website more visible and easier to find.',
            image: 'https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=900&q=80',
            features: [
                'Technical SEO audits and site performance enhancements.',
                'Strategic keyword optimization and content guidance.',
                'Link building and local search improvements.'
            ]
        }
    };

    function updateDetailPanel(serviceKey) {
        const service = serviceDetails[serviceKey];
        if (!service) return;

        detailTitle.textContent = service.title;
        detailSummary.textContent = service.summary;
        detailDescription.textContent = service.description;
        detailImage.src = service.image || detailImage.src;
        detailImage.alt = service.title;
        detailFeatures.innerHTML = service.features.map(item => `<li>${item}</li>`).join('');

        detailTabs.forEach(tab => {
            tab.classList.toggle('active', tab.dataset.service === serviceKey);
        });

        detailPanel.setAttribute('aria-hidden', 'false');
        detailPanel.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }

    detailTriggers.forEach(trigger => {
        trigger.addEventListener('click', event => {
            event.preventDefault();
            const serviceKey = trigger.dataset.service;
            updateDetailPanel(serviceKey);
        });
    });

    detailTabs.forEach(tab => {
        tab.addEventListener('click', () => {
            const serviceKey = tab.dataset.service;
            updateDetailPanel(serviceKey);
        });
    });

    if (detailClose) {
        detailClose.addEventListener('click', () => {
            detailPanel.setAttribute('aria-hidden', 'true');
        });
    }

    // --- 9. Service Section Inquiry Form Logic ---
    const serviceInquiryForm = document.getElementById('service-inquiry-form');
    const serviceInquirySuccess = document.getElementById('service-inquiry-success');
    const serviceSelect = document.getElementById('si-service');
    const serviceInquiryResetBtn = document.getElementById('si-reset-btn');

    window.selectServiceForForm = function(serviceName) {
        const box = document.getElementById('service-inquiry-box');
        if (serviceInquiryForm && serviceInquirySuccess) {
            serviceInquiryForm.style.display = 'block';
            serviceInquirySuccess.style.display = 'none';
        }
        if (serviceSelect && serviceName) {
            let matched = false;
            for (const opt of serviceSelect.options) {
                if (opt.value.toLowerCase() === serviceName.toLowerCase() || opt.text.toLowerCase() === serviceName.toLowerCase()) {
                    serviceSelect.value = opt.value;
                    matched = true;
                    break;
                }
            }
            if (!matched) {
                const customOpt = new Option(serviceName, serviceName, true, true);
                serviceSelect.add(customOpt);
            }
        }
        if (box) {
            box.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
        const nameInput = document.getElementById('si-name');
        if (nameInput) {
            setTimeout(() => nameInput.focus(), 400);
        }
    };

    if (serviceInquiryResetBtn && serviceInquiryForm && serviceInquirySuccess) {
        serviceInquiryResetBtn.addEventListener('click', () => {
            serviceInquiryForm.reset();
            serviceInquirySuccess.style.display = 'none';
            serviceInquiryForm.style.display = 'block';
        });
    }

    if (serviceInquiryForm) {
        serviceInquiryForm.addEventListener('submit', (event) => {
            event.preventDefault();
            const submitBtn = document.getElementById('si-submit-btn');
            const errorBox = document.getElementById('si-error-msg');
            if (errorBox) {
                errorBox.style.display = 'none';
                errorBox.textContent = '';
            }

            const originalBtnHtml = submitBtn ? submitBtn.innerHTML : 'Submit Request';
            if (submitBtn) {
                submitBtn.textContent = 'Submitting...';
                submitBtn.disabled = true;
            }

            const formData = new FormData(serviceInquiryForm);
            const csrfInput = serviceInquiryForm.querySelector('[name=csrfmiddlewaretoken]');
            const csrfToken = csrfInput ? csrfInput.value : '';

            fetch('/service-inquiry/submit/', {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrfToken,
                },
                body: formData,
            })
            .then(res => res.json())
            .then(data => {
                if (data.success) {
                    serviceInquiryForm.style.display = 'none';
                    if (serviceInquirySuccess) serviceInquirySuccess.style.display = 'block';
                } else if (errorBox) {
                    errorBox.textContent = data.error || 'Could not submit your request. Please try again.';
                    errorBox.style.display = 'block';
                }
            })
            .catch(() => {
                if (errorBox) {
                    errorBox.textContent = 'Network error. Please check your connection and try again.';
                    errorBox.style.display = 'block';
                }
            })
            .finally(() => {
                if (submitBtn) {
                    submitBtn.innerHTML = originalBtnHtml;
                    submitBtn.disabled = false;
                }
            });
        });
    }
});

