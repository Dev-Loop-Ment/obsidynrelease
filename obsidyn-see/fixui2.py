# -*- coding: utf-8 -*-
with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    content = f.read()

old = 'case "VERIFY_PVS_PASS":\n            showNotification("Carrier Image Verified Successfully", "success");\n            const bypassBtn = document.getElementById("btn-visual-recovery");\n            if (bypassBtn) {\n                bypassBtn.style.background = "rgba(95, 231, 203, 0.2)";\n                bypassBtn.style.color = "#5fe7cb";\n                bypassBtn.innerHTML = \'<span style="margin-right: 8px;">?</span> Image Verified\';\n                bypassBtn.style.pointerEvents = "none";\n            }\n            break;'

new_case = '''case "VERIFY_PVS_PASS": {
            showNotification("PVS-pass Image Verified. Click Establish Session to log in.", "success");
            showLoginStatus("PVS-pass Verified. Now click Establish Session.", "success");
            const bypassBtn2 = document.getElementById("btn-visual-recovery") || document.querySelector(".btn-pvs-bypass");
            if (bypassBtn2) {
                bypassBtn2.style.background = "rgba(95, 231, 203, 0.25)";
                bypassBtn2.style.border = "1.5px solid #5fe7cb";
                bypassBtn2.style.color = "#5fe7cb";
                bypassBtn2.innerHTML = "&#10003; PVS-pass Verified";
                bypassBtn2.disabled = true;
            }
            state.pvsVerified = true;
            break;
        }'''

if old in content:
    content = content.replace(old, new_case)
    print("Replaced!")
else:
    print("Not found, searching...")
    idx = content.find('case "VERIFY_PVS_PASS":')
    if idx != -1:
        print(repr(content[idx:idx+400]))
    else:
        print("VERIFY_PVS_PASS case not found at all!")

with open(r'ui\src\renderer.js', 'w', encoding='utf-8') as f:
    f.write(content)