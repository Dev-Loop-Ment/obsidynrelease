with open(r'ui\src\renderer.js', 'r', encoding='utf-8') as f:
    lines = f.readlines()
# Show LOGOUT context
for ln in [1815, 1816, 1817, 1818, 1819, 1820, 1821, 1822, 1823, 1824, 1825]:
    print(f"{ln}: {lines[ln].rstrip()}")
print('...')
for ln in [3372, 3373, 3374, 3375, 3376, 3377, 3378, 3379, 3380, 3381, 3382, 3383, 3384, 3385, 3386]:
    print(f"{ln}: {lines[ln].rstrip()}")
