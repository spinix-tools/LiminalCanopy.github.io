import json,subprocess,numpy as np
from pathlib import Path
root=Path(__file__).parent
out=subprocess.check_output(['node',str(root/'test.cjs'),'--cases'],text=True)
print(out.splitlines()[0]); cases=json.loads(out.splitlines()[-1])
for q in cases:
    groups=sorted(set(q['grid'])-{'-'}); k=len(groups); m=q['mode']; rows=[]
    for i,g in enumerate(q['grid']):
        if g=='-':continue
        r,c=divmod(i,12)
        x=[int(g==h) for h in groups]
        if m in ('row','both','edge'):x += [int(r==j) for j in range(8)]
        if m in ('col','both','edge'):x += [int(c==j) for j in range(12)]
        if m=='edge':x += [int(r in (0,7) or c in (0,11))]
        rows.append(x)
    X=np.array(rows,dtype=float); rank=int(np.linalg.matrix_rank(X)); assert rank==q['rank'];assert len(rows)-rank==q['residualDf']
    for pair in q['pairs']:
        d=np.zeros(X.shape[1]);d[groups.index(pair['a'])]=1;d[groups.index(pair['b'])]=-1
        assert bool(np.linalg.matrix_rank(np.vstack([X,d]))==rank)==pair['estimable']
print(f'{len(cases)}/300 independent NumPy SVD rank checks passed')
