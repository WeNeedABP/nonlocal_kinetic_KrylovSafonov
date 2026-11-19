# Relative sign smoothing gives all-order preterminal path equivalence

Date: 2026-11-19. Author: /root/kinetic_mollification.
Status: new auxiliary actual-law and common-component candidate;
independent audit requested. The relative denominator was suggested
by /root after the constant-mark regularizer calculation below.
This note gives a concrete common terminal PHASE component for two
entrances using the SAME focusing row. It does not prove that its
mass exceeds the native receiving/source losses.

## 1. Exact inherited focusing source

Use the complete remaining-time stable construction in
mollification_remaining_time_stable_smoothing.md, frozen blob
c4d19502b439f8e5c936203ae15d5316093458c6, independently audited at
../audits/challenge_audit_remaining_time_stable_smoothing.md,
90f82f2b13da1e0808a9772a3ac2674f6fb60d85.
Write c=T-t, J_cw=(cw,w), and retain its H,U,phi,F,P_c,V.
The input may be the UNION of two original nonnegative fields, so
V and the row selected below do not use an immutable entrance tag.

The same proof permits any fixed finite M>0 in
phi(u)=min(u^beta,M^beta), instead of restricting M<=1: that earlier
restriction only simplified an absolute square-Dini logarithm. The
relative estimates below do not depend on M. Still take
0<beta<min(1/2,sigma/2) and ST<M/2.

At every preterminal sender V>0, since F>=(Sc)^beta. The extracted
constant-intensity kinetic stable component gives

    |D_(J_c e_v)V|<=C l(c)^(-1)V,
    |D_(J_c e_v)^2V|<=C l(c)^(-2)V,                 (P1)
    l(c)=[(c/2)a(c/2)]^(1/sigma)
      comparable to epsilon Q0^(-1/2)
                       c^(r+1/sigma)log(eT/c)^(-p/2).

Here 0<l(c)<1, and every parameter is as in the frozen source note.
In particular its r satisfies
r beta(2-sigma)>(1-beta)sigma/2. The full original receiving values
and all source/cutoff charges remain unchanged.

Let m=(u_*+ell)/2, r_*=(u_*-ell)/2 and b(t)=m+a(c). The inherited
source BEFORE sign regularization is

    partial_t V+P^-V+a(c)L_(J_c)V+Rbar
       <=a_0(t)V+C j(c)+Bbar(t,z),                 (P2)

where Rbar>=0 contains precisely the convolved original contact costs,
a_0 and j are integrable, and Bbar is the explicitly paid inward-cutoff
source. None is replaced by an unaveraged cost at the actual center.

## 2. Relative regularizer: finite source and unweighted square action

Choose a positive continuous e(c)<=1 on 0<c<=T, and put

    D_w=delta_(J_cw)^2 V(t,z),
    q(t,z,w)=b(t)-r_* D_w/sqrt[D_w^2+e(c)^2 V(t,z)^2]. (P3)

The row is increment even, between ell and u_*+1, and smooth in phase
at every preterminal time. It is the SAME row for all entrances into
the declared union field. Its value at the deterministic time T may
be assigned arbitrarily within the interval; no continuity at T is
needed or claimed for this relative formula.

For |w|<=l(c), the first bound in (P1) compares V along its receiving
segment and the second gives

    |D_w|<=C V(t,z)|w|^2/l(c)^2.                    (P4)

The exact positive error relative to P^-V+aL is

    (r_*/2)int [|D_w|-D_w^2/sqrt(D_w^2+e^2 V^2)]nu(dw).

The bracket is at most min(|D_w|,eV). Apply (P4) on the inner ball,
and the second bound on ALL remaining marks. The complete radial
integral gives

    Error_sign(t,z)<=C e(c)^(1-sigma/2)l(c)^(-sigma)V(t,z)
                           =:a_e(t)V(t,z).          (P5)

Thus this source is MULTIPLICATIVE. In particular the crude divergent
bound eV integral nu on all small marks is never used.

On the same inner ball,

    |q-b|^2<=r_*^2 min(1,C|w|^4/[e(c)^2 l(c)^4]).

The exterior uses only |q-b|<=r_*. Integration over every mark proves

    sup_z int |q(t,z,w)-b(t)|^2nu(dw)
                         <=C e(c)^(-sigma/2)l(c)^(-sigma)
                         =:I(t).                    (P6)

This is the UNWEIGHTED full Levy square action, stronger than a critical
square-Dini action. It is finite for EVERY sigma<2. The change from
SDE32's mark-power regularizer is material: no condition kappa>sigma
is imposed, because the actual smooth curvature pays (P5).

For example, choose

    e(c)=e0(c/T)^k, 0<e0<=1,
    k>2r sigma/(2-sigma).                            (P7)

Then a_e is integrable through the focus, while I is integrable on
every fixed preterminal interval. The latter is not generally integrable
on the entire [0,T]. No full-horizon path equivalence is asserted.

## 3. The literal source estimate survives this row change

Equations (P2)--(P5) give

    partial_t V+L_q V+Rbar
              <=[a_0(t)+a_e(t)]V+C j(c)+Bbar(t,z).   (P8)

Let A(t)=integral_0^t(a_0+a_e). It is finite and continuous through T
under (P7). The inherited actual-law construction, or the equivalence
construction in the next section before each T-delta, gives for an
honest buffered source exit theta=tau wedge T,

    E[e^(-A(theta))V(theta,Z_theta)]
      +E int_0^theta e^(-A(t))Rbar(t,Z_t)dt
       <=E V(0,Z0)+C int_0^T j(c)dc
                                    +E int_0^theta Bbar(t,Z_t)dt. (P9)

At own zero birth, the initial bound remains
(ST)^beta+C epsilon^(2beta)T^(2r beta). The source/cutoff term vanishes
j-first at fixed alpha exactly as in the frozen note. Every exit value
is literal. The terminal field at each fixed original/native alpha is
still min(g(T,X_T,V_T)^beta,M^beta), with both original contact
coordinates focused. An outer-alpha terminal trace is not inferred.

One can construct the full q-law first and use source stopping only
for (P9). It need not switch its feedback row after that stop. This
is useful for the common continuation below: it keeps one globally
specified Markov feedback for all entrance populations.

## 4. Preterminal likelihood construction and uniqueness

Fix 0<t0<T. Set A_I=integral_0^t0 I(t)dt<infinity.
Use as reference the additive kinetic process with deterministic
increment-even multiplier b(t), starting at any prescribed phase.
Its jump measure N has compensator b(t)nu(dw)dt. On this SAME
canonical path, put

    theta(t,w)=q(t,Z_(t-),w)/b(t)-1.

It is predictable, bounded, and bounded away from -1. Equation (P6)
gives a deterministic upper bound on integral theta^2 b nu dt.
The compensated-jump stochastic exponential with integrand theta
therefore exists and is a strictly positive true martingale. For
completeness, finite annuli give

    L_t=exp[int log(1+theta)N-int theta b nu dt].       (P10)

Their second moments obey E L_t^2<=exp(C A_I) by the jump product
rule and Gronwall. Their omitted-core quadratic integrals tend to zero,
so their stochastic integrals and exponentials converge in L2 on each
fixed preterminal interval. The positive lower bound on 1+theta and
finite quadratic integral make log L_t finite, giving strict positivity.
The same calculation for L_t^(-1) yields

    E_reference L_(t0)^(-1)<=exp(C A_I).             (P11)

Its drift is L^(-1) theta^2/(1+theta) against b nu, so the constant
uses only the declared stable interval.

Tilting by L gives compensator q(t,Z_(t-),w)nu(dw)dt. Every symmetric
annular drift correction is exactly zero because both q and b are
even in w. The canonical relation X'=V and absence of a continuous
velocity martingale are unchanged. This constructs the actual q-law
on [0,t0]. No added deterministic velocity drift is suppressed.

Conversely, on any q-law the inverse predictable likelihood has finite
deterministically bounded quadratic action by (P6) and changes the
compensator to b(t)nu. The additive reference law is unique, as its
deterministic Fourier martingale equation gives its independent
increment characteristic function. The likelihood is a functional
of the canonical phase path and its actual jumps. Hence the q-law
is unique on [0,t0]. The argument works from every time s<t0 and
every starting phase.

For t0 increasing to T these unique laws are consistent. The uniform
stable characteristic bounds give tight full paths and a cadlag
terminal limit with no jump at the deterministic time T. Equivalently,
first extend the bounded feedback arbitrarily at T and take the
finite-annulus limits on the full compact interval; every preterminal
restriction is the unique law just constructed, and the terminal
state is its left limit. Thus the full law is unique as well, although
it need not be equivalent to the reference at T.

At every deterministic preterminal restart, conditional laws solve the
same uniquely specified martingale problem from the actual current
phase. They therefore give a common transition kernel. Only this
deterministic-time Markov consistency is needed below; no unproved
strong solution or pathwise uniqueness is used.

## 5. An explicit common phase component before and AT the focus

Take two entrances in a fixed compact phase set. For the additive
reference process, there is a common probability measure nu0 and
beta0>0 such that at time t0

    P_reference^i(Z_(t0) in dz)>=beta0 nu0(dz), i=0,1. (P12)

This can be checked directly from Hou--Zhang's constant-isotropic
kinetic stable lower bound. Split the deterministic row b=m+a into
its constant m process and an independent remaining process. The
latter has at least one half its mass in a fixed compact by its
structural stable moment bound. The constant process has a strictly
positive lower density on the difference of that compact, a fixed
target ball, and the two free-flight entrance compacts. This yields
(P12). For bounded entrances and 0<t0<=1, the displayed primary
kernel profile also permits the crude explicit choice

    beta0>=c t0^(d+2sigma+2).                        (P13)

To see the exponent, on a fixed compact the scaled profile is bounded
below by c t0^(2(d+sigma)(1+1/sigma)); multiply by the density prefactor
t0^(-d-2d/sigma). The remaining-noise compact may be fixed uniformly
for t0<=1, and the target ball has fixed positive volume.

Let r_i be the endpoint density of the q-law relative to its own
reference endpoint measure. Conditional Jensen and (P11) give

    int r_i^(-1) dP_reference^i<=exp(C A_I).

By (P12), integral r_i^(-1)dnu0<=beta0^(-1)exp(C A_I).
Choose delta0=beta0 exp(-C A_I)/4. Markov's inequality shows that
both r_i are at least delta0 on one nu0-set of mass at least one half.
There each q endpoint law dominates delta0 beta0 nu0. Consequently
its common phase component has mass at least

    omega0=(beta0^2/8)exp(-C A_I)>0.                 (P14)

The constants are uniform in the original classical and native
indices at FIXED declared smoothing/metric/source parameters.
No total-variation closeness to the reference was assumed.

Because the TWO laws use the SAME feedback q, propagate this common
component by the common transition kernel from t0 to T. Positive
kernels preserve its mass. Thus their literal terminal phase laws
also have a common component of mass at least omega0. Its terminal
image may be singular; terminal absolute continuity is unnecessary
for this conclusion. This is an actual common component for one
row, not the invalid inference of terminal overlap from EAD occupation.

If the rows were selected separately from two own envelopes, this
last propagation would fail. Preterminal equivalence for each row
would still give a common component at t0, but it would not supply
a common continuation to T. The same-union-row premise is essential.

## 6. Explicit source/action calibration and the remaining parameter loop

For t0=T/2 and (P7), define

    D0=epsilon^(-sigma)Q0^(sigma/2)T^(-r sigma)
       =Q0^(sigma/2)[epsilon T^r]^(-sigma).

The estimates above give, with fixed r,k,p,sigma constants,

    integral_0^T a_e(t)dt<=C D0 e0^(1-sigma/2),
    A_I<=C D0 e0^(-sigma/2).                         (P15)

Thus if one chooses e0 to certify a prescribed reaction budget b_*>0,
the sufficient action bound obtained from these estimates is of size

    C D0^(2/(2-sigma)) b_*^(-sigma/(2-sigma))         (P16)

when b_* is smaller than a fixed multiple of D0. This is a calibration
of the CERTIFICATES, not a lower bound on every actual law's action.
The source reaction can be made arbitrarily small, but the explicit
common-component lower bound (P14) deteriorates exponentially in
that action bound.

To turn (P14) into the target contradiction, the same union law must
retain its two initial native colours on disjoint low original sets
with total failure strictly below omega0. A standard finite-height
ledger gives losses involving its full source budget divided by the
height and by the receiving-flip margin. The original positive S T
source has not disappeared in (P9).

The native sharp-modulus geometry does permit exclusion of TWO low
original/envelope colours with a sufficiently sharp FIXED metric;
raw pointwise fidelity delta^alpha/alpha is not necessary for that
exclusion. However increasing the allowed normalized height can force
that fixed metric to sharpen exponentially in the height. Its Q0
then enters D0, while the overlap is exponential in the resulting
action. Neither (P9) nor (P14) proves that this parameter loop closes.

The all-order path-equivalence mechanism is the new concrete result.
The remaining mathematical action is to obtain a relative receiving-
source or colour-retention estimate that beats the DISPLAYED common
mass on this SAME row, with the averaged original contacts and all
literal source exits retained. No generic one-contact Jacobian entropy
is used; the historical contact-fan obstruction remains applicable to
that different route.
