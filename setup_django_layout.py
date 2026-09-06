from pathlib import Path
import shutil
import re

root = Path(r"c:\Users\Admin\Desktop\my company")
templates_dir = root / 'templates'
static_dir = root / 'static'
templates_dir.mkdir(exist_ok=True)
static_dir.mkdir(exist_ok=True)

# Move HTML pages into templates
for html_file in sorted(root.glob('*.html')):
    target = templates_dir / html_file.name
    if html_file != target:
        if target.exists():
            target.unlink()
        shutil.move(str(html_file), str(target))

# Copy CSS and JS to static
for name in ['style.css', 'script.js']:
    src = root / name
    if src.exists():
        shutil.copy2(src, static_dir / name)

# Copy image/media assets to static
for path in root.iterdir():
    if path.is_file() and path.suffix.lower() in {'.png', '.jpg', '.jpeg', '.svg', '.gif', '.webp', '.ico'}:
        dest = static_dir / path.name
        if not dest.exists():
            shutil.copy2(path, dest)

# Update template references for Django
page_names = ['index', 'about', 'services', 'product', 'our-work', 'case-studies', 'blog', 'careers', 'faq', 'contact']
for template_path in sorted(templates_dir.glob('*.html')):
    text = template_path.read_text(encoding='utf-8')
    if '{% load static %}' not in text:
        text = '{% load static %}\n' + text

    text = text.replace('href="style.css"', 'href="{% static \'style.css\' %}"')
    text = text.replace('href="script.js"', 'href="{% static \'script.js\' %}"')

    for name in page_names:
        text = text.replace(f'href="{name}.html"', f'href="{{% url \'{name}\' %}}"')

    # Replace common local image/assets if present
    for asset in ['image.png', 'hero_office.svg', 'hero_office.jpg', 'hero_office_pana.png', 'team.png', 'team_photo.jpg', 'abina_bhusal.jpg', 'binod_sharma.png', 'krishna_bhandari.jpg', 'rahul_pal.jpg', 'ranjeet_khatri.jpg', 'image-removebg-preview.png']:
        text = text.replace(f'src="{asset}"', f'src="{{% static \'{asset}\' %}}"')
        text = text.replace(f'href="{asset}"', f'href="{{% static \'{asset}\' %}}"')

    template_path.write_text(text, encoding='utf-8')

print('templates moved and URLs updated')
