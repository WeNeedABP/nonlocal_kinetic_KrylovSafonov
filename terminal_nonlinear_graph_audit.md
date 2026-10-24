# Audit of the nonlinear terminal velocity-graph bound

**CANDIDATE_VERSION:** Complete `terminal_nonlinear_graph_bound.md`,
TNG0.1 and TNG1–TNG5, frozen Git blob
`fcf2fc5957e6124e56b687d773763916b551e28f`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate written review by
`proof_route` on 2026-10-24. Root authored the candidate and supplied
the requested audit interfaces. The reviewer read the full candidate
and the complete affine-barrier dependency and its existing audit,
and reconstructed the proof. This is a shared-context review, not a
blind review. The reviewer previously authored the scalar TVB barrier
used underneath TAB. A delegated worker,
`proof_route/ordered_sign_check`, separately reconstructed the
conditional last-window bounds, random affine freezing, exponents,
and local graph corollaries. Both reviewers flagged the same
quantifier clarification: one p, one H, and one graph class must be
fixed for all times. Root incorporated that precision before the
final frozen version. No mathematical argument was changed by the
clarification. No formal or external expert verification is claimed.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Every d>=1, every sigma in (0,2),
fixed positive ellipticity interval, and the actual global
constant-small-jump cutoff laws specified in TNG1, with exact
transport and increment-even kernels. Constants are uniform in the
microscopic cutoff, initial state, arbitrary measurable coefficient
dependence, graph time oscillations, and the affine slope in the
Taylor class. One fixed p and H must satisfy one displayed graph
condition at every time. The probability estimate is for terminal
times bounded away from the initial time by tau>0. The occupation
and fixed-graph zero-mass conclusions have their stated scopes.
No rough limiting-process existence, arbitrary measurable-center
estimate, conditional-mean regularity, arbitrary-set occupation
modulus, or target Hölder theorem is concluded.

**VERDICT: NO_GAP_FOUND** in the corrected frozen scope.

**ISSUES:** The fixed-p/class quantifier ambiguity in the preceding
version was repaired before this verdict. No material issue remains
in the frozen candidate.

## 1. The affine input has the needed uniformity

The exact dependency is `terminal_affine_barrier.md`,
`6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`, with its full existing
audit `terminal_affine_barrier_audit.md`,
`529d2f51b0a15b689ec3491a262a765b19c80666`. Both hashes were checked.

The point relevant here can be reconstructed directly. For a terminal
affine functional with covectors xi,eta, the elapsed-time test uses
`xi dot X_u+(eta+(delta-u)xi) dot V_u`. Its time derivative cancels
the exact kinetic transport. Projecting the increment-even jump
measure onto that scalar coordinate gives stable upper and lower
bounds multiplied by `|eta+(delta-u)xi|^sigma`. The bounded scalar
TVB supersolution with remaining clock
`integral_u^delta |eta+(delta-z)xi|^sigma dz` is therefore a
nonnegative supersolution for the actual process. A zero clock
derivative causes no division by zero. Localization and bounded
convergence justify Dynkin without an expected first velocity moment.

The clock obeys

\[
 \int_0^\delta|\eta+u\xi|^\sigma du
 \ge c_\sigma\delta
        (|\eta|^\sigma+\delta^\sigma|\xi|^\sigma).
\]

For `eta=e`, `xi=-A^T e`, with e any unit vector, this is at least
`c_sigma delta`, regardless of A. The terminal center b contributes
only a scalar translation. Thus TAB5.3 gives exactly TNG0.1 with
constants independent of every deterministic A,b and starting state.
The projected scalar process need not be Markov, and no closure or
independence hypothesis was introduced.

This point is essential: a bound whose constant depended on A would
not prove the advertised Taylor-class statement after conditioning.
The actual TAB input has the required stronger quantifier.

## 2. Conditional tails and the transport remainder

Starting at any deterministic s, split velocity jumps at a fixed
multiple of R. The conditional expected count of larger jumps before
s+delta is at most `C delta R^(-sigma)`. The smaller compensated
jumps form a square-integrable martingale; their conditional bracket
is at most `C delta R^(2-sigma)`. Increment-evenness removes the
finite-annular drift in every state, and the symmetric convention
handles the infinite small-jump activity. Conditional Doob gives
the same tail power. Combining the two events and the trivial
probability bound proves TNG2.1 for all R>0. No large-jump first
moment is used, including when sigma<=1.

The exact path identity

\[
 X_{s+\delta}-X_s-\delta V_s
      =\int_s^{s+\delta}(V_r-V_s)\,dr
\]

implies that a position remainder larger than R requires a velocity
supremum larger than R/delta. Substitution in TNG2.1 gives precisely
`C min(1,delta^(1+sigma)R^(-sigma))`. The exponent 1+sigma is
correct. These bounds use only the common stable upper comparison,
so their constants do not deteriorate with the physical cutoff.

## 3. Freezing a random affine graph is legitimate

Fix a terminal time t and a deterministic final window delta<=t.
After conditioning on the full past at t-delta,
`x_c=X_(t-delta)+delta V_(t-delta)` is known. In the Hölder class,
`A=0,b=u(t,x_c)` gives the required approximation. In the Taylor
class, `A=D_x u(t,x_c)` and `b=u(t,x_c)-A x_c` give

\[
 |u(t,X_t)-AX_t-b|\le H|X_t-x_c|^p.
\]

The quantities A,b are measurable and finite under the conditional
law. For the derivative, Borel measurability follows from coordinate
difference quotients of the given Borel function and the pointwise
C1 hypothesis. The actual cutoff process has the conditional restart
law from its current state. Applying TAB with each realized
deterministic A,b is valid since its bound is uniform over all of
them; equivalently its bounded-test argument can be applied after
fixing the past. No future coefficient is frozen or replaced.

For H>0, choose `R=(r/H)^(1/p)`. On a position remainder at most R,
the vector graph-tube event implies the scalar affine slab of
radius 2r for one fixed unit vector e. A union bound with TNG2.2
therefore yields

\[
 \mathbb P(|V_t-u(t,X_t)|<r)
 \le C r^{\sigma\alpha}\delta^{-\alpha}
    +C H^{\sigma/p}\delta^{1+\sigma}r^{-\sigma/p}.
\]

This derives TNG3.1 with no spatial derivative cost in the affine
part and no temporal derivative cost. If H=0, each Hölder-class
slice is constant and each Taylor-class slice is affine. Direct TAB
then gives the stronger power `r^(sigma alpha)` at times t>=tau,
which implies the displayed TNG exponent as well.

## 4. Exponent balance and all uniformities

For the single fixed p of the theorem, define

\[
 b_0=\frac{\sigma(\alpha+1/p)}{1+\sigma+\alpha}.
\]

The condition p>1/(1+sigma) is exactly what gives `0<b0<sigma`.
It holds automatically for the Taylor range 1<p<=2. With
delta=`r^b0`, direct subtraction gives

\[
 \sigma\alpha-\alpha b_0
 =(1+\sigma)b_0-\sigma/p
 =\frac{\sigma\alpha(1+\sigma-1/p)}
        {1+\sigma+\alpha}=\zeta>0.
\]

For `r^b0<=tau`, the chosen window is available at every t>=tau,
and both terms are bounded by a constant times r^zeta. For larger
r<=1, the trivial probability one is bounded by
`tau^(-zeta/b0)r^zeta`. Dependence on H can be absorbed into the
stated constant; optimizing a multiplicative H factor in delta is
unnecessary. No estimate is asserted at the threshold, where this
power becomes zero.

The examples p=1 and p=2 give respectively
`sigma^2 alpha/(1+sigma+alpha)` and
`sigma alpha(sigma+1/2)/(1+sigma+alpha)`. The latter needs only the
uniform Taylor remainder, not a bound on the first derivative.

Tonelli applies to the deterministic Borel graph-tube indicator and
the measurable actual process. The terminal bound thus gives the
occupation bound multiplied by the observed interval's length.
Killing reduces this integrand. No measurable choice of an affine
approximation simultaneously in all times is required beyond the
explicit Borel evaluations already used.

## 5. Fixed local graphs and the limitation

At a fixed positive terminal time, a locally Lipschitz graph can be
multiplied by a smooth compact cutoff that is one on B_R. The result
is globally Lipschitz with a finite, possibly R-dependent constant.
For a locally p-Hölder graph with p above the threshold, the same
cutoff is globally p-Hölder. The cross-boundary estimate uses the
cutoff's Lipschitz bound, local boundedness of the graph, and
`|h|<=|h|^p` for |h|<=1 when p<=1; large separations use boundedness.

To avoid any hidden uniform-in-time local regularity assumption,
one can make this cutoff graph constant in time using the single
terminal slice under consideration. Apply the theorem to that
deterministic time-independent graph and let r decrease to zero.
Then let the integer R increase. This proves the claimed zero mass
on each such fixed graph. It does not provide a uniform modulus
over arbitrary local constants or arbitrary measurable graphs.

**MOST_FRAGILE_STEP_RECONSTRUCTED:** The Taylor affine slope is a
random, possibly unbounded function of the past. Its use is valid
because it is fixed after conditioning and TAB is uniform over
every deterministic affine slope and starting state. The only
remainder to estimate is the centered last-window spatial displacement,
whose stable tail gives the exact positive power above the kinetic
Hölder threshold.

**SOURCE_AND_HYPOTHESIS_CHECKS:** The fixed-p/H/class quantifiers,
pure-jump centered characteristics, exact transport, deterministic
graph, positive terminal-time margin, and stated classical affine
barrier input were all retained. SUMMARY-first recovery was used;
the procedure hash is unchanged at
`64805277286a091ae28f0cbea6b485e5fb8ce8d3`. The conditional mean in
the unresolved projected-law argument is only measurable, so none
of the graph hypotheses can be supplied from that argument. The
original full Hölder problem remains open.
