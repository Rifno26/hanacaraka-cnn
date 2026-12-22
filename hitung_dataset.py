import os

root = 'dataset'
total = 0
for kelas in sorted(k for k in os.listdir(root) if os.path.isdir(os.path.join(root, k))):
    n = len(os.listdir(os.path.join(root, kelas)))
    total += n
    print(kelas, n)
print('Total', total)