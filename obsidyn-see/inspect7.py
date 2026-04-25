with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if "function performVisualRecovery(" in line or "const performVisualRecovery =" in line:
        start = i
        for j in range(start, min(len(lines), i + 40)):
            print(f"{j}: {lines[j].rstrip()}")
        break
