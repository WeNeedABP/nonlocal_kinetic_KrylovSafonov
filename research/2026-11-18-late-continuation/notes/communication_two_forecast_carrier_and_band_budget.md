# Two crossing forecasts: exact carrier elimination and the disjoint-band obstruction

Date: 2026-11-18 UTC. Author: /root/communication.
Identifier: **TFL31**, version 1.
Status: exact conditional geometry and two proved interface obstructions.
No row carrying both ordinary-time codes is constructed.

This examines the specific proposed extension of TCS31 to a singular
ordinary spacetime occupation. The conditional elimination of velocity
is correct. The existing disjoint-scale digit attraction does not certify
the dimension needed by that elimination. A genuinely joint construction
would also have to overcome a pointwise receiving-line compatibility
obstruction.

## 1. Sources and the proposed common law

Read in full at this use point:

- LVC29, geometry_low_dimension_ordinary_velocity_and_focal_carriers.md,
  blob c95a619e834cacec42042ac15f4505fac8e18587;
- TCS31 version 2, communication_singular_transverse_crossing_times.md,
  blob d50046ea64d7bc0a0215c92f3780d1c4554818f6;
- PFO31, communication_periodic_crossing_focus_occupation_budget.md,
  blob 2a8c96bb6b682601190bb4239b5869f6dada48f6;
- DBI, blob 86a4a52b2e9c1593a8ba66c8ffcd3922d463cb38;
- WFC version 1.1, blob 3428817839d04be8a8943d6017b99b5d591a6299;
- FSC/GRD, blob 22814aa586e680498c4464ae544d047d995175a9;
- FCG29, blob 8a9e631492924f47355d66c13e979dea25cdaf0a;
- TFC, blob 5d551fd5d638db09a8ce5379c3e6b9a495229cf4.

Take two fixed distinct spatial foci a_1,a_2 and a compact positive
velocity band m<=V<=M. The exact forecasts are

    F_j(t,x,v)=t+(a_j-x)/v,       T F_j=0,     j=1,2.          (TFL1)

Both are functions of the same actual state and retain the original
physical clock. Writing A=x-tv,

    F_j=(a_j-A)/v,  F_2-F_1=(a_2-a_1)/v,
    v=(a_2-a_1)/(F_2-F_1),    A=a_1-v F_1.                    (TFL2)

Thus the pair is a smooth local coordinate system for the full free
phase (A,v) on every stated compact velocity band. Its two entries
are not independent scalar coordinates under velocity jumps.

## 2. The conditional dimension implication is valid

Suppose ONE actual law, with one actual even bounded row, had a nonzero
ordinary occupation submeasure carried by

                     F_1 in E_1,       F_2 in E_2,            (TFL3)

where E_1,E_2 are fixed Borel sets, and

                  dim_P(E_1)+dim_P(E_2)<1.                   (TFL4)

Then its projection to (t,x) is singular with respect to dt dx.
Indeed the exact inverse relation is

    t=[(a_2-x)F_1-(a_1-x)F_2]/(a_2-a_1).                     (TFL5)

On any bounded compact, the set of possible (t,x) is the Lipschitz
image of E_1 times E_2 times an x interval under (TFL5). Its packing
dimension is at most

                     1+dim_P(E_1)+dim_P(E_2)<2.              (TFL6)

To verify the product step directly, cover each E_j by countably many
bounded pieces whose upper box dimensions are at most any chosen
d_j>dim_P(E_j). Products of their mesh covers have upper box exponent
at most d_1+d_2; adjoining a bounded interval adds one. Countable
stability and then d_j down to the stated dimensions prove (TFL6).
Every such image is Lebesgue null; an analytic null image may if
necessary be enlarged to a Borel null carrier.

This is an ordinary-time implication. Two separately engineered laws,
two terminal laws, or two different stopping clocks do not satisfy
(TFL3). FCG's fractal/countable horizon construction also supplies
no such ordinary carrier.

## 3. What the inherited disjoint-band code can certify

For one LVC-style digit scale r and a good phase width f, the actual
negative-curvature mark mechanism uses a band with envelope

           c_* f r v^2/|a_j-x| < |w|
                              < C_* r v^2/|a_j-x|.           (TFL7)

The constants are fixed once the relative annulus is chosen. On a
compact x region bounded away from both foci, the factors
v^2/|a_j-x| are bounded above and below. They shift logarithmic
mark scales by bounded constants and do not create extra logarithmic
room. The original paired nonlinear increment of TCS is still used;
its small nonlinear error is uniformly paid at sufficiently fine r.

Here is a precise restriction on the DIRECT architecture that enforces
the coefficient bound by making these entire envelopes disjoint.
For each coordinate use the same digit base A, possibly with different
fixed phase-scale offsets,

    r_(j,n)=rho_j A^(-n),       f_j=A^(-c_j),     0<c_j<1.

At any fixed source away from the foci, the logarithmic mark intervals
in (TFL7) have length

              c_j log A + log(C_*/c_*).                      (TFL8)

There is one interval of each coordinate per logarithmic period log A.
If all their envelopes are disjoint for all sufficiently large n,
counting their total lengths in N such periods and discarding only
the bounded two end pieces gives

    (c_1+c_2) log A+2 log(C_*/c_*) <= log A,
    hence, in particular, c_1+c_2 <= 1.                      (TFL9)

If the two relative-annulus constants differ, replace the constant
term by their sum; it is still nonnegative for genuine enclosing
bands. A fixed offset of either family or the bounded geometric
factor in (TFL7) affects only the end pieces.

The standard separate digit count used by LVC gives, at best as the
bad-digit fraction tends to zero, the certified exponents

    d_j,cert = log L_j/log A,
    L_j = number of allowed good base-A symbols
                  >= floor(f_j A),                          (TFL10)

up to the usual fixed enlargement at digit boundaries. Its convenient
upper certificate is 1-c_j+O(1/log A), with additional nonnegative
bad-digit entropy terms. The explicit LVC counting choice
L_j=ceil(6 f_j A+4) has log L_j/log A >= 1-c_j. Therefore (TFL9)
prevents those separate certificates from proving

                         d_1,cert+d_2,cert<1.                (TFL11)

TCS's terminal conversion uses the larger good width sqrt(f), so its
particular certificate is even farther from this threshold.

This is a limitation of that PROOF/ARCHITECTURE, not a lower dimension
theorem for every actual measure. The fields might satisfy extra
joint constraints not detected by the separate digit count.
Overlapping mark envelopes with a new joint sign rule, state-dependent
scale allocation, or a stronger common-carrier argument are not
excluded by (TFL9). They would require a new full-row proof; simply
adding two independent LVC rows would count the same physical activity
twice and can violate the prescribed upper bound.

The same logarithmic bookkeeping applies to finite irregular families:
the sum of their disjoint band lengths cannot exceed the available
logarithmic mark range. One must translate that exact finite count
into the actual nested digit schedule before asserting an asymptotic
dimension. No unproved general adaptive-schedule impossibility is used.

## 4. A receiving-line obstruction to uniform two-coordinate attraction

At a fixed physical (t,x), changing v traces the line

    (F_1,F_2)=t(1,1)+(a_1-x,a_2-x)/v.                        (TFL12)

For example let x=(a_1+a_2)/2 and use one common phase scale r. Then

                         F_1+F_2=2t.                        (TFL13)

Choose t/r modulo one so that 2t/r is a half integer. For every v!=0,

    dist(F_1/r,Z)+dist(F_2/r,Z) >= 1/2.                     (TFL14)

Thus both digit distances cannot be small. This remains an actual
receiving constraint, independent of the choice of even row.

There is a useful generator formulation. Let phi be a smooth periodic
mollification of dist(.,Z)^p, 0<p<1, at a sufficiently small fixed
radius f, and set

                 Psi(t,x,v)=phi(F_1/r)+phi(F_2/r).            (TFL15)

At the source line in (TFL13)--(TFL14), Psi is bounded below by a
positive c_p independent of small f. As a function of
s=(a_2-a_1)/(2rv), it is periodic and attains its global minimum.
For r small enough, every fixed positive velocity interval [m,M]
contains a minimizer, since its s image contains a full period.
At v=0 assign any value at least this same infimum; this one point
does not affect the original receiving integral. The function is
smooth near the chosen positive source and bounded at remote
receivers. Consequently, at such a minimizing source v_*,

                  T Psi=0,        L_q Psi(v_*)>=0            (TFL16)

for EVERY positive increment-even row. In particular no uniform
pair of pointwise estimates of the form

    (T+L_q) phi(F_j/r) <= r^(-sigma)[-kappa phi(F_j/r)+delta],
    j=1,2,                                                  (TFL17)

can hold at all these sources with 2delta<kappa c_p. Summing them
would contradict (TFL16). With different scales the exact resonance
changes, but the receiving-line compatibility still must be checked.

This does not rule out an ordinary-time construction. The displayed
midpoint x is a single spatial level and can have zero occupation.
A scheme may exclude resonant source strips, pay their actual
occupation, use longer marks to find joint targets on nonresonant
lines, or use a different joint Lyapunov function. Each modification
changes its mark span, relaxation clock, transport error, or source
deletion; none is supplied by the two separate scalar estimates.

## 5. What the earlier multifocal results do and do not settle

DBI proves an actual first-interaction spatial occupation bound using
the disjoint physical mark budget. Its remainder is not uniform at
all orders. WFC proves a full-series bound for Wiener-controlled data,
not arbitrary bounded classifiers or generic occupation density.
FSC excludes a bounded number of pure outgoing-focal temporal stages;
it expressly does not cover simultaneous separate velocity dependence.
GRD prices gluing of two rows by the actual active discrepancy rate.

Moreover the crossing forecasts in (TFL1) are nonlinear in v.
A row expressed through them need not belong to DBI/WFC's finite
linear free-phase Fourier family. Those results cannot be transferred
merely by calling both constructions multifocal.

TFC already shows that two fixed Fourier focal planes can implement
nontrivial actual interaction loops and worsen spatial Sobolev gains.
Its lower bounds still decay and do not construct singular ordinary
occupation. Thus there is no existing all-order prohibition of every
two-focus counterarchitecture in the cited sources.

The present concrete conclusion is narrower: (TFL3)--(TFL6) identify
a sufficient common-law carrier; (TFL9)--(TFL11) block the direct
disjoint-band certificate from reaching it; (TFL14)--(TFL17) identify
a real simultaneous receiving obstruction. A new joint construction
would have to overcome both while retaining the original full row.
No such construction, native complementary field, or target
counterexample has been obtained.

