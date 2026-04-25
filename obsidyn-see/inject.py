with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

with open('missing_chunk.js', 'r', encoding='utf-8') as f:
    missing = f.readlines()

out = []
for line in lines:
    if line.startswith("function updateDashboardState()"):
        out.extend(missing)
    out.append(line)

with open(r'ui\src\renderer.js', 'w', encoding='utf-8') as f:
    f.writelines(out)
