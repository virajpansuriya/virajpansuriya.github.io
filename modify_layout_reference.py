import re

with open('d:/Portfolio/virajpansuriya.github.io/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# --- 1. CSS & Variable Updates ---
old_vars = """        :root {
            --bg: #050505;
            --surface: rgba(20, 20, 25, 0.4);
            --surface2: rgba(30, 30, 40, 0.5);
            --border: rgba(255, 255, 255, 0.08);
            --border-hover: rgba(255, 255, 255, 0.15);
            --accent: #06b6d4; /* cyan */
            --accent2: #8b5cf6; /* purple */
            --accent3: #ec4899; /* pink */
            --text: #f3f4f6;
            --text-dim: #9ca3af;
            --text-mid: #d1d5db;
            --green: #10b981;
        }"""
new_vars = """        :root {
            --bg: #080710;
            --surface: rgba(18, 17, 30, 0.6);
            --border: rgba(255, 255, 255, 0.06);
            --border-hover: rgba(255, 255, 255, 0.15);
            --accent: #00e5ff;
            --accent2: #b538ff;
            --text: #ffffff;
            --text-dim: #888899;
            --text-mid: #c0c0d0;
        }"""
html = html.replace(old_vars, new_vars)

old_body = """        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg);
            background-image: 
                radial-gradient(circle at 15% 50%, rgba(124, 58, 237, 0.08), transparent 40%),
                radial-gradient(circle at 85% 30%, rgba(236, 72, 153, 0.08), transparent 40%),
                radial-gradient(circle at 50% 80%, rgba(6, 182, 212, 0.08), transparent 40%);
            background-attachment: fixed;
            color: var(--text);
            overflow-x: hidden;
            cursor: none;
        }"""
new_body = """        body {
            font-family: 'Inter', sans-serif;
            background-color: var(--bg);
            background-image: 
                radial-gradient(circle at 0% 0%, rgba(56, 189, 248, 0.12), transparent 40%),
                radial-gradient(circle at 100% 20%, rgba(168, 85, 247, 0.12), transparent 40%),
                radial-gradient(circle at 50% 100%, rgba(236, 72, 153, 0.12), transparent 40%);
            background-attachment: fixed;
            color: var(--text);
            overflow-x: hidden;
            cursor: none;
        }"""
html = html.replace(old_body, new_body)

# Update glass card for the reference look
old_glass = """        /* GLASSMORPHISM & BENTO UTILITIES */
        .glass-card {
            background: var(--surface);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid var(--border);
            border-radius: 20px;
            padding: 2.5rem;
            transition: transform 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275), border-color 0.3s, box-shadow 0.3s;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            position: relative;
            overflow: hidden;
        }"""
new_glass = """        /* GLASSMORPHISM & BENTO UTILITIES */
        .glass-card {
            background: var(--surface);
            backdrop-filter: blur(24px);
            -webkit-backdrop-filter: blur(24px);
            border: 1px solid var(--border);
            border-radius: 16px;
            padding: 2rem;
            transition: all 0.3s ease;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
            position: relative;
            overflow: hidden;
            display: flex;
            flex-direction: column;
        }
        .bento-layout {
            max-width: 1200px;
            margin: 0 auto;
            padding: 6rem 5%;
            display: flex;
            flex-direction: column;
            gap: 1.5rem;
        }
        .micro-skills-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 1.5rem;
        }
        .main-bento-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 1.5rem;
        }"""
html = html.replace(old_glass, new_glass)

# Remove old section margins
html = html.replace("""        .section {
            padding: 6rem 5%;
            max-width: 1300px;
            margin: 0 auto;
        }""", "")

# Add utility classes for the specific grid items
grid_css = """
        .project-thumbnail {
            height: 180px;
            border-radius: 12px;
            margin-bottom: 1.5rem;
            background: linear-gradient(135deg, rgba(56, 189, 248, 0.3), rgba(168, 85, 247, 0.3), rgba(236, 72, 153, 0.3));
            position: relative;
            overflow: hidden;
        }
        .project-thumbnail::after {
            content: 'NO IMAGE PROVIDED';
            position: absolute;
            inset: 0;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.8rem;
            font-family: 'Space Mono', monospace;
            color: rgba(255,255,255,0.4);
            letter-spacing: 0.1em;
        }
        .glass-card h3 {
            font-family: 'Outfit', sans-serif;
            font-size: 1.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        .glass-card p {
            color: var(--text-dim);
            font-size: 0.95rem;
            line-height: 1.6;
            margin-bottom: 1rem;
            flex-grow: 1;
        }
        .tag-row {
            display: flex;
            gap: 0.5rem;
            align-items: center;
            font-size: 0.8rem;
            color: var(--text-mid);
            font-style: italic;
            margin-bottom: 1.5rem;
        }
        .view-project {
            font-family: 'Outfit', sans-serif;
            font-weight: 600;
            color: var(--text);
            text-decoration: none;
            display: flex;
            align-items: center;
            gap: 0.2rem;
            font-size: 0.9rem;
        }
        .view-project:hover { color: var(--accent); }
        .hero-bento {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 3rem 4rem;
        }
        .avatar-placeholder {
            width: 120px;
            height: 120px;
            border-radius: 50%;
            background: var(--surface);
            border: 2px solid var(--border);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 0.8rem;
            color: var(--text-dim);
            text-align: center;
            flex-shrink: 0;
            margin-bottom: 1rem;
        }
        .hero-bento-content h1 {
            font-family: 'Outfit', sans-serif;
            font-size: 3.5rem;
            font-weight: 700;
            line-height: 1.1;
            margin-bottom: 1rem;
        }
        .hero-bento-content p {
            font-size: 1.2rem;
            color: var(--text-mid);
            max-width: 600px;
            margin: 0;
        }
        
        .micro-skill { padding: 1.5rem; display: flex; flex-direction: column; justify-content: space-between; gap: 1rem; }
        .micro-skill .icon { font-size: 1.8rem; }
        .micro-skill .title { font-weight: 700; font-size: 1.1rem; }
        
        @media (max-width: 1000px) {
            .main-bento-grid { grid-template-columns: repeat(2, 1fr); }
            .micro-skills-grid { grid-template-columns: repeat(2, 1fr); }
            .hero-bento { flex-direction: column; text-align: center; padding: 2.5rem; }
        }
        @media (max-width: 600px) {
            .main-bento-grid { grid-template-columns: 1fr; }
            .micro-skills-grid { grid-template-columns: 1fr; }
            .hero-bento-content h1 { font-size: 2.5rem; }
        }
"""
html = html.replace('.project-block {', grid_css + '\n        .project-block {')


# --- 2. HTML Restructure ---
# We will completely replace the body content from `<nav>` down to `<footer>` to implement the new grid

start_marker = "    <!-- HERO -->"
end_marker = "    <!-- FOOTER -->"

new_html_structure = """    <!-- BENTO LAYOUT -->
    <div class="bento-layout">
        
        <!-- HERO CARD -->
        <div class="glass-card hero-bento reveal">
            <div class="hero-bento-content">
                <h1>Hello, I'm Viraj.<br>I craft reliable, scalable<br>testing frameworks.</h1>
            </div>
            <div style="display: flex; flex-direction: column; align-items: center;">
                <div class="avatar-placeholder">Drop Image Here</div>
                <span style="font-size: 0.85rem; color: var(--text-dim);">Associate QA Engineer</span>
            </div>
        </div>

        <!-- MICRO SKILLS ROW -->
        <div class="micro-skills-grid">
            <div class="glass-card micro-skill reveal" style="transition-delay: 0.1s;">
                <span class="icon">🧪</span>
                <span class="title">Manual Testing</span>
            </div>
            <div class="glass-card micro-skill reveal" style="transition-delay: 0.2s;">
                <span class="icon">⚙️</span>
                <span class="title">Automation</span>
            </div>
            <div class="glass-card micro-skill reveal" style="transition-delay: 0.3s;">
                <span class="icon">🌐</span>
                <span class="title">API Testing</span>
            </div>
            <div class="glass-card micro-skill reveal" style="transition-delay: 0.4s;">
                <span class="icon">📱</span>
                <span class="title">Mobile QA</span>
            </div>
        </div>

        <!-- MAIN BENTO GRID -->
        <div class="main-bento-grid">
            
            <!-- Project 1 -->
            <div class="glass-card reveal" style="transition-delay: 0.1s;">
                <div style="font-family: 'Space Mono', monospace; font-size: 0.75rem; color: var(--text-dim); margin-bottom: 1rem;">01 Project</div>
                <div class="project-thumbnail"></div>
                <h3>Trade Automation</h3>
                <div class="tag-row">DocuSign | MongoDB | Supply Chain</div>
                <p>Full lifecycle verification of a digital supply chain platform, focusing on document management and security.</p>
                <a href="#" class="view-project">[View Details]</a>
            </div>

            <!-- Project 2 -->
            <div class="glass-card reveal" style="transition-delay: 0.2s;">
                <div style="font-family: 'Space Mono', monospace; font-size: 0.75rem; color: var(--text-dim); margin-bottom: 1rem;">02 Project</div>
                <div class="project-thumbnail"></div>
                <h3>SurveySides</h3>
                <div class="tag-row">Razorpay | Postman | APIs</div>
                <p>Led manual and API testing for this digital survey platform. Validated payment integrations and endpoint reliability.</p>
                <a href="https://surveysides.com/" target="_blank" class="view-project">[Visit Live]</a>
            </div>

            <!-- Project 3 -->
            <div class="glass-card reveal" style="transition-delay: 0.3s;">
                <div style="font-family: 'Space Mono', monospace; font-size: 0.75rem; color: var(--text-dim); margin-bottom: 1rem;">03 Project</div>
                <div class="project-thumbnail"></div>
                <h3>AI Audio App</h3>
                <div class="tag-row">iOS | Android | AI/ML</div>
                <p>Comprehensive mobile testing for an intelligent audio application, verifying mood detection and auto-summarization.</p>
                <a href="#" class="view-project">[View Project]</a>
            </div>

            <!-- About / Text Card -->
            <div class="glass-card reveal" style="transition-delay: 0.4s;">
                <div style="font-family: 'Space Mono', monospace; font-size: 0.75rem; color: var(--text-dim); margin-bottom: 1rem;">About Me</div>
                <p style="font-size: 1.05rem; font-style: italic; color: #fff;">"Quality-focused QA Engineer based in Ahmedabad. I specialize in end-to-end manual testing, test automation, and validating complex enterprise workflows ensuring robust deployments every time."</p>
                <div style="margin-top: auto;">
                    <div style="font-weight: 700;">Viraj Pansuriya</div>
                    <div style="font-size: 0.8rem; color: var(--text-dim);">QA Engineer | Synoverge</div>
                </div>
            </div>

            <!-- Tech Stack Grid Card -->
            <div class="glass-card reveal" style="transition-delay: 0.5s;">
                <div style="font-family: 'Space Mono', monospace; font-size: 0.75rem; color: var(--text-dim); margin-bottom: 1.5rem;">Current Tech Stack</div>
                <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem; flex-grow: 1;">
                    <div style="background: rgba(255,255,255,0.03); border: 1px solid var(--border); border-radius: 8px; display: flex; align-items: center; justify-content: center; padding: 1.5rem;">TestKnot</div>
                    <div style="background: rgba(255,255,255,0.03); border: 1px solid var(--border); border-radius: 8px; display: flex; align-items: center; justify-content: center; padding: 1.5rem;">Postman</div>
                    <div style="background: rgba(255,255,255,0.03); border: 1px solid var(--border); border-radius: 8px; display: flex; align-items: center; justify-content: center; padding: 1.5rem;">Python</div>
                    <div style="background: rgba(255,255,255,0.03); border: 1px solid var(--border); border-radius: 8px; display: flex; align-items: center; justify-content: center; padding: 1.5rem;">MongoDB</div>
                </div>
            </div>

            <!-- Contact Card -->
            <div class="glass-card reveal" style="transition-delay: 0.6s;">
                <div style="font-family: 'Space Mono', monospace; font-size: 0.75rem; color: var(--text-dim); margin-bottom: 1rem;">Contact</div>
                <h3 style="font-size: 2.2rem; margin-bottom: 1.5rem;">Let's Build<br>Something<br>Amazing.</h3>
                <a href="mailto:virajpansuriya72@gmail.com" style="display: inline-block; background: #fff; color: #000; padding: 0.6rem 1.5rem; border-radius: 6px; font-weight: 700; text-decoration: none; margin-bottom: auto; max-width: max-content;">[Say Hello]</a>
                
                <div style="margin-top: 2rem;">
                    <span style="font-size: 0.8rem; color: var(--text-dim); display: block; margin-bottom: 0.5rem;">Social</span>
                    <div style="display: flex; gap: 1rem; font-size: 0.9rem;">
                        <a href="#" style="color: #fff; text-decoration: none;">GitHub</a>
                        <a href="#" style="color: #fff; text-decoration: none;">LinkedIn</a>
                    </div>
                </div>
            </div>

        </div>
    </div>

"""

import re
html = re.sub(r'    <!-- HERO -->.*    <!-- FOOTER -->', new_html_structure + '    <!-- FOOTER -->', html, flags=re.DOTALL)


# Clean up unneeded navbar links since this is now a unified bento board
nav_links_old = """        <ul class="nav-links">
            <li><a href="#about">about</a></li>
            <li><a href="#skills">skills</a></li>
            <li><a href="#experience">experience</a></li>
            <li><a href="#education">education</a></li>
            <li><a href="#contact">contact</a></li>
        </ul>"""
nav_links_new = """        <ul class="nav-links">
            <li><a href="mailto:virajpansuriya72@gmail.com" style="border: 1px solid var(--border); padding: 0.4rem 1rem; border-radius: 50px;">Hire me</a></li>
        </ul>"""
html = html.replace(nav_links_old, nav_links_new)

with open('d:/Portfolio/virajpansuriya.github.io/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("HTML structural modifications successful.")
