# Saddle convexity does not freeze a moving singular carrier

Date: 2026-10-28. Author: /root/entropy_compatibility.
Status: exact deterministic countertest. Independent audit requested.
It does NOT preserve the original Airy requirement U in W^{2,1}.

## ESC1. Statement and scope

There is a C1 function V on (0,1)^2 with coordinates (h,y) such that

    V_hh is a bounded nonnegative function,
    V_hy is bounded,
    -V_yy=nu>=0 is a singular Radon measure,

and nu cannot be carried by (0,1) times one Lebesgue-null set of y.
The h derivative V_h may moreover be made strictly increasing with
V_hh>=epsilon>0. Thus V is convex in h and concave in y, its gradient
is BV, and its mixed derivative is better than every finite Lp bound.
These hypotheses do not imply the proposed common-carrier conclusion.

This strengthens MSC by paying the saddle-potential compatibility.
It does not assert that the partial conjugate U(t,y)=sup_h(th-V(h,y))
has an absolutely continuous Hessian. That additional Airy hypothesis
is essential to the remaining research question and is not supplied.
There is no actual kinetic law, stable compensator, or positive hinge
source in this construction.

## ESC2. Modified digit construction

Use the digit law from MSC, now with m=3 random binary digits followed
by one fixed digit in each block. Choose alpha=3/2 and a positive c
with c/(1-2^(1-alpha))<1. Construct a symmetric fat Cantor set E by
removing at stage n from each of the 2^(n-1) surviving intervals a gap
of length

    ell_n=c 2^(-alpha(n-1)).

The total removed length is c/(1-2^(1-alpha)), so e=|E|>0.
Normalized Lebesgue measure on E makes its left/right code b_n
independent fair bits, exactly as in MSC. For h in E, let nu_h be the
law whose first three digits in each four-digit block are random fair
bits and whose fourth digit is b_n(h). It is a nonatomic singular
probability. Write C_h for its continuous CDF and

    P_h(y)=integral (y-a)_+ nu_h(da).

If h,k in E first differ at level n, coupling all their random digits
identically gives

    |a_h-a_k| <= L_m 2^(-(m+1)(n-1)),
    ||P_h-P_k||_infinity <= L_m 2^(-(m+1)(n-1)),          (ESC2.1)
    ||C_h-C_k||_infinity <= 2^(-m(n-1)).                (ESC2.2)

Here L_m is a finite geometric-series constant. The second bound is
MSC's equal-cylinder-mass estimate; the potential bound follows from
the 1-Lipschitz payoff (y-a)_+ and the displayed coupling. The bounds
hold on the entire real y axis, hence on the square under consideration.

## ESC3. Smooth interpolation over the complementary gaps

Fix a smooth nondecreasing theta on [0,1] with theta(0)=0,
theta(1)=1, and theta'(0)=theta'(1)=0. On a level-n gap (l,r) define

    nu_h=(1-theta(u))nu_l+theta(u)nu_r,   u=(h-l)/ell_n.

The same interpolation defines C(h,y) and P(h,y). Every nu_h remains
nonatomic and singular. The endpoint bounds imply on that gap

    |P_h_derivative| <= A 2^(-(m+1-alpha)(n-1)),
    |P_hh_derivative| <= B 2^(-(m+1-2alpha)(n-1)),
    |C_h_derivative| <= D 2^(-(m-alpha)(n-1)),            (ESC3.1)

where A,B,D depend only on c,m,theta. For m=3 and alpha=3/2 all
three exponents are positive. At points of E set P_h_derivative=0.
The first bound and the vanishing endpoint derivatives prove that
P is C1 in h and this is its derivative. More explicitly, at a
nonendpoint point of E, nearby gaps have levels tending to infinity;
the first bound controls their slopes, while (ESC2.1) controls pairs
of E points. At an endpoint the chosen theta' gives the same result.

The second bound shows that P_h_derivative is uniformly Lipschitz in
h. To see this without assuming absolute continuity across E, its
distributional derivative on the gaps is the displayed bounded
function, and P_h_derivative vanishes on E and at every gap endpoint.
One may sum the gap derivatives: their total L1 norms are finite
(the gaps are disjoint and the bound is uniform), their integrals on
each complete gap vanish, and they reconstruct P_h_derivative.
There is consequently no residual Cantor derivative on E.

Similarly, C is Lipschitz in h. It is jointly continuous because its
y modulus is uniformly Holder (the cylinder argument in MSC). The
ordinary mixed derivative P_hy=C_h is bounded; its gap formula is
(theta'(u)/ell_n)(C_r-C_l), and it vanishes almost everywhere on E.
These statements also follow distributionally by commuting the two
first derivatives. In particular P is jointly C1 and P_h is Lipschitz
in both variables.

## ESC4. A bounded convex correction pays the saddle condition

On each level-n gap set

    k(h)=B 2^(-(m+1-2alpha)(n-1)),

using B large enough for the second bound in (ESC3.1); put k=0 on E.
This is a bounded nonnegative function. Choose K in W^{2,infinity}
with K''=k, and define, for any epsilon>=0,

    V(h,y)=K(h)+epsilon h^2/2-P(h,y).

Then V is C1 and

    V_hh=k+epsilon-P_hh>=epsilon,
    V_hy=-C_h is bounded,
    -V_yy=nu_h(dy) dh.                                (ESC4.1)

The last measure is singular with respect to dh dy: on almost every
h slice it is the singular probability nu_h, and the joint kernel is
Borel. Equivalently, its AC density is the almost-everywhere ordinary
y derivative of C, which is zero by slice singularity and Fubini.
Both coordinates of grad V are BV locally, so the usual singular
rank-one compatibility for BV gradients is fully respected. Its only
singular Hessian component is the yy entry; V_hh and V_hy are ordinary
bounded functions. There is no contradictory pair of singular diagonal
components to which one could apply a mutual-singularity argument.

But the average over E is still

    integral_E nu_h dh=e 1_(0,1)(y)dy.                 (ESC4.2)

Indeed all prescribed bits become independent fair bits under normalized
Lebesgue measure on E, independently of the three random bits per block.
A single null y-set carrying nu would contradict (ESC4.2).

## ESC5. What is and is not ruled out

Saddle convexity, BV compatibility, bounded mixed derivative, and even
a uniformly positive bounded hh derivative do not freeze the yy
singular carrier. Applying an abstract singular-Hessian rank-one theorem
to these hypotheses cannot close PLD or IHL.

For epsilon>0 the map (h,y)->(V_h(h,y),y) is locally Lipschitz and has
a locally Lipschitz inverse onto its image. The partial conjugate U is
therefore well defined locally and convex, but no W^{2,1} conclusion
follows. Singular yy curvature survives this change in general. The
smooth inverse identity reads

    U_yy=(-V_yy)+V_hy^2/V_hh

at corresponding points, while dh dy=U_tt dt dy. In measure formulas
one must distinguish the unweighted pushforward of -V_yy (which gives
the Monge--Ampere measure in the smooth calculation) from the weighted
transform needed for the first Hessian. No undefined product of a
singular measure with an almost-everywhere Hessian density is used here.
The original Airy W^{2,1} condition and actual positive source remain
unpaid, and the unrestricted target remains unresolved.
