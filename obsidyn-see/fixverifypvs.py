import re

with open(r'engine\main.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the start of VERIFY_PVS_PASS block
start_marker = '            if action == "VERIFY_PVS_PASS":'
end_marker = '            if action == "REVEAL_PVS_PASS":'

start_idx = content.find(start_marker)
end_idx = content.find(end_marker)

if start_idx == -1 or end_idx == -1:
    print(f"Could not find markers: start={start_idx}, end={end_idx}")
else:
    new_block = '''            if action == "VERIFY_PVS_PASS":
                carrier_path = payload.get("carrier_image_path")
                try:
                    import hashlib, os, tempfile
                    steg = SteganographyEngine()
                    
                    # Write extracted data to a safe temp dir to avoid path issues
                    tmp_dir = tempfile.gettempdir()
                    tmp_out = os.path.join(tmp_dir, "pvs_extracted.bin")
                    extract_res = steg.extract_data(carrier_path, output_path=tmp_out)
                    
                    if extract_res.get("status") == "SUCCESS":
                        extracted_text = ""
                        if os.path.exists(tmp_out):
                            with open(tmp_out, 'rb') as f:
                                extracted_bytes = f.read()
                            try:
                                extracted_text = extracted_bytes.decode('utf-8')
                            except UnicodeDecodeError:
                                extracted_text = extracted_bytes.decode('latin-1', errors='ignore')
                            extracted_text = extracted_text.replace('\\ufeff', '').strip()
                            try:
                                os.remove(tmp_out)
                            except Exception:
                                pass
                        
                        stored_hash = app.config.get("pvs_pass_hash")
                        extracted_hash = hashlib.sha256(extracted_text.encode('utf-8')).hexdigest()
                        
                        mfa_req = app.config.get("pvs_mfa_required", False)
                        if mfa_req and not payload.get("password_hash"):
                            write_response({"status": "AUTH_FAIL", "action": "VERIFY_PVS_PASS", "data": "Multi-Factor Authentication requires both Carrier Image AND Master Key."})
                            continue
                        
                        if not stored_hash:
                            write_response({"status": "AUTH_FAIL", "action": "VERIFY_PVS_PASS", "data": "No PVS-pass verification text is set. Please configure it in Settings."})
                        elif extracted_hash != stored_hash:
                            log(f"[PVS-PASS] Hash mismatch. Extracted: {len(extracted_text)} chars", level="ERROR")
                            write_response({"status": "AUTH_FAIL", "action": "VERIFY_PVS_PASS", "data": "The hidden text in the image does not match your saved PVS-pass."})
                        else:
                            app.session.pvs_verified = True
                            write_response({
                                "status": "SUCCESS",
                                "action": "VERIFY_PVS_PASS",
                                "data": {"message": "PVS-pass Image Verified"},
                            })
                    else:
                        write_response({"status": "AUTH_FAIL", "action": "VERIFY_PVS_PASS", "data": f"Extraction Failed: {extract_res.get('data', 'Invalid Carrier Image')}"})
                except Exception as e:
                    log(f"[PVS-PASS] Exception: {e}", level="ERROR")
                    write_response({"status": "AUTH_FAIL", "action": "VERIFY_PVS_PASS", "data": f"Error: {e}"})
                continue

'''
    content = content[:start_idx] + new_block + content[end_idx:]
    with open(r'engine\main.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Replaced VERIFY_PVS_PASS block cleanly")
