# Independent audit: singular occupation after one transverse injection

Date: 19 November 2026 UTC. Reviewer: `/root/native_law`.

CANDIDATE: CIS32,
`../notes/alternative_common_transverse_injection_singular_flow.md`,
frozen Git blob `92e89e78aaab82ff928c4a5a5fa19e8748f537f7`.

ACTUAL REVIEW: read and reconstructed the complete explicit rounding
semiflow, the infinite-stage entrance, physical-time inversion, null
carrier, and genuine one/two-switch distinction. This review does not
claim a kinetic stable-law or native source counterexample.

VERDICT: **NO_GAP_FOUND** in the stated Borel common-semiflow
countercalibration. One continuous transverse injection need not give
any spacetime absolutely continuous occupation under those hypotheses.

## 1. Exact rounding and the entrance at zero

On one stage I_n, CIS2 decreases a point toward its lower grid point
at speed 1/C and then sticks. It is Borel and order preserving, and
its stage semigroup law holds including grid points. Its jumps as a
function of the INITIAL point do not create jumps along any path.
Concatenation between positive starting and ending heights encounters
only finitely many stages.

At the lower boundary y=C delta/2, CIS3 equals downward rounding
to (delta/2)Z; at the upper boundary y=C delta it equals downward
rounding to delta Z. Nested grid boundaries therefore agree. If the
binary digit b is zero, the path stays at k delta; if it is one, it
moves with slope -1/C from k delta+delta/2 to k delta. The bound
0<=u-F_y(u)<=y/C follows in both cases. It gives a continuous
entrance at zero and, with the stage slopes, a globally 1/C-Lipschitz
path. There is no hidden instantaneous displacement at the infinite
accumulation of stages.

Restarting from F_s(u) follows exactly the same remaining current
stage and later nested grids, proving CIS5. Thus the entrance is
compatible with one common semiflow for all source points.

## 2. Physical-time inversion and common selection

For C=8 and c=1/2, the transformed clock has derivative in
[3/8,1/2]. It is strictly increasing, onto [tau,infinity), and has
a unique Lipschitz inverse. The physical speed is consequently
between 1 and 5/3, uniformly transverse to the incoming speed -1.
The same argument applies to every positive initial height through
R(y,y0,u0), and to the explicitly constant continuation below height
zero. Testing against rational height levels verifies joint Borel
measurability of the inverse.

The clock change preserves the restart law. Two paths which meet
restart from the same physical state and have identical future;
continuous paths cannot cross and later separate. This proves the
claimed order/coalescence property, without adding continuity in
the initial point.

## 3. Full positive-age null carrier

At each positive height the entrance map takes values in the two
countable grid translates stated in CIS6. Substituting into the
physical clock yields exactly the two affine-line families CIS11.
Their union over n and k is one Borel two-dimensional null set.
The invertible affine transformation from (t,y) to (t,x) preserves
that nullity. Every positive-age point of every injected path lies
there, and the total integrated occupation has mass H. Hence the
entire continuously injected positive-age occupation is singular,
not merely one selected slice or component of that injection.

## 4. Honest switching scope

The actual first-switch time has an ordinary positive exponential
density; weighting it by the no-second-switch probability does not
change the null carrier. Occupation UP TO the honest second switch
is therefore singular, including the incoming curve. This statement
does not mean a frozen stopped path is subsequently observed forever
under an advancing physical-time coordinate.

After a genuine second switch to the constant minus mode, the height
y is preserved. Conditional on the first receipt, the second receipt
time maps bi-Lipschitzly to y, with derivative in [2,8/3]. Together
with the later observation time this has a nonzero two-dimensional
Jacobian and positive holding-time density. Thus the full switching
experiment can and does have an absolutely continuous component.
The source correctly keeps that repeated-history distinction.

No complementary native fields, full stable velocity law or exact
kinetic relation X'=V with such a law are furnished. The counterexample
therefore refutes only the stated generic one-injection lemma; it
does not refute the target, the native source ledger, or the stronger
constant-return two-switch mechanism audited separately in CRM32.
