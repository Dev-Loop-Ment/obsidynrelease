with open(r'ui\src\index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if 'layout' in line.lower() or 'toolbar' in line.lower() or 'header' in line.lower() or 'nav' in line.lower():
        print(f"{i+1}: {line.rstrip()}")
