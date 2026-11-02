# Multidimensional common-potential control of spatial volume distortion

Date: 2026-11-02. Author: /root.
Status: complete conditional auxiliary candidate; independent audit requested.
This extends the scalar QFD identity to the determinant of the spatial flow. It does not assert an operator-norm Lipschitz bound in dimension greater than one and does not establish an arbitrary-row target estimate.

## QVD1. Quadratic velocity potential and buffered paths

Fix d>=1, B>0, V>0 and a physical time-position patch I times J. Let
F(t,x,v)=a(t,x)+b(t,x).v+(1/2)v^T C(t,x)v,
where C is symmetric and a,b,C are smooth. Define
D=2B I_d-C,
and assume the quadratic form bounds d0 I_d<=D<=d1 I_d with d0>0.

Let q=(partial_t+v.grad_x)F, and assume |q(t,x,v)|<=M for every |v|<=V on the patch. For a bounded Borel center path z(t), set
beta(t,x,z)=D(t,x)^(-1)[2B z+b(t,x)]
and solve X'=beta(t,X,z). All paths under consideration, including interpolations if invoked, stay in the patch and satisfy |beta|<=V/2. Smoothness is used for the usual classical flow and determinant formulas; bounded measurable time dependence from z is harmless.

If beta is to be interpreted as the ORIGINAL quadratic-log-envelope maximizer, additionally require global attainment in the quadratic velocity region, as in QFD1. No exterior competing velocity is discarded.

## QVD2. A dimension-independent cubic Hessian bound

At each (t,x), q is a polynomial of degree at most three in v. For |v|<=V/2, any unit e and h=V/2, the three points v,v+he,v-he lie in the radius-V ball. The exact cubic central-difference identity is
q(v+he)+q(v-he)-2q(v)=h^2 e^T q_vv(v)e.
Therefore
|e^T q_vv(v)e|<=16 M/V^2.
Since q_vv is symmetric, this gives
||q_vv(v)||_op<=Q:=16 M/V^2.                              (QVD1)

The interval-wide kinetic derivative assumption and finite polynomial degree are both used. A bounded general function q need not have a bounded Hessian.

## QVD3. Exact matrix identity

Use the convention A_ij=partial_(x_j) beta_i and
G_ij=partial_(x_j)b_i+sum_k partial_(x_j)C_ik beta_k.
Differentiating D beta=2Bz+b at fixed z gives
D A=G.                                                   (QVD2)

A direct differentiation of the cubic q yields, evaluated at v=beta,
q_vv=C_t+(beta.grad_x)C+G+G^T.
Along the physical path, D'=-C_t-(beta.grad_x)C. Hence
D'=D A+A^T D-q_vv.                                       (QVD3)

This identity is valid along each bounded Borel center path because D has no center dependence. Its composition with X is absolutely continuous even when z has infinitely many jumps.

Taking the trace after multiplication by D^(-1), and using cyclicity, gives
tr(A)=(1/2)(d/dt)log detD+(1/2)tr(D^(-1)q_vv).             (QVD4)
The trace bound is |tr(D^(-1)q_vv)|<=d Q/d0.

## QVD4. Both spatial volume bounds

For the spatial flow map Phi_(s,t)^z, its derivative J solves J'=A J with J(s)=I_d. Jacobi's formula and QVD4 give exactly
det D_x Phi_(s,t)^z
 =[detD(t,X_t)/detD(s,X_s)]^(1/2)
   exp{(1/2) integral_s^t tr(D^(-1)q_vv)(u,X_u,beta_u)du}.  (QVD5)

Consequently
(d0/d1)^(d/2) exp[-d Q(t-s)/(2d0)]
 <=det D_x Phi_(s,t)^z
 <=(d1/d0)^(d/2) exp[d Q(t-s)/(2d0)].                     (QVD6)

For a measurable set E of initial positions whose full paths remain in the buffered domain, the usual change of variables for the local smooth injective flow yields
c_T |E|<=|Phi_(s,t)^z(E)|<=C_T |E|,
with the explicit constants in QVD6. If an initial measure dominates c 1_E dx, its image therefore dominates (c/C_T) 1_(Phi(E)) dx. Thus a previously constructed spatial density component can be transported with a paid volume loss in this common-potential class.

Only volume is controlled. A determinant bound in d>1 does not bound the largest singular value, the geometry of Phi(E), or derivatives with respect to the center path. In particular it cannot simply replace the endpoint-map Lipschitz estimate in the multidimensional switching-time proof. The scalar QFD4 center-path estimate uses more than this determinant statement.

## QVD5. Where the original equation enters, and the general debt

For F=-log U, the original classical equation gives
q(t,x,v)=integral [1-exp(F(t,x,v)-F(t,x,v+w))] K(t,x,v,v+w)dw-h/U.
A bounded log height, a fixed velocity buffer where F is quadratic with bounded coefficients, and a paid normalized source give the interval-wide bound in QVD1 by symmetric small-mark Taylor expansion and a finite tail bound. A one-center contact inequality does not imply that premise.

For a general smooth F, D=2BI-F_vv is evaluated at the moving beta. The matrix identity instead contains the additional contraction
D'=D A+A^T D-q_vv-sum_k F_vv v_k beta'_k.
A jumping center requires the exact jumps of D and the corresponding stochastic change-of-variables terms. Also bounded q does not pay q_vv without additional structure. These remain actual mathematical obligations, not errors removed by changing notation.

Sources: direct_quadratic_common_potential_flow_distortion.md (QFD1--6); the determinant extension is derived here.
