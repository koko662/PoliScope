import re
import sys
sys.stdout.reconfigure(encoding='utf-8')

with open('Poliscope_dashboard.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

missing = [
    'brief-t', 'c-fc', 'c-grsk', 'cp-add', 'ex-badges',
    'gleg', 'gspi', 'gticks', 'gtip', 'msum', 'pr2', 'rk', 'sh', 'skp'
]

print("=== CONTEXT OF MISSING IDS IN Poliscope_dashboard.html ===")
for mid in missing:
    print(f"\n==========================================")
    print(f"--- ID: {mid} ---")
    print(f"==========================================")
    for i, line in enumerate(lines):
        if re.search(r'id=["\']?' + re.escape(mid) + r'["\']?', line) or re.search(r'["\']#' + re.escape(mid) + r'["\']', line) or re.search(r'\b' + re.escape(mid) + r'\b', line):
            start = max(0, i - 2)
            end = min(len(lines), i + 3)
            print(f"Line {i+1}:")
            for j in range(start, end):
                prefix = ">> " if j == i else "   "
                print(f"{prefix}{j+1}: {lines[j].strip()}")
            print("-" * 30)


