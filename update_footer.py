import os
import re

new_footer_en = """
<footer class="bg-[#2a0808] text-[#f4ddb2] w-full pt-16 pb-8 mt-auto relative overflow-hidden border-t-4 border-primary">
<div class="absolute inset-0 opacity-10 bg-[url('data:image/svg+xml,%3Csvg width=\\'60\\' height=\\'60\\' viewBox=\\'0 0 60 60\\' xmlns=\\'http://www.w3.org/2000/svg\\'%3E%3Cg fill=\\'none\\' fill-rule=\\'evenodd\\'%3E%3Cg fill=\\'%23f4ddb2\\' fill-opacity=\\'1\\'%3E%3Cpath d=\\'M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z\\'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E')]"></div>
<div class="max-w-7xl mx-auto px-6 lg:px-8 relative z-10">
    <div class="grid grid-cols-1 md:grid-cols-4 gap-12 mb-12">
        <div class="md:col-span-2">
            <h3 class="text-3xl font-black text-white uppercase italic tracking-tight font-['Epilogue'] mb-4">Batam Wood-Fired</h3>
            <p class="text-[#dac49b] font-body-md text-body-md max-w-md leading-relaxed mb-6">Experience the true taste of artisanal pizza, hand-stretched and baked at 800°F in our traditional wood-fired oven.</p>
            <div class="flex gap-4">
                <a href="#" class="w-10 h-10 rounded-full bg-[#410003] text-white flex items-center justify-center hover:bg-primary transition-colors duration-300"><span class="material-symbols-outlined text-[20px]">local_fire_department</span></a>
                <a href="#" class="w-10 h-10 rounded-full bg-[#410003] text-white flex items-center justify-center hover:bg-primary transition-colors duration-300"><span class="material-symbols-outlined text-[20px]">restaurant</span></a>
                <a href="#" class="w-10 h-10 rounded-full bg-[#410003] text-white flex items-center justify-center hover:bg-primary transition-colors duration-300"><span class="material-symbols-outlined text-[20px]">location_on</span></a>
            </div>
        </div>
        <div>
            <h4 class="text-white font-h3 text-[18px] mb-6 border-b border-[#410003] pb-2 inline-block">Explore</h4>
            <ul class="space-y-3 font-body-md text-body-md">
                <li><a href="../homepage_batam_wood_fired_pizza/code.html" class="hover:text-white transition-colors flex items-center gap-2 group"><span class="material-symbols-outlined text-[16px] text-primary group-hover:translate-x-1 transition-transform">arrow_right</span> Home</a></li>
                <li><a href="../menu_batam_wood_fired_pizza/code.html" class="hover:text-white transition-colors flex items-center gap-2 group"><span class="material-symbols-outlined text-[16px] text-primary group-hover:translate-x-1 transition-transform">arrow_right</span> Menu</a></li>
                <li><a href="../pizza_builder_create_your_own/code.html" class="hover:text-white transition-colors flex items-center gap-2 group"><span class="material-symbols-outlined text-[16px] text-primary group-hover:translate-x-1 transition-transform">arrow_right</span> Pizza Builder</a></li>
                <li><a href="../track_your_pizza_batam_wood_fired_pizza/code.html" class="hover:text-white transition-colors flex items-center gap-2 group"><span class="material-symbols-outlined text-[16px] text-primary group-hover:translate-x-1 transition-transform">arrow_right</span> Track Order</a></li>
            </ul>
        </div>
        <div>
            <h4 class="text-white font-h3 text-[18px] mb-6 border-b border-[#410003] pb-2 inline-block">Contact</h4>
            <ul class="space-y-4 font-body-md text-body-md text-[#dac49b]">
                <li class="flex items-start gap-3"><span class="material-symbols-outlined text-primary mt-0.5 text-[20px]">map</span> <span>Jl. Engku Putri No.1<br>Batam Centre, Batam</span></li>
                <li class="flex items-center gap-3"><span class="material-symbols-outlined text-primary text-[20px]">call</span> <span>+62 812-3456-7890</span></li>
                <li class="flex items-center gap-3"><span class="material-symbols-outlined text-primary text-[20px]">schedule</span> <span>Daily: 11:00 AM - 10:00 PM</span></li>
            </ul>
        </div>
    </div>
    <div class="pt-8 border-t border-[#410003] flex flex-col md:flex-row justify-between items-center gap-4 font-body-md text-[14px] text-[#dac49b]">
        <p>© 2024 Batam Wood-Fired Pizza. Handcrafted in Indonesia.</p>
        <div class="flex gap-6">
            <a href="#" class="hover:text-white transition-colors">Privacy Policy</a>
            <a href="#" class="hover:text-white transition-colors">Terms of Service</a>
        </div>
    </div>
</div>
</footer>
"""

new_footer_id = """
<footer class="bg-[#2a0808] text-[#f4ddb2] w-full pt-16 pb-8 mt-auto relative overflow-hidden border-t-4 border-primary">
<div class="absolute inset-0 opacity-10 bg-[url('data:image/svg+xml,%3Csvg width=\\'60\\' height=\\'60\\' viewBox=\\'0 0 60 60\\' xmlns=\\'http://www.w3.org/2000/svg\\'%3E%3Cg fill=\\'none\\' fill-rule=\\'evenodd\\'%3E%3Cg fill=\\'%23f4ddb2\\' fill-opacity=\\'1\\'%3E%3Cpath d=\\'M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z\\'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E')]"></div>
<div class="max-w-7xl mx-auto px-6 lg:px-8 relative z-10">
    <div class="grid grid-cols-1 md:grid-cols-4 gap-12 mb-12">
        <div class="md:col-span-2">
            <h3 class="text-3xl font-black text-white uppercase italic tracking-tight font-['Epilogue'] mb-4">Batam Wood-Fired</h3>
            <p class="text-[#dac49b] font-body-md text-body-md max-w-md leading-relaxed mb-6">Rasakan cita rasa sejati pizza artisan, direntangkan dengan tangan dan dipanggang pada suhu 400°C di oven kayu tradisional kami.</p>
            <div class="flex gap-4">
                <a href="#" class="w-10 h-10 rounded-full bg-[#410003] text-white flex items-center justify-center hover:bg-primary transition-colors duration-300"><span class="material-symbols-outlined text-[20px]">local_fire_department</span></a>
                <a href="#" class="w-10 h-10 rounded-full bg-[#410003] text-white flex items-center justify-center hover:bg-primary transition-colors duration-300"><span class="material-symbols-outlined text-[20px]">restaurant</span></a>
                <a href="#" class="w-10 h-10 rounded-full bg-[#410003] text-white flex items-center justify-center hover:bg-primary transition-colors duration-300"><span class="material-symbols-outlined text-[20px]">location_on</span></a>
            </div>
        </div>
        <div>
            <h4 class="text-white font-h3 text-[18px] mb-6 border-b border-[#410003] pb-2 inline-block">Jelajahi</h4>
            <ul class="space-y-3 font-body-md text-body-md">
                <li><a href="../homepage_batam_wood_fired_pizza/code_id.html" class="hover:text-white transition-colors flex items-center gap-2 group"><span class="material-symbols-outlined text-[16px] text-primary group-hover:translate-x-1 transition-transform">arrow_right</span> Beranda</a></li>
                <li><a href="../menu_batam_wood_fired_pizza/code_id.html" class="hover:text-white transition-colors flex items-center gap-2 group"><span class="material-symbols-outlined text-[16px] text-primary group-hover:translate-x-1 transition-transform">arrow_right</span> Menu</a></li>
                <li><a href="../pizza_builder_create_your_own/code_id.html" class="hover:text-white transition-colors flex items-center gap-2 group"><span class="material-symbols-outlined text-[16px] text-primary group-hover:translate-x-1 transition-transform">arrow_right</span> Buat Pizza</a></li>
                <li><a href="../track_your_pizza_batam_wood_fired_pizza/code_id.html" class="hover:text-white transition-colors flex items-center gap-2 group"><span class="material-symbols-outlined text-[16px] text-primary group-hover:translate-x-1 transition-transform">arrow_right</span> Lacak Pesanan</a></li>
            </ul>
        </div>
        <div>
            <h4 class="text-white font-h3 text-[18px] mb-6 border-b border-[#410003] pb-2 inline-block">Kontak</h4>
            <ul class="space-y-4 font-body-md text-body-md text-[#dac49b]">
                <li class="flex items-start gap-3"><span class="material-symbols-outlined text-primary mt-0.5 text-[20px]">map</span> <span>Jl. Engku Putri No.1<br>Batam Centre, Batam</span></li>
                <li class="flex items-center gap-3"><span class="material-symbols-outlined text-primary text-[20px]">call</span> <span>+62 812-3456-7890</span></li>
                <li class="flex items-center gap-3"><span class="material-symbols-outlined text-primary text-[20px]">schedule</span> <span>Setiap Hari: 11:00 - 22:00</span></li>
            </ul>
        </div>
    </div>
    <div class="pt-8 border-t border-[#410003] flex flex-col md:flex-row justify-between items-center gap-4 font-body-md text-[14px] text-[#dac49b]">
        <p>© 2024 Batam Wood-Fired Pizza. Dibuat di Indonesia.</p>
        <div class="flex gap-6">
            <a href="#" class="hover:text-white transition-colors">Kebijakan Privasi</a>
            <a href="#" class="hover:text-white transition-colors">Syarat dan Ketentuan</a>
        </div>
    </div>
</div>
</footer>
"""

def update_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # Replace footer
    # Find <footer ...> ... </footer>
    footer_pattern = re.compile(r'<footer.*?</footer>', re.DOTALL)
    
    is_id = 'code_id.html' in filepath
    footer_to_use = new_footer_id if is_id else new_footer_en
    
    if footer_pattern.search(content):
        content = footer_pattern.sub(footer_to_use, content)
    
    # Also add mobile menu to track_your_pizza if it doesn't have it
    if 'track_your_pizza' in filepath and 'mobile-menu' not in content:
        # add mobile menu button and dropdown
        # look for <button class="text-zinc-600 ... shopping_cart ... </button>
        cart_btn_pattern = re.compile(r'(<button[^>]*>\s*<span class="material-symbols-outlined">shopping_cart</span>\s*</button>)', re.DOTALL)
        
        hamburger_html = """
<button aria-label="Menu" class="md:hidden text-zinc-600 dark:text-zinc-400 hover:text-red-600 dark:hover:text-red-400 p-2 hover:bg-stone-100 dark:hover:bg-zinc-900 rounded-lg transition-all" onclick="document.getElementById('mobile-menu').classList.toggle('hidden'); document.getElementById('mobile-menu').classList.toggle('flex');">
<span class="material-symbols-outlined">menu</span>
</button>
"""
        
        mobile_menu_en = """
</div>
</div>
<!-- Mobile Menu Dropdown -->
<div id="mobile-menu" class="hidden md:hidden absolute top-full left-0 w-full bg-stone-50 dark:bg-zinc-950 border-b border-stone-200 dark:border-zinc-800 shadow-lg flex-col p-4 gap-4 z-50">
<a class="text-zinc-600 dark:text-zinc-400 font-medium hover:text-red-600 dark:hover:text-red-400 hover:bg-stone-100 dark:hover:bg-zinc-900 rounded-lg transition-all px-4 py-3" href="../homepage_batam_wood_fired_pizza/code.html">Home</a>
<a class="text-zinc-600 dark:text-zinc-400 font-medium hover:text-red-600 dark:hover:text-red-400 hover:bg-stone-100 dark:hover:bg-zinc-900 rounded-lg transition-all px-4 py-3" href="../menu_batam_wood_fired_pizza/code.html">Menu</a>
<a class="text-zinc-600 dark:text-zinc-400 font-medium hover:text-red-600 dark:hover:text-red-400 hover:bg-stone-100 dark:hover:bg-zinc-900 rounded-lg transition-all px-4 py-3" href="../pizza_builder_create_your_own/code.html">Pizza Builder</a>
<a class="text-red-700 dark:text-red-500 font-bold hover:bg-stone-100 dark:hover:bg-zinc-900 rounded-lg transition-all px-4 py-3" href="../track_your_pizza_batam_wood_fired_pizza/code.html">Track Order</a>
</div>
</header>
"""
        mobile_menu_id = """
</div>
</div>
<!-- Mobile Menu Dropdown -->
<div id="mobile-menu" class="hidden md:hidden absolute top-full left-0 w-full bg-stone-50 dark:bg-zinc-950 border-b border-stone-200 dark:border-zinc-800 shadow-lg flex-col p-4 gap-4 z-50">
<a class="text-zinc-600 dark:text-zinc-400 font-medium hover:text-red-600 dark:hover:text-red-400 hover:bg-stone-100 dark:hover:bg-zinc-900 rounded-lg transition-all px-4 py-3" href="../homepage_batam_wood_fired_pizza/code_id.html">Beranda</a>
<a class="text-zinc-600 dark:text-zinc-400 font-medium hover:text-red-600 dark:hover:text-red-400 hover:bg-stone-100 dark:hover:bg-zinc-900 rounded-lg transition-all px-4 py-3" href="../menu_batam_wood_fired_pizza/code_id.html">Menu</a>
<a class="text-zinc-600 dark:text-zinc-400 font-medium hover:text-red-600 dark:hover:text-red-400 hover:bg-stone-100 dark:hover:bg-zinc-900 rounded-lg transition-all px-4 py-3" href="../pizza_builder_create_your_own/code_id.html">Buat Pizza</a>
<a class="text-red-700 dark:text-red-500 font-bold hover:bg-stone-100 dark:hover:bg-zinc-900 rounded-lg transition-all px-4 py-3" href="../track_your_pizza_batam_wood_fired_pizza/code_id.html">Lacak Pesanan</a>
</div>
</header>
"""
        menu_html = mobile_menu_id if is_id else mobile_menu_en
        
        # Replace cart button to include hamburger
        content = cart_btn_pattern.sub(r'\1' + hamburger_html, content)
        
        # Replace </div>\s*</div>\s*</header> with menu_html
        content = re.sub(r'</div>\s*</div>\s*</header>', menu_html, content)
        
    with open(filepath, 'w') as f:
        f.write(content)

for root, dirs, files in os.walk('.'):
    for f in files:
        if f.endswith('.html'):
            update_file(os.path.join(root, f))
