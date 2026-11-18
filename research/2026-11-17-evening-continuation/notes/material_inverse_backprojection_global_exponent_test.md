# An inverse-backprojection power test for a global exponent speed

Date: 2026-11-18 UTC. Author: `/root/material_time`.
Identifier: **IBP28**, version 1.
Status: exact all-mark, one-time diagnostic for the minimum of TWO POWERED
coordinates. It does not apply to the full interval Bayes-risk envelope.
It does not construct a native future-strip field or refute the target.

The test shows that a finite decreasing-exponent source cannot by itself
pay every low-amplitude current, even when the source satisfies the
strict native curvature inequality. Its absolute adverse current tends
to zero as the sender amplitude tends to zero; the obstruction is a
relative, instantaneous one.

## 1. Actual Gaussian backprojections and a smooth capped field

Use FSC28's two equal-mass phase atoms and actual minimum decision:

    z0=(-eta,-a), z1=(eta,a), A=|(eta,a)|/epsilon,
    b=a/(epsilon |(eta,a)|), c=Phi(-A),
    c_plus(h)=Phi(-A+bh), c_minus(h)=Phi(-A-bh).

Fix n>=2, a cap delta>0, and K>=4. Let u_s=delta/K.
Choose a smooth increasing function chi_delta on [0,infinity) such that

    chi_delta(v)=v for v<=delta/2,
    delta/2<=chi_delta(v)<=min(v,delta) for v>=delta/2,
    chi_delta(v)=delta for v>=3delta/2.                 (IBP1)

For example integrate a smooth derivative equal to one up to delta/2,
equal to zero beyond 3delta/2, between zero and one, with total integral
delta. Define one lower-slice velocity field for ALL signed h by

    u(-a+h)=chi_delta(
                 u_s [c/Phi(-A+bh)]^(1/(n-1))).        (IBP2)

Its source value is u_s. The reflected upper source has the reflected
field, and the opposite endpoint coordinate is zero on each slice.
The slice fields can be joined smoothly in the spatial direction through
the middle range of a common raw W, exactly as in FSC/LHM. No receiver
depends on the Gaussian output.

Write u_plus=u(-a+h), u_minus=u(-a-h), h>=0, and S=u_plus+u_minus.
The expensive-side value u_plus<=u_s is never capped. If the cheap side
is also uncapped, strict log concavity of Phi gives

    u_plus*u_minus
      =u_s^2 [c^2/(c_plus*c_minus)]^(1/(n-1))>=u_s^2,

so S>=2u_s. If capping acts, u_minus>=delta/2>=2u_s.
Thus for every mark,

    0<u_plus,u_minus<=delta, S>=2u_s,                 (IBP3)

with strict inequality away from zero. Near zero the field is smooth
and S-2u_s=O(h^2); at infinity it is bounded.

## 2. Original equation, actual row, and complete current

Choose the original comparison coefficient k=Lambda and the actual
common source row

    q=Lambda+lambda/2.

Give the raw field its original-PDE material jet at the two source
points. For the active amplitude this is T u=-Lambda L_1 u.
Consequently

    b_q u=(q-Lambda)L_1u
           =(lambda/4) int |delta_h^2 u|nu(dh),       (IBP4)

because every paired curvature in IBP3 is nonnegative. This is the
strict SAC source inequality with equality. The field/jet is only a
snapshot; no future-strip assertion is made.

For the actual minimum of the two observed powers (u_i/delta)^n,

    E=(u_s/delta)^n c.

At each receiver, the cap inequality in IBP1 implies

    c_plus u_plus^n<=c u_s^(n-1)u_plus,
    c_minus u_minus^n<=c u_s^(n-1)u_minus.             (IBP5)

The full physical-plus-live current, including all receiving gains and
the complete power birth, is therefore bounded ABOVE by

    J/E <=(q-n Lambda)
                 int [S/(2u_s)-1] |h|^(-1-sigma)dh.  (IBP6)

To check the factor, the physical paired contribution is
q(c_plus u_plus^n+c_minus u_minus^n-2c u_s^n)/2,
and the original material tangent is
-n Lambda c u_s^(n-1)(S-2u_s)/2. Both source masses sum to one.
Their sum is exactly the expression bounded in IBP6.

Since n Lambda-q>=Lambda-lambda/2>0, the current is strictly negative.
The small-mark Taylor bound and the bounded receiver amplitudes make
every displayed paired current absolutely stable-integrable for
0<sigma<2. The full tails have not been removed.

The exact constant source row is legitimate for this one-time
diagnostic. On the source where every nonzero paired curvature is
positive, SBR's one-sided selector tends to this upper value as its
selector error tends to zero. This observation does not identify the
snapshot with an actual whole-strip SBR field.

## 3. The relative defect grows faster than the exponent derivative

Keep A,b,n and the Gaussian source geometry fixed, and let K tend to
infinity. There is a constant C_(A,n) such that for

    h>=H_K=C_(A,n) b^(-1) sqrt(log K)

the cheap-side input in IBP2 exceeds 3delta/2. Indeed the elementary
Gaussian tail upper bound makes
Phi(-A-bh)<=c(2/(3K))^(n-1) there, after increasing C_(A,n).
Thus u_minus=delta and

    S/(2u_s)-1>=K/2-1>=K/4.

Integrating BOTH full stable tails |h|>=H_K in IBP6 proves

    -J/E >= c_(A,n,lambda,Lambda,sigma)
                      b^sigma K/(log K)^(sigma/2).    (IBP7)

All other marks contribute with the same nonpositive sign in IBP6;
no potentially favorable omitted part is being subtracted.

If n=n(t) decreases at a finite instantaneous speed v=-n'(t)>=0,
the additional explicit source at this symmetric snapshot is exactly

    partial_n E * n'(t)=v log(K) E.                  (IBP8)

For any fixed finite v and fixed positive Gaussian geometry, IBP7
eventually exceeds IBP8 as K grows. More generally adding a finite
width clock C kappa^sigma E does not repair this instantaneous
inequality. Therefore a global exponent speed depending only on the
Gaussian time/width cannot uniformly absorb all low-amplitude currents
by its direct parameter derivative alone.

This is not a theorem against a decreasing-exponent argument with an
additional actual native excursion ledger. The adverse absolute current
is of order at least K^(1-n) times logarithmic factors in this family,
and the native future lifetime can constrain when such sources occur.
Those facts are not replaced by the relative test.

## 4. Distinction from the full interval envelope

The observable here is min(Q0,Q1) with Q_i observing u_i^n. It remains
positive for two arbitrarily small amplitudes. The full interval
Bayes risk optimizes a common interval and can be exactly zero for the
same two low atoms. Its active dominant-source kink and balanced
subgradient are absent from this powered-coordinate test.

Consequently IBP7 must not be quoted as a counterexample to the current
full-interval proposal. That proposal requires its own actual
old-decision and kink bookkeeping.

Sources used: FSC28 v1 `4b8eaa03182ebb940a753563da674428693d82cf`;
LHM28 v1 `cf74daa22f8bcb06fd119c48394acf1e1a721c1c`;
SAC28 v1 `0a22dbb8a01d3f61706da22733dc219b4af7ee5f`.
ZLC28's distinct zero-receiving-cost ellipse test is stronger with
respect to arbitrary auxiliary rows; the present inverse-power profile
instead records the additional very-low-amplitude/exponent-speed
scaling.

Fixed deadline: 2026-11-18 04:39:15 UTC.
