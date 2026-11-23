# Fine forecast grids require a diverging genuine stable clock

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **FGC35**.
Status: **proved auxiliary obstruction; independent audit requested**.

The cheap instantaneous forecast-rounding kernels in FLV35 and
SCE35/SNC35 cannot in general be replaced by zero-drift, full
stable-comparable velocity excursions with a uniformly bounded expected
operational clock. This note proves a quantitative obstruction, using
one velocity projection only. It applies to arbitrary adapted even
auxiliary rows and keeps every actual failed exit.

It does not prove communication for arbitrary HSC laws: their actual
contact sets need not be forecast grids. It does not cover added
auxiliary velocity drifts, as in DAH35.

## 1. A uniformly admissible one-sided power

Fix the one-dimensional projected row bounds

    0<ell<=a(w)<=M,       a(w)=a(-w),       0<sigma<2.

There is a fixed p in (0,sigma), depending only on these bounds and
sigma, such that

    L_a (z_+^p)(z)>=0,       z!=0,                         (FG1)

for EVERY permitted frozen row a. At z=0 the positive integral is
infinite; we will use only smooth regularizations.

For completeness, at z=1 the negative paired increment has uniformly
bounded integral as p increases to sigma from below. Near w=0 its
second derivative gives an integrable O(w^2) bound, on a fixed middle
annulus it is bounded, and for sufficiently large |w| the paired
increment is positive. The positive tail, by contrast, has size
c/(sigma-p)-C. Therefore

    ell P_(z_+^p)(1)-M N_(z_+^p)(1)>=0

when p is sufficiently close to sigma. Scaling gives FG1 for z>0.
For z<0 the source value is zero and all receiving increments are
nonnegative. This is the one-sided power mechanism in PFS35,
`contact_one_sided_power_barriers_and_forecast_spreading.md`, Section 1.
We fix ONE such p for the rest of the argument.

Convolution with any smooth nonnegative compactly supported probability
density preserves FG1. In this assertion the source row is held fixed
inside the convolution identity; no translation regularity of a is
assumed. The integrable singularity can be ensured by choosing
sigma-p<1, as in PFS35.

## 2. A bounded periodic test that vanishes on the target bands

Let r>0 be a velocity-grid spacing and 0<eta<r/1000. There is a smooth
r-periodic nonnegative function g_(r,eta) with structural constants
c,C>0 such that

    0<=g<=C r^p,                                             (FG2)
    g(v)=0 if dist(v,rZ)<=eta,
    g(v)>=c dist(v,rZ)^p if dist(v,rZ)>=4eta,
    L_a g(v)>=-C r^(p-sigma) for EVERY permitted row a.       (FG3)

Here the last assertion holds at every source, uniformly in eta.
The potentially very large derivatives inside the narrow transition
bands do not enter its negative generator bound.

### Construction and generator bound

First take r=1 and put a_0=2eta. On [-1/2,1/2] define a continuous
periodic h that is

    h(v)=(|v|-a_0)_+^p

when (|v|-a_0)_+<=1/16, and is a smooth, strictly positive constant
when (|v|-a_0)_+>=1/8. Interpolate by a fixed smooth positive function
between these regions. It is constant near +/-1/2, so periodic
extension creates no seam. It is nonnegative, bounded, and is bounded
below by a fixed multiple of dist(v,Z)^p when dist(v,Z)>=4eta.

If |v|<=a_0, h(v)=0 and its generator is nonnegative. Near the right
edge, 0<v-a_0<=1/32, compare h to the global one-sided power
f(v)=(v-a_0)_+^p. They agree at the source. On nearby receivers to
the right they agree; receivers beyond the left edge only INCREASE
h relative to f. The negative part of h-f is supported at mark
distance at least a fixed constant from the source. Its full stable
integral is bounded by a structural constant, since p<sigma.
Thus FG1 gives L_a h>=-C there. The left edge is identical after
reflection. Away from these edges h has uniformly bounded local
second derivatives and is globally bounded, so the same lower bound
follows from the paired integral. These estimates are uniform in eta.

Convolve periodically with a smooth probability density supported
in [-xi,xi], 0<xi<=eta/2. The same frozen-row convolution argument
preserves L_a h>=-C. The result is zero on dist(v,Z)<=eta, and its
lower bound for dist(v,Z)>=4eta survives with a fixed smaller constant.
Finally rescale by

    g_(r,eta)(v)=r^p g_(1,eta/r)(v/r).

This proves FG2--FG3. A translation of the grid has exactly the same
constants. For a d-dimensional even stable-comparable row, integrating
out the perpendicular marks gives the required projected bounds,
so g(e.v-b) is also an admissible test for any fixed unit vector e.

## 3. A uniform physical-endpoint cost

Consider one exact constant-stable physical interval of calendar
length Delta. In one projection write

    dV=dJ,       dX=V dt,

where J is the full symmetric sigma-stable reference. Starting from
any (x,v), its next forecast satisfies

    (X_Delta+Delta V_Delta)/Delta
       =x/Delta+2v+S_Delta,
    S_Delta=int_0^Delta (2-s/Delta) dJ_s.                    (FG4)

The random variable S_Delta is symmetric stable with Levy measure
c_sigma Delta |w|^(-1-sigma)dw, where c_sigma is a fixed positive
constant determined by the reference and sigma. Set

    ell_Delta=max(eta,A Delta^(1/sigma)),                    (FG5)

where A is a sufficiently large fixed structural constant. If
ell_Delta<=r/1000, then uniformly over every b in R,

    E g_(r,eta)(b+S_Delta)
         >=c Delta ell_Delta^(p-sigma).                     (FG6)

Here and below changing the numerical 1000 to a larger fixed constant
only changes c,C.

To see FG6 directly, if dist(b,rZ)>=8ell_Delta, the event
|S_Delta|<=ell_Delta has a fixed positive probability. On it the
receiving distance is at least 7ell_Delta, and FG3 gives payoff at
least c ell_Delta^p. This is at least the right side of FG6.
If dist(b,rZ)<8ell_Delta, require one stable jump in a fixed interval
of positive marks of size, for example, [24ell_Delta,25ell_Delta],
no other mark above a suitably small fixed multiple of ell_Delta,
and small total compensated small-mark remainder. Its probability
is at least c Delta ell_Delta^(-sigma); the mark interval can be
slightly widened before leaving the final interval for the remainder.
The remainder bound follows from its quadratic variation
C Delta ell_Delta^(2-sigma), and the choice of A makes all unwanted
probabilities uniformly small. Equivalently this is the elementary
one-jump lower bound for the scaled stable variable. The receiving
distance lies between fixed positive multiples of ell_Delta and
is less than r/4. FG3 again gives payoff c ell_Delta^p.

All constants in this argument are uniform in the initial forecast
phase b. Thus choosing the previous auxiliary endpoint adaptively
cannot evade the next physical cost.

## 4. Literal cycles and their full failure accounting

Consider N cycles, with T=N Delta. The law can have any initial
phase and may have an initial auxiliary excursion, whose duration
can be ignored in the lower bound below. Each cycle consists of:

1. One exact constant-stable physical interval of calendar length
   Delta, unless the entire law truly terminates earlier.
2. At its completed calendar endpoint, a velocity-only auxiliary
   excursion with calendar time and position frozen. Its actual
   adapted full row is increment-even between ell and M, with ZERO
   extra drift. It may stop immediately. On a successful return it
   must satisfy the forecast-band condition

       dist(X+Delta V, Delta r Z)<=Delta eta.                 (FG7)

   Otherwise it terminates the entire law, retaining its actual exit
   receiver. Arbitrary height, source-box, velocity and other honest
   stopping rules are allowed as such failures.

Let C_N denote completion of all N cycles, let F_N=C_N^c, and let
U_aux be the total actual auxiliary duration. No conditioning on
C_N is used to define the law or the clock.

At an auxiliary start, X is frozen. Apply FG3 to the smooth bounded
test

    v -> g_(r,eta)(v+X/Delta).

For each actual excursion with starting payoff G_start and terminal
payoff G_end, stopped Dynkin gives

    E G_start <=E G_end+C r^(p-sigma) E(duration).             (FG8)

A successful return has G_end=0 by FG7 and FG2. At a failed auxiliary
return, G_end<=C r^p. There is at most ONE failure, since it terminates
the entire law. Summing FG8 over the actual auxiliary starts gives

    sum_j E G_start,j
       <=C r^(p-sigma) E U_aux+C r^p P(auxiliary failure).    (FG9)

The same true-exit convention is essential on physical intervals.
Given survival to the start of cycle j, attach its full uninterrupted
reference increment, even on a path whose actual physical interval
will stop early. FG6 holds conditionally on the past for this virtual
endpoint. On a completed physical interval the virtual and actual
endpoints coincide; on its failure their bounded payoff discrepancy
is at most C r^p. Therefore

    sum_j E G_start,j
       >=c N Delta ell_Delta^(p-sigma) P(C_N)
                                  -C r^p P(physical failure). (FG10)

Indeed survival to each cycle start has probability at least P(C_N).
The probabilities of first physical failures sum to at most one;
there is no factor N on the failure term. The unused virtual endpoint
is merely a conditional reference calculation, never a replacement
for a true receiver in the actual law.

Combining FG9--FG10 proves

    E U_aux >=c T (r/ell_Delta)^(sigma-p) P(C_N)
                                      -C r^sigma P(F_N).     (FG11)

If E U_aux is infinite the assertion is automatic. Otherwise all
stopped Dynkin passages are justified by bounded tests and the finite
expected clock. This establishes the claimed quantitative lower bound.

## 5. Consequences for the forecast countermodels

Suppose T stays bounded below, E U_aux and r stay bounded above
(in the applications r tends to zero), and

    eta/r ->0,        Delta^(1/sigma)/r ->0.                  (FG12)

Then ell_Delta/r->0, and FG11 implies P(C_N)->0. In particular no
implementation of these forecast-grid returns by the stated genuine
stable excursions can have both a bounded expected clock and a
completion probability bounded away from zero.

The same result holds for the union of the two one-dimensional
half-offset grids rZ and r(Z+1/2), simply by using spacing r/2 in
the proof. More generally a fixed separated finite periodic set can
be treated by the same separated-cusp construction. The half-offset
case already covers the FIRST coordinate of the two-dimensional
SJD35/SCE35/SNC35 construction.

For SCE35, the exact parameters are

    r=Delta,       eta=Delta^1000,       0<sigma<1/1000.

Thus Delta^(1/sigma)/r->0 and eta/r->0. In fact ell_Delta is comparable
to eta for all sufficiently small Delta, and FG11 requires a clock
at least a constant times

    Delta^[-999(sigma-p)] P(C_N)-C Delta^sigma.               (FG13)

Its exponent is strictly positive, although possibly small. Hence
the audited SCE/SNC high-survival instantaneous contact kernels cannot
also be interpreted as bounded-natural-clock HSC excursions with the
same fine forecast-band endpoints. This is a distinct obstruction
from their already proved global-source and sharp-modulus failures.

For an exact grid with zero band width, one can use arbitrarily small
positive eta and the same conclusion when r/Delta^(1/sigma)->infinity.
FG11 also explains why a small quadratic reset variation by itself
cannot price this implementation: genuine stable waiting sees the
subcritical power p, not merely the quadratic endpoint displacement.

## 6. Scope and open step

The theorem uses the full stable lower and upper bounds during every
auxiliary interval, increment evenness, and zero auxiliary drift. It
allows arbitrary adapted row choices and arbitrary actual stopped
exits. It requires exact constant-stable physical intervals of the
specified length, as in the reference-contact constructions.

DAH's added continuous velocity drifts are outside this assertion.
In particular for sigma<1 a bounded drift has a different small-scale
order from the stable generator, and FG3 alone cannot absorb its
possibly large action on the narrow-band test. No drift-robust version
is asserted.

A general HSC contact geometry need not constrain a forecast to any
periodic band family. FG11 therefore excludes the explicit cheap-reset
countermodel as a bounded-natural-clock construction; it does not
prove spatial overlap, an arbitrary-contact no-segregation theorem,
or the full target Holder estimate. A possible next extension is to
replace periodic bands by measured low-capacity receiving sets while
keeping a lower cost uniform over all preceding physical states.
