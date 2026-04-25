with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for ln in range(1819, 1845):
    print(f"{ln}: {lines[ln].rstrip()}")
