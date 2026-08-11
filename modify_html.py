import re

with open('d:/Portfolio/virajpansuriya.github.io/index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# CSS Updates

# 1. Update about grid CSS
html = html.replace('.about-grid {\n            display: grid;\n            grid-template-columns: 1fr 1fr;\n            gap: 4rem;\n            align-items: center;\n        }',
                    '.about-grid {\n            display: grid;\n            grid-template-columns: 1.5fr 1fr;\n            gap: 2rem;\n            align-items: stretch;\n        }')

# 2. Update skills container CSS
html = html.replace('.skills-container {\n            display: grid;\n            grid-template-columns: repeat(3, 1fr);\n            gap: 1.5rem;\n        }',
                    '.skills-container {\n            display: grid;\n            grid-template-columns: repeat(3, 1fr);\n            gap: 1.5rem;\n        }')

# 3. Update Contact grid CSS
html = html.replace('.contact-grid {\n            display: grid;\n            grid-template-columns: 1fr 1fr;\n            gap: 4rem;\n            align-items: start;\n        }',
                    '.contact-grid {\n            display: grid;\n            grid-template-columns: 1fr 1fr;\n            gap: 2rem;\n            align-items: stretch;\n        }')


# HTML Updates

# Hero updates
html = html.replace('<a href="#contact" class="btn-primary"><span>Get in touch</span></a>', 
                    '<a href="#contact" class="btn-primary glass-card" style="padding: 0.85rem 2rem; border-radius: 50px;"><span>Get in touch</span></a>')
html = html.replace('<a href="#experience" class="btn-outline">View work</a>',
                    '<a href="#experience" class="btn-outline glass-card" style="padding: 0.85rem 2rem; border-radius: 50px; backdrop-filter: none; background: transparent;">View work</a>')

# About section
about_old = """        <div class="about-grid">
            <div class="about-text reveal">"""
about_new = """        <div class="about-grid">
            <div class="about-text glass-card reveal">"""
html = html.replace(about_old, about_new)

about_card_old = """            <div class="about-card reveal">"""
about_card_new = """            <div class="about-card glass-card reveal" style="display: flex; flex-direction: column; justify-content: center;">"""
html = html.replace(about_card_old, about_card_new)

# Skills section
html = html.replace('<div class="skills-container">', '<div class="skills-container bento-grid">')
html = html.replace('<div class="skill-card reveal">', '<div class="skill-card glass-card reveal">')

# Experience section
exp_old = '<div class="exp-item reveal" id="exp1">'
exp_new = '<div class="exp-item glass-card reveal" id="exp1" style="padding: 0;">'
html = html.replace(exp_old, exp_new)

# Make project tags look better against glass
html = html.replace('background: var(--surface2);', 'background: rgba(255, 255, 255, 0.05);')

# Education section
html = html.replace('<div class="edu-card reveal">', '<div class="edu-card glass-card reveal">')

# Contact section
contact_old = """                <div class="contact-intro reveal">
                    <h3>Let's work<br>together.</h3>"""
contact_new = """                <div class="contact-intro glass-card reveal" style="display: flex; flex-direction: column; justify-content: center;">
                    <h3>Let's work<br>together.</h3>"""
html = html.replace(contact_old, contact_new)

link_items_old = '<a href="mailto:virajpansuriya72@gmail.com" class="contact-link-item">'
link_items_new = '<a href="mailto:virajpansuriya72@gmail.com" class="contact-link-item glass-card" style="padding: 1.2rem 1.5rem; transition: all 0.3s; transform: none; box-shadow: none;">'
html = html.replace(link_items_old, link_items_new)

link_items_old2 = '<a href="tel:+918401428606" class="contact-link-item">'
link_items_new2 = '<a href="tel:+918401428606" class="contact-link-item glass-card" style="padding: 1.2rem 1.5rem; transition: all 0.3s; transform: none; box-shadow: none;">'
html = html.replace(link_items_old2, link_items_new2)

link_items_old3 = '<div class="contact-link-item" style="cursor: default;">'
link_items_new3 = '<div class="contact-link-item glass-card" style="cursor: default; padding: 1.2rem 1.5rem; transform: none; box-shadow: none;">'
html = html.replace(link_items_old3, link_items_new3)


# Remove redundant background/borders in CSS for classes since we use glass-card
redundant_css = [
    "background: var(--surface);\n            border: 1px solid var(--border);\n            border-radius: 8px;\n            padding: 2rem;",
    "background: var(--bg);\n            border: 1px solid var(--border);\n            border-radius: 8px;\n            padding: 2rem;",
    "background: var(--surface);\n            border: 1px solid var(--border);\n            border-radius: 8px;",
    "background: var(--bg);\n            border: 1px solid var(--border);\n            border-radius: 6px;"
]

for old_css in redundant_css:
    html = html.replace(old_css, "")

# Fix media queries
mq_old = """        @media (max-width: 900px) {
            .about-grid, .contact-grid { grid-template-columns: 1fr; gap: 2rem; }"""
mq_new = """        @media (max-width: 900px) {
            .about-grid, .contact-grid { grid-template-columns: 1fr; gap: 1rem; }"""
html = html.replace(mq_old, mq_new)

with open('d:/Portfolio/virajpansuriya.github.io/index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("HTML structural modifications successful.")
