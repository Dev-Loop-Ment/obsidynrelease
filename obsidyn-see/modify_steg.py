import sys
import os

def replace_in_file(file_path, old_text, new_text):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if old_text not in content:
        # Also try with \n
        old_text = old_text.replace('\r\n', '\n')
        if old_text not in content:
            print(f"Error: Could not find old_text in {file_path}")
            return False
        
    content = content.replace(old_text, new_text)
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"Successfully updated {file_path}")
    return True

# UI Renderer modifications
renderer_path = r"d:\SAVES\99perccompleteallcheckprofileremain\OBSOS\obsidyn-see\ui\src\renderer.js"

old_1 = """    $("btn-select-extract-image")?.addEventListener("click", () => selectImage("extract-image"));
    $("btn-select-extract-output")?.addEventListener("click", () => selectSavePath("extract-output-path"));
    $("btn-select-scan-image")?.addEventListener("click", () => selectImage("scan-image"));

    $("btn-execute-hide")?.addEventListener("click", executeHide);
    $("btn-execute-extract")?.addEventListener("click", executeExtract);
    $("btn-execute-scan")?.addEventListener("click", executeScan);"""

new_1 = """    $("btn-select-extract-image")?.addEventListener("click", () => selectImage("extract-image"));
    $("btn-select-extract-output")?.addEventListener("click", () => selectSavePath("extract-output-path"));
    $("btn-select-scan-image")?.addEventListener("click", () => selectImage("scan-image"));
    $("btn-select-sanitize-image")?.addEventListener("click", () => selectImage("sanitize-image"));
    $("btn-select-sanitize-output")?.addEventListener("click", () => selectSavePath("sanitize-output-path"));

    $("btn-execute-hide")?.addEventListener("click", executeHide);
    $("btn-execute-extract")?.addEventListener("click", executeExtract);
    $("btn-execute-scan")?.addEventListener("click", executeScan);
    $("btn-execute-sanitize")?.addEventListener("click", executeSanitize);"""

old_2 = """        const defaultName = inputId.includes("hide")
            ? "hidden_image.png"
            : "extracted_file.bin";"""

new_2 = """        const defaultName = inputId.includes("hide")
            ? "hidden_image.png"
            : (inputId.includes("sanitize") ? "sanitized_image.png" : "extracted_file.bin");"""

old_3 = """function executeScan() {
    const imageFile = $("scan-image")?.dataset.path;
    if (!imageFile) {
        showNotification("Choose an image to inspect.", "error");
        return;
    }
    $("scan-result")?.classList.remove("hidden");
    sendCommand("SCAN_IMAGE", { image_file: imageFile });
}"""

new_3 = """function executeScan() {
    const imageFile = $("scan-image")?.dataset.path;
    if (!imageFile) {
        showNotification("Choose an image to inspect.", "error");
        return;
    }
    $("scan-result")?.classList.remove("hidden");
    sendCommand("SCAN_IMAGE", { image_file: imageFile });
}

function executeSanitize() {
    const imageFile = $("sanitize-image")?.dataset.path;
    const outputPath = $("sanitize-output-path")?.dataset.path || null;

    if (!imageFile) {
        showNotification("Choose an image to sanitize.", "error");
        return;
    }

    startLoadingAnimation("Sanitizing image");
    sendCommand("SANITIZE_IMAGE", {
        image_file: imageFile,
        output_path: outputPath
    });
}"""

old_4 = """        case "EXTRACT_DATA":
            stopLoadingAnimation();
            addActivity(message);
            showNotification(message, "success");
            break;"""

new_4 = """        case "EXTRACT_DATA":
            stopLoadingAnimation();
            addActivity(message);
            showNotification(message, "success");
            break;
        case "SANITIZE_IMAGE":
            stopLoadingAnimation();
            addActivity(message);
            showNotification(message, "success");
            if ($("sanitize-image")) {
                $("sanitize-image").value = "";
                $("sanitize-image").dataset.path = "";
            }
            if ($("sanitize-output-path")) {
                $("sanitize-output-path").value = "";
                $("sanitize-output-path").dataset.path = "";
            }
            break;"""

replace_in_file(renderer_path, old_1, new_1)
replace_in_file(renderer_path, old_2, new_2)
replace_in_file(renderer_path, old_3, new_3)
replace_in_file(renderer_path, old_4, new_4)

# Index modifications
index_path = r"d:\SAVES\99perccompleteallcheckprofileremain\OBSOS\obsidyn-see\ui\src\index.html"

old_5 = """                    <!-- Operation Tabs -->
                    <div class="steg-tabs">
                        <button class="steg-tab active" data-tab="hide">🔒 Hide Data</button>
                        <button class="steg-tab" data-tab="extract">🔓 Extract Data</button>
                        <button class="steg-tab" data-tab="scan">🔍 Scan Image</button>
                    </div>"""

new_5 = """                    <!-- Operation Tabs -->
                    <div class="steg-tabs">
                        <button class="steg-tab active" data-tab="hide">🔒 Hide Data</button>
                        <button class="steg-tab" data-tab="extract">🔓 Extract Data</button>
                        <button class="steg-tab" data-tab="scan">🔍 Scan Image</button>
                        <button class="steg-tab" data-tab="sanitize">🧼 Sanitize</button>
                    </div>"""

old_6 = """                            <div id="scan-result" class="scan-result hidden">
                                <div class="scan-result-header">
                                    <span class="scan-icon">📋</span>
                                    <span class="scan-title">Analysis Result</span>
                                </div>
                                <div id="scan-result-content" class="scan-result-content"></div>
                            </div>
                        </div>
                    </div>"""

new_6 = """                            <div id="scan-result" class="scan-result hidden">
                                <div class="scan-result-header">
                                    <span class="scan-icon">📋</span>
                                    <span class="scan-title">Analysis Result</span>
                                </div>
                                <div id="scan-result-content" class="scan-result-content"></div>
                            </div>
                        </div>
                    </div>

                    <!-- Sanitize Panel -->
                    <div id="steg-sanitize-panel" class="steg-panel">
                        <div class="steg-form">
                            <div class="form-row">
                                <label>🖼️ Image to Sanitize</label>
                                <div class="file-input-group">
                                    <input type="text" id="sanitize-image" placeholder="No image selected" readonly>
                                    <button id="btn-select-sanitize-image" class="btn-sm">Browse</button>
                                </div>
                            </div>

                            <div class="form-row">
                                <label>💾 Save As</label>
                                <div class="file-input-group">
                                    <input type="text" id="sanitize-output-path" placeholder="Auto-generated if empty"
                                        readonly>
                                    <button id="btn-select-sanitize-output" class="btn-sm">Choose...</button>
                                </div>
                            </div>

                            <button id="btn-execute-sanitize" class="btn-primary btn-large">
                                <span>🧼 Strip Hidden Data</span>
                            </button>
                        </div>
                    </div>"""

replace_in_file(index_path, old_5, new_5)
replace_in_file(index_path, old_6, new_6)
