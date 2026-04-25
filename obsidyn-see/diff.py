import difflib

with open(r'C:\Users\himes\AppData\Roaming\Cursor\User\History\18484ad2\gELY.js', 'r', encoding='utf-8') as f:
    old = f.readlines()
with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    new = f.readlines()

missing = []
for line in old:
    if line.strip() and "function " in line and line not in new:
        missing.append(line.strip())

print('\n'.join(missing))
