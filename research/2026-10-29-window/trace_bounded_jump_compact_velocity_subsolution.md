# A bounded-jump subsolution with compact initial velocity support

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: analytic construction, awaiting independent audit. The passage
from its finite positive source to an actual law is a separate
subsolution-realization lemma for a fixed truncated stable operator.

Input: the stationary profile from
`coupling_nonlocal_adjoint_non_l2_stationary_density.md`, frozen blob
`292227a25792001eea041490b653049cc5182ca5`, or the general profile
hypotheses NTP1 with 2<gamma<1+sigma and 1<sigma<2.

## BCV1. Statement

Use p=1+sigma and write F=a mu. Fix the jump cutoff R_j=4, and let

    I^j f(v)=integral_{|h|<=4}
        [f(v+h)-f(v)-h f'(v)] |h|^(-1-sigma)dh,
    L^j=v partial_x+a(x,v) I^j.

The fixed positive normalization of the input stable operator is
understood in I^j as well. Choose an even C-infinity cutoff chi such
that chi=1 on [-1/2,1/2], chi>0 on (-1,1), chi=0 outside [-1,1], and
chi is nonincreasing on [0,infinity). Set

    eta(x)=exp(-sqrt(1+x^2)),
    Z=integral eta(x)chi(v)mu(x,v)dx dv,
    q=Z^(-1)eta chi mu.                            (BCV1.1)

Then q is a probability density with compact velocity support and
all polynomial phase moments. It retains the spatial lower bound
c |x|^((1-gamma)/p) near zero. Moreover,

    (L^j)*q is an L1 function,
    (L^j)*q>=-Cq,
    integral (L^j)*q=0.                            (BCV1.2)

The positive source S=Cq+(L^j)*q is integrable, has mass C, is supported
in |v|<=5, and has all polynomial phase moments. Thus

    partial_t(e^(-Ct)q)
       =(L^j)*(e^(-Ct)q)-e^(-Ct)S                 (BCV1.3)

is an exact finite-source subsolution. The ratio S/q is not asserted
bounded and is undefined outside q's support; a bounded-killing
argument cannot replace the finite-source realization interface.

## BCV2. Product formula and the omitted large marks

Let I^far=I_sigma-I^j. The stationary input gives

    (L^j)*(eta chi mu)
       =eta [I^j,chi]F-eta chi I^far F
                           -v eta'chi mu.         (BCV2.1)

For |v|<=1 and |h|>4 one has |v+h|>3>|v|. The profile comparison
therefore gives F(x,v+h)<=C F(x,v), uniformly in x. Since the far
mark rate is finite and its odd compensation vanishes,

    |I^far F(x,v)|<=C F(x,v),  |v|<=1.            (BCV2.2)

Also |eta'/eta|<=1 and |v|<=1 wherever chi is nonzero. Hence the
last two terms of (BCV2.1) are bounded below by -C eta chi mu.
The missing large-mark channel creates no singular negative import
on this compact velocity core.

## BCV3. The cutoff commutator is bounded below by -C chi F

For fixed x put r=|x|^(1/p). The profile assumptions imply

    F(x,v) comparable to (r+|v|)^(-gamma),
    |F_v|<=C(r+|v|)^(-gamma-1),
    |F_vv|<=C(r+|v|)^(-gamma-2).                   (BCV3.1)

The commutator is the symmetric principal value of

    integral_{|h|<=4}[chi(v+h)-chi(v)]
                                  F(x,v+h)|h|^(-1-sigma)dh.
                                                               (BCV3.2)

A negative integrand can occur only when |v+h|>|v|, because chi is
even and decreasing. On that region F(x,v+h)<=C F(x,v). This sign
fact isolates the only potentially large inward fibre mass, which
has a favorable sign.

If |v|<=1/4, all marks |h|<=1/4 leave chi equal to one. Every negative
remaining contribution has a finite mark rate and F(v+h)<=C F(v),
so the commutator is at least -C F(v)=-C chi(v)F(v).

For |v|>=1/4, a sufficiently small fixed neighborhood of v stays
away from velocity zero. On that neighborhood F, F_v and F_vv are
bounded respectively by C F(v), C F(v), C F(v), uniformly in r.
Symmetrization and Taylor's theorem therefore bound the small-mark
negative contribution by C F(v). On the remaining marks, the
outward sign fact again gives a lower bound -C F(v). On each compact
subinterval |v|<=1-delta, chi is bounded below, so this is the claimed
-C_delta chi F bound.

It remains to make the bound uniform as |v| approaches one. This
boundary region actually has a positive commutator. For |v| sufficiently
close to one, the fixed receiving interval y in [-1/4,1/4] contributes
at least c F(v): chi(y)=1, chi(v)<=1/2, F(y)>=c'F(v), and its marks
have lengths between fixed positive constants below four.

Here is the comparison with all possible negative terms. Choose a
small fixed epsilon>0. On |h|<=epsilon, for |v| near one, both
chi' and chi'' are as small as desired because chi is smooth and
flat at the edge of its support. The symmetrized contribution in
absolute value is at most

    C F(v) epsilon^(2-sigma)
          sup_{||y|-1|<=2epsilon}(|chi'(y)|+|chi''(y)|).

First choose epsilon so this is less than cF(v)/4. On marks with
|h|>epsilon, every negative contribution is at most C chi(v)F(v)
times the finite epsilon-truncated rate. Now restrict v still closer
to the boundary so that this is less than cF(v)/4. The fixed inward
contribution then dominates, giving [I^j,chi]F>=cF(v)/2>=0 there.
The negative boundary is identical, using the uniform profile bounds;
no evenness of F is needed.

Consequently

    [I^j,chi]F>=-C chi F                          (BCV3.3)

on the support of chi. Outside that support q=0 and
(L^j)*q=eta I^j(chi F)>=0 directly. Combining this with BCV2 proves
the global lower bound in (BCV1.2).

## BCV4. Integrability and the distributional interfaces

The factor eta F belongs to L1 on the whole phase plane. Its velocity
integral is C |x|^((1-gamma)/p), locally integrable at zero because
gamma<p+1 and exponentially integrable at infinity after eta.
Also eta |F_v| belongs to L1, since its velocity integral is
C |x|^(-gamma/p), locally integrable because gamma<p.

Use the identity

    [I^j,chi]F=F I^j chi+Gamma^j(chi,F),
    Gamma^j(chi,F)
       =integral_{|h|<=4}[chi(v+h)-chi(v)]
                       [F(v+h)-F(v)]|h|^(-1-sigma)dh.

The first term is integrable after multiplication by eta because
I^j chi is bounded. For |h|<=1 the fundamental theorem of calculus
and bounded chi' give

    integral eta |chi(v+h)-chi(v)| |F(v+h)-F(v)|dx dv
       <=C h^2 integral eta |F_v|dx dv.

This is integrable against the stable kernel since sigma<2. The
remaining marks 1<|h|<=4 have finite rate and are controlled by
the L1 norm of eta F. Thus eta Gamma^j is absolutely integrable.
The commutator has an actual L1 representative, and truncated
identities converge by these bounds in distributions. There is no
discarded phase-origin defect.

The far-mark term in (BCV2.1) is L1 by (BCV2.2), and the transport
weight term is bounded by a constant times q. This proves the full
L1 assertion. Multiplying the preceding estimates by any polynomial
in x still gives finite integrals because of eta. The velocity
support of (L^j)*q lies in [-5,5], since q is supported in [-1,1]
and jumps have size at most four. Hence the source has every
polynomial phase moment as asserted.

Finally test by chi_R(x,v)=chi_0((x,v)/R) with chi_0 a standard
compact cutoff. The transport error tends to zero because q has a
finite first velocity moment. The bounded-jump generator satisfies
||I^j chi_R||_infinity<=C R^(-2), using its finite second mark
moment. Since (L^j)*q is L1, this proves zero total mass.

## BCV5. What a finite-source realization would imply

A valid realization of (BCV1.3) yields a driftless kinetic law with
jump compensator

    a_t |h|^(-1-sigma) 1_{|h|<=4} dh dt,
    lambda<=a_t<=Lambda,

and actual marginals dominating e^(-Ct)q. Its spatial occupation
then fails to be L2 on every rectangle intersecting the line x=0.
A countable bounded spatial mixture makes these lines dense while
preserving compact initial velocity support and all polynomial
phase moments. Conditional state averaging and nonlocal
superposition can recover a common Borel time-and-state coefficient
without altering one-time laws.

Unlike an operation that conditions away large jumps in an existing
law, the construction starts with an exact subsolution for the
truncated operator. Thus the favorable marginal lower bound is
proved for that operator at the PDE level. Nevertheless the
finite-source realization itself must be checked for a fixed
truncation radius; scaling stable amplitudes would change that
radius and is not a valid substitute.

The initial spatial measure is a density with a singular phase core,
not the two spatial atoms of LSP. This result therefore tests a
generic moment/pressure argument, and does not dispose of the
special tagged initial geometry. It yields no immutable spatial
label and no counterexample to the exact Holder target.
