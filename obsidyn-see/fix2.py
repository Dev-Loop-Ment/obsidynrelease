import re

with open(r'engine\main.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the while True loop start
idx = content.find("        while True:")
if idx != -1:
    idx2 = content.find("                pwd_hash = payload.get", idx)
    
    new_part = '''            except json.JSONDecodeError:
                log("[ENGINE] Invalid JSON command", level="ERROR")
                continue

            action = cmd.get("action")
            payload = cmd.get("payload", {})
            vault = app.get_vault_manager()

            if action == "AUTH":
                mfa_req = app.config.get("pvs_mfa_required", False)
                if mfa_req and not getattr(app.session, "pvs_verified", False):
                    write_response(
                        {
                            "status": "AUTH_FAIL",
                            "action": "AUTH",
                            "data": {"message": "Multi-Factor Authentication enabled. Please verify your Carrier Image via 'PVS-pass Bypass' first.", "behavioral": {}},
                        }
                    )
                    continue

'''
    
    # We need to replace from "except json.JSONDecodeError:" down to right before "pwd_hash = payload.get"
    start_replace = content.find("            except json.JSONDecodeError:", idx)
    content = content[:start_replace] + new_part + content[idx2:]
    
    with open(r'engine\main.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Fixed!")
else:
    print("Not found")
