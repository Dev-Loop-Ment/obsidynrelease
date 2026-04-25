with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the VERIFY_PVS_PASS case in routeSuccessPayload
for i, line in enumerate(lines):
    if 'case "VERIFY_PVS_PASS":' in line:
        for j in range(i, min(len(lines), i+15)):
            print(f"{j}: {lines[j].rstrip()}")
        break
