with open(r'C:\Users\himes\AppData\Roaming\Cursor\User\History\18484ad2\gELY.js', 'r', encoding='utf-8') as f:
    old = f.readlines()

for i, line in enumerate(old):
    if line.startswith("function handleRecoveryToggleSync"):
        print(f"handleRecoveryToggleSync at {i}")
