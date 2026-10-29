# One spatial anchor can still have no spatial L2 occupation patch

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: written theorem, independent audit requested. It uses the
compact-phase subsolution CPS and its finite-source realization as
explicit inputs. It constructs no nearbinary field or immutable tag.

Dependencies:

- `trace_compact_phase_outgoing_subsolution.md`, frozen blob
  `0409e1d33cb95f1b79f3bdeaf92e8a1bda2508cf` (CPS).
- `root_nonlocal_subsolution_realization.md`,
  `e0d60aaaa37b3b0b3fa403748f12b392847bdce1` (NSR3--5), for full
  stable jumps; its independent audit is recorded in that source chain.
- `root_truncated_realization_and_bcv_audit.md`,
  `ce5448b519cc9b17cc6aa64e745ee5e0c72a84e7` (TNR1--3), for fixed
  bounded jumps; independently audited in
  `trace_audit_truncated_realization.md`.

## AGH1. Precise conclusion and receiving-law scope

Fix one of the near-two orders sigma supplied by NSA and its fixed
positive ellipticity constants. Fix T>0. Either use full stable
jumps or the fixed cutoff |h|<=4 throughout; do not change between
these two classes during the construction.

Let nu be ONE fixed probability density in velocity, with a finite
beta moment for some 0<beta<min(1,sigma). Suppose nu is bounded
below by a positive constant on every compact subinterval of an
open set O in R. Define

    C_O={(t,x):0<t<T, x/t in O}.                    (AGH1.1)

There exists an actual conservative scalar kinetic law with

    X_0=0,       law(V_0)=nu,
    X'=V,
    lambda<=a_t<=Lambda,

zero symmetric velocity drift, no Brownian velocity component and
the chosen stable jump measure, whose spatial occupation has NO
L2 density on any nonempty open rectangle contained in C_O. The
same one-time laws admit one Borel time-and-state scalar coefficient.

For a Gaussian nu one may take O=R. Thus a single spatial anchor,
one common smooth full-support initial velocity law and fixed
ellipticity do not force any open spatial L2 occupation patch. For
bounded jumps, this example has every polynomial phase moment on
finite horizons, since its initial velocity law is Gaussian and
X_0=0. For full stable jumps only the usual sub-sigma moments are
claimed at positive times.

If nu is uniform on a compact interval, the conclusion is restricted
to the corresponding open velocity cone. No assertion outside that
cone follows from this construction. In particular, a prescribed
compact receiving annulus cannot silently be replaced by a Gaussian
when applying this diagnostic to a particular saved LSP law.

Finally, for any fixed d_0!=0 one can arrange the initial spatial
law to be (delta_0+delta_(d_0))/2, with the SAME nu on both anchors,
while retaining the no-L2 conclusion on C_O (and, for O=R, everywhere).
One common Borel time-and-state coefficient can again realize the
combined marginals. This does not make the initial-anchor tag
measurable from the current position.

## AGH2. Compact singular laws with a chosen initial velocity center

CPS provides, for every R>0, a compact phase probability density
q_R on [-R,R] x [-1,1], with a finite positive-source subsolution
and a spatial marginal whose square diverges at zero. Its velocity
cutoff can instead have any fixed width delta in (0,1]: the CPS
proof is unchanged after replacing its fixed cutoff intervals by
their delta multiples. Constants may depend on delta and R; the
coefficient ellipticity interval does not change. All relevant
receiving marks still have length below four in the truncated case.

NSR or TNR therefore gives an actual law P^(R,delta), initially
q_(R,delta), whose marginals dominate e^(-C_(R,delta)t)q_(R,delta).
The resulting coefficient need not equal the original autonomous
profile coefficient, but remains in the same scalar interval.

For any c in O choose delta<=1 so that [c-delta,c+delta] is a
compact subinterval of O. Apply the Galilean transformation

    (X_t,V_t) -> (X_t+c t,V_t+c).

It preserves X'=V, jump sizes, scalar intensity bounds and zero
velocity drift. The new initial density q^c_(R,delta) is supported
in [-R,R] x [c-delta,c+delta]. Its actual marginals dominate

    e^(-C_(R,delta)t)q_(R,delta)(x-c t,v-c).         (AGH2.1)

Its spatial singularity follows the line x=c t for the entire
positive time interval. This is a direct transformation of an
actual law; it introduces no acceleration or velocity drift.

## AGH3. Initial product domination and conditioning only on X_0

Since gamma<p, CPS5 gives an integrable spatial envelope. Let
g_R be the normalized density proportional to

    |x|^(-gamma/p) 1_{|x|<R}.

The fixed nu has a positive lower bound on the compact receiving
interval [c-delta,c+delta]. Hence, for some finite A,

    q^c_(R,delta)(x,v)<=A g_R(x)nu(v).             (AGH3.1)

Choose 0<theta<1 with theta A<=1/2. The probability density

    r(x,v)=[g_R(x)nu(v)-theta q^c_(R,delta)(x,v)]/(1-theta)

is nonnegative. Start any additive admissible stable kinetic law
from r; the constant scalar multiplier may be chosen inside the
same interval [lambda,Lambda]. Mix this law with weight 1-theta
and the Galilean singular law with weight theta. Call the mixture Q.
It is an actual predictable scalar law, because its branch is
sampled in the initial filtration. Crucially,

    law_Q(X_0,V_0)=g_R(x)dx tensor nu(v)dv.         (AGH3.2)

The marginal lower bound (AGH2.1) survives with the factor theta.
This step enlarges an initial measure by a positive additional law;
it does not condition a future event or assert that an arbitrary
initial truncation preserves a singularity.

Disintegrate Q with respect to X_0. For g_R-almost every x, the
conditional law Q_x has X_0=x and velocity law exactly nu.
Moreover it retains the same admissible predictable characteristics.
To check this rigorously, multiply the compact-test martingale
identities by bounded functions of the initial X_0, disintegrate,
and use a countable test core, rational times and a countable
generating class of past events. Intersecting their full-measure
sets gives the conditional martingale problem for almost every x.
The pointwise coefficient bounds and predictable versions survive
the same disintegration. No uniqueness assertion is used.

## AGH4. Arbitrarily large smoothed L2 norms for ONE anchor

Let D=J x U be any nonempty open rectangle intersecting C_O.
Choose (t_*,x_*) in D with c=x_*/t_* in O. Choose a closed
nondegenerate time interval J_0 inside J and a bounded spatial
interval U_0 with closure inside U such that cJ_0 lies inside U_0.
Take R>0 smaller than the distance from U_0 to the complement of U.

Use the preceding construction with this R and c. For a spatial
Gaussian phi_r of standard deviation r, write

    p_r(t,y)=E_Q phi_r(y-X_t),
    p_(x,r)(t,y)=E_(Q_x) phi_r(y-X_t).

These functions are jointly measurable in their displayed variables.
For r>0 they are bounded and have finite L2 norms on bounded
rectangles. The actual lower bound and the divergent square of
the moving spatial profile imply

    ||p_r||_(L2(J_0 x U_0)) -> infinity as r->0.    (AGH4.1)

For example, apply Fatou to the convolution of the lower density;
its Gaussian convolutions converge at its Lebesgue points and its
square has infinite integral around the line x=c t.

The initial disintegration gives p_r=integral g_R(x)p_(x,r)dx.
Jensen's inequality yields

    ||p_r||_2^2<=integral g_R(x)||p_(x,r)||_2^2 dx. (AGH4.2)

Thus, for every M and every upper bound r_0>0, one can choose
0<r<r_0 and an x in [-R,R] belonging to the good disintegration
set such that ||p_(x,r)||_(L2(J_0 x U_0))>M.

Translate this conditional law spatially by -x. It now starts from
the SINGLE anchor zero with the SAME velocity law nu. Its blurred
density is p_(x,r)(t,y+x), and

    (J_0 x U_0)-(0,x) is contained in J x U.

Therefore its blurred L2 norm on D exceeds M. The coefficient is
translated together with the law, preserving all structural bounds.
We have obtained the exact quantified statement

    for every D meeting C_O, M<infinity and r_0>0,
    there are an admissible anchor-zero law P and 0<r<r_0
    with initial velocity nu and ||p_r^P||_(L2(D))>M. (AGH4.3)

This is stronger than a failure of an unconditioned density bound,
but by itself still concerns a family of laws. The next step
constructs one law and is necessary for the qualitative conclusion.

## AGH5. The gliding-hump mixture is one actual law

Take a countable basis of bounded closed nondegenerate rectangles
D_m whose closures lie inside C_O. Every nonempty open rectangle
inside C_O contains one of them with a positive spatial margin.
Enumerate pairs (m,n), n>=1, by k. Fix positive weights omega_k
summing to one, for example 2^(-k) under enumeration from k=1.

For pair (m,n), apply (AGH4.3) with

    M=n/omega_k,       r_0=1/n.

Obtain an actual law P_k, always with the same initial delta_0
tensor nu, and a radius r_k<1/n satisfying

    ||p_(r_k)^(P_k)||_(L2(D_m))>n/omega_k.

Sample k at time zero with probabilities omega_k and run P_k.
This countable mixture P is one actual conservative predictable
scalar law in the same interval. Compact-test martingale identities
pass through the sum because their generators are uniformly bounded.
Its initial law is still exactly delta_0 tensor nu. If desired,
each component can first be taken in its Borel state-coefficient
realization, so the mixture coefficient is simply a_k(t,X,V) with
k in the initial filtration.

By positivity of the Gaussian kernel,

    p_(r_k)^P>=omega_k p_(r_k)^(P_k),
    ||p_(r_k)^P||_(L2(D_m))>n.                     (AGH5.1)

For every fixed m these norms diverge along n->infinity, while
r_k->0. Suppose the spatial occupation of P had an L2 density
on some open rectangle D inside C_O. Choose D_m compactly inside
D. The Gaussian convolution of the density restricted to D is
uniformly bounded in L2(D_m) by the convolution contraction. The
contribution from positions outside D's spatial interval is at
most C r^(-1)exp(-d^2/(2r^2)) on D_m, where d>0 is the spatial
margin, because every time marginal has mass one. This tends to
zero. Thus the blurred norms on D_m would be uniformly bounded,
contradicting (AGH5.1). This proves the qualitative no-L2-patch
conclusion for ONE law, including possible singular occupation.

Uniform stable or bounded-jump characteristic estimates, together
with the common initial law, give the usual uniform sub-sigma
moments before mixing. In the bounded-jump case and for Gaussian
nu they give every polynomial moment. The countable mixture
therefore does not evade the moment assumptions by unbounded
initial data or an explosion of structural constants.

## AGH6. State coefficients and two distinct spatial anchors

Condition the scalar flux a_t dt P(domega) on (t,X_t,V_t), obtaining
one Borel coefficient a_bar(t,x,v) in [lambda,Lambda]. The unchanged
one-time probability measures solve its forward equation. Ordinary
nonlocal superposition, with the same growth checks as NSR/TNR,
provides an actual law with these marginals and this common state
coefficient. The no-L2 conclusion concerns exactly those marginals
and is preserved. No Markov uniqueness is asserted.

For two anchors, mix the anchor-zero law and its spatial translate
by d_0 with weights one half. The total occupation dominates half
the anchor-zero occupation and hence retains the no-L2 conclusion.
Both branches begin with the identical velocity distribution nu.
A final common state average and superposition preserve the total
marginals and initial law

    [(delta_0+delta_(d_0))/2] tensor nu.

Under this final martingale law define I=1_{X_0=d_0}. Multiplying
its martingale identities by 1_{I=i} shows that both conditional
branches use the same Borel coefficient. Their individual one-time
laws need not be the tagged laws from the pre-averaged mixture;
only the combined laws and their initial tag geometry are retained.
This distinction is essential and explicitly part of the conclusion.

## What is still special about LSP

The construction rules out a density proof based solely on the
two-anchor geometry, common full-support initial velocity law,
fixed ellipticity and the ordinary moment bounds. For a prescribed
compact receiving law, the exact conclusion is the cone statement
in AGH1, not an unrestricted spatial statement.

It supplies neither a deterministic nearbinary field with vanishing
original jump energy nor an exact nontrivial label visible in the
current position. The initial tag above is only an initial tag;
it has not been proved immutable under spatial observation. Thus
the sharp-profile and label-retention hypotheses remain genuine
additional constraints. No implication for failure of the requested
Holder estimate is claimed.
