import re

with open(r'engine\main.py', 'r', encoding='utf-8') as f:
    content = f.read()

new_start = '''    while True:
        try:
            raw_line = sys.stdin.readline()
            if not raw_line:
                log("[ENGINE] stdin closed, exiting", level="DEBUG")
                break
            
            raw_line = raw_line.strip()
            if not raw_line:
                continue

            try:
                cmd = json.loads(raw_line)
            except json.JSONDecodeError:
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

                pwd_hash = payload.get("password_hash")
                if not pwd_hash:
                    write_response(
                        {
                            "status": "AUTH_FAIL",
                            "action": "AUTH",
                            "data": {"message": "No password provided", "behavioral": {}},
                        }
                    )
                    continue
'''

start_idx = content.find("    while True:\n        try:\n            raw_line = sys.stdin.readline()")
end_idx = content.find('                    continue\n\n                success, message, behavioral = app.authenticate(')

if start_idx != -1 and end_idx != -1:
    content = content[:start_idx] + new_start + content[end_idx:]
    with open(r'engine\main.py', 'w', encoding='utf-8') as f:
        f.write(content)
    print("Fixed accurately!")
else:
    print(f"Could not find bounds: start={start_idx}, end={end_idx}")
