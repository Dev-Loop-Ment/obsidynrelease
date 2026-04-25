with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if 'LOGOUT' in line or 'logout' in line.lower():
        print(f"{i}: {line.rstrip()}")
