import os
import re

def replace_in_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # Replace variations
    new_content = content.replace("Batam Wood-Fired Pizza", "Pizza Go")
    new_content = new_content.replace("Batam Wood-Fired", "Pizza Go")
    new_content = new_content.replace("batam wood-fired", "pizza go")
    new_content = new_content.replace("Batam Wood-fired", "Pizza Go")
    
    if new_content != content:
        with open(filepath, 'w') as f:
            f.write(new_content)
        print(f"Updated {filepath}")

for root, dirs, files in os.walk('.'):
    for f in files:
        if f.endswith('.html'):
            replace_in_file(os.path.join(root, f))
