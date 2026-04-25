with open(r'C:\Users\himes\AppData\Roaming\Cursor\User\History\18484ad2\gELY.js', 'r', encoding='utf-8') as f:
    old = f.readlines()

out = []
recording = False
for line in old:
    if line.startswith("function renderSecurityPolicy("):
        recording = True
    
    if recording:
        out.append(line)
        
    if recording and line.startswith("function updateDashboardState("):
        # We went too far. Let's backtrack to find the end of syncProfileUi
        break

# The last function was syncProfileUi. It ends right before updateDashboardState.
with open("missing_chunk.js", "w", encoding='utf-8') as f:
    f.writelines(out[:-1])
