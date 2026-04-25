with open(r'engine\core\application.py', 'r', encoding='utf-8') as f:
    content = f.read()

import re

start_str = '    def get_app_settings(self):\n        """Get operator-controlled runtime settings."""\n        return {'
end_str = '        }\n\n    def update_app_settings(self, settings):'

if start_str in content and end_str in content:
    start_idx = content.find(start_str)
    end_idx = content.find(end_str)
    
    new_func = '''    def get_app_settings(self):
        """Get operator-controlled runtime settings."""
        return {
            "status": "OK",
            "data": {
                "auto_lock_minutes": self.config.get("auto_lock_minutes", 10),
                "default_security_profile": self.config.get("default_security_profile", "PERSONAL"),
                "privacy_mode": self.config.get("privacy_mode", True),
                "store_full_paths": self.config.get("store_full_paths", False),
                "visual_recovery_enabled": self.config.get("visual_recovery_enabled", True),
                "visual_recovery_min_failed_attempts": self.config.get("visual_recovery_min_failed_attempts", 3),
                "pvs_pass_hash_set": bool(self.config.get("pvs_pass_hash")),
                "pvs_mfa_required": self.config.get("pvs_mfa_required", False),
                "login_binary_enabled": self.config.get("login_binary_enabled", True),
                "reduced_motion": self.config.get("reduced_motion", False),
                "decoy_email_enabled": self.config.get("decoy_email_enabled", False),
                "decoy_email_live": self.config.get("decoy_email_live", self.config.get("decoy_email_enabled", False)),
                "decoy_email_recipient": self.config.get("decoy_email_recipient", "himeshsainichd@gmail.com"),
                "decoy_email_sender": self.config.get("decoy_email_sender", ""),
                "decoy_email_has_secret": bool(self.config.get("decoy_email_app_password", "")),
                "decoy_email_smtp_host": self.config.get("decoy_email_smtp_host", "smtp.gmail.com"),
                "decoy_email_smtp_port": self.config.get("decoy_email_smtp_port", 587),
                "decoy_email_use_tls": self.config.get("decoy_email_use_tls", True),
            },
'''
    
    new_content = content[:start_idx] + new_func + content[end_idx:]
    with open(r'engine\core\application.py', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Replaced!")
else:
    print("Not found")
