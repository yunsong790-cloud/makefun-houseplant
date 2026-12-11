import os

# entry for make.fun, revision 3
ENTRY = open(os.path.join(os.path.dirname(__file__), 'entry.txt'), encoding='utf-8').read().rstrip('\n')

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
