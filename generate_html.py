import sys

html_content = """<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Portfolio y CV de Ana Colina Arismendi, Data Analyst con foco en Healthcare & Pharma. Python, SQL, Machine Learning, Streamlit y Vercel.">
    <!-- Open Graph -->
    <meta property="og:title" content="Ana Colina Arismendi - Data Analyst">
    <meta property="og:description" content="Portfolio y CV de Ana Colina Arismendi, Data Analyst con foco en Healthcare & Pharma. Python, SQL, Machine Learning, Streamlit y Vercel.">
    <meta property="og:type" content="website">
    <meta property="og:image" content="profile.jpg">
    <!-- Twitter -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="Ana Colina Arismendi - Data Analyst">
    <meta name="twitter:description" content="Portfolio y CV de Ana Colina Arismendi, Data Analyst con foco en Healthcare & Pharma. Python, SQL, Machine Learning, Streamlit y Vercel.">
    <meta name="twitter:image" content="profile.jpg">
    <link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>📊</text></svg>">
    <title>Ana Colina Arismendi - Data Analyst</title>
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
            color: rgba(255,255,255,0.9);
            margin-bottom: 0.9rem;
            max-width: 720px;
            letter-spacing: 1px;
            text-transform: uppercase;
            position: relative;
            z-index: 2;
        }

        header p.hero-pitch {
            font-size: clamp(0.98rem, 2vw, 1.12rem);
            font-weight: 400;
            color: rgba(255,255,255,0.88);
            margin-bottom: 2rem;
            max-width: 680px;
            line-height: 1.6;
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

        .pill-featured {
            background-color: #fff5f8;
            color: var(--btn-accent-hover);
            border-color: var(--btn-accent);
        }

        .actions {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 0.9rem;
            width: 100%;
            max-width: 660px;
            justify-content: center;
            position: relative;
            z-index: 2;
        }

        .btn {
            width: 100%;
            min-height: 45px;
            padding: 9px 14px;
            border-radius: 30px;
            font-weight: 600;
            text-decoration: none;
            transition: all 0.3s ease;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            cursor: pointer;
            border: none;
            font-size: 0.9rem;
            line-height: 1.2;
            letter-spacing: 0.3px;
            white-space: nowrap;
        }

        @media (max-width: 740px) {
            .actions {
                gap: 0.6rem;
            }
            .btn {
                font-size: 0.8rem;
                padding: 8px 8px;
                min-height: 42px;
                letter-spacing: 0.1px;
            }
        }

        @media (max-width: 520px) {
            .actions {
                grid-template-columns: 1fr;
                max-width: 230px;
            }
        }

        .btn-primary {
            background-color: var(--btn-accent);
            color: white;
            border: 2px solid var(--btn-accent);
            box-shadow: 0 6px 18px rgba(178, 55, 94, 0.35);
        }

        .btn-primary:hover {
            background-color: var(--btn-accent-hover);
            border-color: var(--btn-accent-hover);
            color: white;
            transform: translateY(-2px);
            box-shadow: 0 10px 22px rgba(178, 55, 94, 0.45);
        }

        .btn-secondary {
            background-color: transparent;
            color: white;
            border: 2px solid rgba(255,255,255,0.6);
        }

        .availability-note {
            margin-top: 2rem;
            text-align: center;
            font-size: 0.95rem;
            color: var(--navy-dark);
            background-color: var(--card-bg);
            border: 1px solid rgba(178, 216, 178, 0.6);
            border-radius: 12px;
            padding: 1rem 1.5rem;
            box-shadow: 0 6px 20px -10px rgba(26, 54, 93, 0.08);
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

        .timeline-content p {
            color: var(--text-muted);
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

        .skill-item.skill-featured {
            color: var(--navy-dark);
            background-color: rgba(178, 55, 94, 0.07);
            border: 1px solid rgba(178, 55, 94, 0.25);
            border-radius: 10px;
            padding: 0.45rem 0.7rem;
            margin: 0 -0.35rem;
        }

        /* --- Proyectos --- */
        .projects-grid {
            display: grid;
            grid-template-columns: 1fr;
            gap: 2rem;
        }

        @media (min-width: 768px) {
            .projects-grid {
                grid-template-columns: repeat(2, 1fr);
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

        .tech-tag.featured {
            background-color: rgba(178, 55, 94, 0.12);
            color: var(--btn-accent-hover);
            border: 1px solid rgba(178, 55, 94, 0.4);
            font-weight: 700;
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

        .project-link-primary {
            background-color: var(--navy-dark);
            color: white;
            border-color: var(--navy-dark);
        }

        .project-link-accent {
            background-color: var(--btn-accent);
            color: white;
            border-color: var(--btn-accent);
        }

        .project-link-accent:hover {
            background-color: var(--btn-accent-hover);
            border-color: var(--btn-accent-hover);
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
        <p class="hero-subtitle" data-i18n="hero_title">Data Analyst · Healthcare &amp; Pharma</p>
        <p class="hero-pitch" data-i18n="hero_pitch">Transformo datos clínicos y comerciales en decisiones accionables, combinando Python, SQL, Power BI e IA aplicada con experiencia real en farmacovigilancia y gestión de cuentas clave (KAM/CRM).</p>
        
        <div class="pills mono">
            <span class="pill">Python</span>
            <span class="pill">SQL</span>
            <span class="pill">Power BI</span>
            <span class="pill" data-i18n="pill_ml">Machine Learning</span>
            <span class="pill pill-featured">Streamlit</span>
            <span class="pill pill-featured">Vercel</span>
        </div>

        <div class="actions">
            <a href="CV_Ana_Colina_Arismendi.pdf" download="CV_Ana_Colina_Arismendi.pdf" class="btn btn-secondary" data-i18n="btn_cv">📄 Descargar CV (PDF)</a>
            <a href="#projects" class="btn btn-secondary" data-i18n="btn_projects">Ver Proyectos</a>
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
                    Soy Data Analyst orientada al sector Healthcare & Pharma, enfocada en transformar datos clínicos y comerciales en decisiones accionables. Domino <strong>Python</strong> (Pandas, NumPy, Scikit-learn), <strong>SQL</strong>, análisis y modelado de datos, <strong>Machine Learning</strong>, IA aplicada (<strong>RAG</strong> y <strong>NLP</strong>) y consumo de <strong>APIs</strong>, además del despliegue de aplicaciones interactivas con <strong>Streamlit</strong> y <strong>Vercel</strong> (Next.js), junto con manejo complementario de <strong>Power BI</strong> y <strong>Azure</strong>. Complemento esta base técnica con competencias en <strong>farmacovigilancia</strong>, fármacos biológicos, seguimiento de pacientes y manejo responsable de datos sensibles, así como visión de negocio, gestión de riesgos, <strong>Key Account Management (KAM)</strong>, sistemas <strong>CRM</strong> y comunicación efectiva con equipos multidisciplinarios.
                </p>
            </div>
        </section>

        <!-- Experiencia -->
        <section id="experience">
            <h2 class="section-title" data-i18n="section_exp">Experiencia Laboral</h2>
            <div class="timeline">
                
                <!-- Proyectos Aplicados de Data Science & IA Clínica -->
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="exp_date_uoc">Jun 2024 — Presente</div>
                    <div class="timeline-title" data-i18n="exp_title_uoc" style="margin-bottom: 1.2rem;">Proyectos Aplicados de Data Science &amp; IA Clínica</div>
                    <div class="timeline-content">
                        <ul>
                            <li data-i18n="exp_uoc_bullet1"><strong>Sistemas RAG e IA Clínica:</strong> Desarrollé asistentes conversacionales con recuperación aumentada y política de grounding estricto — <em>Sofia</em> (244 documentos clínicos de psicofarmacología e interacciones CYP450) y pipelines de ingesta desde PubMed/NCBI con almacenamiento en SQLite e indexación semántica en FAISS con citas verificables (PMID).</li>
                            <li data-i18n="exp_uoc_bullet2"><strong>Modelado Predictivo y Epidemiología:</strong> Construí un pipeline de Machine Learning sin fuga de datos en Scikit-Learn sobre la cohorte longitudinal Framingham (4.238 pacientes) para predicción de riesgo coronario a 10 años, incluyendo validación fisiológica, ingeniería de biomarcadores, calibración probabilística y análisis de Odds Ratios.</li>
                            <li data-i18n="exp_uoc_bullet3"><strong>Motores Clínicos, APIs y Farmacovigilancia:</strong> Diseñé un prototipo de verificación de prescripciones (<em>Safe-AI</em>) con motor determinista en SQLite para interacciones y contraindicaciones, API en FastAPI compatible con el estándar HL7 FHIR CDS Hooks, estimador auxiliar Random Forest y análisis exploratorio de señales OpenFDA FAERS (PRR/ROR).</li>
                            <li data-i18n="exp_uoc_bullet4"><strong>Despliegue End-to-End y Storytelling:</strong> Publiqué aplicaciones analíticas interactivas y multilingües en <strong>Streamlit</strong> y frontends web con Next.js en <strong>Vercel</strong> — incluyendo modelado energético y ROI residencial (VDI 2067, API Open-Meteo/DWD, escenarios EU ETS-2) — aplicando control de versiones con Git/GitHub y reproducibilidad técnica.</li>
                        </ul>
                    </div>
                </div>

                <!--Tutorías Particulares de Ciencias -->
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="exp_date_aula">Dic 2020 — Dic 2023</div>
                    <div class="timeline-title" data-i18n="exp_title_aula">Docente y Tutora Particular de Ciencias</div>
                    <div class="timeline-subtitle" data-i18n="exp_subtitle_aula">Tutorías Particulares de Ciencias (Autónoma) · Sevilla</div>
                    <div class="timeline-content">
                        <ul>
                            <li data-i18n="exp_aula_bullet1"><strong>Comunicación de Conceptos Complejos:</strong> Impartí tutorías personalizadas de ciencias a ~15 alumnos por semana (clases 1 a 1 y grupos de 4 estudiantes), traduciendo conceptos científicos técnicos a un lenguaje claro y estructurado — base directa para el data storytelling.</li>
                            <li data-i18n="exp_aula_bullet2"><strong>Seguimiento de Métricas de Progreso:</strong> Analicé semanalmente métricas de evolución, hitos de aprendizaje y resolución de ejercicios en sesiones individuales y grupales para adaptar planes de estudio y mejorar el rendimiento académico.</li>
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
                            <li data-i18n="exp_bullet3"><strong>Licitación en Salud Pública:</strong> Contribuí a la obtención de la licitación de Blastoferon en Salud Pública, ampliando el acceso al tratamiento para Esclerosis Múltiple dentro del sistema público.</li>
                            <li data-i18n="exp_bullet2"><strong>Seguimiento Personalizado y Farmacovigilancia:</strong> Visitadora médica especializada en Esclerosis Múltiple: brindé trato personalizado y seguimiento continuo a 120 pacientes en tratamiento con Blastoferon, recopilando y reportando datos de seguridad y adherencia en farmacovigilancia.</li>
                            <li data-i18n="exp_bullet1"><strong>Gestión de Cuentas Clave (KAM) y CRM:</strong> Gestioné una cartera de neurología, incluidos 3 especialistas en Esclerosis Múltiple, además de cuentas en Pediatría y Cirugía Plástica, utilizando sistemas CRM para estructurar interacciones médicas y optimizar la prospección.</li>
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
                        <li class="skill-item skill-featured" data-i18n="skill_deploy"><strong>Streamlit & Vercel</strong> (Despliegue de Apps)</li>
                        <li class="skill-item">Pandas & NumPy</li>
                        <li class="skill-item">RAG & NLP</li>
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
                        <span class="tech-tag featured">Streamlit</span>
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
                    <div class="project-title" data-i18n="proj3_title">Safe-AI — Motor de Reglas Farmacológicas y API CDS Hooks</div>
                    <div class="project-tech mono">
                        <span class="tech-tag">Python</span>
                        <span class="tech-tag">FastAPI / FHIR</span>
                        <span class="tech-tag">SQLite</span>
                        <span class="tech-tag featured">Streamlit</span>
                        <span class="tech-tag featured">Vercel</span>
                        <span class="tech-tag">Next.js</span>
                    </div>
                    <div class="project-desc" data-i18n="proj3_desc">
                        Prototipo de verificación de prescripciones sobre datos sintéticos: motor determinista en SQLite para interacciones fármaco-fármaco y contraindicaciones, API FastAPI compatible con HL7 FHIR CDS Hooks, estimador auxiliar con Random Forest y módulo exploratorio OpenFDA FAERS (PRR/ROR). Desplegado en Streamlit y Next.js en Vercel.
                    </div>
                    <div style="display: flex; gap: 0.75rem; flex-wrap: wrap; margin-top: auto;">
                        <a href="https://safe-ai-pharma.streamlit.app" target="_blank" rel="noopener noreferrer" class="project-link project-link-primary">🚀 <span data-i18n="proj_demo_streamlit">App en Streamlit</span></a>
                        <a href="https://safe-ai-frontend.vercel.app" target="_blank" rel="noopener noreferrer" class="project-link project-link-accent">🌐 <span data-i18n="proj_demo_vercel">Web en Vercel</span></a>
                        <a href="https://github.com/anacolinaarismendi/Safe-AI" target="_blank" rel="noopener noreferrer" class="project-link">🔗 <span data-i18n="proj_link">Ver repositorio</span></a>
                    </div>
                </div>

                <div class="project-card">
                    <div class="project-title" data-i18n="proj4_title">CardioRisk Studio — Predicción de Riesgo Cardiovascular (Framingham)</div>
                    <div class="project-tech mono">
                        <span class="tech-tag">Python</span>
                        <span class="tech-tag">Scikit-learn</span>
                        <span class="tech-tag featured">Streamlit</span>
                        <span class="tech-tag">Pandas</span>
                        <span class="tech-tag" data-i18n="tag_epi">Epidemiología Clínica</span>
                    </div>
                    <div class="project-desc" data-i18n="proj4_desc">
                        Sistema de modelado epidemiológico y Machine Learning sobre la cohorte longitudinal Framingham Heart Study (4.238 pacientes validados) para predecir riesgo coronario a 10 años. Implementa pipeline Scikit-Learn sin fuga de datos (imputación, winsorización post-split y escalado), comparación de modelos con Regresión Logística calibrada (ROC-AUC 0,71; sensibilidad 62,8%; Brier 0,118) y Odds Ratios clínicos en una app interactiva multilingüe de 7 módulos en Streamlit.
                    </div>
                    <div style="display: flex; gap: 1rem; flex-wrap: wrap; margin-top: auto;">
                        <a href="https://cardiovascular-disease-ana.streamlit.app" target="_blank" rel="noopener noreferrer" class="project-link project-link-primary">🚀 <span data-i18n="proj_demo">Ver aplicación</span></a>
                        <a href="https://github.com/anacolinaarismendi/Cardiovascular-Disease" target="_blank" rel="noopener noreferrer" class="project-link">🔗 <span data-i18n="proj_link">Ver repositorio</span></a>
                    </div>
                </div>

                <div class="project-card">
                    <div class="project-title" data-i18n="proj2_title">Gas-to-HeatPump Advisor — Modelado Energético y ROI (Frankfurt)</div>
                    <div class="project-tech mono">
                        <span class="tech-tag">Python</span>
                        <span class="tech-tag">Scikit-learn</span>
                        <span class="tech-tag featured">Streamlit</span>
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
                    <div class="timeline-date" data-i18n="edu_udemy_date">En curso</div>
                    <div class="timeline-title" data-i18n="edu_udemy_title">Máster Completo Python de cero a experto</div>
                    <div class="timeline-subtitle">Udemy</div>
                    <div class="timeline-content">
                        <p data-i18n="edu_udemy_desc">Formación práctica en Python, desde los fundamentos hasta temas avanzados, con aplicaciones en desarrollo de software, APIs, análisis de datos e inteligencia artificial.</p>
                    </div>
                </div>
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="edu_bootcamp_date">Finalizado · Abr 2026 — Oct 2026</div>
                    <div class="timeline-title" data-i18n="edu_bootcamp_title">Bootcamp en Data &amp; IA</div>
                    <div class="timeline-subtitle">
                        <span>Upgrade hub</span>
                        <a href="https://artifacts.credential.net/52edpn1s/certificate/96a8ad767a8caedd60c2bc4e52ea5913/master.encrypted.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view_diploma">📄 Ver diploma oficial</a>
                    </div>
                    <div class="timeline-content">
                        <p data-i18n="edu_bootcamp_desc">Formación intensiva en análisis de datos, Python, SQL, Power BI, Machine Learning, IA aplicada (LLM/RAG), Microsoft Azure y desarrollo end-to-end de productos analíticos.</p>
                    </div>
                </div>
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="exp_date_courses">May 2024 — Jul 2024</div>
                    <div class="timeline-title" data-i18n="exp_title_courses">Certificaciones en Analítica Web y Marketing Digital</div>
                    <div class="timeline-subtitle" data-i18n="exp_subtitle_courses">FomentFormacio, Barcelona</div>
                    <div class="timeline-content">
                        <ul>
                            <li><span data-i18n="exp_courses_bullet1">Marketing Digital, SEO, SEM y Analítica Web (45 h).</span> <a href="certificates/certificado_foment_seo_sem_analitica_web.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view">📄 Ver certificado</a></li>
                            <li><span data-i18n="exp_courses_bullet2">Marketing Digital, Google Analytics y Google Metatags (8 h).</span> <a href="certificates/certificado_foment_marketing_digital.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view">📄 Ver certificado</a></li>
                        </ul>
                    </div>
                </div>
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="edu2_date">Finalizado · Promoción Dic 2017</div>
                    <div class="timeline-title" data-i18n="edu2_title">Visitador Médico Profesional – Gestión Comercial y Marketing Farmacéutico</div>
                    <div class="timeline-subtitle">
                        <span>Universidad Católica del Uruguay (UCU)</span>
                        <a href="certificates/diploma_ucu_visitador_medico.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view_diploma">📄 Ver diploma oficial</a>
                    </div>
                </div>
                <div class="timeline-item">
                    <div class="timeline-date" data-i18n="edu3_date">2012 — 2017</div>
                    <div class="timeline-title" data-i18n="edu3_title">Estudios de Medicina (Coursework)</div>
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
                    <div class="lang-level" data-i18n="lang_en_lvl">B2 · Intermedio-Alto / Profesional</div>
                    <div style="margin-top: 0.8rem;">
                        <a href="certificates/certificado_ingles_vhs.pdf" target="_blank" rel="noopener noreferrer" class="cert-link" data-i18n="cert_view">📄 Ver certificado</a>
                    </div>
                </div>
                <div class="lang-card">
                    <div class="lang-name" data-i18n="lang_de">Alemán</div>
                    <div class="lang-level" data-i18n="lang_de_lvl">A1–A2 · Básico en formación</div>
                </div>
            </div>
            <div class="availability-note" data-i18n="availability_note">
                📍 Frankfurt am Main, Alemania · Modalidad híbrida o remota · Disponibilidad inmediata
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
            <a href="CV_Ana_Colina_Arismendi.pdf" download="CV_Ana_Colina_Arismendi.pdf" class="contact-btn">
                📄 <span data-i18n="btn_cv_visual">CV Visual (PDF)</span>
            </a>
            <a href="CV_Ana_Colina_Arismendi_ATS.pdf" download="CV_Ana_Colina_Arismendi_ATS.pdf" class="contact-btn">
                📑 <span data-i18n="btn_cv_ats">CV ATS (PDF)</span>
            </a>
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
                doc_title: "Ana Colina Arismendi - Data Analyst",
                skip_link: "Saltar al contenido",
                nav_profile: "Perfil", nav_exp: "Experiencia", nav_edu: "Educación", nav_skills: "Habilidades", nav_projects: "Proyectos",
                hero_title: "Data Analyst · Healthcare &amp; Pharma",
                hero_pitch: "Transformo datos clínicos y comerciales en decisiones accionables, combinando Python, SQL, Power BI e IA aplicada con experiencia real en farmacovigilancia y gestión de cuentas clave (KAM/CRM).",
                pill_ml: "Machine Learning",
                btn_cv: "📄 Descargar CV (PDF)", btn_cv_visual: "CV Visual (PDF)", btn_cv_ats: "CV ATS (PDF)", btn_projects: "Ver Proyectos", btn_contact: "Contactar",
                metric_1: "Conocimiento del negocio (KAM) y sector farmacéutico", 
                metric_2: "Python & SQL para modelado, ETL y análisis", 
                metric_3: "Formación continua en IA y Machine Learning", 

                section_profile: "Perfil Profesional",
                profile_desc: "Soy Data Analyst orientada al sector Healthcare & Pharma, enfocada en transformar datos clínicos y comerciales en decisiones accionables. Domino <strong>Python</strong> (Pandas, NumPy, Scikit-learn), <strong>SQL</strong>, análisis y modelado de datos, <strong>Machine Learning</strong>, IA aplicada (<strong>RAG</strong> y <strong>NLP</strong>) y consumo de <strong>APIs</strong>, además del despliegue de aplicaciones interactivas con <strong>Streamlit</strong> y <strong>Vercel</strong> (Next.js), junto con manejo complementario de <strong>Power BI</strong> y <strong>Azure</strong>. Complemento esta base técnica con competencias en <strong>farmacovigilancia</strong>, fármacos biológicos, seguimiento de pacientes y manejo responsable de datos sensibles, así como visión de negocio, gestión de riesgos, <strong>Key Account Management (KAM)</strong>, sistemas <strong>CRM</strong> y comunicación efectiva con equipos multidisciplinarios.",
                section_exp: "Experiencia Laboral",
                exp_date_uoc: "Jun 2024 — Presente",
                exp_title_uoc: "Proyectos Aplicados de Data Science & IA Clínica",
                exp_uoc_bullet1: "<strong>Sistemas RAG e IA Clínica:</strong> Desarrollé asistentes conversacionales con recuperación aumentada y política de grounding estricto — <em>Sofia</em> (244 documentos clínicos de psicofarmacología e interacciones CYP450) y pipelines de ingesta desde PubMed/NCBI con almacenamiento en SQLite e indexación semántica en FAISS con citas verificables (PMID).",
                exp_uoc_bullet2: "<strong>Modelado Predictivo y Epidemiología:</strong> Construí un pipeline de Machine Learning sin fuga de datos en Scikit-Learn sobre la cohorte longitudinal Framingham (4.238 pacientes) para predicción de riesgo coronario a 10 años, incluyendo validación fisiológica, ingeniería de biomarcadores, calibración probabilística y análisis de Odds Ratios.",
                exp_uoc_bullet3: "<strong>Motores Clínicos, APIs y Farmacovigilancia:</strong> Diseñé un prototipo de verificación de prescripciones (<em>Safe-AI</em>) con motor determinista en SQLite para interacciones y contraindicaciones, API en FastAPI compatible con el estándar HL7 FHIR CDS Hooks, estimador auxiliar Random Forest y análisis exploratorio de señales OpenFDA FAERS (PRR/ROR).",
                exp_uoc_bullet4: "<strong>Despliegue End-to-End y Storytelling:</strong> Publiqué aplicaciones analíticas interactivas y multilingües en <strong>Streamlit</strong> y frontends web con Next.js en <strong>Vercel</strong> — incluyendo modelado energético y ROI residencial (VDI 2067, API Open-Meteo/DWD, escenarios EU ETS-2) — aplicando control de versiones con Git/GitHub y reproducibilidad técnica.",
                exp_date_courses: "May 2024 — Jul 2024",
                exp_title_courses: "Certificaciones en Analítica Web y Marketing Digital",
                exp_subtitle_courses: "FomentFormacio, Barcelona",
                exp_courses_bullet1: "Marketing Digital, SEO, SEM y Analítica Web (45 h).",
                exp_courses_bullet2: "Marketing Digital, Google Analytics y Google Metatags (8 h).",
                exp_date_aula: "Dic 2020 — Dic 2023", exp_title_aula: "Docente y Tutora Particular de Ciencias", exp_subtitle_aula: "Tutorías Particulares de Ciencias (Autónoma) · Sevilla",
                exp_aula_bullet1: "<strong>Comunicación de Conceptos Complejos:</strong> Impartí tutorías personalizadas de ciencias a ~15 alumnos por semana (clases 1 a 1 y grupos de 4 estudiantes), traduciendo conceptos científicos técnicos a un lenguaje claro y estructurado — base directa para el data storytelling.",
                exp_aula_bullet2: "<strong>Seguimiento de Métricas de Progreso:</strong> Analicé semanalmente métricas de evolución, hitos de aprendizaje y resolución de ejercicios en sesiones individuales y grupales para adaptar planes de estudio y mejorar el rendimiento académico.",
                exp_date: "Ene 2015 — Oct 2017", exp_title: "Visitadora Médica & Key Account Manager (KAM)",
                exp_bullet1: "<strong>Gestión de Cuentas Clave (KAM) y CRM:</strong> Gestioné una cartera de neurología, incluidos 3 especialistas en Esclerosis Múltiple, además de cuentas en Pediatría y Cirugía Plástica, utilizando sistemas CRM para estructurar interacciones médicas y optimizar la prospección.",
                exp_bullet2: "<strong>Seguimiento Personalizado y Farmacovigilancia:</strong> Visitadora médica especializada en Esclerosis Múltiple: brindé trato personalizado y seguimiento continuo a 120 pacientes en tratamiento con Blastoferon, recopilando y reportando datos de seguridad y adherencia en farmacovigilancia.",
                exp_bullet3: "<strong>Licitación en Salud Pública:</strong> Contribuí a la obtención de la licitación de Blastoferon en Salud Pública, ampliando el acceso al tratamiento para Esclerosis Múltiple dentro del sistema público.",
                exp_bullet4: "<strong>Optimización de Prácticas:</strong> Impartí formación en el uso del kit de medicación y analicé el feedback cualitativo de pacientes y especialistas para mejorar los protocolos de acompañamiento.",
                section_skills: "Habilidades por Dominio",
                skill_group1: "Ciencia de Datos & Análisis", skill_analysis: "Análisis y Modelado de Datos", skill_deploy: "<strong>Streamlit & Vercel</strong> (Despliegue de Apps)", skill_api: "Consumo de APIs",
                skill_group2: "Sector Farmacéutico", skill_pharma: "Farmacovigilancia", skill_bio: "Fármacos Biológicos", skill_safety: "Seguimiento de Pacientes",
                skill_group3: "Estrategia & KAM", skill_crm: "Sistemas CRM", skill_plan: "Visión de Negocio", skill_risk: "Gestión de Riesgos",
                section_projects: "Proyectos Data Science",
                proj1_title: "Sofia — Asistente Clínico y RAG de Psicofarmacología",
                proj1_desc: "Sistema de soporte a la decisión clínica y generación aumentada por recuperación (RAG) enfocado en psicofarmacología basada en la evidencia. Integra 244 documentos clínicos consolidados (Jufe, Stahl, CANMAT) para consulta posológica, análisis de interacciones enzimáticas del citocromo P450 y alertas de seguridad con política de grounding estricto.",
                proj2_title: "Gas-to-HeatPump Advisor — Modelado Energético y ROI (Frankfurt)",
                proj2_desc: "Aplicación interactiva multilingüe que modela el consumo de gas residencial en Frankfurt am Main mediante regresión lineal física con Grados-Día de Calefacción (estándar VDI 2067 y datos Open-Meteo/DWD). Cuantifica bandas de incertidumbre climática (P10–P90) y compara el coste acumulado a 15 años entre caldera de gas y sistema híbrido (bomba de calor + gas) bajo escenarios EU ETS-2.",
                proj3_title: "Safe-AI — Motor de Reglas Farmacológicas y API CDS Hooks",
                proj3_desc: "Prototipo de verificación de prescripciones sobre datos sintéticos: motor determinista en SQLite para interacciones fármaco-fármaco y contraindicaciones, API FastAPI compatible con HL7 FHIR CDS Hooks, estimador auxiliar con Random Forest y módulo exploratorio OpenFDA FAERS (PRR/ROR). Desplegado en Streamlit y Next.js en Vercel.",
                proj4_title: "CardioRisk Studio — Predicción de Riesgo Cardiovascular (Framingham)",
                proj4_desc: "Sistema de modelado epidemiológico y Machine Learning sobre la cohorte longitudinal Framingham Heart Study (4.238 pacientes validados) para predecir riesgo coronario a 10 años. Implementa pipeline Scikit-Learn sin fuga de datos (imputación, winsorización post-split y escalado), comparación de modelos con Regresión Logística calibrada (ROC-AUC 0,71; sensibilidad 62,8%; Brier 0,118) y Odds Ratios clínicos en una app interactiva multilingüe de 7 módulos en Streamlit.",
                proj_demo: "Ver aplicación",
                proj_demo_streamlit: "App en Streamlit",
                proj_demo_vercel: "Web en Vercel",
                proj_link: "Ver repositorio",
                tag_safety: "Farmacovigilancia",
                tag_epi: "Epidemiología Clínica",
                section_edu: "Educación y Formación",
                edu_udemy_date: "En curso", edu_udemy_title: "Máster Completo Python de cero a experto",
                edu_udemy_desc: "Formación práctica en Python, desde los fundamentos hasta temas avanzados, con aplicaciones en desarrollo de software, APIs, análisis de datos e inteligencia artificial.",
                edu_bootcamp_date: "Finalizado · Abr 2026 — Oct 2026", edu_bootcamp_title: "Bootcamp en Data &amp; IA",
                edu_bootcamp_desc: "Formación intensiva en análisis de datos, Python, SQL, Power BI, Machine Learning, IA aplicada (LLM/RAG), Microsoft Azure y desarrollo end-to-end de productos analíticos.",
                edu2_date: "Finalizado · Promoción Dic 2017", edu2_title: "Visitador Médico Profesional – Gestión Comercial y Marketing Farmacéutico",
                edu3_date: "2012 — 2017", edu3_title: "Estudios de Medicina (Coursework)", 
                section_lang: "Idiomas", lang_es: "Español", lang_es_lvl: "Nativo", lang_en: "Inglés", lang_en_lvl: "B2 · Intermedio-Alto / Profesional", lang_de: "Alemán", lang_de_lvl: "A1–A2 · Básico en formación",
                availability_note: "📍 Frankfurt am Main, Alemania · Modalidad híbrida o remota · Disponibilidad inmediata",
                cert_view: "📄 Ver certificado", cert_view_diploma: "📄 Ver diploma oficial",
                footer_contact: "Contacto y Enlaces", footer_copy: "Todos los derechos reservados."
            },
            en: {
                doc_title: "Ana Colina Arismendi - Data Analyst",
                skip_link: "Skip to content",
                nav_profile: "Profile", nav_exp: "Experience", nav_edu: "Education", nav_skills: "Skills", nav_projects: "Projects",
                hero_title: "Data Analyst · Healthcare &amp; Pharma",
                hero_pitch: "Turning clinical and commercial data into actionable decisions by combining Python, SQL, Power BI, and applied AI with real-world experience in pharmacovigilance and Key Account Management (KAM/CRM).",
                pill_ml: "Machine Learning",
                btn_cv: "📄 Download CV (PDF)", btn_cv_visual: "Visual CV (PDF)", btn_cv_ats: "ATS CV (PDF)", btn_projects: "View Projects", btn_contact: "Contact",
                metric_1: "Business acumen (KAM) and pharmaceutical sector", 
                metric_2: "Python & SQL for modeling, ETL and analysis", 
                metric_3: "Continuous training in AI and Machine Learning", 

                section_profile: "Professional Profile",
                profile_desc: "I am a Data Analyst focused on the Healthcare & Pharma sector, dedicated to turning clinical and commercial data into actionable decisions. My technical skill set covers <strong>Python</strong> (Pandas, NumPy, Scikit-learn), <strong>SQL</strong>, data analysis and modeling, <strong>Machine Learning</strong>, applied AI (<strong>RAG</strong> and <strong>NLP</strong>), and <strong>API</strong> consumption, along with deploying interactive applications on <strong>Streamlit</strong> and <strong>Vercel</strong> (Next.js) and complementary proficiency in <strong>Power BI</strong> and <strong>Azure</strong>. I pair this technical foundation with domain expertise in <strong>pharmacovigilance</strong>, biological drugs, patient follow-up, and responsible handling of sensitive data, complemented by business acumen, risk management, <strong>Key Account Management (KAM)</strong>, <strong>CRM</strong> systems, and clear communication across multidisciplinary teams.",
                section_exp: "Work Experience",
                exp_date_uoc: "Jun 2024 — Present",
                exp_title_uoc: "Applied Data Science & Clinical AI Projects",
                exp_uoc_bullet1: "<strong>RAG Systems & Clinical AI:</strong> Built Retrieval-Augmented Generation assistants with strict grounding — <em>Sofia</em> (244 clinical psychopharmacology documents and CYP450 interaction analysis) alongside PubMed/NCBI ingestion pipelines with SQLite storage and FAISS semantic indexing with verifiable PMID citations.",
                exp_uoc_bullet2: "<strong>Predictive Modeling & Clinical Epidemiology:</strong> Built a zero-data-leakage Scikit-Learn Machine Learning pipeline on the longitudinal Framingham cohort (4,238 patients) for 10-year coronary risk prediction, covering physiological validation, biomarker feature engineering, probability calibration, and multivariate Odds Ratios.",
                exp_uoc_bullet3: "<strong>Clinical Rule Engines, APIs & Pharmacovigilance:</strong> Designed a prescription-checking prototype (<em>Safe-AI</em>) featuring a deterministic SQLite engine for drug-drug interactions and contraindications, a FastAPI service supporting HL7 FHIR CDS Hooks, an auxiliary Random Forest estimator, and exploratory OpenFDA FAERS signal detection (PRR/ROR).",
                exp_uoc_bullet4: "<strong>End-to-End Deployment & Data Storytelling:</strong> Shipped multilingual interactive analytics apps on <strong>Streamlit</strong> and Next.js web frontends on <strong>Vercel</strong> — including residential energy and ROI modeling (VDI 2067, Open-Meteo/DWD API, EU ETS-2 scenarios) — applying Git/GitHub version control and reproducible engineering practices.",
                exp_date_courses: "May 2024 — Jul 2024",
                exp_title_courses: "Web Analytics & Digital Marketing Certifications",
                exp_subtitle_courses: "FomentFormacio, Barcelona",
                exp_courses_bullet1: "Digital Marketing, SEO, SEM & Web Analytics (45 h).",
                exp_courses_bullet2: "Digital Marketing, Google Analytics & Google Metatags (8 h).",
                exp_date_aula: "Dec 2020 — Dec 2023", exp_title_aula: "Science Teacher & Private Tutor", exp_subtitle_aula: "Private Science Tutoring (Self-Employed) · Seville, Spain",
                exp_aula_bullet1: "<strong>Complex Concept Communication:</strong> Delivered personalized science tutoring to ~15 students per week across 1-on-1 lessons and 4-student study groups, translating technical concepts into clear explanations—a core foundation for data storytelling.",
                exp_aula_bullet2: "<strong>Progress & Performance Tracking:</strong> Monitored weekly assessment metrics, learning milestones, and practice accuracy across individual and group sessions to adapt study plans and improve academic outcomes.",
                exp_date: "Jan 2015 — Oct 2017", exp_title: "Medical Representative & Key Account Manager (KAM)",
                exp_bullet1: "<strong>Key Account Management (KAM) & CRM:</strong> Managed a neurology portfolio, including 3 Multiple Sclerosis specialists, alongside Pediatrics and Plastic Surgery accounts, leveraging CRM systems to structure medical interactions and optimize prospecting.",
                exp_bullet2: "<strong>Personalized Follow-up & Pharmacovigilance:</strong> Medical representative specialized in Multiple Sclerosis: provided personalized care and ongoing follow-up to 120 patients treated with Blastoferon, collecting and reporting safety and adherence data for pharmacovigilance.",
                exp_bullet3: "<strong>Public Health Tender & Account Growth:</strong> Contributed to winning the public-health procurement tender for Blastoferon, expanding access to Multiple Sclerosis treatment within the public healthcare system.",
                exp_bullet4: "<strong>Care Practice Optimization:</strong> Delivered medication kit training and analyzed qualitative feedback from patients and specialists to improve patient support protocols.",
                section_skills: "Domain Skills",
                skill_group1: "Data Science & Analysis", skill_analysis: "Data Analysis & Modeling", skill_deploy: "<strong>Streamlit & Vercel</strong> (App Deployment)", skill_api: "API Consumption",
                skill_group2: "Pharmaceutical Sector", skill_pharma: "Pharmacovigilance", skill_bio: "Biological Drugs", skill_safety: "Patient Follow-up",
                skill_group3: "Strategy & KAM", skill_crm: "CRM Systems", skill_plan: "Business Acumen", skill_risk: "Risk Management",
                section_projects: "Data Science Projects",
                proj1_title: "Sofia — Clinical Assistant & Psychopharmacology RAG",
                proj1_desc: "Clinical Decision Support System (CDSS) and Retrieval-Augmented Generation (RAG) focused on evidence-based psychopharmacology. Integrates 244 consolidated clinical documents (Jufe, Stahl, CANMAT) for dosing queries, cytochrome P450 enzyme interaction analysis, and safety alerts with strict grounding.",
                proj2_title: "Gas-to-HeatPump Advisor — Energy Modeling & ROI (Frankfurt)",
                proj2_desc: "Multilingual interactive Streamlit app modeling residential natural gas consumption in Frankfurt am Main using physics-based Linear Regression with Heating Degree Days (VDI 2067 standard & Open-Meteo/DWD data). Quantifies climate uncertainty bands (P10–P90) and compares 15-year cumulative ROI between a gas boiler and a hybrid heat pump system under EU ETS-2 carbon price scenarios.",
                proj3_title: "Safe-AI — Drug Rules Engine & CDS Hooks API",
                proj3_desc: "Prescription-checking prototype built on synthetic data: deterministic SQLite rules engine for drug-drug interactions and contraindications, FastAPI service supporting HL7 FHIR CDS Hooks, auxiliary Random Forest estimator, and exploratory OpenFDA FAERS signal detection (PRR/ROR). Deployed on Streamlit and Next.js on Vercel.",
                proj4_title: "CardioRisk Studio — Cardiovascular Risk Prediction (Framingham)",
                proj4_desc: "Epidemiological modeling and Machine Learning system built on the longitudinal Framingham Heart Study cohort (4,238 validated patients) to predict 10-year coronary heart disease risk. Features a zero-data-leakage Scikit-Learn pipeline (post-split imputation, winsorization, and scaling), model benchmarking with calibrated Logistic Regression (ROC-AUC 0.71, 62.8% recall, Brier 0.118), and multivariate clinical Odds Ratios in a 7-module multilingual Streamlit app.",
                proj_demo: "View live app",
                proj_demo_streamlit: "Streamlit App",
                proj_demo_vercel: "Vercel Web",
                proj_link: "View repository",
                tag_safety: "Pharmacovigilance",
                tag_epi: "Clinical Epidemiology",
                section_edu: "Education & Background",
                edu_udemy_date: "In progress", edu_udemy_title: "Complete Python Master: From Zero to Expert",
                edu_udemy_desc: "Hands-on training in Python, from fundamentals to advanced topics, with applications in software development, APIs, data analysis, and artificial intelligence.",
                edu_bootcamp_date: "Completed · Apr 2026 — Oct 2026", edu_bootcamp_title: "Data &amp; AI Bootcamp",
                edu_bootcamp_desc: "Intensive training in data analysis, Python, SQL, Power BI, Machine Learning, applied AI (LLM/RAG), Microsoft Azure, and end-to-end analytics product development.",
                edu2_date: "Completed · Class of Dec 2017", edu2_title: "Professional Medical Representative – Commercial Management & Pharma Marketing",
                edu3_date: "2012 — 2017", edu3_title: "Medical Studies (Coursework)", 
                section_lang: "Languages", lang_es: "Spanish", lang_es_lvl: "Native", lang_en: "English", lang_en_lvl: "B2 · Upper-Intermediate / Professional", lang_de: "German", lang_de_lvl: "A1–A2 · Basic (in training)",
                availability_note: "📍 Frankfurt am Main, Germany · Hybrid or Remote · Immediate availability",
                cert_view: "📄 View certificate", cert_view_diploma: "📄 View official diploma",
                footer_contact: "Contact & Links", footer_copy: "All rights reserved."
            },
            de: {
                doc_title: "Ana Colina Arismendi - Data Analyst",
                skip_link: "Zum Hauptinhalt springen",
                nav_profile: "Profil", nav_exp: "Erfahrung", nav_edu: "Bildung", nav_skills: "Fähigkeiten", nav_projects: "Projekte",
                hero_title: "Data Analyst · Healthcare &amp; Pharma",
                hero_pitch: "Ich verwandle klinische und kommerzielle Daten in fundierte Entscheidungen – mit Python, SQL, Power BI und angewandter KI sowie praktischer Erfahrung in Pharmakovigilanz und Key Account Management (KAM/CRM).",
                pill_ml: "Machine Learning",
                btn_cv: "📄 Lebenslauf (PDF)", btn_cv_visual: "CV Visuell (PDF)", btn_cv_ats: "CV ATS (PDF)", btn_projects: "Projekte ansehen", btn_contact: "Kontakt",
                metric_1: "Geschäftsverständnis (KAM) & Pharmasektor", 
                metric_2: "Python & SQL für Modellierung, ETL und Analyse", 
                metric_3: "Kontinuierliche Weiterbildung in KI und ML", 

                section_profile: "Berufsprofil",
                profile_desc: "Ich bin Data Analystin mit Fokus auf den Bereich Healthcare & Pharma und darauf spezialisiert, klinische und kommerzielle Daten in fundierte Entscheidungen zu überführen. Mein technisches Kompetenzprofil umfasst <strong>Python</strong> (Pandas, NumPy, Scikit-learn), <strong>SQL</strong>, Datenanalyse und -modellierung, <strong>Machine Learning</strong>, angewandte KI (<strong>RAG</strong> und <strong>NLP</strong>) sowie <strong>API</strong>-Nutzung, ergänzt durch das Deployment interaktiver Anwendungen mit <strong>Streamlit</strong> und <strong>Vercel</strong> (Next.js) sowie Kenntnisse in <strong>Power BI</strong> und <strong>Azure</strong>. Diese technische Basis verbinde ich mit Fachkompetenzen in <strong>Pharmakovigilanz</strong>, biologischen Arzneimitteln, Patientenbegleitung und dem verantwortungsvollen Umgang mit sensiblen Daten sowie Geschäftsverständnis, Risikomanagement, <strong>Key Account Management (KAM)</strong>, <strong>CRM</strong>-Systemen und klarer Kommunikation in multidisziplinären Teams.",
                section_exp: "Berufserfahrung",
                exp_date_uoc: "Jun 2024 — Heute",
                exp_title_uoc: "Angewandte Data-Science- & Clinical-AI-Projekte",
                exp_uoc_bullet1: "<strong>RAG-Systeme & Klinische KI:</strong> Entwickelte Retrieval-Augmented-Generation-Assistenten mit striktem Grounding – <em>Sofia</em> (244 klinische Dokumente zur Psychopharmakologie und CYP450-Interaktionen) sowie PubMed/NCBI-Ingestionspipelines mit SQLite-Speicherung und semantischer FAISS-Indexierung mit überprüfbaren PMID-Quellen.",
                exp_uoc_bullet2: "<strong>Prädiktive Modellierung & Klinische Epidemiologie:</strong> Entwickelte eine Scikit-Learn-Machine-Learning-Pipeline ohne Datenleck auf der longitudinalen Framingham-Kohorte (4.238 Patienten) zur 10-Jahres-Prognose des koronaren Risikos – inklusive physiologischer Validierung, Biomarker-Feature-Engineering, Wahrscheinlichkeitskalibrierung und multivariater Odds Ratios.",
                exp_uoc_bullet3: "<strong>Klinische Regelengines, APIs & Pharmakovigilanz:</strong> Entwarf einen Prototyp zur Verordnungsprüfung (<em>Safe-AI</em>) mit deterministischer SQLite-Engine für Wechselwirkungen und Kontraindikationen, HL7-FHIR-CDS-Hooks-kompatibler FastAPI-Schnittstelle, ergänzendem Random-Forest-Schätzer und explorativer OpenFDA-FAERS-Signalerkennung (PRR/ROR).",
                exp_uoc_bullet4: "<strong>End-to-End-Deployment & Data Storytelling:</strong> Veröffentlichte mehrsprachige interaktive Analyse-Apps auf <strong>Streamlit</strong> sowie Next.js-Web-Frontends auf <strong>Vercel</strong> – einschließlich Energiemodellierung und ROI-Analyse (VDI 2067, Open-Meteo/DWD-API, EU-ETS-2-Szenarien) – unter Anwendung von Git/GitHub-Versionskontrolle und reproduzierbaren Workflows.",
                exp_date_courses: "Mai 2024 — Jul 2024",
                exp_title_courses: "Zertifizierungen in Webanalyse & Digitalem Marketing",
                exp_subtitle_courses: "FomentFormacio, Barcelona",
                exp_courses_bullet1: "Digitales Marketing, SEO, SEM und Webanalyse (45 Std.).",
                exp_courses_bullet2: "Digitales Marketing, Google Analytics und Google Metatags (8 Std.).",
                exp_date_aula: "Dez 2020 — Dez 2023", exp_title_aula: "Lehrerin & Privatdozentin für Naturwissenschaften", exp_subtitle_aula: "Privater Nachhilfeunterricht (Selbstständig) · Sevilla, Spanien",
                exp_aula_bullet1: "<strong>Vermittlung komplexer Konzepte:</strong> Betreute ~15 Schüler pro Woche im Einzelunterricht (1:1) sowie in 4er-Lerngruppen und übersetzte komplexe naturwissenschaftliche Inhalte in klare Erklärungen – eine zentrale Grundlage für Data Storytelling.",
                exp_aula_bullet2: "<strong>Leistungs- & Fortschrittsanalyse:</strong> Verfolgte wöchentliche Lernmetriken und Übungsergebnisse im Einzel- und Gruppenunterricht, um Lernpläne gezielt anzupassen und die schulischen Leistungen nachhaltig zu steigern.",
                exp_date: "Jan 2015 — Okt 2017", exp_title: "Pharmareferentin & Key Account Managerin (KAM)",
                exp_bullet1: "<strong>Key Account Management (KAM) & CRM:</strong> Betreute ein Neurologie-Portfolio, darunter 3 Spezialisten für Multiple Sklerose, sowie Accounts in Pädiatrie und plastischer Chirurgie und nutzte CRM-Systeme zur Strukturierung medizinischer Kontakte und Optimierung der Akquise.",
                exp_bullet2: "<strong>Persönliche Patientenbegleitung & Pharmakovigilanz:</strong> Pharmareferentin spezialisiert auf Multiple Sklerose: bot persönliche Betreuung und laufendes Follow-up für 120 Patienten unter Blastoferon-Therapie und dokumentierte Sicherheits- und Adhärenzdaten für die Pharmakovigilanz.",
                exp_bullet3: "<strong>Öffentliche Ausschreibung im Gesundheitswesen:</strong> Trug zum Gewinn der öffentlichen Ausschreibung für Blastoferon im öffentlichen Gesundheitswesen bei und erweiterte damit den Zugang zur Multiple-Sklerose-Therapie.",
                exp_bullet4: "<strong>Praxisoptimierung:</strong> Führte Schulungen zur Anwendung des Medikamenten-Kits durch und analysierte qualitatives Feedback von Patienten und Fachärzten zur Verbesserung der Betreuungsprotokolle.",
                section_skills: "Fähigkeiten",
                skill_group1: "Data Science & Analyse", skill_analysis: "Datenanalyse & Modellierung", skill_deploy: "<strong>Streamlit & Vercel</strong> (App-Deployment)", skill_api: "API-Nutzung",
                skill_group2: "Pharmasektor", skill_pharma: "Pharmakovigilanz", skill_bio: "Biologische Arzneimittel", skill_safety: "Patientenbegleitung",
                skill_group3: "Strategie & KAM", skill_crm: "CRM-Systeme", skill_plan: "Geschäftsverständnis", skill_risk: "Risikomanagement",
                section_projects: "Data Science Projekte",
                proj1_title: "Sofia — Klinische Assistentin & Psychopharmakologie-RAG",
                proj1_desc: "Klinisches Entscheidungsunterstützungssystem (CDSS) und Retrieval-Augmented Generation (RAG) für evidenzbasierte Psychopharmakologie. Integriert 244 konsolidierte klinische Dokumente (Jufe, Stahl, CANMAT) für Dosierungsabfragen, Analyse von Cytochrom-P450-Interaktionen und Sicherheitswarnungen mit festem Grounding.",
                proj2_title: "Gas-to-HeatPump Advisor — Energiemodellierung & ROI (Frankfurt)",
                proj2_desc: "Mehrsprachige interaktive Streamlit-App zur physikalischen Modellierung des Erdgasverbrauchs in Frankfurt am Main mittels linearer Regression auf Basis von Heizgradtagen (VDI 2067 & Open-Meteo/DWD). Quantifiziert Klima-Unsicherheitsbänder (P10–P90) und vergleicht die 15-Jahres-Gesamtkosten zwischen Gasheizung und Hybridsystem (Wärmepumpe + Gas) unter EU-ETS-2-Szenarien.",
                proj3_title: "Safe-AI — Arzneimittel-Regelengine & CDS-Hooks-API",
                proj3_desc: "Prototyp zur Verordnungsprüfung auf Basis synthetischer Daten: deterministische SQLite-Regelengine für Arzneimittelinteraktionen und Kontraindikationen, FastAPI-Schnittstelle mit HL7 FHIR CDS Hooks, ergänzender Random-Forest-Schätzer sowie explorative OpenFDA-FAERS-Signalerkennung (PRR/ROR). Bereitgestellt über Streamlit und Next.js auf Vercel.",
                proj4_title: "CardioRisk Studio — Kardiovaskuläre Risikoprognose (Framingham)",
                proj4_desc: "Epidemiologisches Modellierungs- und Machine-Learning-System auf Basis der longitudinalen Framingham-Heart-Study-Kohorte (4.238 validierte Patienten) zur 10-Jahres-Prognose des koronaren Risikos. Beinhaltet eine Scikit-Learn-Pipeline ohne Datenleck (Post-Split-Imputation, Winsorisierung, Skalierung), Modellvergleich mit kalibrierter logistischer Regression (ROC-AUC 0,71; Sensitivität 62,8 %; Brier 0,118) sowie klinische Odds Ratios in einer mehrsprachigen 7-Modul-Streamlit-App.",
                proj_demo: "Live-App ansehen",
                proj_demo_streamlit: "Streamlit-App",
                proj_demo_vercel: "Vercel-Web",
                proj_link: "Repo ansehen",
                tag_safety: "Pharmakovigilanz",
                tag_epi: "Klinische Epidemiologie",
                section_edu: "Ausbildung",
                edu_udemy_date: "Laufend", edu_udemy_title: "Kompletter Python-Masterkurs: Von Grund auf zum Experten",
                edu_udemy_desc: "Praxisnahe Python-Ausbildung von den Grundlagen bis zu fortgeschrittenen Themen mit Anwendungen in Softwareentwicklung, APIs, Datenanalyse und künstlicher Intelligenz.",
                edu_bootcamp_date: "Abgeschlossen · Apr 2026 — Okt 2026", edu_bootcamp_title: "Data &amp; AI Bootcamp",
                edu_bootcamp_desc: "Intensivausbildung in Datenanalyse, Python, SQL, Power BI, Machine Learning, angewandter KI (LLM/RAG), Microsoft Azure und End-to-End-Datenprodukten.",
                edu2_date: "Abgeschlossen · Jahrgang Dez 2017", edu2_title: "Pharmareferentin – Handelsmanagement und Pharma-Marketing",
                edu3_date: "2012 — 2017", edu3_title: "Medizinstudium (Coursework)", 
                section_lang: "Sprachen", lang_es: "Spanisch", lang_es_lvl: "Muttersprache", lang_en: "Englisch", lang_en_lvl: "B2 · Gute Mittelstufe / Professionell", lang_de: "Deutsch", lang_de_lvl: "A1–A2 · Grundkenntnisse (in Weiterbildung)",
                availability_note: "📍 Frankfurt am Main, Deutschland · Hybrid oder Remote · Sofort verfügbar",
                cert_view: "📄 Zertifikat anzeigen", cert_view_diploma: "📄 Offizielles Diplom anzeigen",
                footer_contact: "Kontakt & Links", footer_copy: "Alle Rechte vorbehalten."
            },
            fr: {
                doc_title: "Ana Colina Arismendi - Data Analyst",
                skip_link: "Aller au contenu principal",
                nav_profile: "Profil", nav_exp: "Expérience", nav_edu: "Éducation", nav_skills: "Compétences", nav_projects: "Projets",
                hero_title: "Data Analyst · Healthcare &amp; Pharma",
                hero_pitch: "Je transforme les données cliniques et commerciales en décisions concrètes en associant Python, SQL, Power BI et IA appliquée à mon expérience en pharmacovigilance et Key Account Management (KAM/CRM).",
                pill_ml: "Machine Learning",
                btn_cv: "📄 Télécharger le CV", btn_cv_visual: "CV Visuel (PDF)", btn_cv_ats: "CV ATS (PDF)", btn_projects: "Voir les Projets", btn_contact: "Contacter",
                metric_1: "Vision métier (KAM) et secteur pharmaceutique", 
                metric_2: "Python & SQL pour modélisation, ETL et analyse", 
                metric_3: "Formation continue en IA et Machine Learning", 

                section_profile: "Profil Professionnel",
                profile_desc: "Je suis Data Analyst orientée vers le secteur Healthcare & Pharma, dédiée à la transformation des données cliniques et commerciales en décisions concrètes. Je maîtrise <strong>Python</strong> (Pandas, NumPy, Scikit-learn), <strong>SQL</strong>, l'analyse et la modélisation de données, le <strong>Machine Learning</strong>, l'IA appliquée (<strong>RAG</strong> et <strong>NLP</strong>) et la consommation d'<strong>APIs</strong>, ainsi que le déploiement d'applications interactives avec <strong>Streamlit</strong> et <strong>Vercel</strong> (Next.js), complétés par <strong>Power BI</strong> et <strong>Azure</strong>. J'allie cette base technique à des compétences en <strong>pharmacovigilance</strong>, médicaments biologiques, suivi des patients et gestion responsable des données sensibles, ainsi qu'à une solide vision métier, la gestion des risques, le <strong>Key Account Management (KAM)</strong>, les systèmes <strong>CRM</strong> et une communication claire au sein d'équipes multidisciplinaires.",
                section_exp: "Expérience Professionnelle",
                exp_date_uoc: "Juin 2024 — Présent",
                exp_title_uoc: "Projets Appliqués en Data Science & IA Clinique",
                exp_uoc_bullet1: "<strong>Systèmes RAG & IA Clinique :</strong> J'ai développé des assistants conversationnels RAG à ancrage strict — <em>Sofia</em> (244 documents cliniques de psychopharmacologie et interactions CYP450) ainsi que des pipelines d'ingestion PubMed/NCBI avec stockage SQLite et indexation sémantique FAISS avec citations vérifiables (PMID).",
                exp_uoc_bullet2: "<strong>Modélisation Prédictive & Épidémiologie Clinique :</strong> J'ai construit un pipeline Machine Learning Scikit-Learn sans fuite de données sur la cohorte longitudinale Framingham (4 238 patients) pour prédire le risque coronarien à 10 ans, incluant validation physiologique, ingénierie de biomarqueurs, calibration probabiliste et Odds Ratios multivariés.",
                exp_uoc_bullet3: "<strong>Moteurs Cliniques, APIs & Pharmacovigilance :</strong> J'ai conçu un prototype de vérification de prescriptions (<em>Safe-AI</em>) combinant un moteur déterministe SQLite pour les interactions et contre-indications, une API FastAPI compatible HL7 FHIR CDS Hooks, un estimateur auxiliaire Random Forest et une détection exploratoire de signaux OpenFDA FAERS (PRR/ROR).",
                exp_uoc_bullet4: "<strong>Déploiement End-to-End & Data Storytelling :</strong> J'ai déployé des applications analytiques interactives multilingues sur <strong>Streamlit</strong> et des frontends web Next.js sur <strong>Vercel</strong> — dont la modélisation énergétique et ROI résidentiel (VDI 2067, API Open-Meteo/DWD, scénarios EU ETS-2) — avec contrôle de version Git/GitHub et reproductibilité technique.",
                exp_date_courses: "Mai 2024 — Juil 2024",
                exp_title_courses: "Certifications en Web Analytics & Marketing Digital",
                exp_subtitle_courses: "FomentFormacio, Barcelone",
                exp_courses_bullet1: "Marketing Digital, SEO, SEM et Web Analytics (45 h).",
                exp_courses_bullet2: "Marketing Digital, Google Analytics et Google Metatags (8 h).",
                exp_date_aula: "Déc 2020 — Déc 2023", exp_title_aula: "Professeure & Tutrice Particulière de Sciences", exp_subtitle_aula: "Cours Particuliers de Sciences (Indépendante) · Séville, Espagne",
                exp_aula_bullet1: "<strong>Communication de Concepts Complexes :</strong> J'ai accompagné ~15 élèves par semaine en cours individuels (1-à-1) et en groupes de 4 étudiants, en traduisant des notions scientifiques complexes en explications claires — base directe du data storytelling.",
                exp_aula_bullet2: "<strong>Suivi des Performances :</strong> J'ai suivi chaque semaine les indicateurs de progression et la réussite aux exercices afin d'adapter les plans d'étude et d'améliorer les résultats académiques.",
                exp_date: "Jan 2015 — Oct 2017", exp_title: "Visiteuse Médicale & Key Account Manager (KAM)",
                exp_bullet1: "<strong>Gestion des Comptes Clés (KAM) & CRM :</strong> J'ai géré un portefeuille en neurologie, incluant 3 spécialistes de la sclérose en plaques, ainsi que des comptes en Pédiatrie et Chirurgie Plastique, en utilisant le CRM pour structurer les interactions médicales et optimiser la prospection.",
                exp_bullet2: "<strong>Suivi Personnalisé & Pharmacovigilance :</strong> Visiteuse médicale spécialisée en sclérose en plaques : j'ai assuré un accompagnement personnalisé et un suivi continu de 120 patients sous Blastoferon, en collectant et déclarant les données de sécurité et d'observance en pharmacovigilance.",
                exp_bullet3: "<strong>Appel d'Offres en Santé Publique :</strong> J'ai contribué à l'obtention de l'appel d'offres public pour le Blastoferon, élargissant l'accès au traitement de la sclérose en plaques au sein du système de santé publique.",
                exp_bullet4: "<strong>Optimisation des Pratiques :</strong> J'ai formé les patients à l'utilisation du kit de traitement et analysé les retours qualitatifs des patients et spécialistes afin d'améliorer les protocoles d'accompagnement.",
                section_skills: "Compétences par Domaine",
                skill_group1: "Data Science & Analyse", skill_analysis: "Analyse et Modélisation de Données", skill_deploy: "<strong>Streamlit & Vercel</strong> (Déploiement d'Apps)", skill_api: "Consommation d'APIs",
                skill_group2: "Secteur Pharmaceutique", skill_pharma: "Pharmacovigilance", skill_bio: "Médicaments Biologiques", skill_safety: "Suivi des Patients",
                skill_group3: "Stratégie & KAM", skill_crm: "Systèmes CRM", skill_plan: "Vision Métier", skill_risk: "Gestion des Risques",
                section_projects: "Projets Data Science",
                proj1_title: "Sofia — Assistante Clinique et RAG en Psychopharmacologie",
                proj1_desc: "Système d'aide à la décision clinique (CDSS) et génération augmentée par récupération (RAG) dédié à la psychopharmacologie factuelle. Intègre 244 documents cliniques consolidés (Jufe, Stahl, CANMAT) pour les posologies, l'analyse des interactions enzymatiques du cytochrome P450 et les alertes de sécurité sous ancrage strict.",
                proj2_title: "Gas-to-HeatPump Advisor — Modélisation Énergétique & ROI (Francfort)",
                proj2_desc: "Application Streamlit interactive multilingue modélisant la consommation de gaz résidentiel à Francfort par régression linéaire physique basée sur les degrés-jours de chauffage (norme VDI 2067 et données Open-Meteo/DWD). Quantifie les bandes d'incertitude climatique (P10–P90) et compare le coût cumulé sur 15 ans entre chaudière gaz et système hybride (pompe à chaleur + gaz) selon les scénarios EU ETS-2.",
                proj3_title: "Safe-AI — Moteur de Règles Pharmacologiques & API CDS Hooks",
                proj3_desc: "Prototype de vérification de prescriptions sur données synthétiques : moteur déterministe SQLite pour les interactions médicamenteuses et contre-indications, API FastAPI compatible HL7 FHIR CDS Hooks, estimateur auxiliaire Random Forest et module exploratoire OpenFDA FAERS (PRR/ROR). Déployé sur Streamlit et Next.js sur Vercel.",
                proj4_title: "CardioRisk Studio — Prédiction du Risque Cardiovasculaire (Framingham)",
                proj4_desc: "Système de modélisation épidémiologique et de Machine Learning sur la cohorte longitudinale Framingham Heart Study (4 238 patients validés) pour prédire le risque coronarien à 10 ans. Intègre un pipeline Scikit-Learn sans fuite de données (imputation, winsorisation post-split et mise à l'échelle), une comparaison de modèles avec régression logistique calibrée (ROC-AUC 0,71 ; sensibilité 62,8 % ; Brier 0,118) et des Odds Ratios cliniques dans une application Streamlit multilingue en 7 modules.",
                proj_demo: "Voir l'application",
                proj_demo_streamlit: "App Streamlit",
                proj_demo_vercel: "Site Vercel",
                proj_link: "Voir le dépôt",
                tag_safety: "Pharmacovigilance",
                tag_epi: "Épidémiologie Clinique",
                section_edu: "Éducation et Formation",
                edu_udemy_date: "En cours", edu_udemy_title: "Master Complet Python : de zéro à expert",
                edu_udemy_desc: "Formation pratique en Python, des fondamentaux aux sujets avancés, avec des applications en développement logiciel, APIs, analyse de données et intelligence artificielle.",
                edu_bootcamp_date: "Terminé · Avr 2026 — Oct 2026", edu_bootcamp_title: "Bootcamp Data &amp; IA",
                edu_bootcamp_desc: "Formation intensive en analyse de données, Python, SQL, Power BI, Machine Learning, IA appliquée (LLM/RAG), Microsoft Azure et déploiement de produits data.",
                edu2_date: "Terminé · Promotion Déc 2017", edu2_title: "Visiteuse Médicale Professionnelle – Gestion Commerciale et Marketing Pharmaceutique",
                edu3_date: "2012 — 2017", edu3_title: "Études de médecine (Coursework)", 
                section_lang: "Langues", lang_es: "Espagnol", lang_es_lvl: "Maternel", lang_en: "Anglais", lang_en_lvl: "B2 · Intermédiaire avancé / Professionnel", lang_de: "Allemand", lang_de_lvl: "A1–A2 · Basique (en cours)",
                availability_note: "📍 Francfort-sur-le-Main, Allemagne · Hybride ou Télétravail · Disponibilité immédiate",
                cert_view: "📄 Voir le certificat", cert_view_diploma: "📄 Voir le diplôme officiel",
                footer_contact: "Contact & Liens", footer_copy: "Tous droits réservés."
            },
            it: {
                doc_title: "Ana Colina Arismendi - Data Analyst",
                skip_link: "Vai al contenuto principale",
                nav_profile: "Profilo", nav_exp: "Esperienza", nav_edu: "Formazione", nav_skills: "Competenze", nav_projects: "Progetti",
                hero_title: "Data Analyst · Healthcare &amp; Pharma",
                hero_pitch: "Trasformo dati clinici e commerciali in decisioni concrete, unendo Python, SQL, Power BI e IA applicata a un'esperienza reale in farmacovigilanza e Key Account Management (KAM/CRM).",
                pill_ml: "Machine Learning",
                btn_cv: "📄 Scarica CV (PDF)", btn_cv_visual: "CV Visivo (PDF)", btn_cv_ats: "CV ATS (PDF)", btn_projects: "Vedi Progetti", btn_contact: "Contatto",
                metric_1: "Visione aziendale (KAM) e settore farmaceutico", 
                metric_2: "Python & SQL per modellazione, ETL e analisi", 
                metric_3: "Formazione continua in IA e Machine Learning", 

                section_profile: "Profilo Professionale",
                profile_desc: "Sono una Data Analyst orientata al settore Healthcare & Pharma, focalizzata nel trasformare dati clinici e commerciali in decisioni concrete. Le mie competenze tecniche includono <strong>Python</strong> (Pandas, NumPy, Scikit-learn), <strong>SQL</strong>, analisi e modellazione dei dati, <strong>Machine Learning</strong>, IA applicata (<strong>RAG</strong> e <strong>NLP</strong>) e consumo di <strong>API</strong>, oltre al deploy di applicazioni interattive con <strong>Streamlit</strong> e <strong>Vercel</strong> (Next.js) e competenze complementari in <strong>Power BI</strong> e <strong>Azure</strong>. Integro questa base tecnica con competenze in <strong>farmacovigilanza</strong>, farmaci biologici, follow-up dei pazienti e gestione responsabile dei dati sensibili, insieme a visione aziendale, gestione del rischio, <strong>Key Account Management (KAM)</strong>, sistemi <strong>CRM</strong> e comunicazione efficace con team multidisciplinari.",
                section_exp: "Esperienza Lavorativa",
                exp_date_uoc: "Giu 2024 — Presente",
                exp_title_uoc: "Progetti Applicati di Data Science & IA Clinica",
                exp_uoc_bullet1: "<strong>Sistemi RAG e IA Clinica:</strong> Ho sviluppato assistenti conversazionali RAG con grounding stretto — <em>Sofia</em> (244 documenti clinici di psicofarmacologia e interazioni CYP450) e pipeline di ingestione da PubMed/NCBI con archiviazione SQLite e indicizzazione semantica FAISS con citazioni verificabili (PMID).",
                exp_uoc_bullet2: "<strong>Modellazione Predittiva ed Epidemiologia Clinica:</strong> Ho costruito una pipeline di Machine Learning in Scikit-Learn senza data leakage sulla coorte longitudinale Framingham (4.238 pazienti) per la previsione del rischio coronarico a 10 anni, includendo validazione fisiologica, feature engineering di biomarcatori, calibrazione probabilistica e Odds Ratio multivariati.",
                exp_uoc_bullet3: "<strong>Motori Clinici, API e Farmacovigilanza:</strong> Ho progettato un prototipo per la verifica delle prescrizioni (<em>Safe-AI</em>) con motore deterministico SQLite per interazioni e controindicazioni, API FastAPI compatibile con HL7 FHIR CDS Hooks, stimatore ausiliario Random Forest e analisi esplorativa dei segnali OpenFDA FAERS (PRR/ROR).",
                exp_uoc_bullet4: "<strong>Deploy End-to-End e Data Storytelling:</strong> Ho pubblicato applicazioni analitiche interattive multilingue su <strong>Streamlit</strong> e frontend web Next.js su <strong>Vercel</strong> — inclusa la modellazione energetica e ROI residenziale (VDI 2067, API Open-Meteo/DWD, scenari EU ETS-2) — applicando controllo di versione Git/GitHub e flussi riproducibili.",
                exp_date_courses: "Mag 2024 — Lug 2024",
                exp_title_courses: "Certificazioni in Web Analytics e Marketing Digitale",
                exp_subtitle_courses: "FomentFormacio, Barcellona",
                exp_courses_bullet1: "Marketing Digitale, SEO, SEM e Web Analytics (45 h).",
                exp_courses_bullet2: "Marketing Digitale, Google Analytics e Google Metatags (8 h).",
                exp_date_aula: "Dic 2020 — Dic 2023", exp_title_aula: "Docente e Tutor Privata di Scienze", exp_subtitle_aula: "Lezioni Private di Scienze (Autonoma) · Siviglia, Spagna",
                exp_aula_bullet1: "<strong>Comunicazione di Concetti Complessi:</strong> Ho seguito ~15 studenti a settimana in lezioni individuali (1-a-1) e gruppi di 4 studenti, traducendo concetti scientifici complessi in spiegazioni chiare — base essenziale per il data storytelling.",
                exp_aula_bullet2: "<strong>Monitoraggio dei Progressi:</strong> Ho analizzato settimanalmente le metriche di apprendimento e l'accuratezza negli esercizi per adattare i piani di studio e migliorare i risultati accademici.",
                exp_date: "Gen 2015 — Ott 2017", exp_title: "Informatore Medico Scientifico & Key Account Manager (KAM)",
                exp_bullet1: "<strong>Key Account Management (KAM) & CRM:</strong> Ho gestito un portafoglio di neurologia, inclusi 3 specialisti in Sclerosi Multipla, oltre a conti in Pediatria e Chirurgia Plastica, utilizzando sistemi CRM per strutturare le interazioni mediche e ottimizzare la prospezione.",
                exp_bullet2: "<strong>Follow-up Personalizzato & Farmacovigilanza:</strong> Informatore medico scientifico specializzato in Sclerosi Multipla: ho offerto supporto personalizzato e follow-up continuo a 120 pazienti in trattamento con Blastoferon, raccogliendo e segnalando dati di sicurezza e aderenza per la farmacovigilanza.",
                exp_bullet3: "<strong>Gara d'Appalto nella Sanità Pubblica:</strong> Ho contribuito all'aggiudicazione della gara pubblica per Blastoferon nella sanità pubblica, ampliando l'accesso al trattamento per la Sclerosi Multipla nel sistema sanitario pubblico.",
                exp_bullet4: "<strong>Ottimizzazione delle Pratiche:</strong> Ho svolto formazione sull'uso del kit terapeutico e analizzato il feedback qualitativo di pazienti e specialisti per migliorare i protocolli di supporto.",
                section_skills: "Competenze",
                skill_group1: "Data Science & Analisi", skill_analysis: "Analisi e Modellazione Dati", skill_deploy: "<strong>Streamlit & Vercel</strong> (Deploy di App)", skill_api: "Consumo di API",
                skill_group2: "Settore Farmaceutico", skill_pharma: "Farmacovigilanza", skill_bio: "Farmaci Biologici", skill_safety: "Follow-up Pazienti",
                skill_group3: "Strategie & KAM", skill_crm: "Sistemi CRM", skill_plan: "Visione Aziendale", skill_risk: "Gestione del Rischio",
                section_projects: "Progetti Data Science",
                proj1_title: "Sofia — Assistente Clinico e RAG di Psicofarmacologia",
                proj1_desc: "Sistema di supporto alle decisioni cliniche (CDSS) e generazione aumentata da recupero (RAG) focalizzato sulla psicofarmacologia basata sulle evidenze. Integra 244 documenti clinici consolidati (Jufe, Stahl, CANMAT) per dosaggi, analisi delle interazioni enzimatiche del citocromo P450 e avvisi di sicurezza con grounding stretto.",
                proj2_title: "Gas-to-HeatPump Advisor — Modellazione Energetica e ROI (Francoforte)",
                proj2_desc: "Applicazione interattiva multilingue in Streamlit che modella il consumo residenziale di gas a Francoforte mediante regressione lineare fisica basata sui gradi-giorno di riscaldamento (standard VDI 2067 e dati Open-Meteo/DWD). Quantifica le fasce di incertezza climatica (P10–P90) e confronta il costo cumulato a 15 anni tra caldaia a gas e sistema ibrido (pompa di calore + gas) in scenari EU ETS-2.",
                proj3_title: "Safe-AI — Motore di Regole Farmacologiche e API CDS Hooks",
                proj3_desc: "Prototipo per la verifica delle prescrizioni su dati sintetici: motore deterministico SQLite per interazioni farmaco-farmaco e controindicazioni, API FastAPI compatibile con HL7 FHIR CDS Hooks, stimatore ausiliario Random Forest e modulo esplorativo OpenFDA FAERS (PRR/ROR). Distribuito su Streamlit e Next.js su Vercel.",
                proj4_title: "CardioRisk Studio — Previsione del Rischio Cardiovascolare (Framingham)",
                proj4_desc: "Sistema di modellazione epidemiologica e Machine Learning sulla coorte longitudinale Framingham Heart Study (4.238 pazienti validati) per prevedere il rischio coronarico a 10 anni. Implementa una pipeline Scikit-Learn senza data leakage (imputazione, winsorizzazione post-split e scaling), confronto modelli con Regressione Logistica calibrata (ROC-AUC 0,71; sensibilità 62,8%; Brier 0,118) e Odds Ratio clinici in un'app Streamlit multilingue a 7 moduli.",
                proj_demo: "Vedi applicazione",
                proj_demo_streamlit: "App Streamlit",
                proj_demo_vercel: "Web Vercel",
                proj_link: "Vedi repository",
                tag_safety: "Farmacovigilanza",
                tag_epi: "Epidemiologia Clinica",
                section_edu: "Formazione",
                edu_udemy_date: "In corso", edu_udemy_title: "Master Completo Python: da zero a esperto",
                edu_udemy_desc: "Formazione pratica in Python, dai fondamenti agli argomenti avanzati, con applicazioni nello sviluppo software, API, analisi dei dati e intelligenza artificiale.",
                edu_bootcamp_date: "Completato · Apr 2026 — Ott 2026", edu_bootcamp_title: "Bootcamp Data &amp; AI",
                edu_bootcamp_desc: "Formazione intensiva in analisi dei dati, Python, SQL, Power BI, Machine Learning, IA applicata (LLM/RAG), Microsoft Azure e sviluppo end-to-end di prodotti analitici.",
                edu2_date: "Completato · Sessione Dic 2017", edu2_title: "Informatore Medico Scientifico Professionale – Gestione Commerciale e Marketing Farmaceutico",
                edu3_date: "2012 — 2017", edu3_title: "Studi di Medicina (Coursework)", 
                section_lang: "Lingue", lang_es: "Spagnolo", lang_es_lvl: "Madrelingua", lang_en: "Inglese", lang_en_lvl: "B2 · Intermedio-Avanzato / Professionale", lang_de: "Tedesco", lang_de_lvl: "A1–A2 · Base (in formazione)",
                availability_note: "📍 Francoforte sul Meno, Germania · Ibrido o Remoto · Disponibilità immediata",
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
