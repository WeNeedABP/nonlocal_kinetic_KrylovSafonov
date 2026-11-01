# Continuity of one packet row and a clock-paid frequency coupling

Date: 2026-11-01. Author/auditor: `/root/direct_route/audit_ock`, checking
and developing the row and common-clock proposals of `/root/direct_route`.
Status: proved auxiliary estimates. No compatible-word spatial L2 upper
bound or zero-frequency tube-exit estimate is asserted.

## PRC1. Exact normalized accepted row

Use nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2, and

    integral [1-cos(eta.w)]nu(dw)=c_(d,sigma)|eta|^sigma.

Fix ONE actual measurable Fourier-variation kernel
mu_(t,w)=|Gamma_(t,w)| with mass at most epsilon<a0, and put q=epsilon/a0.
For eta!=0 the normalized accepted row on full marks (w,n,m) is

    B_(t,eta)(dw,dn,dm)
      =[1-cos(eta.w)]nu(dw)mu_(t,w)(dn,dm)
                               /[a0 c_(d,sigma)|eta|^sigma].

Its total mass is at most q. Write ||.||_TV for the total variation MASS
norm of a signed measure (not half that norm). If

    delta=|eta-eta'|<=|eta|/2,
    u=delta/|eta|,

then uniformly in t and in all packet supports and frequencies,

    ||B_(t,eta)-B_(t,eta')||_TV<=C_(d,sigma) q omega_sigma(u), (PRC1)

where

    omega_sigma(u)=u^sigma,                  sigma<1,
    omega_1(u)=u log(e/u),
    omega_sigma(u)=u,                        sigma>1,

and omega_sigma(0)=0. The row is independent of the incoming spatial
frequency xi. No continuity of Gamma in t or in its mark is assumed.

## PRC2. Complete stable-mark proof of the modulus

Let R=|eta| and delta=|eta-eta'|, with 0<delta<=R/2. The identity

    cos a-cos b=-2 sin((a+b)/2)sin((a-b)/2)

gives, since |eta+eta'|<=3R,

    |cos(eta.w)-cos(eta'.w)|
                    <=C min(R|w|,1)min(delta|w|,1).

The bound on mu_(t,w) therefore reduces the numerator variation to
epsilon times a constant multiple of

    I(R,delta)=integral_0^infinity
          r^(-1-sigma)min(Rr,1)min(delta r,1)dr.

Split the integral into (0,1/R), (1/R,1/delta), and (1/delta,infinity).
The first part is C delta R^(sigma-1), the last part is C delta^sigma,
and the middle part is

    delta integral_(1/R)^(1/delta) r^(-sigma)dr.

After division by R^sigma, these give respectively
C u^sigma if sigma<1, C u log(e/u) if sigma=1, and C u if sigma>1.
This integrates every stable mark scale and yields

    integral |cos(eta.w)-cos(eta'.w)|nu(dw)
                           <=C R^sigma omega_sigma(u). (PRC2)

To pay the normalization, set R'=|eta'|. The remaining variation term
is at most

    q R'^sigma |R^(-sigma)-R'^(-sigma)|
       =q |(R'/R)^sigma-1|<=C q u,

because R'/R lies in [1/2,3/2]. Since u<=C omega_sigma(u) on this
interval, PRC1 follows. The case delta=0 is immediate.

The use of a common mu_(t,w) is essential. Replacing the two packet
measures separately by their total masses would discard this estimate.

## PRC3. Cemetery rows and synchronized embedded words

Adjoin a cemetery mark dagger and form the probability row

    P_(t,eta)=B_(t,eta)+[1-B_(t,eta)(all)]delta_dagger.

Then

    ||P_(t,eta)-P_(t,eta')||_TV
                    <=2||B_(t,eta)-B_(t,eta')||_TV.

A maximal coupling of the probability rows consequently has mismatch
probability at most C q omega_sigma(u). The shared accepted mark is the
SAME complete triple (w,n,m), not just a matched frequency increment.

For a sequence of synchronized row trials, stop on the first mismatch,
joint cemetery outcome, or violation of the relative-closeness hypothesis.
The probability of a common accepted outcome at each trial is at most q.
Hence the expected number of common accepted outcomes is at most q/(1-q),
and the expected number of row trials is at most 1/(1-q). If the relative
distance at every admitted trial is at most u, the total mismatch bound is

    P(mismatch before joint death or exit)
                         <=C q omega_sigma(u)/(1-q).   (PRC3)

This statement alone compares embedded rows at synchronized times. It does
not couple the original waiting times: their total hazard is
a0 c_(d,sigma)|eta|^sigma, which differs between inputs. The next section
pays that difference directly at common physical backward time.

## PRC4. Raw rates and an exact common-time killed-frequency coupling

The positive-word representation has affine backward flights and, at
physical coefficient time t, raw accepted measure

    J_(t,eta)(dw,dn,dm)
                    =[1-cos(eta.w)]nu(dw)mu_(t,w)(dn,dm),

total event hazard lambda(eta)=a0 c_(d,sigma)|eta|^sigma, and killing rate

    d_(t,eta)=lambda(eta)-J_(t,eta)(all)
                         >=(1-q)lambda(eta).

For two inputs in the relative tube |eta1-eta2|<=u|eta1|, u<=1/2,
PRC2 and the radial power difference give

    ||J_(t,eta1)-J_(t,eta2)||_TV
                    <=C a0 q |eta1|^sigma omega_sigma(u),
    |lambda(eta1)-lambda(eta2)|<=C a0 |eta1|^sigma u.

Consequently the sum of the unmatched accepted intensity and unmatched
killing intensity is at most

    C a0 |eta1|^sigma [u+q omega_sigma(u)].             (PRC4)

Indeed the killing-rate difference is bounded by the hazard difference
plus the accepted-mass difference.

Couple the two processes using the COMMON physical backward time. Their
shared accepted measure has density

    min(1-cos(eta1.w),1-cos(eta2.w))

against the SAME nu(dw)mu_(t,w)(dn,dm). Its events apply the same (n,m)
to both states. Their shared killing rate is min(d_(t,eta1),d_(t,eta2)).
The residual accepted measures and residual killing rate cause a coupling
failure. These overlap and residual kernels are measurable directly from
their displayed densities; no selection theorem for an abstract maximal
coupling is needed.

Inside the tube the common killing rate is bounded below by

    c_(d,sigma) a0(1-q)|eta1|^sigma,

because |eta2|>=|eta1|/2. Thus PRC4 is at most

    C [u+q omega_sigma(u)]/(1-q)

times the common killing intensity. Stop at first mismatch, common death,
tube exit, or the initial-time boundary. Optional compensation then gives

    P(mismatch before common death, tube exit, or time boundary)
       <=C [u+q omega_sigma(u)]/(1-q)
       <=C omega_sigma(u)/(1-q).                       (PRC5)

To see the compensation step explicitly, the stopped mismatch count and
the stopped common-killing count are each at most one. The expected
mismatch count is the expected integral of its rate, bounded by the
displayed ratio times the expected integrated common-killing rate; the
latter equals the common-killing probability and is at most one.
This is a comparison of predictable rates, not conditioning compensation
on an uncontrolled future event.

## PRC5. Construction, nonexplosion, and the exact frequency difference

On a finite affine flight, frequencies remain finite and the total hazard
is locally integrable. All full-mark measures above have finite mass at
each finite velocity frequency, despite the infinite stable mark measure.
The joint event rate is at least either marginal event rate, while its
shared accepted rate is at most q times either corresponding marginal
total hazard. Hence the probability that the next joint event is a common
accepted event is at most q, also with time-varying hazards. The number of
common accepted events before stopping has a geometric tail. This rules
out explosion; every individual frequency shift is a finite vector.

Alternatively, first stop at a finite frequency bound and a finite event
count, prove PRC5 there, and remove these stops by the preceding geometric
bound and monotone compensation. The construction keeps the correct
marginal killed-frequency processes up to the first mismatch; after a
mismatch they can be continued separately if a full coupling is desired.

If elapsed backward time is r, then until a mismatch, shared shifts imply

    Delta xi(r)=Delta xi(0),
    Delta eta(r)=Delta eta(0)+r Delta xi(0).            (PRC6)

The potentially very large common shifts cancel exactly from these
differences. This is valid through every matched jump and affine flight.
The time argument of Gamma is identical in the two raw-rate kernels,
so arbitrary Borel dependence on physical time causes no additional error.

At eta1=eta2=0 both raw hazards vanish, and their raw-rate estimates hold
with zero on both sides. The normalized row from PRC1 need not be defined
there. If the relative tube is left immediately or after a matched shift,
the stopping convention applies; no regularity through an unmatched
zero-frequency crossing is asserted.

## PRC6. The remaining spatial covering gate

PRC5 is a coupling for the exact killed FREQUENCY process representing
positive Duhamel words, not a coupling of the physical kinetic sample
paths. It preserves one coefficient and pays both event-row and waiting-
time differences. This is more than the embedded-row estimate PRC3.

It still does not show that tube exit is rare. With terminal eta=0 and
nearby initial spatial frequencies, PRC6 reads Delta eta(r)=r Delta xi.
A common writing shift can bring eta1 close to zero while this difference
is nonzero, forcing exit. Such near-zero resets are precisely where the
free-before payoff can become large. Their occurrence is not bounded by
PRC1 or PRC5 and may not be discarded from an L2 trace estimate.

The unresolved task is a compatible spatial-frequency covering or
occupation estimate paying those tube exits and retained resets. No
factorial word denominator, uniform full-series Sobolev bound, or target
regularity claim follows from the continuity lemma alone.

## PRC7. A global absolute-frequency variant

There is a weaker global consequence which does not stop at the relative
tube boundary. Fix the backward horizon T and two initial frequency
states, and put

    D=|Delta eta(0)|+T|Delta xi(0)|.

Use the same raw-rate common-time coupling, stopped only at mismatch,
common death, or the time boundary. Before mismatch, |Delta eta(r)|<=D.
The radial calculation of PRC2, now using R+D in place of R and without
a relative-smallness hypothesis, bounds the unmatched rate by

    C a0 D^sigma,                                  sigma<1,
    C a0 D[1+q log(1+|eta1|/D)],                    sigma=1,
    C a0 D[|eta1|^(sigma-1)+D^(sigma-1)],            sigma>1.

The first marginal's TOTAL killing rate, including residual killing events,
is at least a0 c_(d,sigma)(1-q)|eta1|^sigma. Its stopped killing count
is at most one. Compensation therefore gives

    E integral_(before stop) |eta1(r)|^sigma dr
                              <=C/[a0(1-q)].         (PRC7)

For sigma<1, integrate the first rate bound directly over a horizon at
most T. For sigma>1, Holder on dr dP gives

    E integral |eta1|^(sigma-1)dr
       <=T^(1/sigma)[C/(a0(1-q))]^((sigma-1)/sigma).

For sigma=1, concavity of log, applied to uniform time times probability
(setting eta1=0 after stopping), gives

    E integral log(1+|eta1|/D)dr
       <=T log[1+C/(a0(1-q)T D)].

Consequently, for 0<D<=1,

    P(mismatch before common death or time boundary)
                       <=C_(d,sigma,T,a0,q) omega_sigma(D). (PRC8)

At D=0 the two processes can be identical. This estimate preserves the
same measurable coefficient and pays all hazard differences globally.
For the positive-majorant law started at the phase origin, the killed
frequency process has payoff one on survival to the initial time; its
characteristic is that survival probability. Hence PRC8 also gives the
corresponding absolute Fourier continuity bound for f_* at a fixed horizon.

This is an absolute-frequency continuity estimate, of the scale expected
from stable moment/tail bounds. It gives no decay as the COMMON frequency
tends to infinity. In particular it is not a substitute for paying tube
exits when a spatial covering argument uses cells whose absolute width
grows with the frequency scale. The compatible-word high-frequency upper
problem remains unchanged.
