# Conditioning on selected original jumps preserves residual martingales

Date: 28 October 2026. Author: `/root/entropy_approximation`.
Status: exact auxiliary decomposition, author checked; independent review
requested. It retains adaptation and does not assert independent residual
motion or unsmoothed occupation overlap.

## OJS1. Fixed-channel original marks and conditioning

Let an actual kinetic law have predictable even jump density K_t(w),
with the stated stable upper bound. Mark a fixed finite even density
J(w)<=K_t(w) with 0<q=int J<infinity using independent uniforms at the original jumps. Let N
be the selected marked measure and N^R the unselected measure. Work
without stopping in this paragraph. In the enlarged original filtration,

    compensator(N)=dt J(w)dw,
    compensator(N^R)=dt [K_t(w)-J(w)]dw.                (OJS1.1)

The deterministic compensator makes N a Poisson random measure, with
future increments independent of the entire past filtration, including
initial data. This can be proved directly from its finite-intensity
exponential test martingales: the conditional Laplace functional of a
future deterministic test equals the Poisson functional. The residual
motion need NOT be independent of N; its coefficient may react to all
selected marks already observed.

Nevertheless every square-integrable compensated residual-jump martingale
remains a martingale after initial enlargement by the ENTIRE selected
skeleton N on [0,T]. In particular the residual compensator in OJS1.1
remains valid under this enlargement, or under almost every regular
conditional selected-skeleton law on the canonical path/control space.

Proof. Let M be a square-integrable residual-jump martingale. For a bounded
skeleton functional H, put Z_t=E[H|F_t]. Future-Poisson independence makes
Z a martingale in the natural selected-Poisson filtration, with jumps only
at selected times. For bounded cylinder functionals this follows directly
by backward conditioning; general bounded H follow by L2 approximation.
Thus [M,Z]=0, since selected and residual jumps are disjoint. For s<t
and bounded G in F_s, the product martingale calculation gives

    E[G(M_t-M_s)H]=E[G(M_t-M_s)Z_t]=0.

A monotone-class argument over products G H proves the enlargement claim.
Apply it first to bounded residual integrands on finite annuli, then
localize/complete in L2 to identify all compensated residual integrals.
No claim that a residual path can be frozen while changing a selected
mark is used.

## OJS2. A bounded-jump version with an exact kinetic barycenter

Suppose additionally that all velocity jumps have size at most R, and
the initial velocity has a finite second moment. Then the even velocity
motion is a square-integrable martingale and

    V_t=V_0+sum_(s in N, s<=t) W_s+M_t^R,
    X_t=X_0+tV_0+sum_(s in N, s<=t)(t-s)W_s
                                      +int_0^t(t-r)dM_r^R.          (OJS2.1)

The selected finite sum has zero compensator because J is even. After
conditioning on N and the initial data, M^R is still a martingale by
OJS1. Consequently the conditional means are EXACTLY the explicit
ballistic sums in OJS2.1. The conditional covariance of its error obeys,
for xi,eta in R^d,

    E[|xi.dot Delta X_t+eta.dot Delta V_t|^2 |N,F_0]
       <=C_R int_0^t |(t-r)xi+eta|^2 dr,
    C_R=Lambda |S^(d-1)| R^(2-sigma)/(2-sigma).          (OJS2.2)

Indeed the residual bracket matrix is bounded above by C_R times the
identity at every time. The residual quadratic-test martingales also
have only residual jumps and remain martingales under skeleton
conditioning. Conditional stochastic isometry proves OJS2.2. In
particular E|Delta V_t|^2<=d C_R t and
E|Delta X_t|^2<=d C_R t^3/3 (the factors d may be omitted using the
trace bound directly). The residual error is generally dependent on
the selected marks despite these exact conditional mean identities.

A full stable LSP law can be reduced to this bounded-jump setting by a
genuine absolutely continuous finite change: suppress original jumps
larger than R using the bounded stochastic exponential

    exp(int_0^T int_(|w|>R)K_t(w)dw dt)
                         1_{no original jump larger than R}.

Its finite rate is structurally bounded. The new law preserves initial
data and every previously almost-sure exact label, and has kernel
K 1_(|w|<=R), still even. This change is absolute continuity, not
equivalence, and deliberately removes the large-jump lower bound.
No theorem requiring that removed lower bound is then invoked. Choose
the selected J inside the retained range. The LSP initial receiving
velocities are bounded, supplying the initial second moment here.

## OJS3. One and two selected jumps give explicit reference densities

Conditional on the initial data and exactly two selected jumps at times
0<s_1<s_2<t, their
marks W_1,W_2 are independent with density J/q, q=int J, and independent
of initial data. Their ballistic reference map is

    (W_1,W_2) ->
      (X_0+tV_0+(t-s_1)W_1+(t-s_2)W_2, V_0+W_1+W_2).

Its determinant in absolute value is (s_2-s_1)^d. Therefore the
conditional reference phase density is

    q^(-2)(s_2-s_1)^(-d) J(w_1)J(w_2),                (OJS3.1)

with (w_1,w_2) obtained from the inverse affine map. Averaging initial
data integrates this expression against their unchanged initial law. One selected jump
already gives a spatial reference density by the factor (t-s)^(-d).
These formulas concern the conditional BARYCENTER map, not the actual
endpoint law after its adapted residual error. Their positivity on
overlapping reference regions does not by itself give actual overlap.

## OJS4. Why centered small errors are not enough for a Borel trace

The following elementary diagnostic isolates the missing implication.
Let Y be any continuously distributed real reference position, with the
same law under two initial tags i=0,1. Fix delta>0 and disjoint grids
G_i=delta(Z+i/2). For every y choose consecutive a_i(y),b_i(y) in G_i
bracketing y and set Z_i=b_i with probability (y-a_i)/delta and a_i
otherwise. Then

    E[Z_i|Y=y,i]=y,
    |Z_i-y|<=delta,
    E[(Z_i-y)^2|Y=y,i]<=delta^2/4,

but the two actual endpoint laws have disjoint carriers G_0,G_1 and
the tag is exactly recoverable from the endpoint. The mean error is
zero at every reference value, not merely after averaging over marks.

A correlated phase error Delta V=(Z_i-Y)/a, Delta X=Z_i-Y, with fixed
a>0, preserves both conditional barycenters and has a rank-one kinetic
covariance of the form produced by a martingale kick a units before
observation. At each fixed t>0 the kinetic Gramian in OJS2.2 is positive definite;
taking delta sufficiently small therefore makes this rank-one covariance
satisfy that prescribed bound. This is a fixed-time endpoint construction. This diagnostic does not have the full original
stable characteristics, phase Frostman control, or a conserved label
over a physical time interval. It is not a kinetic counterexample.

Thus selected-skeleton conditioning legitimately supplies a smooth
finite-dimensional reference and an adapted, centered martingale error.
It does NOT license differentiating the actual endpoint in the selected
marks, treating the residual as independent, or inferring overlap from
the reference Jacobian and small conditional moments. To settle the
original bottleneck one must still use the residual stable dynamics or
a time-integrated carrier theorem beyond these endpoint constraints.
