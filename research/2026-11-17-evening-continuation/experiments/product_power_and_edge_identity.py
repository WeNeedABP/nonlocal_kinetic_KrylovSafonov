"""Exact symbolic checks for the product-current power/edge note.

This checks finite algebra, not Gaussian integrability or the target theorem.
Run from this file's parent or from the repository root with Python + SymPy.
"""
import json
from pathlib import Path
import sympy as S

p, D, Delta, g, d, D1, Delta1 = S.symbols("p D Delta g d D1 Delta1", real=True)
J = p*((p-1)*D*g*g+(p-2)*Delta*g*d/4-D*d*d/4+(p-1)*D1*g-Delta1*d/4)
M1 = -p*(p-1)*D*g*g+p*D*d*d/4+2*(1-p)*D1*g+Delta1*d/2
rhs = p*(2-p)*(4*(p-1)*D*g*g-2*Delta*g*d-D*d*d)/8
power_residual = S.factor(J+p*M1/2-rhs)

P0y,P1y,P0z,P1z,N0y,N1y,N0z,N1z = S.symbols(
    "P0y P1y P0z P1z N0y N1y N0z N1z", positive=True)
vs=[P0y,P1y,P0z,P1z,N0y,N1y,N0z,N1z]
aux=[P0z-P0y,P1z-P1y,P0y-P0z,P1y-P1z,
     N0z-N0y,N1z-N1y,N0y-N0z,N1y-N1z]
H=S.sqrt(P0y*P1y)+S.sqrt(P0z*P1z)
M=(S.sqrt(P0y*P1y)*(N0y/P0y+N1y/P1y)
   +S.sqrt(P0z*P1z)*(N0z/P0z+N1z/P1z))/2
physical=[N0z-N0y,N1z-N1y,N0y-N0z,N1y-N1z]
Jedge=-sum(S.diff(H,z)*dz for z,dz in zip(vs[:4],physical))
Maux=sum(S.diff(M,z)*dz for z,dz in zip(vs,aux))
h,t,R,A0,A1,B0,B1=S.symbols("h t R A0 A1 B0 B1",positive=True)
subs={P0y:h/R,P1y:h*R,P0z:t,P1z:t,
      N0y:A0*h/R,N1y:A1*h*R,N0z:B0*t,N1z:B1*t}
edge_lhs=S.simplify((Jedge+Maux/2).subs(subs))
edge_rhs=-(h*(A0+A1)+t*(B0+B1))*(R+1/R-2)/8+(t-h)*(A1-A0+B1-B0)*(R-1/R)/8
edge_residual=S.factor(edge_lhs-edge_rhs)

out={"power_identity_residual":str(power_residual),
     "finite_edge_identity_residual":str(edge_residual),
     "p_equals_two_residual":str(S.factor((J+M1).subs(p,2))),
     "verification_scope":"Exact symbolic polynomial/rational algebra only; no target or analytic certification."}
target=Path(__file__).resolve().parents[1]/"outputs"/"product_power_and_edge_identity.json"
target.parent.mkdir(exist_ok=True)
target.write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
