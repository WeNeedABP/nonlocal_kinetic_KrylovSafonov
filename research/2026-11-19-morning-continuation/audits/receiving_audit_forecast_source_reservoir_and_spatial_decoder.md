# Independent source and decoder audit of FCF32

Date: 19 November 2026 UTC. Auditor: `/root/receiving`.
Verdict: **NO_GAP_FOUND in Sections 4, 7 and 8 and their stated
conditional closure**, assuming the actual common forecast law proved
in Section 6 and the audited NDF theorem. No own-history estimate of
FCF18, and therefore no unconditional target closure, is certified.

Audited source:
`../notes/native_forecast_source_feedback_and_communication.md`,
blob `84cefccbfd835d4aa7301ec3c83b4af1eb631d1d`.

I read the complete source. This audit independently checks the source
reservoir, true-receiver spatial decoder and the exact defect scope,
as requested. The finite-proposal construction and NDF input are also
kept in view, but have their separate full audits; a generic projected
martingale law is not substituted for that common forecast law.

## 1. Four actual lower-source tests

The smooth rescaled positive-part minorant is convex in d_alpha-F_i.
Its derivative lies in [0,1] and its normalization is comparable to
d_alpha. Since F_i is nonnegative, the resulting H_i is between zero
and one. Positivity requires F_i<d_alpha; the original lower bound
F_0+F_1>s_alpha>2d_alpha therefore makes H_0 H_1 identically zero.

The original-row convex jump chain yields b_*H_i>=-s_j with every
original receiver present. The nonnegative convex remainder is not
discarded when the conditional defect is expanded in FCF13. At its
own anchor the actual hinge deficit is O(delta_j/d_alpha); its
opposite hinge is zero. This gives the small initial reservoir
without assuming a low-height property later on the new law.

FCF9 correctly expresses the required conditional source constraints.
Its factor two matches L_q=(1/2)int q delta^2. For the achieved row,
one half of the sum of positive affine violations is the total
conditional lower-source debit. The regularized bound FCF16 can be
integrated against the forecast marginal of that SAME joint law.
No original-row witness depending on hidden velocity is treated as a
feasible common forecast row.

## 2. Fidelity and full quadratic receiving work

For the first two constraints, the sum of the alive label indicators
is at most one. Integrating their actual source inequalities and
using stopped Dynkin therefore gives FCF19, including its source,
defect and regularizer constants. Its endpoint is the literal stopped
state, not the state immediately before a velocity exit.

For the last two constraints the exact chain identity is

    b_q(1-H_0^2-H_1^2)
       =-2 sum_i H_i b_qH_i-sum_i int q|H_i'-H_i|^2nu.

The weights H_i in FCF8 are precisely the weights needed here.
Because H_0+H_1<=1 and the reservoir is nonnegative, its actual
stopped expectation and the full squared-jump work are bounded by
the right side of FCF20. The factor two on the defect and source
is correct. There is no assumption that the original row's bracket
budget remains valid after changing laws: this is derived anew from
the achieved conditional source constraints.

The hinges are globally bounded. At a fixed stage their full-mark
formula has the classical quadratic inner cancellation and bounded
outer receivers; positive work passes by Fatou. Honest source-box
exits remain part of the stopped identity. With d_alpha=sqrt(alpha),
the allowed source is O(sqrt(alpha)) after the fixed-alpha classical
limit, as claimed.

## 3. Original-position decoder, with ordinary time retained

Fix a compact source velocity ball B_R and a receiving ball B separated
from it. The genuine physical marks u-v lie in one fixed finite
annulus, with a uniform positive lower stable density. For each
original label the displayed elementary inequality bounds receiving
(1-H_i)^2 by the actual sender fidelity and its actual squared jump
work. The fidelity term is controlled because
`(1-H_i)^2<=1-H_i` on [0,1]. The label-restricted own bracket is no
larger than the full uncolored sum in FCF20.

Consequently the two receiving error integrals tend to zero against
their respective ORIGINAL time-retaining position measures. Passing
to the common submeasure is legitimate because both receiving errors
are nonnegative. At each literal original receiver,

    (1-H_0)^2+(1-H_1)^2>=1

follows from H_0H_1=0 and 0<=H_i<=1. This forces their common
original-position occupation to tend to zero. No terminal trace,
contact map, or equality of receiver velocities chosen on another law
is used.

The conservative forecast row continues after an exit and is the same
deterministic function of (t,Y,w) for both labels. Thus NDF applies
to its actual transformed Markov family. On a fixed positive-time
strip away from the focus, its density derivative bounds and positive
tube probabilities give the uniform positive overlap described in
Section 3. The compactness argument there is valid: locally uniform
density limits have open dense positivity sets, whose intersection
contains a positive common patch. Removing the fixed large velocity
tails and then the growing source-box exits costs only the stated
small total masses. This contradicts the decoder conclusion IF the
own-history defect FCF18 tends to zero.

## 4. Exact unresolved part and sign checks

At H_i=0, the full constant-lower-row arrivals have the favorable sign;
at H_i=1, delta^2H_i<=0 makes L_ell H_i>=L_(k_*)H_i. Thus the
constant-row source violation is supported at intermediate heights,
as stated in FCF21. Jensen's positive-part inequality gives the
conditional upper bound on the dual defect with the correct factors.
The curvature expansion FCF22 retains the original nonnegative
reserve and has the correct sign.

For FCF23, write P=E[(a_lambda)_+|Y] and N=E[(a_lambda)_-|Y].
The original-row upper bound is Lambda P-lambda N. If P>=N, subtract
U(P-N), and if P<=N, subtract ell(P-N). In both cases the result is

    (Lambda-lambda)min(P,N)-(lambda/2)|P-N|.

This verifies the displayed conditional sign-cancellation defect.
The complete favorable reserve and the explicitly separated exterior
term must still be included. Neither rare intermediate heights nor
the old ZDH receiving estimate, by itself, controls the infinite small
core on this NEW forecast feedback history. The note correctly
leaves that as its exact remaining obligation.
