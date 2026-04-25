with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if "switch (payload.status)" in line or "switch (payload.action)" in line:
        for j in range(i, min(len(lines), i + 35)):
            print(f"{j}: {lines[j].rstrip()}")
        break
