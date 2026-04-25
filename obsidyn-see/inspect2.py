with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if "function updateDashboardState()" in line:
        start = max(0, i - 10)
        for j in range(start, min(len(lines), i + 10)):
            print(f"{j}: {lines[j].rstrip()}")
        break
