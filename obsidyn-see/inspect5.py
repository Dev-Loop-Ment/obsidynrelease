with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if "function updateDashboardState()" in line:
        start = max(0, i - 15)
        for j in range(start, i):
            print(f"{j}: {lines[j].rstrip()}")
        break
