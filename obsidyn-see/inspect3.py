with open(r'C:\Users\himes\AppData\Roaming\Cursor\User\History\18484ad2\gELY.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()
for i, line in enumerate(lines):
    if "function syncProfileUi()" in line:
        start = i
        for j in range(start, min(len(lines), i + 20)):
            print(f"{j}: {lines[j].rstrip()}")
        break
