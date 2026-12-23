"""Acha trechos repetidos de uma musica (auto-similaridade de chroma): mostra para cada atraso (lag) o intervalo que se repete."""
import numpy as np, sys
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
sr, x = wavfile.read(sys.argv[1]); x = x.astype(float)
N, H = 4096, 2048
w = np.hanning(N); fr = np.array([np.abs(np.fft.rfft(x[i:i+N]*w)) for i in range(0, len(x)-N, H)])
f = np.fft.rfftfreq(N, 1/sr); sel = (f > 80) & (f < 2000)
pc = (np.round(12*np.log2(f[sel]/440.0)) % 12).astype(int)
C = np.stack([fr[:, sel][:, pc == k].sum(1) for k in range(12)], 1)
C = np.log1p(C); C -= C.mean(1, keepdims=True); C /= np.linalg.norm(C, axis=1, keepdims=True) + 1e-9
dt = H/sr; n = len(C); res = []
for L in range(int(15/dt), int(200/dt)):
    s = uniform_filter1d((C[:n-L]*C[L:]).sum(1), int(4/dt))
    hi = s > 0.75
    best = (0, 0, 0); i = 0
    while i < len(hi):
        if hi[i]:
            j = i
            while j < len(hi) and hi[j]: j += 1
            if j-i > best[0]: best = (j-i, i, j)
            i = j
        else: i += 1
    if best[0]*dt > 10: res.append((best[0]*dt, L*dt, best[1]*dt, best[2]*dt))
res.sort(reverse=True); shown = []
for d, L, a, b in res:
    if all(abs(L-l) > 3 for l in shown):
        shown.append(L); print(f"lag {L:6.1f}s  repete {a:6.1f}-{b:6.1f}  (dur {d:.0f}s)")
    if len(shown) >= 8: break
