with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_case = '''        case "VERIFY_PVS_PASS":
            showNotification("Carrier Image Verified Successfully", "success");
            const bypassBtn = document.getElementById("btn-visual-recovery");
            if (bypassBtn) {
                bypassBtn.style.background = "rgba(95, 231, 203, 0.2)";
                bypassBtn.style.color = "#5fe7cb";
                bypassBtn.innerHTML = '<span style="margin-right: 8px;">?</span> Image Verified';
                bypassBtn.style.pointerEvents = "none";
            }
            break;
'''

for i, line in enumerate(lines):
    if "case \"HIDE_DATA\":" in line:
        start_replace = i
        lines.insert(i, new_case)
        break

with open(r'ui\src\renderer.js', 'w', encoding='utf-8') as f:
    f.writelines(lines)
print("Added VERIFY_PVS_PASS to routeSuccessPayload")
