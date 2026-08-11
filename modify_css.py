import re

with open('d:/Portfolio/virajpansuriya.github.io/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update font imports
content = content.replace(
    'https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Playfair+Display:ital,wght@0,400;0,600;0,700;0,800;0,900;1,400;1,700&family=DM+Sans:wght@300;400;500&display=swap',
    'https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Outfit:wght@300;400;500;600;700;800;900&family=Inter:wght@300;400;500;600&display=swap'
)

# 2. Update font families
content = content.replace("'Playfair Display', serif", "'Outfit', sans-serif")
content = content.replace("'DM Sans', sans-serif", "'Inter', sans-serif")

# 3. Modify :root variables
root_css_old = """        :root {
            --bg: #0a0a0f;
            --surface: #111118;
            --surface2: #18181f;
            --border: rgba(255,255,255,0.07);
            --accent: #00e5ff;
            --accent2: #7c3aed;
            --accent3: #f59e0b;
            --text: #e8e8f0;
            --text-dim: #6b6b80;
            --text-mid: #a0a0b8;
            --green: #22c55e;
        }"""
root_css_new = """        :root {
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
content = content.replace(root_css_old, root_css_new)


# 4. Global body background update for mesh gradient
body_css_old = """        body {
            font-family: 'Inter', sans-serif;
            background: var(--bg);
            color: var(--text);
            overflow-x: hidden;
            cursor: none;
        }"""
body_css_new = """        body {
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
content = content.replace(body_css_old, body_css_new)

# 5. Inject Bento Utility Classes right after CUSTOM CURSOR section ends
# Find standard CSS point
insert_point = "        /* CUSTOM CURSOR */"
glass_classes = """        /* GLASSMORPHISM & BENTO UTILITIES */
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
        }
        .glass-card:hover {
            border-color: var(--border-hover);
            transform: translateY(-4px);
            box-shadow: 0 12px 40px rgba(0, 0, 0, 0.2);
        }
        
        /* Inner subtle glow for glass cards */
        .glass-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 1px;
            background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.1), transparent);
            opacity: 0.5;
        }

        .bento-grid {
            display: grid;
            gap: 1.5rem;
        }
        
"""
content = content.replace(insert_point, glass_classes + insert_point)

with open('d:/Portfolio/virajpansuriya.github.io/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Modifications successful.")
