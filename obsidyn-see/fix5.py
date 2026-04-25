with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('"AUTH_VISUAL_RECOVERY_BYPASS"', '"VERIFY_PVS_PASS"')

with open(r'ui\src\renderer.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("Replaced AUTH_VISUAL_RECOVERY_BYPASS with VERIFY_PVS_PASS in UI")
