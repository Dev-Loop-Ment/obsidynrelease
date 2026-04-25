with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if "function routeSuccessPayload(" in line:
        for j in range(i, min(len(lines), i + 35)):
            print(f"{j}: {lines[j].rstrip()}")
        break
