import sys

html_content = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Portfolio y CV de Ana Colina Arismendi, Data Analyst con foco en Healthcare & Pharma. Python, SQL y fundamentos de Machine Learning.">
    <!-- Open Graph -->
    <meta property="og:title" content="Ana Colina Arismendi - Data Analyst | Healthcare & Pharma">
    <meta property="og:description" content="Portfolio y CV de Ana Colina Arismendi, Data Analyst con foco en Healthcare & Pharma. Python, SQL y fundamentos de Machine Learning.">
    <meta property="og:type" content="website">
    <meta property="og:image" content="profile.jpg">
    <!-- Twitter -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="Ana Colina Arismendi - Data Analyst | Healthcare & Pharma">
    <meta name="twitter:description" content="Portfolio y CV de Ana Colina Arismendi, Data Analyst con foco en Healthcare & Pharma. Python, SQL y fundamentos de Machine Learning.">
    <meta name="twitter:image" content="profile.jpg">
    <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>📊</text></svg>">
    <title>Ana Colina Arismendi - Data Analyst | Healthcare & Pharma</title>
    <style>
        :root {
            /* Colores principales (Azul corporativo claro) */
            --bg-body: #f0f4f8; 
            --bg-alt: #e2e8f0;  
            --card-bg: #ffffff; 
            
            /* Bordes */
            --card-border: #b2d8b2; 
            --timeline-border: #8fbc8f; 
            
            /* Azules corporativos */
            --navy-dark: #1a365d; 
            --navy-light: #378ADD; 
            --cobalt: #3182ce; 
            --cobalt-hover: #2b6cb0;
            
            /* Verdes para tags */
            --slate-light: #e6f2e6; 
            --slate-text: #2e8b57; 
            
            /* Vino Burdeos (Acento) */
            --btn-accent: #B2375E; 
            --btn-accent-hover: #8C2A49;
            
            /* Texto */
            --text-main: #2d3748;
            --text-muted: #4a5568;
            
            /* Accesibilidad */
            --focus-ring: #B2375E;
        }

        @media (prefers-reduced-motion: reduce) {
            * {
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                transition-duration: 0.01ms !important;
                scroll-behavior: auto !important;
            }
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
        }
        
        /* Tipografía Serif para elegancia y formalidad */
        h1, h2, h3, .logo, .project-title, .timeline-title, .skill-cluster-title, .lang-name {
            font-family: Georgia, "Times New Roman", serif;
        }

        .mono {
            font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        }

        body {
            background-color: var(--bg-body);
            color: var(--text-main);
            line-height: 1.7;
            scroll-behavior: smooth;
        }

        a:focus-visible, button:focus-visible {
            outline: 3px solid var(--focus-ring);
            outline-offset: 2px;
        }
        
        a:focus, button:focus {
            outline: none;
        }

        .skip-link {
            position: absolute;
            top: -40px;
            left: 0;
            background: var(--navy-dark);
            color: white;
            padding: 8px 16px;
            z-index: 2000;
            transition: top 0.2s;
            text-decoration: none;
            font-weight: bold;
        }
        .skip-link:focus-visible {
            top: 0;
            outline: 3px solid var(--btn-accent);
        }

        /* --- Navbar --- */
        nav {
            background-color: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(12px);
            position: sticky;
            top: 0;
            z-index: 1000;
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 1rem 5%;
            border-bottom: 1px solid rgba(178, 216, 178, 0.5); /* Borde verde suave */
        }

        .menu-toggle {
            display: none;
            background: none;
            border: none;
            font-size: 1.5rem;
            color: var(--navy-dark);
            cursor: pointer;
        }

        .nav-links {
            display: flex;
            gap: 2rem;
        }
        
        .nav-links a {
            color: var(--navy-dark);
            text-decoration: none;
            font-weight: 500;
            font-size: 0.9rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            transition: color 0.3s;
        }

        .nav-links a:hover {
            color: var(--btn-accent);
        }

        @media (max-width: 899px) {
            .menu-toggle {
                display: block;
            }
            .nav-links {
                display: none;
                flex-direction: column;
                position: absolute;
                top: 100%;
                left: 0;
                width: 100%;
                background-color: rgba(255, 255, 255, 0.98);
                padding: 1rem 5%;
                border-bottom: 1px solid var(--card-border);
                box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            }
            .nav-links.open {
                display: flex;
            }
        }

        .lang-selector {
            display: flex;
            gap: 0.25rem;
        }

        .lang-btn {
            background: none;
            border: 1px solid transparent;
            padding: 4px 8px;
            cursor: pointer;
            border-radius: 6px;
            font-size: 0.8rem;
            font-weight: 700;
            color: var(--navy-dark);
            transition: all 0.3s ease;
        }

        .lang-btn:hover {
            background-color: var(--bg-alt);
        }

        .lang-btn.active {
            background-color: rgba(178, 55, 94, 0.1);
            color: var(--btn-accent);
            border-color: rgba(178, 55, 94, 0.3);
        }

        /* --- Hero Header --- */
        header {
            background: linear-gradient(135deg, var(--navy-dark) 0%, #2A4365 60%, #46253b 100%);
            color: white;
            padding: 6rem 5%;
            text-align: center;
            display: flex;
            flex-direction: column;
            align-items: center;
            position: relative;
            overflow: hidden;
        }
        
        header::before {
            content: '';
            position: absolute;
            top: -50%; left: -50%; width: 200%; height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.03) 10%, transparent 10%), radial-gradient(circle, rgba(255,255,255,0.03) 10%, transparent 10%);
            background-size: 20px 20px;
            background-position: 0 0, 10px 10px;
            opacity: 0.5;
            pointer-events: none;
        }

        .avatar {
            width: 150px;
            height: 150px;
            border-radius: 50%;
            object-fit: cover;
            border: 3px solid rgba(255,255,255,0.8);
            box-shadow: 0 0 0 6px rgba(255,255,255,0.1), 0 15px 35px rgba(0,0,0,0.4);
            margin-bottom: 2rem;
            position: relative;
            z-index: 2;
            transition: transform 0.5s ease;
        }
        
        .avatar:hover {
            transform: scale(1.05);
        }

        header h1 {
            font-size: clamp(2.5rem, 6vw, 4rem);
            margin-bottom: 0.5rem;
            font-weight: normal;
            letter-spacing: -0.5px;
            position: relative;
            z-index: 2;
        }

        header p.hero-subtitle {
            font-size: clamp(1.1rem, 2.5vw, 1.4rem);
            font-weight: 300;
            color: rgba(255,255,255,0.85);
            margin-bottom: 2rem;
            max-width: 700px;
            letter-spacing: 1px;
            text-transform: uppercase;
            position: relative;
            z-index: 2;
        }

        .pills {
            display: flex;
            gap: 1rem;
            flex-wrap: wrap;
            justify-content: center;
            margin-bottom: 3rem;
            position: relative;
            z-index: 2;
        }

        .pill {
            background-color: rgba(255, 255, 255, 0.95);
            color: var(--navy-dark);
            padding: 8px 18px;
            border-radius: 30px;
            font-size: 0.85rem;
            font-weight: 700;
            border: 2px solid #248A64;
            letter-spacing: 0.5px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
        }
        
        .pill:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(0,0,0,0.2);
            border-color: var(--btn-accent);
        }

        .actions {
            display: flex;
            gap: 1.5rem;
            flex-wrap: wrap;
            justify-content: center;
            position: relative;
            z-index: 2;
        }

        .btn {
            padding: 12px 32px;
            border-radius: 30px;
            font-weight: 600;
            text-decoration: none;
            transition: all 0.3s ease;
            display: inline-block;
            cursor: pointer;
            border: none;
            font-size: 1rem;
            letter-spacing: 0.5px;
        }

        .btn-secondary {
            background-color: transparent;
            color: white;
            border: 2px solid rgba(255,255,255,0.6);
        }

        .btn-secondary:hover {
            background-color: white;
            color: var(--navy-dark);
            transform: translateY(-2px);
            box-shadow: 0 10px 20px rgba(0,0,0,0.2);
        }

        /* --- Panel Métricas --- */
        .metrics-container {
            max-width: 1100px;
            margin: -4rem auto 3rem;
            padding: 0 5%;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 1.5rem;
            position: relative;
            z-index: 10;
        }

        /* Estilo general de las tarjetas para darles elegancia */
        .metric-card, .profile-card, .timeline-content, .skill-cluster, .project-card, .lang-card {
            background-color: var(--card-bg);
            border: 1px solid rgba(178, 216, 178, 0.4);
            border-radius: 16px;
            padding: 2rem;
            box-shadow: 0 10px 30px -10px rgba(26, 54, 93, 0.08); /* Sombra difusa y sofisticada */
            transition: transform 0.4s ease, box-shadow 0.4s ease;
        }

        .metric-card {
            text-align: center;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }
        
        .metric-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 20px 40px -10px rgba(26, 54, 93, 0.12);
        }

        .metric-icon {
            margin-bottom: 1.2rem;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .metric-icon svg {
            width: 46px;
            height: 46px;
            transition: all 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }

        .metric-card:hover .metric-icon svg {
            transform: scale(1.2) translateY(-4px);
            filter: drop-shadow(0 10px 15px rgba(0,0,0,0.1));
        }

        .icon-blue { stroke: #378ADD; fill: rgba(55, 138, 221, 0.12); }
        .icon-green { stroke: #248A64; fill: rgba(36, 138, 100, 0.12); }
        .icon-wine { stroke: #B2375E; fill: rgba(178, 55, 94, 0.12); }
        .icon-gold { stroke: #D97706; fill: rgba(217, 119, 6, 0.12); }

        .metric-text {
            font-size: 1rem;
            font-weight: 500;
            color: var(--navy-dark);
            line-height: 1.5;
        }

        /* --- Main Content --- */
        main {
            max-width: 1000px;
            margin: 0 auto;
            padding: 3rem 5%;
        }

        section {
            margin-bottom: 6rem;
        }

        .section-title {
            font-size: 2.2rem;
            color: var(--navy-dark);
            margin-bottom: 3rem;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 1.5rem;
            text-align: center;
            font-weight: normal;
        }

        .section-title::before,
        .section-title::after {
            content: '';
            height: 1px;
            flex-grow: 1;
            background: linear-gradient(90deg, transparent, var(--btn-accent), transparent);
            opacity: 0.4;
        }

        /* --- Perfil --- */
        .profile-card {
            font-size: 1.1rem;
            color: var(--text-muted);
            line-height: 1.8;
            text-align: justify;
        }

        /* --- Timeline (Exp & Edu) --- */
        .timeline {
            border-left: 2px solid var(--timeline-border);
            padding-left: 2.5rem;
            margin-left: 1rem;
        }

        .timeline-item {
            position: relative;
            margin-bottom: 4rem;
        }

        @keyframes subtlePulse {
            0% { box-shadow: 0 0 0 0 rgba(178, 55, 94, 0.3); }
            70% { box-shadow: 0 0 0 10px rgba(178, 55, 94, 0); }
            100% { box-shadow: 0 0 0 0 rgba(178, 55, 94, 0); }
        }

        .timeline-item::before {
            content: '';
            position: absolute;
            left: -3.2rem;
            top: 0.2rem;
            width: 22px;
            height: 22px;
            background-color: var(--bg-body);
            border: 5px solid var(--btn-accent);
            border-radius: 50%;
            animation: subtlePulse 3s infinite;
        }

        .timeline-date {
            font-weight: 600;
            color: var(--btn-accent);
            font-size: 0.95rem;
            letter-spacing: 2px;
            margin-bottom: 0.5rem;
            font-family: ui-monospace, SFMono-Regular, monospace;
        }

        .timeline-title {
            font-size: 1.6rem;
            font-weight: normal;
            color: var(--navy-dark);
            margin-bottom: 0.3rem;
        }

        .timeline-subtitle {
            font-weight: 600;
            color: var(--navy-light);
            margin-bottom: 1.5rem;
            font-size: 1.05rem;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .timeline-content ul {
            margin-left: 1.2rem;
            color: var(--text-muted);
        }

        .timeline-content li {
            margin-bottom: 0.8rem;
        }

        /* --- Habilidades en Clusters --- */
        .skills-container {
            display: grid;
            grid-template-columns: 1fr;
            gap: 2rem;
        }

        @media (min-width: 768px) {
            .skills-container {
                grid-template-columns: repeat(3, 1fr);
            }
        }
        
        .skill-cluster:hover {
            transform: translateY(-5px);
            border-color: var(--btn-accent);
        }

        .skill-cluster-title {
            font-size: 1.3rem;
            color: var(--navy-dark);
            margin-bottom: 1.5rem;
            font-weight: normal;
            border-bottom: 1px solid rgba(178, 55, 94, 0.2);
            padding-bottom: 0.8rem;
            text-align: center;
        }

        .skill-list {
            list-style: none;
            display: flex;
            flex-direction: column;
            gap: 1rem;
        }

        .skill-item {
            display: flex;
            align-items: center;
            gap: 0.8rem;
            font-weight: 500;
            color: var(--text-muted);
        }

        .skill-item::before {
            content: '♦';
            color: var(--btn-accent);
            font-size: 1.2rem;
        }

        /* --- Proyectos --- */
        .projects-grid {
            display: grid;
            grid-template-columns: 1fr;
            gap: 2rem;
        }

        @media (min-width: 768px) {
            .projects-grid {
                grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            }
        }

        .project-card {
            display: flex;
            flex-direction: column;
        }

        .project-card:hover {
            transform: translateY(-8px);
            box-shadow: 0 20px 40px -10px rgba(26, 54, 93, 0.15);
            border-color: var(--btn-accent);
        }

        .project-title {
            font-size: 1.4rem;
            color: var(--navy-dark);
            font-weight: normal;
            margin-bottom: 0.8rem;
        }

        .project-desc {
            color: var(--text-muted);
            font-size: 1rem;
            margin-bottom: 2rem;
            flex-grow: 1;
            line-height: 1.6;
        }

        .project-tech {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-bottom: 1.5rem;
        }

        .tech-tag {
            background-color: var(--slate-light);
            color: var(--slate-text);
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
            letter-spacing: 0.5px;
            border: 1px solid rgba(46, 139, 87, 0.2);
        }

        .project-link {
            color: var(--navy-light);
            text-decoration: none;
            font-weight: 600;
            font-size: 0.95rem;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            padding: 8px 16px;
            background-color: transparent;
            border-radius: 30px;
            border: 1px solid var(--card-border);
            transition: all 0.3s ease;
        }
        
        .project-link:hover {
            background-color: var(--btn-accent);
            border-color: var(--btn-accent);
            color: white;
        }

        .cert-link {
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            font-size: 0.78rem;
            font-weight: 600;
            color: var(--navy-dark);
            text-decoration: none;
            padding: 3px 9px;
            border-radius: 12px;
            border: 1px solid var(--timeline-border);
            background-color: var(--slate-light);
            transition: all 0.25s ease;
            margin-left: 0.4rem;
            vertical-align: middle;
            white-space: nowrap;
        }

        .cert-link:hover {
            background-color: var(--btn-accent);
            border-color: var(--btn-accent);
            color: white;
            transform: translateY(-1px);
            box-shadow: 0 4px 10px rgba(178, 55, 94, 0.25);
        }

        /* --- Idiomas --- */
        .lang-cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1.5rem;
        }
        
        .lang-card {
            text-align: center;
        }
        
        .lang-card:hover {
            transform: translateY(-5px);
            border-color: var(--navy-light);
        }

        .lang-name {
            font-weight: normal;
            color: var(--navy-dark);
            font-size: 1.4rem;
            margin-bottom: 0.5rem;
        }

        .lang-level {
            color: var(--text-muted);
            font-size: 0.95rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            font-weight: 500;
        }

        /* --- Footer & Contact --- */
        footer {
            background-color: var(--navy-dark);
            color: white;
            padding: 5rem 5% 3rem;
            text-align: center;
        }

        .contact-links {
            display: flex;
            justify-content: center;
            flex-wrap: wrap;
            gap: 1.5rem;
            margin-bottom: 4rem;
        }

        .contact-btn {
            background-color: rgba(255,255,255,0.05);
            color: white;
            padding: 14px 28px;
            border-radius: 30px;
            text-decoration: none;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 0.8rem;
            border: 1px solid rgba(255,255,255,0.1);
            transition: all 0.3s ease;
        }

        .contact-btn:hover {
            background-color: var(--btn-accent);
            border-color: var(--btn-accent);
            transform: translateY(-3px);
            box-shadow: 0 10px 20px rgba(0,0,0,0.2);
        }

        .copyright {
            color: rgba(255,255,255,0.5);
            font-size: 0.9rem;
            border-top: 1px solid rgba(255,255,255,0.1);
            padding-top: 2.5rem;
            letter-spacing: 1px;
        }
    </style>
</head>
<body>
    <a href="#main-content" class="skip-link" data-i18n="skip_link">Saltar al contenido</a>

    <!-- Navegación -->
    <nav>
        <div class="logo" style="font-size: 1.2rem; font-weight: normal; color: var(--navy-dark); letter-spacing: 1px;">A. Colina</div>
        
        <button class="menu-toggle" aria-expanded="false" aria-label="Abrir menú" onclick="toggleMenu()">☰</button>
        
        <div class="nav-links" id="nav-links">
            <a href="#profile" data-i18n="nav_profile" onclick="closeMenu()">Perfil</a>
            <a href="#experience" data-i18n="nav_exp" onclick="closeMenu()">Experiencia</a>
            <a href="#education" data-i18n="nav_edu" onclick="closeMenu()">Educación</a>
            <a href="#skills" data-i18n="nav_skills" onclick="closeMenu()">Habilidades</a>
            <a href="#projects" data-i18n="nav_projects" onclick="closeMenu()">Proyectos</a>
        </div>
        <div class="lang-selector">
            <button class="lang-btn active" aria-pressed="true" aria-label="Español" onclick="setLang('es', this)" id="btn-es">ES</button>
            <button class="lang-btn" aria-pressed="false" aria-label="English" onclick="setLang('en', this)" id="btn-en">EN</button>
            <button class="lang-btn" aria-pressed="false" aria-label="Deutsch" onclick="setLang('de', this)" id="btn-de">DE</button>
            <button class="lang-btn" aria-pressed="false" aria-label="Français" onclick="setLang('fr', this)" id="btn-fr">FR</button>
            <button class="lang-btn" aria-pressed="false" aria-label="Italiano" onclick="setLang('it', this)" id="btn-it">IT</button>
        </div>
    </nav>

    <!-- Cabecera Hero -->
    <header>
        <img src="profile.jpg" alt="Ana Colina Arismendi" class="avatar">
        <h1>Ana Colina Arismendi</h1>
        <p class="hero-subtitle" data-i18n="hero_title">📊 Data Analyst · Healthcare & Pharma</p>
        
        <div class="pills mono">
            <span class="pill">Python</span>
            <span class="pill">SQL</span>
            <span class="pill" data-i18n="pill_ml">Machine Learning</span>
        </div>

        <div class="actions">
            <a href="#contact" class="btn btn-secondary" data-i18n="btn_contact">Contactar</a>
        </div>
    </header>

    <!-- Métricas / Data Highlights -->
    <div class="metrics-container">
        <div class="metric-card">
            <div class="metric-icon">
                <svg class="icon-blue" viewBox="0 0 24 24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"></rect><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"></path></svg>
            </div>
            <div class="metric-text" data-i18n="metric_1">Conocimiento del negocio (KAM) y sector farmacéutico</div>
        </div>
        <div class="metric-card">
            <div class="metric-icon">
                <svg class="icon-green" viewBox="0 0 24 24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5" rx="9" ry="3"></ellipse><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"></path><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"></path></svg>
            </div>
            <div class="metric-text" data-i18n="metric_2">Python & SQL para modelado, ETL y análisis predictivo</div>
        </div>
        <div class="metric-card">
            <div class="metric-icon">
                <svg class="icon-wine" viewBox="0 0 24 24" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="4" width="16" height="16" rx="2" ry="2"></rect><rect x="9" y="9" width="6" height="6"></rect><line x1="9" y1="1" x2="9" y2="4"></line><line x1="15" y1="1" x2="15" y2="4"></line><line x1="9" y1="20" x2="9" y2="23"></line><line x1="15" y1="20" x2="15" y2="23"></line><line x1="20" y1="9" x2="23" y2="9"></line><line x1="20" y1="14" x2="23" y2="14"></line><line x1="1" y1="9" x2="4" y2="9"></line><line x1="1" y1="14" x2="4" y2="14"></line></svg>
            </div>
            <div class="metric-text" data-i18n="metric_3">Formación continua en IA y Machine Learning</div>
        </div>
    </div>

    <main id="main-content">
        <!-- Perfil -->
        <section id="profile">
            <h2 class="section-title" data-i18n="section_profile">Perfil Profesional</h2>
            <div class="profile-card">
                <p data-i18n="profile_desc">
                    Soy Data Analyst con foco en el sector Healthcare & Pharma. Utilizo Python, SQL y fundamentos de Machine Learning —junto con Power BI y Azure como herramientas complementarias— para transformar datos clínicos y comerciales en decisiones accionables. Cuento con un Bootcamp en Data & IA finalizado (Upgrade hub). Mi trayectoria previa en el sector farmacéutico —gestionando una cartera de 10 neurólogos (incluidos 3 especialistas en Esclerosis Múltiple), brindando trato personalizado, seguimiento y farmacovigilancia a ~50 pacientes y trabajando con sistemas CRM— me aporta experiencia en el manejo responsable de datos sensibles, visión de negocio y comunicación clara con distintos equipos. ¿Buscas una Data Analyst con experiencia en el sector salud y farma? Te invito a explorar mis proyectos o a contactarme.
                </p>
            </div>
        </section>

        <!-- Experiencia -->
        <section id="experience">
            <h2 class="section-title" data-i18n="section_exp">Experiencia Laboral</h2>
            <div class="timeline">
                
                <!-- Formación y Proyectos UOC -->
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="exp_date_uoc">2024 — Presente</div>
                    <div class="timeline-title" data-i18n="exp_title_uoc">Formación y Proyectos en Ciencia de Datos (autodidacta)</div>
                    <div class="timeline-subtitle" data-i18n="exp_subtitle_uoc">Ciencia de Datos Aplicada</div>
                    <div class="timeline-content">
                        <ul>
                            <li data-i18n="exp_uoc_bullet1">Cursé formación estructurada en Python (pandas, programación orientada a objetos, control de flujo, manejo de excepciones) y control de versiones con Git/GitHub.</li>
                            <li data-i18n="exp_uoc_bullet2">Desarrollé un pipeline de ingesta y almacenamiento (SQLite) de artículos científicos de PubMed sobre enfermedad cardiovascular, con un asistente de consulta basado en RAG.</li>
                            <li data-i18n="exp_uoc_bullet3">Construí un modelo de predicción de riesgo cardiovascular: limpieza de datos, ingeniería de variables y pipeline de preprocesamiento, comunicado en una app interactiva y una presentación con estadística embebida.</li>
                            <li data-i18n="exp_uoc_bullet4">Diseñé y desplegué (Next.js, Vercel) un portal de proyectos de datos y, como proyecto de curso, el sitio de un caso práctico simulando la creación de una startup de datos.</li>
                        </ul>
                    </div>
                </div>

                <!-- Cursos -->
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="exp_date_courses">Feb 2023 — Jul 2023</div>
                    <div class="timeline-title" data-i18n="exp_title_courses">Cursos</div>
                    <div class="timeline-subtitle" data-i18n="exp_subtitle_courses">FomentFormacio, Barcelona</div>
                    <div class="timeline-content">
                        <ul>
                            <li><span data-i18n="exp_courses_bullet1">Marketing Digital, SEO, SEM y Analítica Web.</span> <a href="certificates/certificado_foment_seo_sem_analitica_web.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view">📄 Ver certificado</a></li>
                            <li><span data-i18n="exp_courses_bullet2">Google Analytics y Google Metatags.</span> <a href="certificates/certificado_foment_marketing_digital.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view">📄 Ver certificado</a></li>
                            <li><span data-i18n="exp_courses_bullet3">Marketing Digital.</span> <a href="certificates/certificado_foment_marketing_digital.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view">📄 Ver certificado</a></li>
                        </ul>
                    </div>
                </div>

                <!-- Academia -->
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="exp_date_aula">Feb 2019 — Nov 2022</div>
                    <div class="timeline-title" data-i18n="exp_title_aula">Docente de Ciencias</div>
                    <div class="timeline-subtitle">Academia, Sevilla</div>
                    <div class="timeline-content">
                        <ul>
                            <li data-i18n="exp_aula_bullet1"><strong>Comunicación de Datos Complejos:</strong> Traduje conceptos científicos complejos a un lenguaje accesible, habilidad esencial para el data storytelling y la presentación de insights a stakeholders de negocio.</li>
                            <li data-i18n="exp_aula_bullet2"><strong>Seguimiento de Rendimiento:</strong> Analicé y evalué métricas de progreso de los estudiantes para iterar y optimizar las metodologías de enseñanza, mejorando los resultados académicos.</li>
                        </ul>
                    </div>
                </div>

                <!-- Voluntariado Pumarejo -->
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="exp_date_pumarejo">Oct 2019 — Jun 2021</div>
                    <div class="timeline-title" data-i18n="exp_title_pumarejo">Voluntariado Social y Comunitario</div>
                    <div class="timeline-subtitle">
                        <span data-i18n="exp_subtitle_pumarejo">Asociación Mujeres Supervivientes — Casa del Pumarejo, Sevilla</span>
                        <a href="certificates/certificado_voluntariado_pumarejo.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view_pumarejo">📄 Ver acreditación</a>
                    </div>
                    <div class="timeline-content">
                        <ul>
                            <li data-i18n="exp_pumarejo_bullet1"><strong>Orientación y Acompañamiento Sanitario:</strong> Asesoré a mujeres en situación de vulnerabilidad en el acceso al sistema público de salud, gestión de tarjetas sanitarias y protocolos preventivos.</li>
                            <li data-i18n="exp_pumarejo_bullet2"><strong>Dinamización y Talleres Formativos:</strong> Diseñé e impartí talleres socioeducativos sobre salud, autocuidado, derechos y prevención de la violencia, fomentando el empoderamiento personal.</li>
                            <li data-i18n="exp_pumarejo_bullet3"><strong>Gestión Comunitaria y Recursos:</strong> Coordiné iniciativas de captación de fondos (crowdfunding) y articulación de redes de apoyo mutuo para dar respuesta a emergencias sociales y de acogida.</li>
                        </ul>
                    </div>
                </div>

                <!-- Laboratorios Pellier -->
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="exp_date">Ene 2015 — Oct 2017</div>
                    <div class="timeline-title" data-i18n="exp_title">Visitadora Médica & Key Account Manager (KAM)</div>
                    <div class="timeline-subtitle">Laboratorios Pellier SRL</div>
                    <div class="timeline-content">
                        <ul>
                            <li data-i18n="exp_bullet2"><strong>Seguimiento Personalizado y Farmacovigilancia:</strong> Visitadora médica especializada en Esclerosis Múltiple: brindé trato personalizado y seguimiento continuo a ~50 pacientes en tratamiento con Blastoferon, recopilando y reportando datos de seguridad y adherencia en farmacovigilancia.</li>
                            <li data-i18n="exp_bullet1"><strong>Gestión de Cuentas Clave (KAM) y CRM:</strong> Gestioné una cartera de 10 neurólogos —incluidos 3 especialistas en Esclerosis Múltiple— además de cuentas en Pediatría y Cirugía Plástica, utilizando sistemas CRM para estructurar interacciones médicas y optimizar la prospección.</li>
                            <li data-i18n="exp_bullet4"><strong>Optimización de Prácticas:</strong> Impartí formación en el uso del kit de medicación y analicé el feedback cualitativo de pacientes y especialistas para mejorar los protocolos de acompañamiento.</li>
                        </ul>
                    </div>
                </div>
            </div>
        </section>

        <!-- Habilidades (Clusters) -->
        <section id="skills">
            <h2 class="section-title" data-i18n="section_skills">Habilidades por Dominio</h2>
            <div class="skills-container">
                <!-- Cluster 1 -->
                <div class="skill-cluster">
                    <div class="skill-cluster-title" data-i18n="skill_group1">Ciencia de Datos & Análisis</div>
                    <ul class="skill-list">
                        <li class="skill-item">Python & SQL</li>
                        <li class="skill-item" data-i18n="skill_analysis">Análisis y Modelado de Datos</li>
                        <li class="skill-item">Machine Learning & IA</li>
                        <li class="skill-item">Pandas & NumPy</li>
                        <li class="skill-item">RAG / NLP & Streamlit</li>
                        <li class="skill-item">Power BI & Azure</li>
                        <li class="skill-item" data-i18n="skill_api">Consumo de APIs</li>
                    </ul>
                </div>
                <!-- Cluster 2 -->
                <div class="skill-cluster">
                    <div class="skill-cluster-title" data-i18n="skill_group2">Sector Farmacéutico</div>
                    <ul class="skill-list">
                        <li class="skill-item" data-i18n="skill_pharma">Farmacovigilancia</li>
                        <li class="skill-item" data-i18n="skill_bio">Fármacos Biológicos</li>
                        <li class="skill-item" data-i18n="skill_safety">Seguimiento de Pacientes</li>
                    </ul>
                </div>
                <!-- Cluster 3 -->
                <div class="skill-cluster">
                    <div class="skill-cluster-title" data-i18n="skill_group3">Estrategia & KAM</div>
                    <ul class="skill-list">
                        <li class="skill-item">Key Account Management</li>
                        <li class="skill-item" data-i18n="skill_crm">Sistemas CRM</li>
                        <li class="skill-item" data-i18n="skill_plan">Visión de Negocio</li>
                        <li class="skill-item" data-i18n="skill_risk">Gestión de Riesgos</li>
                    </ul>
                </div>
            </div>
        </section>

        <!-- Proyectos Data Science -->
        <section id="projects">
            <h2 class="section-title" data-i18n="section_projects">Proyectos Data Science</h2>
            <div class="projects-grid">
                
                <div class="project-card">
                    <div class="project-title" data-i18n="proj1_title">Sofia — Asistente Clínico y RAG de Psicofarmacología</div>
                    <div class="project-tech mono">
                        <span class="tech-tag">Python</span>
                        <span class="tech-tag">RAG / LLM</span>
                        <span class="tech-tag">Streamlit</span>
                        <span class="tech-tag">NLP</span>
                        <span class="tech-tag" data-i18n="tag_safety">Farmacovigilancia</span>
                    </div>
                    <div class="project-desc" data-i18n="proj1_desc">
                        Sistema de soporte a la decisión clínica y generación aumentada por recuperación (RAG) enfocado en psicofarmacología basada en la evidencia. Integra 244 documentos clínicos consolidados (Jufe, Stahl, CANMAT) para consulta posológica, análisis de interacciones enzimáticas del citocromo P450 y alertas de seguridad con política de grounding estricto.
                    </div>
                    <div style="display: flex; gap: 1rem; flex-wrap: wrap; margin-top: auto;">
                        <a href="https://appapppy-olzne8ryns9sw9j6dc6rbw.streamlit.app" target="_blank" rel="noopener noreferrer" class="project-link" style="background-color: var(--navy-dark); color: white; border-color: var(--navy-dark);">🚀 <span data-i18n="proj_demo">Ver aplicación</span></a>
                        <a href="https://github.com/anacolinaarismendi/Sofia" target="_blank" rel="noopener noreferrer" class="project-link">🔗 <span data-i18n="proj_link">Ver repositorio</span></a>
                    </div>
                </div>

                <div class="project-card">
                    <div class="project-title" data-i18n="proj2_title">Gas-to-HeatPump Advisor — Modelado Energético y ROI (Frankfurt)</div>
                    <div class="project-tech mono">
                        <span class="tech-tag">Python</span>
                        <span class="tech-tag">Scikit-learn</span>
                        <span class="tech-tag">Streamlit</span>
                        <span class="tech-tag">Plotly</span>
                        <span class="tech-tag">Open-Meteo API</span>
                    </div>
                    <div class="project-desc" data-i18n="proj2_desc">
                        Aplicación interactiva multilingüe que modela el consumo de gas residencial en Frankfurt am Main mediante regresión lineal física con Grados-Día de Calefacción (estándar VDI 2067 y datos Open-Meteo/DWD). Cuantifica bandas de incertidumbre climática (P10–P90) y compara el coste acumulado a 15 años entre caldera de gas y sistema híbrido (bomba de calor + gas) bajo escenarios EU ETS-2.
                    </div>
                    <div style="display: flex; gap: 1rem; flex-wrap: wrap; margin-top: auto;">
                        <a href="https://gas-to-heatpump-advisor-hea.streamlit.app" target="_blank" rel="noopener noreferrer" class="project-link" style="background-color: var(--navy-dark); color: white; border-color: var(--navy-dark);">🚀 <span data-i18n="proj_demo">Ver aplicación</span></a>
                        <a href="https://github.com/anacolinaarismendi/Gas-to-heatpump-advisor" target="_blank" rel="noopener noreferrer" class="project-link">🔗 <span data-i18n="proj_link">Ver repositorio</span></a>
                    </div>
                </div>

            </div>
        </section>

        <!-- Educación -->
        <section id="education">
            <h2 class="section-title" data-i18n="section_edu">Educación y Formación</h2>
            <div class="timeline">
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="edu1_date">2024 — En curso</div>
                    <div class="timeline-title" data-i18n="edu1_title">Grado en Ciencia de Datos Aplicada</div>
                    <div class="timeline-subtitle">Universitat Oberta de Catalunya (UOC)</div>
                </div>
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="edu_bootcamp_date">Finalizado · Abr 2026</div>
                    <div class="timeline-title" data-i18n="edu_bootcamp_title">Bootcamp en Data & IA</div>
                    <div class="timeline-subtitle">Upgrade hub</div>
                </div>
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="edu2_date">Mar 2017 — Nov 2017</div>
                    <div class="timeline-title" data-i18n="edu2_title">Visitador Médico Profesional – Gestión Comercial y Marketing Farmacéutico</div>
                    <div class="timeline-subtitle">
                        <span>Universidad Católica del Uruguay (UCU)</span>
                        <a href="certificates/diploma_ucu_visitador_medico.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view_diploma">📄 Ver diploma oficial</a>
                    </div>
                </div>
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="edu3_date">2012 — 2017</div>
                    <div class="timeline-title" data-i18n="edu3_title">Estudios de Medicina en formación</div>
                    <div class="timeline-subtitle">Universidad de la República (UdelaR)</div>
                </div>
            </div>
        </section>
        
        <!-- Idiomas -->
        <section id="languages">
            <h2 class="section-title" data-i18n="section_lang">Idiomas</h2>
            <div class="lang-cards">
                <div class="lang-card">
                    <div class="lang-name" data-i18n="lang_es">Español</div>
                    <div class="lang-level" data-i18n="lang_es_lvl">Nativo</div>
                </div>
                <div class="lang-card">
                    <div class="lang-name" data-i18n="lang_en">Inglés</div>
                    <div class="lang-level" data-i18n="lang_en_lvl">Fluido / Profesional</div>
                    <div style="margin-top: 0.8rem;">
                        <a href="certificates/certificado_ingles_vhs.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view">📄 Ver certificado</a>
                    </div>
                </div>
                <div class="lang-card">
                    <div class="lang-name" data-i18n="lang_de">Alemán</div>
                    <div class="lang-level" data-i18n="lang_de_lvl">Básico (A1-A2) en formación</div>
                </div>
            </div>
        </section>
    </main>

    <footer id="contact">
        <h2 style="margin-bottom: 2rem; font-family: Georgia, serif; font-weight: normal;" data-i18n="footer_contact">Contacto y Enlaces</h2>
        <div class="contact-links">
            <a href="mailto:acolinaarismendi@gmail.com" class="contact-btn">
                ✉️ acolinaarismendi@gmail.com
            </a>
            <a href="https://www.linkedin.com/in/anacolinaarismendi/" target="_blank" rel="noopener noreferrer" class="contact-btn">
                💼 LinkedIn
            </a>
            <a href="https://github.com/anacolinaarismendi" target="_blank" class="contact-btn">
                💻 GitHub
            </a>
            <div class="contact-btn" style="cursor: default;">
                📍 Frankfurt am Main, Germany
            </div>
        </div>
        <div class="copyright">
            © <span id="current-year"></span> Ana Colina Arismendi. <span data-i18n="footer_copy">Todos los derechos reservados.</span>
        </div>
    </footer>

    <!-- Script de Traducciones Dinámicas y Funcionalidad -->
    <script>
        document.getElementById('current-year').textContent = new Date().getFullYear();

        function toggleMenu() {
            const nav = document.getElementById('nav-links');
            const btn = document.querySelector('.menu-toggle');
            nav.classList.toggle('open');
            const isOpen = nav.classList.contains('open');
            btn.setAttribute('aria-expanded', isOpen);
        }
        
        function closeMenu() {
            const nav = document.getElementById('nav-links');
            const btn = document.querySelector('.menu-toggle');
            if(nav.classList.contains('open')) {
                nav.classList.remove('open');
                btn.setAttribute('aria-expanded', 'false');
            }
        }

        const dict = {
            es: {
                doc_title: "Ana Colina Arismendi - Data Analyst | Healthcare & Pharma",
                skip_link: "Saltar al contenido",
                nav_profile: "Perfil", nav_exp: "Experiencia", nav_edu: "Educación", nav_skills: "Habilidades", nav_projects: "Proyectos",
                hero_title: "📊 Data Analyst · Healthcare & Pharma",
                pill_ml: "Machine Learning",
                btn_cv: "Descargar CV (PDF)", btn_contact: "Contactar",
                metric_1: "Conocimiento del negocio (KAM) y sector farmacéutico", 
                metric_2: "Python & SQL para modelado, ETL y análisis", 
                metric_3: "Formación continua en IA y Machine Learning", 

                section_profile: "Perfil Profesional",
                profile_desc: "Soy Data Analyst con foco en el sector Healthcare & Pharma. Utilizo Python, SQL y fundamentos de Machine Learning —junto con Power BI y Azure como herramientas complementarias— para transformar datos clínicos y comerciales en decisiones accionables. Cuento con un Bootcamp en Data & IA finalizado (Upgrade hub). Mi trayectoria previa en el sector farmacéutico —gestionando una cartera de 10 neurólogos (incluidos 3 especialistas en Esclerosis Múltiple), brindando trato personalizado, seguimiento y farmacovigilancia a ~50 pacientes y trabajando con sistemas CRM— me aporta experiencia en el manejo responsable de datos sensibles, visión de negocio y comunicación clara con distintos equipos. ¿Buscas una Data Analyst con experiencia en el sector salud y farma? Te invito a explorar mis proyectos o a contactarme.",
                section_exp: "Experiencia Laboral",
                exp_date_uoc: "2024 — Presente",
                exp_title_uoc: "Formación y Proyectos en Ciencia de Datos (autodidacta)",
                exp_subtitle_uoc: "Ciencia de Datos Aplicada",
                exp_uoc_bullet1: "Cursé formación estructurada en Python (pandas, programación orientada a objetos, control de flujo, manejo de excepciones) y control de versiones con Git/GitHub.",
                exp_uoc_bullet2: "Desarrollé un pipeline de ingesta y almacenamiento (SQLite) de artículos científicos de PubMed sobre enfermedad cardiovascular, con un asistente de consulta basado en RAG.",
                exp_uoc_bullet3: "Construí un modelo de predicción de riesgo cardiovascular: limpieza de datos, ingeniería de variables y pipeline de preprocesamiento, comunicado en una app interactiva y una presentación con estadística embebida.",
                exp_uoc_bullet4: "Diseñé y desplegué (Next.js, Vercel) un portal de proyectos de datos y, como proyecto de curso, el sitio de un caso práctico simulando la creación de una startup de datos.",
                exp_date_courses: "Feb 2023 — Jul 2023",
                exp_title_courses: "Cursos",
                exp_subtitle_courses: "FomentFormacio, Barcelona",
                exp_courses_bullet1: "Marketing Digital, SEO, SEM y Analítica Web.",
                exp_courses_bullet2: "Google Analytics y Google Metatags.",
                exp_courses_bullet3: "Marketing Digital.",
                exp_date_aula: "Feb 2019 — Nov 2022", exp_title_aula: "Docente de Ciencias",
                exp_aula_bullet1: "<strong>Comunicación de Datos Complejos:</strong> Traduje conceptos científicos complejos a un lenguaje accesible, habilidad esencial para el data storytelling y la presentación de insights a stakeholders de negocio.",
                exp_aula_bullet2: "<strong>Seguimiento de Rendimiento:</strong> Analicé y evalué métricas de progreso de los estudiantes para iterar y optimizar las metodologías de enseñanza, mejorando los resultados académicos.",
                exp_date_pumarejo: "Oct 2019 — Jun 2021", exp_title_pumarejo: "Voluntariado Social y Comunitario",
                exp_subtitle_pumarejo: "Asociación Mujeres Supervivientes — Casa del Pumarejo, Sevilla",
                exp_pumarejo_bullet1: "<strong>Orientación y Acompañamiento Sanitario:</strong> Asesoré a mujeres en situación de vulnerabilidad en el acceso al sistema público de salud, gestión de tarjetas sanitarias y protocolos preventivos.",
                exp_pumarejo_bullet2: "<strong>Dinamización y Talleres Formativos:</strong> Diseñé e impartí talleres socioeducativos sobre salud, autocuidado, derechos y prevención de la violencia, fomentando el empoderamiento personal.",
                exp_pumarejo_bullet3: "<strong>Gestión Comunitaria y Recursos:</strong> Coordiné iniciativas de captación de fondos (crowdfunding) y articulación de redes de apoyo mutuo para dar respuesta a emergencias sociales y de acogida.",
                cert_view_pumarejo: "📄 Ver acreditación",
                exp_date: "Ene 2015 — Oct 2017", exp_title: "Visitadora Médica & Key Account Manager (KAM)",
                exp_bullet1: "<strong>Gestión de Cuentas Clave (KAM) y CRM:</strong> Gestioné una cartera de 10 neurólogos —incluidos 3 especialistas en Esclerosis Múltiple— además de cuentas en Pediatría y Cirugía Plástica, utilizando sistemas CRM para estructurar interacciones médicas y optimizar la prospección.",
                exp_bullet2: "<strong>Seguimiento Personalizado y Farmacovigilancia:</strong> Visitadora médica especializada en Esclerosis Múltiple: brindé trato personalizado y seguimiento continuo a ~50 pacientes en tratamiento con Blastoferon, recopilando y reportando datos de seguridad y adherencia en farmacovigilancia.",
                exp_bullet4: "<strong>Optimización de Prácticas:</strong> Impartí formación en el uso del kit de medicación y analicé el feedback cualitativo de pacientes y especialistas para mejorar los protocolos de acompañamiento.",
                section_skills: "Habilidades por Dominio",
                skill_group1: "Ciencia de Datos & Análisis", skill_analysis: "Análisis y Modelado de Datos", skill_api: "Consumo de APIs",
                skill_group2: "Sector Farmacéutico", skill_pharma: "Farmacovigilancia", skill_bio: "Fármacos Biológicos", skill_safety: "Seguimiento de Pacientes",
                skill_group3: "Estrategia & KAM", skill_crm: "Sistemas CRM", skill_plan: "Visión de Negocio", skill_risk: "Gestión de Riesgos",
                section_projects: "Proyectos Data Science",
                proj1_title: "Sofia — Asistente Clínico y RAG de Psicofarmacología",
                proj1_desc: "Sistema de soporte a la decisión clínica y generación aumentada por recuperación (RAG) enfocado en psicofarmacología basada en la evidencia. Integra 244 documentos clínicos consolidados (Jufe, Stahl, CANMAT) para consulta posológica, análisis de interacciones enzimáticas del citocromo P450 y alertas de seguridad con política de grounding estricto.",
                proj2_title: "Gas-to-HeatPump Advisor — Modelado Energético y ROI (Frankfurt)",
                proj2_desc: "Aplicación interactiva multilingüe que modela el consumo de gas residencial en Frankfurt am Main mediante regresión lineal física con Grados-Día de Calefacción (estándar VDI 2067 y datos Open-Meteo/DWD). Cuantifica bandas de incertidumbre climática (P10–P90) y compara el coste acumulado a 15 años entre caldera de gas y sistema híbrido (bomba de calor + gas) bajo escenarios EU ETS-2.",
                proj_demo: "Ver aplicación",
                proj_link: "Ver repositorio",
                tag_safety: "Farmacovigilancia",
                section_edu: "Educación y Formación",
                edu1_date: "2024 — En curso", edu1_title: "Grado en Ciencia de Datos Aplicada",
                edu_bootcamp_date: "Finalizado · Abr 2026", edu_bootcamp_title: "Bootcamp en Data & IA",
                edu2_date: "Mar 2017 — Nov 2017", edu2_title: "Visitador Médico Profesional – Gestión Comercial y Marketing Farmacéutico",
                edu3_date: "2012 — 2017", edu3_title: "Estudios de Medicina en formación", 
                section_lang: "Idiomas", lang_es: "Español", lang_es_lvl: "Nativo", lang_en: "Inglés", lang_en_lvl: "Fluido / Profesional", lang_de: "Alemán", lang_de_lvl: "Básico (A1-A2) en formación",
                cert_view: "📄 Ver certificado", cert_view_diploma: "📄 Ver diploma oficial",
                footer_contact: "Contacto y Enlaces", footer_copy: "Todos los derechos reservados."
            },
            en: {
                doc_title: "Ana Colina Arismendi - Data Analyst | Healthcare & Pharma",
                skip_link: "Skip to content",
                nav_profile: "Profile", nav_exp: "Experience", nav_edu: "Education", nav_skills: "Skills", nav_projects: "Projects",
                hero_title: "📊 Data Analyst · Healthcare & Pharma",
                pill_ml: "Machine Learning",
                btn_cv: "Download CV (PDF)", btn_contact: "Contact",
                metric_1: "Business acumen (KAM) and pharmaceutical sector", 
                metric_2: "Python & SQL for modeling, ETL and analysis", 
                metric_3: "Continuous training in AI and Machine Learning", 

                section_profile: "Professional Profile",
                profile_desc: "I am a Data Analyst focused on the Healthcare & Pharma sector. I use Python, SQL, and Machine Learning fundamentals—alongside Power BI and Azure as complementary tools—to turn clinical and commercial data into actionable decisions. I have completed a Data & AI Bootcamp (Upgrade hub). My prior pharmaceutical experience—managing a portfolio of 10 neurologists (including 3 Multiple Sclerosis specialists), providing personalized patient follow-up and pharmacovigilance for ~50 patients, and using CRM systems—gives me experience handling sensitive data responsibly, business acumen, and clear communication across teams. Looking for a Data Analyst with Healthcare & Pharma experience? Explore my projects below or get in touch.",
                section_exp: "Work Experience",
                exp_date_uoc: "2024 — Present",
                exp_title_uoc: "Data Science Training and Projects (Self-taught)",
                exp_subtitle_uoc: "Applied Data Science",
                exp_uoc_bullet1: "Completed structured training in Python (pandas, object-oriented programming, control flow, exception handling) and version control with Git/GitHub.",
                exp_uoc_bullet2: "Developed an ingestion and storage pipeline (SQLite) for PubMed scientific articles on cardiovascular disease, with a RAG-based query assistant.",
                exp_uoc_bullet3: "Built a cardiovascular risk prediction model: data cleaning, feature engineering, and preprocessing pipeline, communicated in an interactive app and a presentation with embedded statistics.",
                exp_uoc_bullet4: "Designed and deployed (Next.js, Vercel) a data projects portal and, as a course project, the site for a case study simulating the creation of a data startup.",
                exp_date_courses: "Feb 2023 — Jul 2023",
                exp_title_courses: "Courses",
                exp_subtitle_courses: "FomentFormacio, Barcelona",
                exp_courses_bullet1: "Digital Marketing, SEO, SEM and Web Analytics.",
                exp_courses_bullet2: "Google Analytics and Google Metatags.",
                exp_courses_bullet3: "Digital Marketing.",
                exp_date_aula: "Feb 2019 — Nov 2022", exp_title_aula: "Science Teacher",
                exp_aula_bullet1: "<strong>Complex Data Communication:</strong> Translated complex scientific concepts into accessible language, an essential skill for data storytelling and presenting insights to business stakeholders.",
                exp_aula_bullet2: "<strong>Performance Tracking:</strong> Analyzed and evaluated student progress metrics to iterate and optimize teaching methodologies, improving academic results.",
                exp_date_pumarejo: "Oct 2019 — Jun 2021", exp_title_pumarejo: "Social & Community Volunteering",
                exp_subtitle_pumarejo: "Mujeres Supervivientes Association — Casa del Pumarejo, Seville",
                exp_pumarejo_bullet1: "<strong>Healthcare Guidance & Support:</strong> Assisted vulnerable women in navigating the public healthcare system, processing health cards, and implementing preventive safety protocols.",
                exp_pumarejo_bullet2: "<strong>Workshops & Educational Facilitation:</strong> Designed and led community workshops on health, self-care, human rights, and gender-based violence prevention to foster empowerment.",
                exp_pumarejo_bullet3: "<strong>Community Management & Fundraising:</strong> Coordinated crowdfunding campaigns and grassroots support networks to address social emergencies and shelter needs.",
                cert_view_pumarejo: "📄 View accreditation",
                exp_date: "Jan 2015 — Oct 2017", exp_title: "Medical Representative & Key Account Manager (KAM)",
                exp_bullet1: "<strong>Key Account Management (KAM) & CRM:</strong> Managed a portfolio of 10 neurologists—including 3 Multiple Sclerosis specialists—alongside Pediatrics and Plastic Surgery accounts, leveraging CRM systems to track medical interactions and optimize prospecting.",
                exp_bullet2: "<strong>Personalized Follow-up & Pharmacovigilance:</strong> Medical representative specialized in Multiple Sclerosis: provided personalized care and ongoing follow-up to ~50 patients treated with Blastoferon, collecting and reporting safety and adherence data for pharmacovigilance.",
                exp_bullet4: "<strong>Care Practice Optimization:</strong> Delivered medication kit training and analyzed qualitative feedback from patients and specialists to improve patient support protocols.",
                section_skills: "Domain Skills",
                skill_group1: "Data Science & Analysis", skill_analysis: "Data Analysis & Modeling", skill_api: "API Consumption",
                skill_group2: "Pharmaceutical Sector", skill_pharma: "Pharmacovigilance", skill_bio: "Biological Drugs", skill_safety: "Patient Follow-up",
                skill_group3: "Strategy & KAM", skill_crm: "CRM Systems", skill_plan: "Business Acumen", skill_risk: "Risk Management",
                section_projects: "Data Science Projects",
                proj1_title: "Sofia — Clinical Assistant & Psychopharmacology RAG",
                proj1_desc: "Clinical Decision Support System (CDSS) and Retrieval-Augmented Generation (RAG) focused on evidence-based psychopharmacology. Integrates 244 consolidated clinical documents (Jufe, Stahl, CANMAT) for dosing queries, cytochrome P450 enzyme interaction analysis, and safety alerts with strict grounding.",
                proj2_title: "Gas-to-HeatPump Advisor — Energy Modeling & ROI (Frankfurt)",
                proj2_desc: "Multilingual interactive Streamlit app modeling residential natural gas consumption in Frankfurt am Main using physics-based Linear Regression with Heating Degree Days (VDI 2067 standard & Open-Meteo/DWD data). Quantifies climate uncertainty bands (P10–P90) and compares 15-year cumulative ROI between a gas boiler and a hybrid heat pump system under EU ETS-2 carbon price scenarios.",
                proj_demo: "View live app",
                proj_link: "View repository",
                tag_safety: "Pharmacovigilance",
                section_edu: "Education & Background",
                edu1_date: "2024 — In progress", edu1_title: "BSc in Applied Data Science",
                edu_bootcamp_date: "Completed · Apr 2026", edu_bootcamp_title: "Data & AI Bootcamp",
                edu2_date: "Mar 2017 — Nov 2017", edu2_title: "Professional Medical Representative – Commercial Management & Pharma Marketing",
                edu3_date: "2012 — 2017", edu3_title: "Medical Studies (In progress / Coursework)", 
                section_lang: "Languages", lang_es: "Spanish", lang_es_lvl: "Native", lang_en: "English", lang_en_lvl: "Fluent / Professional", lang_de: "German", lang_de_lvl: "Basic (A1-A2) in training",
                cert_view: "📄 View certificate", cert_view_diploma: "📄 View official diploma",
                footer_contact: "Contact & Links", footer_copy: "All rights reserved."
            },
            de: {
                doc_title: "Ana Colina Arismendi - Data Analyst | Healthcare & Pharma",
                skip_link: "Zum Hauptinhalt springen",
                nav_profile: "Profil", nav_exp: "Erfahrung", nav_edu: "Bildung", nav_skills: "Fähigkeiten", nav_projects: "Projekte",
                hero_title: "📊 Data Analyst · Healthcare & Pharma",
                pill_ml: "Machine Learning",
                btn_cv: "Lebenslauf (PDF) laden", btn_contact: "Kontakt",
                metric_1: "Geschäftsverständnis (KAM) & Pharmasektor", 
                metric_2: "Python & SQL für Modellierung, ETL und Analyse", 
                metric_3: "Kontinuierliche Weiterbildung in KI und ML", 

                section_profile: "Berufsprofil",
                profile_desc: "Ich bin Data Analystin mit Fokus auf den Bereich Healthcare & Pharma. Ich nutze Python, SQL und Grundlagen des Machine Learning – ergänzt durch Power BI und Azure – um klinische und kommerzielle Daten in fundierte Entscheidungen zu verwandeln. Ich habe ein Data & AI Bootcamp (Upgrade hub) erfolgreich abgeschlossen. Meine vorherige Erfahrung in der Pharmabranche – Betreuung eines Portfolios von 10 Neurologen (darunter 3 Spezialisten für Multiple Sklerose), persönliche Begleitung und Pharmakovigilanz für ca. 50 Patienten sowie CRM-Arbeit – verleiht mir Erfahrung im verantwortungsvollen Umgang mit sensiblen Daten, Geschäftsverständnis und klare Kommunikation im Team. Suchen Sie eine Data Analystin mit Erfahrung im Gesundheits- und Pharmasektor? Entdecken Sie meine Projekte oder kontaktieren Sie mich gerne.",
                section_exp: "Berufserfahrung",
                exp_date_uoc: "2024 — Heute",
                exp_title_uoc: "Ausbildung und Projekte in Data Science (Autodidaktisch)",
                exp_subtitle_uoc: "Applied Data Science",
                exp_uoc_bullet1: "Absolvierte strukturierte Schulungen in Python (Pandas, objektorientierte Programmierung, Kontrollfluss, Ausnahmebehandlung) und Versionskontrolle mit Git/GitHub.",
                exp_uoc_bullet2: "Entwickelte eine Ingestions- und Speicherpipeline (SQLite) für wissenschaftliche PubMed-Artikel über Herz-Kreislauf-Erkrankungen mit einem RAG-basierten Abfrage-Assistenten.",
                exp_uoc_bullet3: "Erstellte ein Modell zur Vorhersage des kardiovaskulären Risikos: Datenbereinigung, Feature-Engineering und Preprocessing-Pipeline, präsentiert in einer interaktiven App und einer Präsentation mit eingebetteten Statistiken.",
                exp_uoc_bullet4: "Entwarf und implementierte (Next.js, Vercel) ein Portal für Datenprojekte sowie als Kursprojekt die Website einer Fallstudie, die die Gründung eines Daten-Startups simuliert.",
                exp_date_courses: "Feb 2023 — Jul 2023",
                exp_title_courses: "Kurse",
                exp_subtitle_courses: "FomentFormacio, Barcelona",
                exp_courses_bullet1: "Digitales Marketing, SEO, SEM und Webanalyse.",
                exp_courses_bullet2: "Google Analytics und Google Metatags.",
                exp_courses_bullet3: "Digitales Marketing.",
                exp_date_aula: "Feb 2019 — Nov 2022", exp_title_aula: "Naturwissenschaftslehrerin",
                exp_aula_bullet1: "<strong>Kommunikation komplexer Daten:</strong> Übersetzte komplexe wissenschaftliche Konzepte in eine verständliche Sprache – eine wesentliche Fähigkeit für Data Storytelling und die Präsentation von Insights vor Business-Stakeholdern.",
                exp_aula_bullet2: "<strong>Leistungsverfolgung:</strong> Analysierte und bewertete Fortschrittsmetriken der Studierenden, um Lehrmethoden zu iterieren und zu optimieren und so die akademischen Ergebnisse zu verbessern.",
                exp_date_pumarejo: "Okt 2019 — Jun 2021", exp_title_pumarejo: "Soziale und gemeinnützige Freiwilligenarbeit",
                exp_subtitle_pumarejo: "Verein Mujeres Supervivientes — Casa del Pumarejo, Sevilla",
                exp_pumarejo_bullet1: "<strong>Gesundheitsberatung und -begleitung:</strong> Unterstützung von Frauen in schwierigen Lebenslagen beim Zugang zum Gesundheitssystem, Krankenversicherungskarten und Präventionsprotokollen.",
                exp_pumarejo_bullet2: "<strong>Workshops und Bildungsarbeit:</strong> Konzeption und Durchführung von Workshops zu Gesundheit, Selbstfürsorge, Rechten und Gewaltprävention zur Förderung der Selbstbestimmung.",
                exp_pumarejo_bullet3: "<strong>Gemeinschaftsmanagement und Mittelbeschaffung:</strong> Koordination von Crowdfunding-Initiativen und Hilfsnetzwerken zur Bewältigung sozialer Notlagen.",
                cert_view_pumarejo: "📄 Bescheinigung anzeigen",
                exp_date: "Jan 2015 — Okt 2017", exp_title: "Pharmareferentin & Key Account Managerin (KAM)",
                exp_bullet1: "<strong>Key Account Management (KAM) & CRM:</strong> Betreute ein Portfolio von 10 Neurologen – darunter 3 Spezialisten für Multiple Sklerose – sowie Accounts in Pädiatrie und plastischer Chirurgie und nutzte CRM-Systeme zur Strukturierung medizinischer Kontakte und Optimierung der Akquise.",
                exp_bullet2: "<strong>Persönliche Patientenbegleitung & Pharmakovigilanz:</strong> Pharmareferentin spezialisiert auf Multiple Sklerose: bot persönliche Betreuung und laufendes Follow-up für ca. 50 Patienten unter Blastoferon-Therapie und dokumentierte Sicherheits- und Adhärenzdaten für die Pharmakovigilanz.",
                exp_bullet4: "<strong>Praxisoptimierung:</strong> Führte Schulungen zur Anwendung des Medikamenten-Kits durch und analysierte qualitatives Feedback von Patienten und Fachärzten zur Verbesserung der Betreuungsprotokolle.",
                section_skills: "Fähigkeiten",
                skill_group1: "Data Science & Analyse", skill_analysis: "Datenanalyse & Modellierung", skill_api: "API-Nutzung",
                skill_group2: "Pharmasektor", skill_pharma: "Pharmakovigilanz", skill_bio: "Biologische Arzneimittel", skill_safety: "Patientenbegleitung",
                skill_group3: "Strategie & KAM", skill_crm: "CRM-Systeme", skill_plan: "Geschäftsverständnis", skill_risk: "Risikomanagement",
                section_projects: "Data Science Projekte",
                proj1_title: "Sofia — Klinische Assistentin & Psychopharmakologie-RAG",
                proj1_desc: "Klinisches Entscheidungsunterstützungssystem (CDSS) und Retrieval-Augmented Generation (RAG) für evidenzbasierte Psychopharmakologie. Integriert 244 konsolidierte klinische Dokumente (Jufe, Stahl, CANMAT) für Dosierungsabfragen, Analyse von Cytochrom-P450-Interaktionen und Sicherheitswarnungen mit festem Grounding.",
                proj2_title: "Gas-to-HeatPump Advisor — Energiemodellierung & ROI (Frankfurt)",
                proj2_desc: "Mehrsprachige interaktive Streamlit-App zur physikalischen Modellierung des Erdgasverbrauchs in Frankfurt am Main mittels linearer Regression auf Basis von Heizgradtagen (VDI 2067 & Open-Meteo/DWD). Quantifiziert Klima-Unsicherheitsbänder (P10–P90) und vergleicht die 15-Jahres-Gesamtkosten zwischen Gasheizung und Hybridsystem (Wärmepumpe + Gas) unter EU-ETS-2-Szenarien.",
                proj_demo: "Live-App ansehen",
                proj_link: "Repo ansehen",
                tag_safety: "Pharmakovigilanz",
                section_edu: "Ausbildung",
                edu1_date: "2024 — In Bearbeitung", edu1_title: "B.Sc. Applied Data Science",
                edu_bootcamp_date: "Abgeschlossen · Apr 2026", edu_bootcamp_title: "Data & AI Bootcamp",
                edu2_date: "Mär 2017 — Nov 2017", edu2_title: "Pharmareferentin – Handelsmanagement und Pharma-Marketing",
                edu3_date: "2012 — 2017", edu3_title: "Medizinstudium (in Ausbildung)", 
                section_lang: "Sprachen", lang_es: "Spanisch", lang_es_lvl: "Muttersprache", lang_en: "Englisch", lang_en_lvl: "Fließend / Professionell", lang_de: "Deutsch", lang_de_lvl: "Grundkenntnisse (A1-A2)",
                cert_view: "📄 Zertifikat anzeigen", cert_view_diploma: "📄 Offizielles Diplom anzeigen",
                footer_contact: "Kontakt & Links", footer_copy: "Alle Rechte vorbehalten."
            },
            fr: {
                doc_title: "Ana Colina Arismendi - Data Analyst | Healthcare & Pharma",
                skip_link: "Aller au contenu principal",
                nav_profile: "Profil", nav_exp: "Expérience", nav_edu: "Éducation", nav_skills: "Compétences", nav_projects: "Projets",
                hero_title: "📊 Data Analyst · Healthcare & Pharma",
                pill_ml: "Machine Learning",
                btn_cv: "Télécharger le CV", btn_contact: "Contacter",
                metric_1: "Vision métier (KAM) et secteur pharmaceutique", 
                metric_2: "Python & SQL pour modélisation, ETL et analyse", 
                metric_3: "Formation continue en IA et Machine Learning", 

                section_profile: "Profil Professionnel",
                profile_desc: "Je suis Data Analyst avec un focus sur le secteur Healthcare & Pharma. J'utilise Python, SQL et les fondamentaux du Machine Learning — ainsi que Power BI et Azure comme outils complémentaires — pour transformer les données cliniques et commerciales en décisions concrètes. Je suis diplômée d'un Bootcamp en Data & IA (Upgrade hub). Mon expérience en pharmacie — gestion d'un portefeuille de 10 neurologues (dont 3 spécialistes de la sclérose en plaques), accompagnement personnalisé, suivi et pharmacovigilance d'environ 50 patients et gestion CRM — m'apporte une expérience dans la gestion responsable des données sensibles, une vision métier et une communication claire avec différentes équipes. Vous recherchez une Data Analyst avec une expérience dans le secteur santé et pharma ? Découvrez mes projets ou contactez-moi.",
                section_exp: "Expérience Professionnelle",
                exp_date_uoc: "2024 — Présent",
                exp_title_uoc: "Formation et Projets en Data Science (Autodidacte)",
                exp_subtitle_uoc: "Data Science Appliquée",
                exp_uoc_bullet1: "J'ai suivi une formation structurée en Python (pandas, programmation orientée objet, contrôle de flux, gestion des exceptions) et en contrôle de version avec Git/GitHub.",
                exp_uoc_bullet2: "J'ai développé un pipeline d'ingestion et de stockage (SQLite) d'articles scientifiques PubMed sur les maladies cardiovasculaires, avec un assistant de requête basé sur le RAG.",
                exp_uoc_bullet3: "J'ai construit un modèle de prédiction du risque cardiovasculaire : nettoyage des données, ingénierie des variables et pipeline de prétraitement, communiqué dans une application interactive et une présentation avec des statistiques intégrées.",
                exp_uoc_bullet4: "J'ai conçu et déployé (Next.js, Vercel) un portail de projets de données et, comme projet de cours, le site d'une étude de cas simulant la création d'une startup de données.",
                exp_date_courses: "Fév 2023 — Juil 2023",
                exp_title_courses: "Cours",
                exp_subtitle_courses: "FomentFormacio, Barcelone",
                exp_courses_bullet1: "Marketing Digital, SEO, SEM et Web Analytics.",
                exp_courses_bullet2: "Google Analytics et Google Metatags.",
                exp_courses_bullet3: "Marketing Digital.",
                exp_date_aula: "Fév 2019 — Nov 2022", exp_title_aula: "Professeure de Sciences",
                exp_aula_bullet1: "<strong>Communication de Données Complexes :</strong> J'ai traduit des concepts scientifiques complexes dans un langage accessible, compétence essentielle pour le data storytelling et la présentation d'insights aux parties prenantes.",
                exp_aula_bullet2: "<strong>Suivi des Performances :</strong> J'ai analysé et évalué les métriques de progression des étudiants pour itérer et optimiser les méthodologies d'enseignement, améliorant les résultats académiques.",
                exp_date_pumarejo: "Oct 2019 — Juin 2021", exp_title_pumarejo: "Bénévolat Social et Communautaire",
                exp_subtitle_pumarejo: "Association Mujeres Supervivientes — Casa del Pumarejo, Séville",
                exp_pumarejo_bullet1: "<strong>Accompagnement et Orientation Sanitaire :</strong> Soutien aux femmes vulnérables pour l'accès aux soins, démarches de carte de santé et protocoles de prévention sanitaire.",
                exp_pumarejo_bullet2: "<strong>Ateliers et Animation Socio-éducative :</strong> Conception et animation d'ateliers sur la santé, l'autonomie, les droits et la prévention des violences pour encourager l'émancipation.",
                exp_pumarejo_bullet3: "<strong>Gestion Communautaire et Levée de Fonds :</strong> Coordination de collectes de fonds participatives (crowdfunding) et de réseaux de solidarité face aux urgences sociales.",
                cert_view_pumarejo: "📄 Voir l'attestation",
                exp_date: "Jan 2015 — Oct 2017", exp_title: "Visiteuse Médicale & Key Account Manager (KAM)",
                exp_bullet1: "<strong>Gestion des Comptes Clés (KAM) & CRM :</strong> J'ai géré un portefeuille de 10 neurologues — dont 3 spécialistes de la sclérose en plaques — ainsi que des comptes en Pédiatrie et Chirurgie Plastique, en utilisant le CRM pour structurer les interactions médicales et optimiser la prospection.",
                exp_bullet2: "<strong>Suivi Personnalisé & Pharmacovigilance :</strong> Visiteuse médicale spécialisée en sclérose en plaques : j'ai assuré un accompagnement personnalisé et un suivi continu d'environ 50 patients sous Blastoferon, en collectant et déclarant les données de sécurité et d'observance en pharmacovigilance.",
                exp_bullet4: "<strong>Optimisation des Pratiques :</strong> J'ai formé les patients à l'utilisation du kit de traitement et analysé les retours qualitatifs des patients et spécialistes afin d'améliorer les protocoles d'accompagnement.",
                section_skills: "Compétences par Domaine",
                skill_group1: "Data Science & Analyse", skill_analysis: "Analyse et Modélisation de Données", skill_api: "Consommation d'APIs",
                skill_group2: "Secteur Pharmaceutique", skill_pharma: "Pharmacovigilance", skill_bio: "Médicaments Biologiques", skill_safety: "Suivi des Patients",
                skill_group3: "Stratégie & KAM", skill_crm: "Systèmes CRM", skill_plan: "Vision Métier", skill_risk: "Gestion des Risques",
                section_projects: "Projets Data Science",
                proj1_title: "Sofia — Assistante Clinique et RAG en Psychopharmacologie",
                proj1_desc: "Système d'aide à la décision clinique (CDSS) et génération augmentée par récupération (RAG) dédié à la psychopharmacologie factuelle. Intègre 244 documents cliniques consolidés (Jufe, Stahl, CANMAT) pour les posologies, l'analyse des interactions enzymatiques du cytochrome P450 et les alertes de sécurité sous ancrage strict.",
                proj2_title: "Gas-to-HeatPump Advisor — Modélisation Énergétique & ROI (Francfort)",
                proj2_desc: "Application Streamlit interactive multilingue modélisant la consommation de gaz résidentiel à Francfort par régression linéaire physique basée sur les degrés-jours de chauffage (norme VDI 2067 et données Open-Meteo/DWD). Quantifie les bandes d'incertitude climatique (P10–P90) et compare le coût cumulé sur 15 ans entre chaudière gaz et système hybride (pompe à chaleur + gaz) selon les scénarios EU ETS-2.",
                proj_demo: "Voir l'application",
                proj_link: "Voir le dépôt",
                tag_safety: "Pharmacovigilance",
                section_edu: "Éducation et Formation",
                edu1_date: "2024 — En cours", edu1_title: "Licence en Data Science Appliquée",
                edu_bootcamp_date: "Terminé · Avr 2026", edu_bootcamp_title: "Bootcamp Data & IA",
                edu2_date: "Mar 2017 — Nov 2017", edu2_title: "Visiteuse Médicale Professionnelle – Gestion Commerciale et Marketing Pharmaceutique",
                edu3_date: "2012 — 2017", edu3_title: "Études de médecine (en formation)", 
                section_lang: "Langues", lang_es: "Espagnol", lang_es_lvl: "Maternel", lang_en: "Anglais", lang_en_lvl: "Courant / Professionnel", lang_de: "Allemand", lang_de_lvl: "Basique (A1-A2)",
                cert_view: "📄 Voir le certificat", cert_view_diploma: "📄 Voir le diplôme officiel",
                footer_contact: "Contact & Liens", footer_copy: "Tous droits réservés."
            },
            it: {
                doc_title: "Ana Colina Arismendi - Data Analyst | Healthcare & Pharma",
                skip_link: "Vai al contenuto principale",
                nav_profile: "Profilo", nav_exp: "Esperienza", nav_edu: "Formazione", nav_skills: "Competenze", nav_projects: "Progetti",
                hero_title: "📊 Data Analyst · Healthcare & Pharma",
                pill_ml: "Machine Learning",
                btn_cv: "Scarica CV (PDF)", btn_contact: "Contatto",
                metric_1: "Visione aziendale (KAM) e settore farmaceutico", 
                metric_2: "Python & SQL per modellazione, ETL e analisi", 
                metric_3: "Formazione continua in IA e Machine Learning", 

                section_profile: "Profilo Professionale",
                profile_desc: "Sono una Data Analyst con focus sul settore Healthcare & Pharma. Utilizzo Python, SQL e fondamenti di Machine Learning — insieme a Power BI e Azure come strumenti complementari — per trasformare dati clinici e commerciali in decisioni concrete. Ho completato un Bootcamp in Data & AI (Upgrade hub). La mia precedente esperienza nel settore farmaceutico — gestione di un portafoglio di 10 neurologi (tra cui 3 specialisti in Sclerosi Multipla), supporto personalizzato, follow-up e farmacovigilanza di circa 50 pazienti e gestione CRM — mi offre esperienza nella gestione responsabile di dati sensibili, visione di business e comunicazione chiara con diversi team. Cerchi una Data Analyst con esperienza nel settore salute e pharma? Ti invito a esplorare i miei progetti o a contattarmi.",
                section_exp: "Esperienza Lavorativa",
                exp_date_uoc: "2024 — Presente",
                exp_title_uoc: "Formazione e Progetti in Data Science (Autodidatta)",
                exp_subtitle_uoc: "Data Science Applicata",
                exp_uoc_bullet1: "Ho completato una formazione strutturata in Python (pandas, programmazione orientata agli oggetti, controllo di flusso, gestione delle eccezioni) e controllo della versione con Git/GitHub.",
                exp_uoc_bullet2: "Ho sviluppato una pipeline di ingestione e archiviazione (SQLite) di articoli scientifici PubMed sulle malattie cardiovascolari, con un assistente di query basato su RAG.",
                exp_uoc_bullet3: "Ho costruito un modello di previsione del rischio cardiovascolare: pulizia dei dati, feature engineering e pipeline di preprocessing, comunicato in un'app interattiva e una presentazione con statistiche integrate.",
                exp_uoc_bullet4: "Ho progettato e distribuito (Next.js, Vercel) un portale di progetti di dati e, come progetto di corso, il sito di un caso di studio che simulava la creazione di una startup di dati.",
                exp_date_courses: "Feb 2023 — Lug 2023",
                exp_title_courses: "Corsi",
                exp_subtitle_courses: "FomentFormacio, Barcellona",
                exp_courses_bullet1: "Marketing Digitale, SEO, SEM e Web Analytics.",
                exp_courses_bullet2: "Google Analytics e Google Metatags.",
                exp_courses_bullet3: "Marketing Digitale.",
                exp_date_aula: "Feb 2019 — Nov 2022", exp_title_aula: "Insegnante di Scienze",
                exp_aula_bullet1: "<strong>Comunicazione di Dati Complessi:</strong> Ho tradotto concetti scientifici complessi in un linguaggio accessibile, competenza essenziale per il data storytelling e la presentazione di insight agli stakeholder aziendali.",
                exp_aula_bullet2: "<strong>Monitoraggio delle Prestazioni:</strong> Ho analizzato e valutato le metriche di progresso degli studenti per iterare e ottimizzare le metodologie di insegnamento, migliorando i risultati accademici.",
                exp_date_pumarejo: "Ott 2019 — Giu 2021", exp_title_pumarejo: "Volontariato Sociale e Comunitario",
                exp_subtitle_pumarejo: "Associazione Mujeres Supervivientes — Casa del Pumarejo, Siviglia",
                exp_pumarejo_bullet1: "<strong>Orientamento e Supporto Sanitario:</strong> Assistenza a donne in condizioni di vulnerabilità per l'accesso al sistema sanitario, pratiche burocratiche e protocolli di prevenzione.",
                exp_pumarejo_bullet2: "<strong>Workshop e Formazione:</strong> Progettazione e conduzione di laboratori su salute, cura di sé, diritti e prevenzione della violenza per promuovere l'empowerment.",
                exp_pumarejo_bullet3: "<strong>Gestione Comunitaria e Raccolta Fondi:</strong> Coordinamento di campagne di crowdfunding e reti di solidarietà per rispondere a situazioni di emergenza sociale.",
                cert_view_pumarejo: "📄 Vedi attestazione",
                exp_date: "Gen 2015 — Ott 2017", exp_title: "Informatore Medico Scientifico & Key Account Manager (KAM)",
                exp_bullet1: "<strong>Key Account Management (KAM) & CRM:</strong> Ho gestito un portafoglio di 10 neurologi — tra cui 3 specialisti in Sclerosi Multipla — oltre a conti in Pediatria e Chirurgia Plastica, utilizzando sistemi CRM per strutturare le interazioni mediche e ottimizzare la prospezione.",
                exp_bullet2: "<strong>Follow-up Personalizzato & Farmacovigilanza:</strong> Informatore medico scientifico specializzato in Sclerosi Multipla: ho offerto supporto personalizzato e follow-up continuo a circa 50 pazienti in trattamento con Blastoferon, raccogliendo e segnalando dati di sicurezza e aderenza per la farmacovigilanza.",
                exp_bullet4: "<strong>Ottimizzazione delle Pratiche:</strong> Ho svolto formazione sull'uso del kit terapeutico e analizzato il feedback qualitativo di pazienti e specialisti per migliorare i protocolli di supporto.",
                section_skills: "Competenze",
                skill_group1: "Data Science & Analisi", skill_analysis: "Analisi e Modellazione Dati", skill_api: "Consumo di API",
                skill_group2: "Settore Farmaceutico", skill_pharma: "Farmacovigilanza", skill_bio: "Farmaci Biologici", skill_safety: "Follow-up Pazienti",
                skill_group3: "Strategie & KAM", skill_crm: "Sistemi CRM", skill_plan: "Visione Aziendale", skill_risk: "Gestione del Rischio",
                section_projects: "Progetti Data Science",
                proj1_title: "Sofia — Assistente Clinico e RAG di Psicofarmacologia",
                proj1_desc: "Sistema di supporto alle decisioni cliniche (CDSS) e generazione aumentata da recupero (RAG) focalizzato sulla psicofarmacologia basata sulle evidenze. Integra 244 documenti clinici consolidati (Jufe, Stahl, CANMAT) per dosaggi, analisi delle interazioni enzimatiche del citocromo P450 e avvisi di sicurezza con grounding stretto.",
                proj2_title: "Gas-to-HeatPump Advisor — Modellazione Energetica e ROI (Francoforte)",
                proj2_desc: "Applicazione interattiva multilingue in Streamlit che modella il consumo residenziale di gas a Francoforte mediante regressione lineare fisica basata sui gradi-giorno di riscaldamento (standard VDI 2067 e dati Open-Meteo/DWD). Quantifica le fasce di incertezza climatica (P10–P90) e confronta il costo cumulato a 15 anni tra caldaia a gas e sistema ibrido (pompa di calore + gas) in scenari EU ETS-2.",
                proj_demo: "Vedi applicazione",
                proj_link: "Vedi repository",
                tag_safety: "Farmacovigilanza",
                section_edu: "Formazione",
                edu1_date: "2024 — In corso", edu1_title: "Laurea in Applied Data Science",
                edu_bootcamp_date: "Completato · Apr 2026", edu_bootcamp_title: "Bootcamp Data & AI",
                edu2_date: "Mar 2017 — Nov 2017", edu2_title: "Informatore Medico Scientifico Professionale – Gestione Commerciale e Marketing Farmaceutico",
                edu3_date: "2012 — 2017", edu3_title: "Studi di Medicina (in formazione)", 
                section_lang: "Lingue", lang_es: "Spagnolo", lang_es_lvl: "Madrelingua", lang_en: "Inglese", lang_en_lvl: "Fluente / Professionale", lang_de: "Tedesco", lang_de_lvl: "Base (A1-A2)",
                cert_view: "📄 Vedi certificato", cert_view_diploma: "📄 Vedi diploma ufficiale",
                footer_contact: "Contatti e Link", footer_copy: "Tutti i diritti riservati."
            }
        };

        function setLang(lang, btnElement) {
            document.querySelectorAll('.lang-btn').forEach(btn => {
                btn.classList.remove('active');
                btn.setAttribute('aria-pressed', 'false');
            });
            
            const activeBtn = btnElement || document.getElementById('btn-' + lang);
            activeBtn.classList.add('active');
            activeBtn.setAttribute('aria-pressed', 'true');

            const translation = dict[lang];
            document.querySelectorAll('[data-i18n]').forEach(el => {
                const key = el.getAttribute('data-i18n');
                if (translation[key]) {
                    el.innerHTML = translation[key];
                }
            });

            document.documentElement.lang = lang;
            
            // Actualizar título del documento
            if(translation['doc_title']) {
                document.title = translation['doc_title'];
            }
        }

        document.addEventListener('DOMContentLoaded', () => {
            setLang('es', document.getElementById('btn-es'));
        });
    </script>
</body>
</html>
"""

with open('/Users/anaisabecolinaarismendi/Documents/GitHub/Ana Colina Ariemdni/index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)
