# Independent audit of TCM36 v2

21 November 2026 UTC. Auditor: `/root/height_particles`.

Candidate: `../notes/direct_true_infimum_center_laws_and_one_sided_activity.md`,
exact frozen Git blob **6053c6df65714f6b8a303012dfe47022b820d2f5**.
The complete first version **3cbcedff591ecd3696ee1a458b3a7d4eaccd6a35**
was read and independently reconstructed. I then read the entire exact
v2 diff. The revision makes the finite-stage legal-exit live indicator
explicit; it changes no asserted limiting estimate.

## Verdict

**NO_GAP_FOUND in the stated fixed-c actual center-law construction,
its one-sided receiving constraint, and its declared native finite-c
separation scope.** The changing-c and genuine coarse-to-fine risk
obligations remain open exactly as stated in Section 8.

The construction uses the genuine single-contact infimum T3. It does
not identify the EHT barycentric envelope deficit with a stochastic
height, and it does not claim a c-uniform receiving activity bound.

## 1. Original input, contact, and full receiving comparison

The bounded minorant step is legitimate at the sources where the
minorant equals the original field on a neighborhood. Their material
derivatives agree there, while every receiving increment of the
minorant is smaller. Thus its same-row generator is at most that of
the original field. Equality on the contact compact is chosen using
T4, whose displacement bound depends only on the declared center
compact, height threshold, and fixed c; this avoids a circular choice
of the minorant region. The native original individual source bounds
are precisely HNU35 H1--H2, which I reread.

Along a free center characteristic, transporting the candidate contact
by the same free flow keeps the quadratic penalty fixed. At a time
of differentiability of the attained infimum, all active time slopes
agree. This proves T5 along each individual jump-free path segment,
which is stronger than a phase-Lebesgue-almost-everywhere statement.

At a true velocity jump, translating BOTH center and contact by the
same w leaves their difference unchanged. The translated original
contact is a legal competitor for the global infimum, yielding T6
for every mark, including the full far tail. Removing the small marks
from the original classical generator costs only
`C_(n,R,M) rho^(2-sigma)` after pairing the original even row. The
order "classical stage first, small cutoff afterward" is explicit.

For a fixed contact a, the square root of
`F_n(a)+c|P_t(a-z)|^2` is `sqrt(c)||P_t||`-Lipschitz in z.
Infima preserve that common Lipschitz constant. T8 is therefore an
exact global receiving modulus, with no differentiability of an
optimizer map. It is not being deduced from semiconcavity alone.

## 2. Finite-rate law and its path-carried drift budget

At a finite small-mark cutoff the selected row is Borel, has finite
intensity bounded by a fixed thinning row, and remains even in w.
Interlacing finite Poisson proposals with free motion constructs an
actual process. On its jump-free segments T5 applies pathwise almost
everywhere. The usual chain rule, T6, and the small-mark error prove
T11. Increasing concave height truncations preserve the same upper
source bound because Abar>=0 and their derivative is at most one.

The true exit value is retained before freezing. The height maximal
bound follows by stopping at a threshold and using nonnegativity of
the true terminal height. The transported p-moment, with
`0<p<min(1,sigma)`, pays physical compact containment under the full
upper stable row. These facts justify the stated legal-box exhaustion,
given the uniform actual entrance-height budget supplied by the native
anchors. Neither a post-exit height reset nor a free tail deletion is
used.

For r=H/(1+H), the function of sqrt(H) is globally Lipschitz. Therefore
the actual jump square satisfies T13, and the integral over physical
marks smaller than delta is `O(c delta^(2-sigma))`, uniformly in n.
The decomposition

    r=r_0+M+Abar t-D_n,
    D_n'=Abar-P_n^rho r>=0,

is an actual adapted path decomposition. Its expected total increasing
clock is at most `1+Abar T`, while the martingale bracket is at most
`C_c dt`. In particular this is not an expected activity measure
mistaken for an individual particle clock.

## 3. Stretching, compactness, and identifying the limiting characteristics

For s=t+D_n(t), one has q=dt/ds=1/(1+D_n') before inversion, so

    q P_n^rho r=q(Abar-D_n')=(Abar+1)q-1.

This verifies the sign and constant in T17. Its height drift already
contains the complete compensated height generator; adding a second
height first-moment term would be incorrect. The physical small-mark
drift vanishes because the chosen cutoff is even at the same source.

The v2 clarification correctly separates the legal live part from a
frozen finite-stage exit. On the frozen part physical time still
advances, but phase and height do not. That part has vanishing
probability under the declared exhaustion and does not survive in the
full-strip limiting law.

In stretched time, t is Lipschitz, the r drift is bounded, and its
martingale bracket is bounded by C_c times elapsed stretched time.
The upper stable row gives the corresponding Aldous increment bound
for V by splitting large and compensated small physical marks.
Physical compact containment then bounds the X drift. The stretched
duration has a uniform first-moment bound; the height maximal estimate
also holds after the clock change. Thus no clock mass at height infinity
is removed when obtaining joint cadlag J1 tightness.

For the relaxed characteristic limit, two features are decisive.
First, on every fixed physical annulus, the physical marginal is
q k(w)nu(dw), with the original even row bounds. Averaging the control
and dividing by averaged q where q>0 preserves those bounds and
evenness. Second, T14 and the physical second-moment estimate force
the full small-joint-mark second-moment remainder to vanish uniformly.
There is consequently neither a vertical jump kernel at w=0 nor a
new diffusion covariance hidden in a vanishing physical annulus.
At finite source height and bounded w, T8 also bounds the receiving
height; hence its graph constraint is closed in this limit. The
stopped core martingale identities therefore pass against bounded
past-cylinder tests on the actual path space, with the relaxed
controls carried by the actual pre-jump state.

These observations are precisely the extra input missing from a
generic HSP expected-activity compactness argument. The general HAT35
construction, whose truncation conventions I reread, can have vertical
defects; T13--T14 rule out their jump and diffusion forms here.

## 4. Collapsing the clock and the actual receiver inequality

On q=0, all physical jump characteristics and martingale bracket
vanish, while the height coordinate has drift dr/ds=-1. Such clock
pieces therefore carry only downward height variation. The standard
right-inverse time change of the stopped martingale identities applies
because the clock is continuous, its inverse is a stopping-time family,
and the finite physical horizon is reached in finite stretched time
almost surely.

For clarity, the same argument can be applied first to any fixed
physical annulus. Its marked counting processes have continuous
compensators dominated by q ds. After inverse time change those
compensators are absolutely continuous in physical dt, so the
collapsed ordinary physical jump process is simple and has the
declared dt receiver kernel. Two annular physical jumps cannot be
silently merged into a single net mark across a flat clock interval.
The remaining physical small marks are handled by the already uniform
second-moment bound.

Choosing the endpoint of a flat interval for the physical-time height
can only add a downward change to its adjacent physical jump. If the
downward piece precedes the physical jump, its pre-jump height is
smaller than the height before the whole collapsed piece; if it
follows the jump, its final receiving height is smaller. In either
case the one-sided bound

    sqrt(H_post)<=sqrt(H_pre)+L_c|w|

is preserved. Downward singular continuous variation is favorable
for the same reason. The two-sided finite-stage Lipschitz constraint
is not incorrectly asserted after collapse.

For each finite R, phi_R(H) is a bounded smooth function of r on its
compactified state interval. Its limiting generator inequality is
`C phi_R<=Aq`; on zero-q clock pieces its derivative is nonpositive.
The inverse-clock stopped supermartingale inequality therefore passes
without requiring an unbounded stretched stopping time to have a
bounded deterministic duration. Boundedness of phi_R and t<=T supplies
the required uniform integrability. Monotone convergence in R gives
the honest optional first-moment inequality T20 and the height maximal
bound. These concern the actual collapsed receiving heights.

## 5. Native gap, activity, and limits of the conclusion

The original pair barrier is used only at genuine finite-stage
contacts, where the chosen minorant agrees with the original native
individual field. T4 bounds their Euclidean displacement by
`C_T sqrt(M/c)`. Conversion to the kinetic metric gives the explicit
error `C_T(M/c)^(1/[2(1+sigma)])`; the original height barrier gives
the exponential gap in M. This proves the stated finite-c T22.

Passing the pair constraint at almost every physical time through
the two inverse clocks and then using right continuity is legitimate.
At a threshold attained exactly, one first enlarges M slightly and
then lets that enlargement decrease to zero. Product path laws retain
the independence declared in the candidate. No deterministic field
trace at every exceptional time is being assumed.

For the one-sided loss activity, an adverse receiver has H'>H.
The bound T19 gives
`H'-H<=2L_c sqrt(M)|w|+L_c^2|w|^2` on H<=M. Integrating
the resulting `min(C B_M L_c(1+sqrt(M))|w|,1)^2` proves T24,
including its exact c^(sigma/2) dependence. No factor 1/g(H) is
introduced by this argument. Receivers with decreased height are
favorable and need not be charged to the packet-loss budget.

For the double-exponential weight, the resulting good-age condition
is T25. Its compatibility with a finite-c native gap at one chosen
age does not supply a coarse-risk lower bound at that age. Finally,
the parameter identity `partial_c m=|P_t(a-z)|^2<=m/c` has the
displayed adverse sign when c increases. Its double-exponential
Euler cost can indeed be of order `(c'/c)D L log L`.

Accordingly this audit establishes a fixed-c actual receiving-law
interface. It establishes neither a c-uniform interface nor a paid
changing-c native current comparison.

## Provenance of this review

The candidate's infimum law and stretched-path construction are the
author's work. I previously identified the distinction between the EHT
barycentric deficit and a genuine single-contact infimum, and authored
the receiving-height activity antecedent ARC36 and the FSP36 audit.
The calculations and construction checks recorded above were
independently reconstructed from the frozen TCM source. The v2 live-exit
clarification was requested during this review. No target resolution
is included in the verdict.
