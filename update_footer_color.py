import os
import re

def update_footer_colors(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # Find the footer
    footer_pattern = re.compile(r'(<footer.*?>)(.*?)(</footer>)', re.DOTALL)
    
    def replace_colors(match):
        footer_tag = match.group(1)
        footer_content = match.group(2)
        footer_close = match.group(3)
        
        # Replace text-[#f4ddb2] with text-white
        footer_tag = footer_tag.replace('text-[#f4ddb2]', 'text-white')
        footer_content = footer_content.replace('text-[#dac49b]', 'text-white/90')
        footer_content = footer_content.replace('text-[#f4ddb2]', 'text-white')
        # Ensure 'text-white' is used where previously there were hover states that transition to white, though they might now be redundant.
        
        return footer_tag + footer_content + footer_close

    new_content = footer_pattern.sub(replace_colors, content)
    
    if new_content != content:
        with open(filepath, 'w') as f:
            f.write(new_content)
        print(f"Updated {filepath}")

for root, dirs, files in os.walk('.'):
    for f in files:
        if f.endswith('.html'):
            update_footer_colors(os.path.join(root, f))
