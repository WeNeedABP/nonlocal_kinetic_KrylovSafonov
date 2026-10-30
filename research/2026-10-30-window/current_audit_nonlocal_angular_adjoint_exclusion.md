# Independent audit of the positive-flux angular exclusion

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Verdict: **NO_GAP_FOUND** in the stated auxiliary theorem and its
explicitly jointly homogeneous kinetic consequence.

Frozen source: `cutoff_nonlocal_angular_adjoint_exclusion.md`, Git blob
`de94b4b5e03aa17171988dd6d7b3f8d36cb6eb44` (NAE).
This audit does not assert a strict degree gap, a Bellman barrier, or
the unrestricted Holder theorem.

## ANA1. Source and scope check

I read the complete frozen note and independently reconstructed its
flux identity, tail estimate, BV integration, positivity argument, and
homogeneous-coordinate calculation. I also independently opened the
primary source, Loher--Mooney--Mouhot, *From Doblin to Aleksandrov*,
https://hexagonmath.org/pdf/2610.00618v1, Appendix B, printed pages
59--61. Its local angular equation and degree-three exclusion are
correctly credited. The nonlocal theorem is proved in NAE rather than
being attributed to that local result.

The essential restrictions are `1<sigma<2`, increment-even rows, the
weighted angular tail in NAE1.1, positivity of F, and beta>=3. The
kinetic consequence additionally requires joint homogeneity of the
controlled collision measure, not merely homogeneity of the state
measure. These restrictions remain explicit.

## ANA2. Full-mark flux and absolute integration

Write nu(dw)=|w|^(-1-sigma)dw. The paired Taylor formula, followed by
evenness in w, gives

    L_a phi(v) = integral_0^1 integral
       (1-theta) w^2 phi''(v+theta w) a(v,w) nu(dw)dtheta.

The substitution y=v+theta w gives exactly the factor
theta^(sigma-2). Consequently the kernel in NAE2.1 has no missing
factor two and lies between

    lambda |y-v|^(1-sigma)/[sigma(sigma-1)]
    and Lambda |y-v|^(1-sigma)/[sigma(sigma-1)].

Against |phi''|, its integral is bounded on bounded departure sets
because sigma<2. At large departure velocity it is bounded by a
constant times (1+|v|)^(1-sigma). NAE1.1 therefore pays absolute
Fubini over every mark, including the large marks. This proves both
H in L1_loc and L_a^*F=H'' without any density of F or mark regularity.

The dyadic average A_R is uniformly dominated by the same weighted
tail. In the intermediate region |v| comparable with R, integrating
the local power singularity costs O(R^(1-sigma)); away from it the
direct distance bound gives the same estimate. For each fixed v the
average tends to zero. Dominated convergence therefore proves

    R^(-1) integral_R^(2R) H(y)dy -> 0.

No pointwise decay of H is needed.

## ANA3. The measure-valued angular integration is exact

The signs of the angular distributional equation are

    H''+(y^2F)'/p+c_beta yF=0,
    J=H'+y^2F/p,       J'=-c_beta yF.

Thus J has a locally BV density as a distribution, and H'=Jdy-y^2F/p
is a Radon measure. The initially L1 function H has a locally BV
representative with finite one-sided values at zero. Nonnegativity
holds also for its right-continuous representative.

With I(y)=integral_(0,y] vF(dv), M(y)=integral_(0,y]v^2F(dv), the
right-continuous identity is

    H(y)=H_0+j_0y-c_beta y I(y)+d_beta M(y).

In particular an atom at y>0 contributes a jump
(-c_beta+d_beta)y^2F{y}=-y^2F{y}/p, exactly as required by H'.
The atom at zero is annihilated by y and y^2, and introduces no omitted
boundary term.

For beta>=3, M<=yI and d_beta>=0 imply

    0<=H(y)/y<=H_0/y+j_0-I(y)/p.

This forces I(infinity)<infinity. Applying dominated convergence to
(v/y)1_(v<=y) against the finite measure vF(dv) proves M(y)/y->0.
The resulting limit of H(y)/y cannot be positive, by the dyadic-mean
limit; positivity rules out a negative limit. Hence
j_0=c_beta I(infinity), and the exact formula makes H(y)>=H_0.
The same dyadic limit forces H_0=0.

Any positive mass of F on a compact set separated from zero supplies
a strictly positive lower bound for H just to the right of zero,
contradicting that BV right limit. An atom at zero would instead force
H(y) to diverge as |y|^(1-sigma), contradicting local BV boundedness.
These arguments exhaust every positive Radon measure. The angular
exclusion is therefore complete.

## ANA4. Homogeneous kinetic interface

For x=s^p, v=sy, joint homogeneity gives

    dmu=s^(p-beta)ds F(dy).

The separated-test transport derivative is

    (y/p)s^(1-sigma)zeta'(s)phi(y)
      -(y^2/p)s^(-sigma)zeta(s)phi'(y).

Multiplication by the radial measure produces weights s^(2-beta) and
s^(1-beta), respectively. Radial integration by parts gives the
coefficient (beta-2)/p with the sign in NAE1.3. Stable scaling of the
collision operator produces the same s^(1-beta) weight. No coordinate
Jacobian is lost: the exponent p-beta is the disintegrated measure
exponent, not a density with respect to dx dv.

Local finiteness on a compact rectangle meeting x=0 and 1<=v<=2
gives the angular tail integral with weight y^(beta-sigma-2), by
integrating s from 1/y to 2/y. For beta>=3 this dominates the required
y^(1-sigma) weight. The negative-velocity rectangle pays the other
tail. Reflection eliminates x<0 after the x>0 argument.

On the remaining line x=0, tests chi(x)psi(v) with chi(0)=0 and
chi'(0)=1 have exactly zero collision contribution. Their transport
term is integral v psi(v)mu({0},dv); varying psi compactly away from
zero removes all remaining support. The excluded origin is never
silently reintroduced.

## ANA5. What is still needed

The audited theorem excludes beta>=3. It does not by itself prove
that admissible degrees have a structural upper bound strictly below
three: that requires normalized compactness of homogeneous state and
collision measures, including tails at the angular ends. A universal
Bellman barrier further requires a separation argument and full-mark
radial integration. The theorem cannot be extended to sigma<=1 by
the same displayed positive flux, whose theta integral then diverges.

Audit independence disclosure: before the source was frozen I had
discussed the general positive Taylor-flux mechanism elsewhere in the
window. I did not supply NAE's angular BV/dyadic-mean exclusion, and
the reconstruction above checks its actual stated proof independently.
