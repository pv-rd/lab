import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

def load_data(path):
    x, y = [], []
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.replace('\t', ' ').split(',')
            if len(parts) < 2:
                continue
            try:
                x.append(float(parts[0].strip()))
                y.append(float(parts[1].strip()))
            except ValueError:
                continue
    return np.array(x), np.array(y)

# Список файлов и соответствующих сдвигов по X
files = ['/home/user/repo/lab/_vacel/3/prog/endv1.txt', 
         '/home/user/repo/lab/_vacel/3/prog/endv2.txt']
shifts = [0.0, 180]  # сдвиг по X для каждого файла

assert len(files) == len(shifts), 'Число файлов и сдвигов должно совпадать'

fig, ax = plt.subplots(figsize=(12, 7))

for fname, dx in zip(files, shifts):
    if not Path(fname).exists():
        print(f'Нет файла: {fname}')
        continue
    x, y = load_data(fname)
    ax.plot(x + dx, y, linewidth=1.2,
            label=f'{Path(fname).name} (сдвиг X: {dx:+g})')

ax.set_title('Все файлы в одной системе координат', fontsize=14)
ax.set_xlabel('X (со сдвигом)', fontsize=12)
ax.set_ylabel('Y', fontsize=12)
ax.grid(True, linestyle='--', alpha=0.4)
ax.legend(fontsize=10)

plt.tight_layout()
plt.show()