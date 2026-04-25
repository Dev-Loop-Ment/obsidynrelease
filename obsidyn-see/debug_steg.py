import sys
import hashlib
sys.path.append('engine')
from steganography.steganography_engine import SteganographyEngine

steg = SteganographyEngine()
res = steg.extract_data('D:\DEMOooooooooooooooooooooooooooo\Pass\bmw_hidden.png')
print('Res:', res)

if res.get('status') == 'SUCCESS':
    out_path = res.get('output_path')
    with open(out_path, 'rb') as f:
        bts = f.read()
    print('Raw bytes:', bts)
    text = bts.decode('utf-8', errors='ignore').strip()
    print('Text:', text)
    print('Hash:', hashlib.sha256(text.encode('utf-8')).hexdigest())
