# SCD36 — An exact signed Cauchy current and the missing chronological debit

21 November 2026. Author: `/root/direct_proof`.

**STATUS:** elementary frozen-prior calibration; independent audit
requested. This is not a native HSP continuation or a counterexample to
the exact target. Its purpose is to identify a necessary ingredient of
any proposed charge of the normalized signed current to actual receiving
height concavity debits.

FNC36 already constructs one fixed prior with finite unnormalized and
divergent normalized positive-before-mark current. RFA, blob
`3da73618f27b9ac7c6d38ca000e4152c2ed4ce65`, already has a full signed
tempered-ballistic frozen-family obstruction. The calculation here is a
short exact formula for the full signed **standard SFC** current; it
does not replace either result or assert their stronger conclusions.

## 1. Exact one-dimensional computation

Put `nu(dw)=|w|^(-2)dw`. Its symmetric generator has Fourier multiplier
`-pi |eta|`. Use the SFC copy intensity and physical bounds

    A=1/pi,       lambda=2/pi,       Lambda=4/pi.       (SCD1)

At copy age h=1 the velocity marginal is the standard Cauchy density.
Write `P_s(v)=s/[pi(v^2+s^2)]`. In the spatially homogeneous intermediate
calculation, take equal tagged masses with observed velocity densities

    p_0(v)=P_s(v)/2,          p_1(v)=P_t(v)/2.

Their Brier ambiguity is exactly

    D(s,t)=integral p_0 p_1/(p_0+p_1)dv
          =sqrt(s t)/[2(s+t)].                         (SCD2)

Indeed the integrand is `s t/[2pi(s+t)(v^2+s t)]`.
Give the two source tags the respective physical rows lambda and Lambda.
The residual rows after the SFC cancellation are `lambda-A=1/pi` and
`Lambda-A=3/pi`. Since `L_0 P_s=pi partial_s P_s`, their velocity
semigroup increases the two Cauchy widths at rates 1 and 3. Thus the
complete signed purity current, with every negative collision retained,
is

    T(s,t)=-(partial_s+3 partial_t)D(s,t).             (SCD3)

This is also obtained by integrating the exact CBR paired integrand

    j=b(1-b)(2/pi) S-[(1+2b)/(4pi)](S^2+A_odd^2)

against `p nu(dw)dv`, where `b=p_1/p`,
`S=b(v+w)+b(v-w)-2b(v)`, and
`A_odd=b(v+w)-b(v-w)`. No positive part is taken in SCD3.

At `s=1,t=2`,

    (partial_s+3 partial_t)log D
       =(1/2-1/3)+3(1/4-1/3)=-1/12,
    D=sqrt(2)/6,          T=sqrt(2)/72>0.              (SCD4)

These observed scales come from the fixed velocity priors `delta_0`
and `P_1(v)dv` under the same age-one SFC observer. Spatial Lebesgue
measure is used only for this intermediate computation, not as a
finite source law. The two row values there are temporarily attached
to the tags. The next step gives one finite prior and one common
source-position row.

## 2. A finite atomic phase prior preserves strict full signed positivity

The standard SFC density `k_1(x,v)` is positive and smooth. Its verified
relative first/second vertical score bounds imply

    L_0^v k_1 in L^1(R^2).                             (SCD5)

For clarity, pair increments of magnitude at most one and use
`||partial_v^2 k_1||_1<infinity`; for larger increments use
`||k_1(.-w)-k_1||_1<=2`. Both stable mark integrals are finite.

For positive tagged densities define

    T(p_0,p_1)=-integral [b^2 alpha_0 L_0 p_0
                              +(1-b)^2 alpha_1 L_0 p_1],
    alpha_0=1/pi,       alpha_1=3/pi.                 (SCD6)

This expression is the same full signed current as SCD3. If `p_i^n`
and `L_0 p_i^n` converge in L1 to `p_i` and `L_0 p_i`, with the limiting
total density positive almost everywhere on its support, then SCD6
converges. Pass to an almost-everywhere subsequence for the densities;
the coefficients `b^2,(1-b)^2` lie in [0,1], converge where the limiting
density is positive, and are dominated against the limiting integrable
generator densities. On a zero-density region the limiting generator
must be zero in the uses below. The L1 error in the generator terms is
bounded directly. The same argument for every subsequence proves
convergence of the whole sequence.

First use the spatial probability `g_L(x)=1_[-L,L](x)/(2L)` for both
colors, independently of their preceding velocity priors. With
`g(y)=1_[-1,1](y)/2`, change coordinates `x=L y`. Translation
continuity of g in L1 and the integrability of k_1 show that

    L p_(i,L)(L y,v) -> g(y) P_(s_i)(v)/2 in L1(dy dv).

The same convergence holds after applying `L_0^v`, by SCD5 and the
identical translation argument for its signed integrable kernel.
The limiting generator density vanishes where g vanishes. SCD6
therefore converges to the value in SCD4. Choose one finite L for
which the signed current is still strictly positive.

Next truncate and normalize the color-one Cauchy prior on a compact
velocity interval. This changes its probability in total variation
by a quantity tending to zero. Convolution with k_1 and with
`L_0^v k_1` consequently converges in L1, so strict positivity survives
for one finite truncation.

Finally approximate both compact spatial laws by finite atomic laws
on **disjoint** finite spatial grids, and approximate the compact
velocity laws by finite atomic laws. Translation is continuous in L1
for both k_1 and `L_0^v k_1`; integrating the translations against weakly
convergent measures on a common compact support therefore gives the
required L1 convergences. One finite approximation retains `T>0`.
Call it `mu_*`. Its opposite-color spatial supports `S_0,S_1` are finite
and separated by a distance `delta_x>0`.

Choose one smooth `q(x) in [lambda,Lambda]` with `q=lambda` on S_0
and `q=Lambda` on S_1. The genuine common physical row

    K(x,v,v+w)=q(x)|w|^(-2)                            (SCD7)

is increment even and has the fixed bounds SCD1. At the frozen prior
mu_* its posterior coefficients are exactly those used in SCD6,
because every color-zero source has row lambda and every color-one
source has row Lambda. We have thus proved strict positivity of the
**full signed kinetic SFC current** for one finite atomic phase prior
under a common, smooth source-position multiplier. There is no
unjustified replacement of the full kinetic observer by its velocity
marginal: that marginal appears only in the limiting spatially
homogeneous calculation, and SCD5 pays the finite approximation.

## 3. Every instantaneous true receiving height debit can be zero

Choose a finite constant M sufficiently large in terms of delta_x and
the finite supports. At this one time define extended phase fields

    H_i(x,v)=M if x in S_i, and +infinity otherwise.   (SCD8)

They are nonnegative and lower semicontinuous. On every true physical
receiving edge of color i, position stays in S_i and hence both the
departure and receiving heights are exactly M, for **all** receiving
velocities. The same is true for any fresh common-rho receiving
subchannel. For every differentiable concave height transform phi,

    phi(M)+phi'(M)(M-M)-phi(M)=0.                     (SCD9)

In particular each logarithmic, bounded-resolvent, or power concavity
jump debit vanishes identically. This statement holds before averaging
over any marks or observers.

The static native-form phase gap is nevertheless satisfied: for all
opposite finite phase points,

    d_kin((x,v),(y,u))=|v-u|+|x-y|^(1/2)
                  >=delta_x^(1/2).

Increasing M if necessary gives
`log_+(1/d_kin)<=C(1+H_0+H_1)` with any preassigned positive structural
constant C. Both own and common-rho receiving first-height moments
are finite. Yet SCD4--SCD7 give `T>0`, and therefore `Q>=T>0` for the
positive-before-mark current Q as well.

Consequently a purely instantaneous inequality charging T, Q, T/D,
or Q/D only to these actual receiving height concavity debits cannot
follow from full ellipticity, a common row, the static phase gap, and
finite receiving heights. Any successful charge must use an additional
term or hypothesis involving chronology, spatial transport, the native
field equations, or selection of the evolving source.

This does not contradict a chronological charge. The fields in SCD8
are finite only on fixed spatial fibres; transport immediately leaves
those fibres. No claim is made that they remain native fields for an
actual interval or that a constant augmented height can retain their
trace. The example is also **not** a common-rho birth prior: the two
frozen tagged velocity laws differ. The separate common-rho receiving
subchannel is used only to check the instantaneous debit and geometry.

## 4. Dependencies and boundary of the result

- SFC, `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`: exact reflected
  kinetic copy, residual-row normalization, and verified relative scores.
- CBR, `5dd3b3572b229db29b7b87e036d95964a0d24507`: complete paired
  Brier current and genuine fresh-receiver scope.
- FNC36 v2, `0e833ed4eefa809585cc031d2b9a25388f23fd11`: distinct
  one-fixed-prior normalized-current construction.

No whole-multiscale **signed** lower bound is asserted. Its negative
contributions outside a chosen dominant cluster would require a
separate proof. The exact unrestricted mathematical target remains
unresolved.
