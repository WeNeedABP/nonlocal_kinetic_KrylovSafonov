# Adversarial audit of the log-periodic window Holder theorem

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** in LPW1--LPW6 after the explicit strictness
scope clarification recorded below. This is a proper-class theorem,
not a resolution of the unrestricted target.

Frozen main source:
`entropy_approximation_log_periodic_window_holder.md` (LPW),
`8ecc7a9b5c5b801665c3be53f6bf22c60a6c44e4`.

The full LPR realization, including its paired-reference extension LPR6,
was read in `original_classical_log_periodic_realization.md`, source
`7c4c13f36ccfd97fc72d37da0fc283f02020e3ac`. Its separate full realization audit
is assigned to `/root/label_rigidity`. The full LPE statement and proof
were read in `entropy_approximation_log_periodic_entropy.md`, source
`7889a684e44c9703589e8abe30d22333e194ab45`; its analytic
posterior estimate has the separate completed audit `f327f73d` reported
by the parent. This audit reconstructs the MAIN theorem's new class,
optimizer, compactness/composition and separation example; it does not
present that analytic audit as its own independent derivation.

## 1. Exact coefficient class and quantifiers

There is ONE deterministic global period P in [0,P0] per coefficient,
shared by every phase base and every radial window. P=0 means angular
homogeneity, not the vacuous identity under a zero translation. For
positive P, the reference may be an arbitrary bounded measurable
function of direction and log-radius phase modulo P. A different
reference may be chosen at each base and window. The actual coefficient
need only have square approximation cost at most B on each sufficiently
long window; it need not itself be periodic.

The theorem asserts existence of a finite sufficient length L_* and
uniform classical Holder constants, depending on the structural data,
P0 and B. No numerical L_* is claimed. Restricting a longer-window
competitor proves nesting in L, even when different coefficients use
different global periods. A kinetic dilation merely rotates log phase
and leaves the period unchanged. Exact global-periodic coefficients
have zero cost on every window, so the claimed special case follows.

The period must remain globally shared. The proof would not cover a
different period at each base, at each physical time, or at each window.

The final source also explicitly resolves the short-window quantifier:
if L<=P0, choose P=P0 and periodize each row's restriction to that window,
so its optimized cost is zero for an arbitrary kernel. The useful
existence conclusion therefore chooses L_*>P0, which nesting permits.
It supplies no bound making the condition automatic for every kernel,
and one cannot choose a new larger P0 after obtaining L_*(P0,B) without
changing the theorem's parameters. This is a scope barrier, not a gap
in the fixed-parameter contradiction.

## 2. Explicit fiber optimizer

For fixed positive P and window E, partition log radius uniquely as
q=b+nP, b in [0,P), up to endpoints. For each phase b the finite fiber
contains N_E(b) samples. Averaging those samples separately at each
direction is the ordinary finite-dimensional least-squares minimizer.
Summing its variance identity over fibers gives exactly LPW2.2, including
the weight N_E(b) on the reference error.

For L>=P every phase has a nonempty fiber apart from null endpoints.
The finite sums, fiber counts and periodic extension are jointly Borel
in the base and phase. Evenness and the bounds [lambda,Lambda] are
preserved. No pointwise evaluation of a weak-star equivalence class
is used in constructing these ORIGINAL references. For P=0 the radial
average is the already checked angular optimizer.

Changing window endpoints by total length delta changes the cost for
EVERY admissible reference by at most C delta, uniformly in that
reference. Taking infima in both directions proves continuity of the
optimized cost. Thus rational windows suffice to define a Borel good
base set. This argument remains valid despite discontinuous fiber
counts.

## 3. Closed graph as positive periods approach zero

Weak-star convergence in the finite-m multiplier space implies local
weak-star convergence in (q,theta), by converting every compact-annulus
L1 test using dmu_log/dm. If P_n tends to P>0, the periodic identity
passes against compactly supported dual tests because translating such
a test by P_n tends strongly in L1 to translation by P. All supports
remain in one compact log strip.

If P_n tends to zero, choose integers m_n with m_n P_n tending to any
fixed displacement h. Exact periodicity gives invariance under m_n P_n;
the same dual translation estimate passes to invariance under h. Its
error depends on the difference m_n P_n-h, not on the potentially large
integer m_n. Countably many rational h suffice, and dual continuity
then gives every real h. Convolution in q shows that the limit is
constant in q for almost every direction, hence angular. Subsequences
already having zero period satisfy the same conclusion. This proves
the claimed closed graph with the NONVACUOUS zero-period fiber.

On each finite annulus, paired weak-star convergence of reference and
kernel gives weak L2 convergence of their difference. Consequently the
square-cost sublevel is closed and convex. For a FIXED period, the
periodic-reference fiber is also closed and convex. The entire graph
over periods need not be convex; the source does not claim otherwise.

## 4. Original classical realization and both limit orders

At each FIXED alpha, original failures have L_j tending to infinity.
Choose their central-window optimizer and extract their deterministic
global P_j to one P_alpha. The actual finite-proposal cutoff changes
only k below delta_j, retaining the periodic reference. Although the
cutoff can destroy its central/global remainder bound, every fixed
annulus eventually lies both inside the window and above delta_j.
Thus each required finite-annulus pair constraint holds for every
actual control before passing to its limit.

The periodic-reference graph is retained exactly, and the period
coordinate in the limit is the SAME deterministic P_alpha everywhere.
Predictable barycentering therefore occurs inside one convex fiber.
Joint L2 Jensen preserves the square budget on each annulus, and
exhaustion yields the global budget B. If periods were random across
that barycenter, the periodicity conclusion would fail; determinism
is doing actual work here.

The original fixed-lambda cutoff/null-set construction, classical tests,
receiver tails, overshoots and exact sharp-profile martingale passage
are unchanged OCM inputs. No unrestricted selector is applied to the
limiting profile. Only after this complete fixed-alpha construction
does alpha tend to zero in LSP. Extract the deterministic periods again
and retain RAW reference/kernel controls through the outer passage.
The same closed graph and convex annular constraints give period P_*
and global remainder budget B.

After removal of J the actual residual is reference-j+r. The bounded
deterministic -j remains separate, rather than being incorrectly
absorbed into a periodic field or an infinite logarithmic remainder.
The full residual remains elliptic. LPE applies when P_*>0, and ARE
applies when P_*=0, to the SAME actual law and its initial spatial tag.
Their conditional communication contradiction supplies the conclusion.

The failure quantifier is also correct: negating every positive estimate
at every finite L allows the original divergent fixed-alpha sequences
for EACH chosen small alpha. Alpha is held fixed during inner STF
compactness. The outer small-alpha budget constants do not depend on
the periods or cutoff rates.

## 5. Strictness example and its exact integrability claim

For the spatial Rademacher example, take one period partition with every
phase set E_j of positive length. At a phase in E_j,
E_x[R_j k]=epsilon. If a bounded Hilbert factorization existed, put
u_j=E_x[R_j b]. Hilbert-valued Bessel gives
sum_j||u_j||^2<=E||b||^2<=B0^2. Hence some j has C0||u_j||<=epsilon/2.
For almost every radius phase in EVERY recurrence of this E_j,

    |E_x[R_j r]|>=epsilon/2,
    E_x|r|^2>=epsilon^2/4.

Summing its positive phase length over the infinitely many periods
already on q tending to MINUS infinity gives infinite prior-averaged
small-increment logarithmic square cost. Thus the example is outside
the bounded-Hilbert plus uniformly bounded square-Dini remainder class,
not just outside an unnecessary large-radius integrability condition.
An additional deterministic baseline is absorbed in one Hilbert
coordinate. For b(t,x,v), fix almost every (t,v) before applying the
diffuse SPATIAL Rademacher argument; the increment factor is then fixed.

The original wording was clarified during this audit: this calculation
contradicts FINITE PRIOR-AVERAGED square cost, hence any uniform row
bound. It does not by itself rule out remainders that are merely finite
pointwise in x but have a nonintegrable cost under the chosen prior.
The frozen source now states the correct scope explicitly.

For almost every spatial Rademacher realization the phase field is
nonconstant, so its optimized angular-only variance grows linearly
over repeated periods. Yet its periodic-reference cost is exactly zero.
This is a genuine coefficient-class gain with persistent full-amplitude
radial oscillation. It is not a classical PDE counterexample, and the
unrestricted class without a bounded common recurrence period remains
outside the result.
