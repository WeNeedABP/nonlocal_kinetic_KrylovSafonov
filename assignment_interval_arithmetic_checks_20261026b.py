"""Independent exact-rational checks of the certificate's interval primitives."""
import ast,json,random,time
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D,getcontext,localcontext
source=Path('assignment_cell_certificate_20261026b.py').read_text()
tree=ast.parse(source)
# Load only imports, precision assignment, and the interval class; do not rerun
# the adaptive certificate or use its flow/result assertions as this check.
nodes=[]
for node in tree.body:
    if isinstance(node,(ast.Import,ast.ImportFrom,ast.ClassDef)):nodes.append(node)
ns={};exec(compile(ast.Module(body=nodes,type_ignores=[]),'<interval-primitives>','exec'),ns)
I=ns['I'];getcontext().prec=48;random.seed(461021);started=time.monotonic()
def encl(v,a,b):
    assert F(v.lo)<=a<=b<=F(v.hi),(v,a,b)
for k in range(2000):
    x=sorted(F(random.randint(-100000,100000),random.randint(1,10000)) for _ in range(2))
    y=sorted(F(random.randint(-100000,100000),random.randint(1,10000)) for _ in range(2))
    a=I(I.exact(x[0]).lo,I.exact(x[1]).hi);b=I(I.exact(y[0]).lo,I.exact(y[1]).hi)
    encl(a+b,x[0]+y[0],x[1]+y[1]);encl(a-b,x[0]-y[1],x[1]-y[0])
    prod=[v*w for v in x for w in y];encl(a*b,min(prod),max(prod))
    sq=[v*v for v in x];encl(a.square(),F(0) if x[0]<=0<=x[1] else min(sq),max(sq))
    if not y[0]<=0<=y[1]:
        quot=[v/w for v in x for w in y];encl(a/b,min(quot),max(quot))
for k in range(300):
    x=D(random.randint(1,100000))/D(random.randint(1,10000))
    for name in ['ln','sqrt','exp']:
        v=getattr(I.exact(x),name)()
        with localcontext() as ctx:
            ctx.prec=100;q=getattr(x,name)()
        assert v.lo<=q<=v.hi,(name,x,v,q)
out={'status':'implementation regression checks passed; not formal verification','exact_rational_random_cases':2000,'transcendental_high_precision_comparisons':900,'random_seed':461021,'elapsed_seconds':time.monotonic()-started}
Path('assignment_interval_arithmetic_checks_20261026b.json').write_text(json.dumps(out,indent=2));print(json.dumps(out))
