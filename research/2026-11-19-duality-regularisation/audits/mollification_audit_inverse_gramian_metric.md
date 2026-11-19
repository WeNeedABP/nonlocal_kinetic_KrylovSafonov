# Independent audit: inverse kinetic Gramian contact metric

Date: 2026-11-19. Reviewer: `/root/kinetic_mollification`.
Verdict: **NO_GAP_FOUND** in the stated analytic matrix source and focal
observable conclusions. The terminal actual-law construction and any
common-color estimate remain outside this candidate's proved scope.

Frozen source:
`notes/challenge_inverse_gramian_concave_metric.md`, blob
`b4de799641688913e86d9eed0c8eb0ff447a529f`.

The complete source and its full pure-Y and full phase concave-metric
dependencies were read. This review independently reconstructs I1--I21,
including the case D0=0, rather than treating the Gramian as a symbolic
analogy with local kinetic diffusion.

## 1. Identity and physical jump geometry

Physical time differentiation has dc/dt=-1, so
Sigma_t=-rho(c)J_cJ_c^T and
H_t=-H Sigma_t H=rho(c)H J_cJ_c^T H. This is the stated positive
rank-d derivative. For p=2H xi, its exact penalty charge is
rho |J_c^T H xi|^2=rho K P_J. Weighted Cauchy--Schwarz gives
P_J<=xi^T Hxi, and nonnegative input g gives xi^T Hxi<=U.

Shifting the original input by (cw,w) and the output by the same vector
keeps xi and the original position A-cv unchanged. Thus the matrix
cross term introduces no nonlocal receiving-penalty error. Holding the
original contact fixed in the time derivative gives Tg plus exactly
xi^T H_t xi, with the correct sign.

## 2. Uniform two-by-two bounds

The substitution s=cu gives the precise factor
Q0^(-1)c^a L(c)^(-p) and the two factors D_c in I8. The reduced
weight is bounded above by u^(a-1). On [1/2,1] it is bounded below
by 2^(-(a-1))(1+log 2)^(-p), since a=2/sigma>1.

The unweighted reduced matrix on that interval has entries
7/24, 3/8, 1/2, determinant 1/192 and trace 19/24. Its smallest
eigenvalue is at least determinant/trace=1/152. This checks the
explicit lower constant and hence the uniform positive reduced matrix.

Inverse monotonicity supplies the upper K bound for every D0>=0.
For the lower bound, matrix Cauchy--Schwarz applied to the first
coordinate and J_c gives c^2<=A(c)K(c). Since L(s)>=L(c),
A(c)<=Q0^(-1)c^(a+2)L(c)^(-p)/(a+2). This proves both sides of
I11 with constants independent of D0, including its zero limit.

## 3. The full-mark concavity and the integrable clock

On the original mark plane, the quadratic coefficient is the scalar K
and the first derivative is p_J. The gradient-ball argument therefore
uses actual w marks and yields I13 without an extra c^sigma factor.
Such a factor is already contained in K when the metric is projected
onto the jump plane.

Young's inequality has m=2+gamma and multiplies
(rho K)^m by K^(-gamma), giving exactly rho^m K^2. Its Q0 power
is 2-m=-gamma, its c power is
m(a-1)-2a=-1, and its logarithmic power is -p gamma. The integral
from c=0 to T is exactly 1/(p gamma-1). The strict condition
p gamma>1 is therefore both present and sufficient for this estimate.

The decreasing deterministic future-source offset cancels s before
the concave chain rule, exactly as in the earlier audited lemma. Its
real accumulated cost remains the initial concave height. The stopped
reaction estimate is valid on the declared low strip and does not
discard the endpoint or a conditional-label source.

## 4. Literal focal contact fidelity

For D0=0, the velocity displacement projection of Sigma is E(c).
The ORIGINAL position difference is -dY+c dV, whose inverse-metric
quadratic form is int_0^c rho(s)(c-s)^2 ds. Matrix Cauchy--Schwarz
therefore gives precisely I18. The bounds hold for vector displacements
with the same scalar block coefficients; no missing dimension factor
is needed beyond the allowed structural constants.

For bounded continuous g, every near-minimizer has penalty bounded by
sup g plus its vanishing minimization error. Both contact coordinates
therefore approach their actual centers uniformly on compact output
sets. The zero-penalty competitor and the lower compact-continuity
bound give I19, with g evaluated at the literal terminal phase (Y,V).

For D0>0, direct block inversion gives I20. Bounded near-minimizers
have bounded dV and dY tending to zero. Conversely the competitor
dY=C/(D0+E)dV removes the first square exactly and its original
position tends to Y. These prove I21 and retain the stated terminal
velocity precision 1/D0.

## 5. Scope retained

The source is an analytic one-envelope certificate. It needs the same
original source-valid contact buffers, transformed-before-smoothed
extremal comparison, true stops and full receiver costs as its cited
dependencies. A terminal law has not been manufactured by matrix
algebra alone. The candidate correctly notes that the additional
conditional-label clock K^(sigma/2) is nonintegrable for fixed positive
height and is not paid by rho^m K^2. No target closure follows from
the analytic result without those further actual-law interfaces.
