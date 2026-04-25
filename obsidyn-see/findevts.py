with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if 'function bindCoreEvents' in line:
        print(f"bindCoreEvents at line {i+1}")
        break
for i, line in enumerate(lines):
    if 'document.addEventListener("DOMContentLoaded"' in line:
        print(f"DOMContentLoaded at line {i+1}")
