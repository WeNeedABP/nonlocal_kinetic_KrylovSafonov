"""Exact PBF28 Hessian and rational local-current checks."""
import sympy as s

q0,p0,q1,p1,p,c=s.symbols("q0 p0 q1 p1 p c", positive=True)
g0,h0,g1,h1=s.symbols("g0 h0 g1 h1", real=True)
U=s.Matrix([q0,p0,q1,p1])
F=(q0**p-p0**p)*(q1**p-p1**p)
v=s.Matrix([q0*g0,p0*h0,q1*g1,p1*h1])
V=-(v.T*s.hessian(F,U)*v)[0]
X=[q0**p,q1**p]
Y=[p0**p,p1**p]
D=[X[i]-Y[i] for i in range(2)]
A=[X[0]*g0-Y[0]*h0,X[1]*g1-Y[1]*h1]
claimed=p*(1-p)*(D[1]*(X[0]*g0**2-Y[0]*h0**2)
                 +D[0]*(X[1]*g1**2-Y[1]*h1**2))-2*p**2*A[0]*A[1]
assert s.simplify(V-claimed)==0
print("PBF9 exact Hessian identity: checked")
H=[(p-1)*g0+p*A[1]/D[1],(p-1)*g1+p*A[0]/D[0]]
N=-p/s.Integer(2)*sum(X[i]*D[1-i]*H[i]**2 for i in range(2))
base={q0:4,p0:1,q1:4,p1:1,p:s.Rational(1,2)}
for name,scores,expected in [
    ("A",(0,1,0,1),c-s.Rational(5,4)),
    ("B",(1,0,-1,0),s.Rational(3,4)-3*c)
]:
    z=base|dict(zip([g0,h0,g1,h1],scores))
    result=s.simplify(((1-c)*V+N).subs(z))
    assert s.simplify(result-expected)==0
    print(name, "V =", s.simplify(V.subs(z)),
          "N_min =", s.simplify(N.subs(z)),
          "combined =", result)
