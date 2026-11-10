# Independent audit of actual filtered-reset spatial freezing

Date: 2026-11-10 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the stated auxiliary-law diagnostic scope**.

Exact source:
../notes/filtered_reset_fixed_horizon_spatial_freezing.md,
version 2, blob 0ae8e9856ab29e6e8f2c60aa0380b34a9184556e.
Version 1 e45bdac63396ca34489881c8cbd50759f65ee306 is preserved at
../versions/filtered_reset_fixed_horizon_spatial_freezing_v1.md.

The complete v1 and the complete added v2 section were read. I
reconstructed the generator signs, actual last-reset decomposition,
full-tail estimates, stopped broad-receiver argument, and all claimed
native field budgets. The central freezing mechanism was suggested
by /root and independently developed by the source author; this audit
then checks the resulting exact written statement and its extensions.

## 1. The exact PDE and actual normalized receiver

With L_1 cos=-kappa cos and epsilon'=kappa epsilon, the cosine field
W=2alpha^2-epsilon cos satisfies TW+L_1W=0. Its value is globally
between alpha^2 and 3alpha^2 on the strictly buffered interval.
Its raw fold is therefore W, and the literal immutable bit is zero.

The full original velocity curvature and all base drift terms are
O(alpha^2). The exact folded row, with any actually realized RRP
perturbation, remains even and has the uniform bounds in FZL3.
No derivative of that row enters the proof.

The acceptance condition is cos y>=cos v-r(t). On [-1,1] it is
exactly the symmetric interval in FZL6. Its radius is strictly positive
for every v because r>0 and cos v<=1. Thus the normalized clock is
indeed rate M everywhere, rather than merely a proposal-rate bound.

The estimate a_t(v)^2<=min(v^2,1)+Cr is valid. On |v|<=1 use the
bounded derivative of [arccos(1-s)]^2, including its finite derivative
at s=0, and then truncate at one. On |v|>=1 use a_t<=1.
This verifies the actual receiver's second-moment contraction.

A smooth bounded psi equal to v^2 on [-1,1] and at least one outside
can be chosen with bounded first two derivatives. The full paired base
action is bounded by a constant. The normalized reset action is
M(a^2/3-psi), giving FZL9--10 with the correct factor 2/3.
This does not claim a finite global second moment for the stable law.

## 2. The last-reset decomposition preserves every base mark

The even base driver has zero symmetric-truncation drift. Its small
marks form a square-integrable martingale A with uniformly bounded
bracket density. Its complete large marks form a finite-activity sum,
without requiring their first absolute moment.

At every actual reset the entire old velocity is replaced by its
new receiver. The decomposition into the initial velocity before
the first ring, the most recent receiver, the small base increments
since that ring, and all large base increments since that ring is
therefore exact. Independent reset proposals and continuous base
compensators exclude simultaneous base/reset jumps.

The most recent receiver is a bounded recorded process. Its square
compensator is M(a_t(V)^2/3-Ybar^2); the receiving value remains
conditioned on the actual incoming state. Solving this inequality
using FZL10 proves FZL14--15. Independence of the receiver from its
incoming state is neither true nor used.

For B=A-A_last, the reset jump is exactly -B. The square identity
therefore contains -M E B^2, and yields E B^2<=C/M. This is an
identity on the enlarged actual record, not conditioning the base
noise on a hypothetical no-reset leg.

For a large base jump at u, its contribution lasts only until the
next actual reset. The intended lifetime is explicitly
min(S_next(u),T)-u, as clarified in the source. Conditional at that
actual jump, the independent proposal clock has an exponential
remaining lifetime of rate M. Its beta moment is C_beta M^(-beta).
Conditioning first and then using the incoming base compensator gives
FZL18 because int_(|w|>1)|w|^beta nu(dw)<infinity for beta<sigma.

This calculation includes the full tail even when sigma<=1. It uses
subadditivity of the beta power for beta<=1; it does not incorrectly
replace a divergent large-jump first moment by a finite one.

## 3. Fixed-horizon spatial convergence

The initial velocity contributes only until the first independent
reset, and its beta-moment cost is C M^(-beta)E|V_0|^beta. Thus a fixed
product velocity law with a finite beta moment is allowed.

The two components with controlled first moments can be raised to
beta using Jensen. Combining them with the complete large-jump and
initial terms gives FZL20. Its (r_*+M^(-1))^(beta/2) term already
contains the small-martingale M^(-beta/2) contribution.

For M=alpha^(-2), r_*=O(alpha), the resulting bound is
C alpha^(beta/2), uniformly over the fixed time horizon. The whole
spatial path, not merely one endpoint, converges in probability to
its initial position. The strict future buffer remains fixed.

For separated starting positions, one fixed neighborhood of one
start bounds the common endpoint mass by the two escape
probabilities. Markov's inequality gives FZL25 uniformly in time.
The comparison to a full additive stable reference is legitimate:
at every fixed positive time its integrated stable displacement
has a strictly positive density. The source only claims failure of
a broad reference comparison for this enlarged filtered class.

## 4. The literal field work is paid directly

For accepted jumps Delta W<=delta, so
|Delta W|=2(Delta W)_+-Delta W.
Dynkin's formula yields the exact sign in FZL22:
the negative integral of JW is W_0-W_T plus the integrated base
time/generator action. The global field bounds and pointwise base
bound give O(delta M+alpha^2).

This pays the absolute raw field jump at every fast reset. It
therefore also pays its absolute drift contribution. The full base
bracket is O(alpha^4), while the reset bracket is at most
2alpha^2 times the just-paid reset variation. The native work statement
FZL23 is consequently stronger than a small-height assertion.

For the fixed original product count N^0, the product identity adds
the actual postsource W value, bounded by 3alpha^2. Its rate and
moments remain structurally bounded on the enlarged law. The terminal
N^0 W has the favorable sign. This proves FZL24 without substituting
the high-rate filtered count for N^0.

## 5. The broad-receiver v2 strengthening

For the normalized Cauchy generator, U=a/(a^2+v^2) with
a=1+T_*-t is P_(T_*-t)(1+v^2)^(-1). Hence
partial_t U+L_1U=0, and the new field in FZL26 again solves the exact
original equation on the entire buffered interval.

Solving U(y)>=U(v)-r gives precisely the rational accepted-radius
formula FZL29. On |v|<L=sqrt(R), r=R^(-4) gives a denominator at
least one half and A(v)^2<=v^2+C rL^4. Its receiving support lies
inside [-2L,2L] for large R, so the scaled bounded test is exactly
quadratic at every pre-exit receiver.

For psi_L=L^2 chi(v/L), full Cauchy scaling gives
|L_(q^b)psi_L|<=CL, including every large mark. The actual normalized
reset action is M(A(v)^2/3-v^2). Thus stopped bounded-test Dynkin
gives FZL33 with its negative kinetic-energy integral. The terminal
test is at least L^2 on the true exit, including an overshooting
base or reset jump. This proves both inequalities in FZL34.

The parameter arithmetic is correct:
L/M=R^(-3/2), rL^4=R^(-2), and MrL^2=R^(-1).
For a fixed initial law with a finite beta moment, beta<=2,
psi_L(v)<=C L^(2-beta)|v|^beta gives FZL36. No moment of the
later Cauchy velocities beyond that of a bounded test is required.

On the no-exit event the stopped and original paths agree. On its
complement the proof pays the actual exit probability rather than
asserting anything about the later path. Cauchy--Schwarz for
X_t-X_0=int V then proves FZL37.

The bare unfiltered-reset variance in FZL38 follows by integrating
(R^2/3)(1-e^(-R^2s))e^(-R^2(u-s)) over the time triangle. Its limit
2t/3 is a scale calibration only, not a replacement of the actual
stable dynamics. This qualification is necessary and is present.

Finally the explicit field is globally bounded independently of R.
The direct literal-jump calculation therefore yields
O(alpha^2+delta M)=O(alpha^2) for R=alpha^(-1), delta=alpha^6.
No uniform-in-R overshoot constant is imported from the fixed-R
PFA theorem.

## 6. Precise scope of the conclusion

Both examples are actual laws on a fixed buffered horizon and their
original PDE is exact there. They demonstrate that a fast filtered
reset clock, even with broad proposals and a diffusion-balanced
rate, can concentrate its receivers and freeze spatial motion while
all claimed native field work remains small.

They have only the native bit I=0. In particular, the two separated
initial positions used to test mixing are not opposite oscillation
anchors. Macroscopic freezing also does not rule out mixing on a
much smaller stripe scale. The source does not claim otherwise.

The examples do not refute the authoritative two-anchor Hölder
estimate, do not disprove all controlled-coupling approaches, and do
not remove the actual receiving/chronological obligation. Their
proper use is to require a separately proved receiver-geometry or
nontrivial two-color premise in any such approach.

Written through the functioning GitHub connector after the local
executor outage. No numerical computation is claimed.
