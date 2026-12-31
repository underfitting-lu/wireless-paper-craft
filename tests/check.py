"""Offline checks for the installed materials, tabular input and analytical figures."""
import csv
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from statistics import NormalDist

if not __debug__:
    raise RuntimeError("Run without -O")
root=Path(__file__).resolve().parents[1]
skill=root/'skills'/'wireless-paper-craft'
scripts=skill/'scripts'
sys.path.insert(0,str(scripts))
from plot_curves import read_data
from sensing_example import allocation

def cmd(script,*args):
    subprocess.run([sys.executable,'-B',str(scripts/script),*map(str,args)],check=True)

for f in [root/'README.md',*skill.rglob('*.md')]:
    for name in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf-8')):
        if '://' not in name:
            assert (f.parent/name.split('#')[0]).is_file(),(f,name)
decisions=(skill/'references/decisions.md').read_text(encoding='utf-8')
ids=[]
for a,b in re.findall(r'^\| (\d+)(?:–(\d+))? \|',decisions,re.M):
    ids.extend(range(int(a),int(b or a)+1))
assert ids==list(range(1,193))
assert (skill/'SKILL.md').read_text(encoding='utf-8').startswith('---\nname: wireless-paper-craft\n')
q=NormalDist()
with tempfile.TemporaryDirectory() as temp:
    dest=Path(temp)
    table=dest/'sensing.csv'
    cmd('sensing_example.py',table)
    with table.open(encoding='utf-8') as f:
        observed=list(csv.DictReader(f))
    with (root/'examples'/'sensing.csv').open(encoding='utf-8') as f:
        saved=list(csv.DictReader(f))
    assert len(observed)==len(saved)==4*57
    for u,v in zip(observed,saved):
        assert all(u[k]==v[k] for k in ('method','x','style'))
        assert u['y']==v['y'] or math.isclose(float(u['y']),float(v['y']),abs_tol=2e-9)
    for e in range(2,6):
        alpha=10**(-e)
        threshold=q.inv_cdf(1-alpha)
        last=-1
        for i in range(40,97):
            snr=10**(i/40)
            result=allocation(alpha,.9,snr,10)
            if result is None:
                assert q.cdf(math.sqrt(snr)-threshold)<.9
            else:
                share,rate=result
                assert 0<share<=1 and rate>last
                assert abs(q.cdf(math.sqrt(snr*share)-threshold)-.9)<1e-10
                last=rate
        c=(threshold-q.inv_cdf(1-.9))**2
        assert allocation(alpha,.9,c,10)==(1.,0.)
    for bad in ['A,1,2\nA,1,4','B,3,nan','B,1,','A,inf,1']:
        test=dest/'bad.csv'
        test.write_text('method,x,y\n'+bad+'\n',encoding='utf-8')
        try:read_data(test)
        except ValueError:pass
        else:raise AssertionError("Invalid observation accepted")
    cmd('plot_curves.py',table,'--x-label','SNR (dB)','--y-label','Rate (bit/s/Hz)','--output',dest/'line.pdf')
    cmd('plot_panels.py','--demo','--output',dest/'three.pdf')
    cmd('plot_panels.py','--panel',table,'SNR (dB)','Rate','Linear scale',
        '--panel',table,'SNR (dB)','Rate','Log scale','--log-y',2,'--output',dest/'two.pdf')
    assert all((dest/file).read_bytes().startswith(b'%PDF') for file in ['line.pdf','three.pdf','two.pdf'])
print("Links, editorial coverage, operating points, input checks and figures passed.")
