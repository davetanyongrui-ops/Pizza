import os
import re

def process_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # If already has mobile menu, skip
    if 'id="mobile-menu"' in content:
        print(f"Skipping {filepath}, already has mobile menu.")
        return

    # Extract the <nav> inner content
    nav_match = re.search(r'<nav class="hidden md:flex gap-8 items-center">(.*?)</nav>', content, re.DOTALL)
    if not nav_match:
        print(f"Warning: No <nav> found in {filepath}")
        return
    nav_inner = nav_match.group(1)
    
    # We want the mobile links to be stacked.
    # Replace some classes for mobile:
    # Instead of doing that, we can just style the mobile menu to make them block.
    # The links already have hover effects. We'll wrap them in flex-col.
    mobile_links = nav_inner
    mobile_links = mobile_links.replace('px-3', 'px-4').replace('py-2', 'py-3')
    mobile_links = mobile_links.replace('px-2', 'px-4').replace('pt-1', 'py-3').replace('pb-1', '')

    mobile_menu_html = f"""
<!-- Mobile Menu Dropdown -->
<div id="mobile-menu" class="hidden md:hidden absolute top-full left-0 w-full bg-stone-50 dark:bg-zinc-950 border-b border-stone-200 dark:border-zinc-800 shadow-lg flex-col p-4 gap-2 z-50">
{mobile_links}
</div>
"""

    # Add the hamburger button to the gap-4 div
    # Find the gap-4 div inside header
    header_match = re.search(r'<header.*?</header>', content, re.DOTALL)
    if not header_match:
        print(f"Warning: No <header> found in {filepath}")
        return
    header_content = header_match.group(0)

    # Insert hamburger button inside the <div class="flex items-center gap-4 ...">
    # We look for <div class="flex items-center gap-4[^"]*">
    gap4_match = re.search(r'(<div class="flex items-center gap-4[^"]*">.*?)(</div>\s*</div>)', header_content, re.DOTALL)
    
    if not gap4_match:
        # Maybe the classes are different
        gap4_match = re.search(r'(<div class="flex items-center gap-4[^"]*">.*?)(</div>\s*</div>)', header_content, re.DOTALL)

    if not gap4_match:
        print(f"Warning: Could not find gap-4 div in {filepath}")
        return

    hamburger_html = """
<button aria-label="Menu" class="md:hidden hover:bg-stone-100 dark:hover:bg-zinc-900 rounded-full p-2 transition-all flex items-center justify-center text-zinc-600 dark:text-zinc-400" onclick="document.getElementById('mobile-menu').classList.toggle('hidden'); document.getElementById('mobile-menu').classList.toggle('flex');">
<span class="material-symbols-outlined">menu</span>
</button>
"""
    # Wait, the gap4 match group 1 contains the opening tag and inner elements
    # But let's just insert it before the closing </div> of that container
    # Better to find the specific closing div.
    # Actually, a simpler way is to replace `</header>` with the mobile menu and `</header>`,
    # and insert the hamburger button.
    
    new_header_content = header_content
    # Insert hamburger button before the last </div> of the gap-4 container.
    # To do this safely, let's find the shopping_cart button and insert the hamburger right after it.
    cart_btn_match = re.search(r'(<button[^>]*shopping_cart.*?</button>)', new_header_content, re.DOTALL)
    if cart_btn_match:
        new_header_content = new_header_content.replace(cart_btn_match.group(1), cart_btn_match.group(1) + hamburger_html)
    else:
        print(f"Warning: Could not find shopping_cart button in {filepath}")
        return

    # Insert mobile menu before </header>
    new_header_content = new_header_content.replace('</header>', mobile_menu_html + '</header>')

    new_content = content.replace(header_content, new_header_content)

    with open(filepath, 'w') as f:
        f.write(new_content)
    print(f"Successfully added mobile menu to {filepath}")

for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            process_file(filepath)
