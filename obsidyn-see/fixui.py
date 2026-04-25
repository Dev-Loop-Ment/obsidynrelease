with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix: update the VERIFY_PVS_PASS success case
old = '''        case "VERIFY_PVS_PASS":
            showNotification("Carrier Image Verified Successfully", "success");
            const bypassBtn = document.getElementById("btn-visual-recovery");
            if (bypassBtn) {
                bypassBtn.style.background = "rgba(95, 231, 203, 0.2)";
                bypassBtn.style.color = "#5fe7cb";
                bypassBtn.innerHTML = '<span style="margin-right: 8px;">?</span> Image Verified';
                bypassBtn.style.pointerEvents = "none";
            }
            break;'''

new = '''        case "VERIFY_PVS_PASS": {
            showNotification("? Carrier Image Verified — now click Establish Session", "success");
            showLoginStatus("? PVS-pass Image Verified. Click 'Establish Session' to continue.", "success");
            const bypassBtn2 = document.getElementById("btn-visual-recovery") || document.querySelector(".btn-pvs-bypass");
            if (bypassBtn2) {
                bypassBtn2.style.background = "rgba(95, 231, 203, 0.25)";
                bypassBtn2.style.border = "1.5px solid #5fe7cb";
                bypassBtn2.style.color = "#5fe7cb";
                bypassBtn2.innerHTML = '<span style="margin-right: 8px;">&#10003;</span> PVS-pass Verified';
                bypassBtn2.disabled = true;
            }
            state.pvsVerified = true;
            break;
        }'''

content = content.replace(old, new)
with open(r'ui\src\renderer.js', 'w', encoding='utf-8') as f:
    f.write(content)
print("Done")
