# Independent audit of the closed-focus occupation and Holder pair

## CANDIDATE_VERSION

Complete CFO1–CFO6 in `closed_focus_occupation.md`, frozen Git blob
`89101a60b6afba1373f5c74e6b8c69d73a740373`, and complete CFH1–CFH4 in
`closed_focus_holder.md`, frozen Git blob
`9469e7ea3ff07af47f8aba7eb3bd102eaa547081`.

Both identities were verified from the workspace, including after the
mathematical reconstruction. No candidate source was edited.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate spawned LLM reviewer, not an author of either candidate. The
reviewer reloaded SUMMARY and the exact target and read both complete
frozen files. The reviewer had previously audited the scalar coupling,
its all-dimensional extension, and the spatially homogeneous Fourier
and Holder pair; those dependencies were rechecked for the changed
interfaces here. Prior status labels and author/root messages were
visible, so this is not a blinded or fresh-context review.

A child reviewer separately reconstructed complete CFO1–CFO6 at the
same frozen hash and reported no material gap. It independently checked
the weighted Fourier argument, transformed cutoff, conditional closed
phase, position identity, backward clock and focus-layer estimate. The
child inherited this task context; no blinded check is claimed. This is
written LLM mathematical scrutiny, not formal verification or external
expert certification.

## SCOPE_CHECKED_AND_NOT_CHECKED

The weighted Fourier theorem CFO1–CFO2 is checked in all dimensions,
0<sigma<2 and every fixed ellipticity interval. Its deterministic common
additive baseline may vary measurably in time and increment. The
nonnegative state-dependent residual is supported above one uniformly
positive increment cutoff on the interval under consideration. The
deterministic phase weight is Borel and lies between fixed positive
bounds. Constants depend only on these displayed structural parameters.

CFO3–CFO6 and CFH1–CFH4 are checked for the proper subclass

    k(t,x,v,w) = b(t,x+(T_*-t)v,(T_*-t)w),   t != T_*,

with b globally defined in its phase variable, increment even, measurable
and between lambda and Lambda. The focus T_* is any real number. At its
single time an arbitrary admissible coefficient is allowed. The
occupation estimates cover every deterministic initial phase point,
both time directions, and intervals that start at or cross the focus.
The Holder conclusion has constants independent of T_* and all
coefficient oscillations, in the explicitly stated local C1(t,x)/C2(v)
classical domain with compact-continuous derivatives and essential data
norms. Solutions and sources need not have closed-phase dependence.

No uniform spatial density at the focus, uniform joint phase-space
density, limiting rough process, or theorem for coefficients depending
independently on arbitrary x and v is certified. The unrestricted target
remains unresolved.

## VERDICT

**NO_GAP_FOUND** in complete frozen CFO1–CFO6 and CFH1–CFH4, with exactly
the proper-subclass scope above.

## ISSUES

No material mathematical gap located. The transformed residual has a
uniform positive cutoff on each endpoint comparison interval; mere
pointwise finite activity is not substituted for that condition. The
conditional density argument freezes the full state, without assuming
independence of its position and closed-phase coordinates. The global
extension is made in the phase variable, and no base-velocity extension
or extremal selector is used to break closure.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. The weighted Fourier extension retains the exact SHF interface

The baseline extension in SCP1 is applicable: couple the deterministic
`b_0-lambda` intensity synchronously. The shifted-minimum lambda-stable
channels and unmatched residual are unchanged. The residual remains
nonnegative, even and supported above delta with a uniform proposal-rate
bound. Infinite additional common jumps leave the difference unchanged,
so the SCP4 reset/doubling nonaccumulation argument is unaffected.
FC5 supplies the same construction and small-power Lyapunov estimate in
every dimension. The resulting meeting and maximum estimates have no
baseline regularity or cutoff dependence.

For steering, let `I=integral_(1/4)^(3/4) g`. The bounds on g give
`g_min/2<=I<=g_max/2`. The marks `w_*=pi e/(2I)` and `-w_*` return the
velocity to zero and generate weighted integral pi e/2. Their sizes
stay in the fixed annulus `[pi/g_max,pi/g_min]`. A jump-time perturbation
of length h changes its integrated weight by at most g_max|h| even for
merely Borel g. Mark perturbations are likewise bounded linearly.
Thus fixed structural time and mark windows achieve the specified
endpoint and weighted-phase tolerances.

The large universal envelope with u in (0,Lambda) can be used with this
baseline as well. One explicit construction assigns u<=b_0(t,w) to the
deterministic baseline and b_0<u<=k to the accepted residual, adding
rejected dummy proposals where necessary. Splitting this driver at r_0
gives independent large and small drivers and preserves the actual
baseline-plus-finite-residual law. The prescribed large marks have
u<lambda/2 and are accepted for every state.

Condition on all large proposals, not on their acceptance decisions.
The remaining small drivers are independent, their state-dependent
acceptance remains predictable, and evenness cancels finite-annulus
drifts. The conditional martingale bound is
`E sup|M|^2 <= C Lambda r_0^(2-sigma)`. The weighted error is at most
g_max sup|M|. Decreasing r_0 yields conditional success probability at
least one half; multiplying by the positive large-configuration
probability gives a uniform lower bound for both steering events. This
does not subtract an unconditional error from a rare-event probability.

Equal-mass restriction of the disjoint steering events is exactly the
one checked in SHF4. Their future endpoints are within 2eta. Set
`H=A eta^sigma`, first choose A so meeting failure is at most 1/16,
then choose eta so the chance that the weighted future difference
exceeds 1/8 is at most 1/16. The latter uses
`|integral g(V-V')| <= g_max H sup|V-V'|` and the beta-moment with
beta=gamma/2. On the resulting event the terminal velocities agree and
the scalar phases differ by pi within 1/4. The same possibly complex
terminal value therefore multiplies both phases, giving modulus at most
1/4; the bad-event bound is two. The paired mass p and remainder 1-2p
give the claimed uniform operator contraction.

Kinetic rescaling changes the weight to `g(s+r^sigma u)`, preserving its
bounds, and the residual cutoff to delta/r. The initial-velocity term
is deterministic. The weighted phase remains additive under the exact
velocity Markov composition rule. Hence the full-block iteration works
for arbitrary bounded Borel complex terminal functions, with the same
frequency exponent sigma/(1+sigma). Fourier inversion gives the
weighted-integral density with exponent D=d(1+sigma)/sigma.

### 2. The normalized closed phase has a uniformly finite residual

The physical cutoff is in w, not in the closed-phase increment. Write
`a(r)=T_*-r`. Away from the focus its closed-phase threshold is
`delta|a(r)|`. The product rule gives

    dY = dX + a dV - V dr = a dV.

The deterministic drift cancels exactly. Changing symmetric
compensation radii introduces no drift because the increment kernels
are even. This is an identity of the actual physical semimartingale,
not a formal closure after conditioning.

At a fixed endpoint t with a_t!=0 use the last interval of length
`h=min((t-s)/2,|a_t|/2)`. Then
`q(r)=a(r)/a_t=1+(t-r)/a_t` is positive and lies in [1/2,3/2], including
when a_t is negative. For U=Y/a_t an original velocity jump w becomes
the U increment z=q(r)w. Stable-measure scaling therefore gives exactly

    k_tilde(r,U,z) = q(r)^sigma b_delta(r,a_t U,a_t z).

Its deterministic common baseline is lambda q(r)^sigma. Its remaining
coefficient vanishes for `|z|<delta q(r)`, hence for `|z|<delta/2` on
the entire interval. The lower and upper bounds are
`lambda 2^(-sigma)` and `Lambda (3/2)^sigma`. Consequently the uniform
finite-residual hypothesis of CFO1 holds, independent of a_t and T_*.

The deterministic change of jump marks transforms the independent
physical drivers into independent drivers with this time-dependent
intensity. On the chosen interval the transformed residual envelope is
uniformly finite. Its recursion depends only on current U and time.
Thus conditional on the entire physical state and past at the interval
start, the future U law is the closed evolution starting at U_u. This
uses the explicit interlacing construction; no unproved uniqueness for a
general infinite-rate state-dependent equation is required.

### 3. The spatial law is a weighted phase after freezing the full state

Since a'=-1 and X is absolutely continuous,

    d(X/a)/dr = V/a + X/a^2 = Y/a^2.

Integrating and substituting Y=a_t U proves

    X_t = (a_t/a_u) X_u + integral_u^t q(r)^(-2) U_r dr.

The weight lies in [4/9,4]. Conditional on the full state at u, the first
term is a deterministic shift and the second has CFO1's bounded density
for a deterministic starting U_u. The estimate is uniform in both
frozen coordinates, so averaging preserves it. No independence of X_u
and U_u is needed. Earlier crossings of the focus do not matter because
the last comparison interval avoids it and the actual process has a
conditional restart there.

This yields `C min(t-s,|T_*-t|)^(-D)` for all positive elapsed times
except the focus itself. For occupation, remove the initial layer of
length epsilon and the focus layer of length at most 2epsilon. The
remaining density is at most C epsilon^(-D), so

    E integral 1_E <= 3epsilon + C epsilon^(-D)|E|.

Optimization gives the stated power 1/(D+1). Null sets follow by letting
epsilon decrease to zero; the initial and focus instants have zero
Lebesgue time measure. This also justifies passing from Borel to
completed Lebesgue sets. Killing only decreases occupation. The proof
works from points and on intervals crossing or beginning at the focus.

### 4. Backward clocks and arbitrary transformed focuses are covered

In backward elapsed time theta, physical time is t_0-theta, a has
derivative +1, and dX=-V dtheta. Hence dY=a dV again and
`d(X/a)/dtheta=-Y/a^2`. On a last interval of length at most half the
absolute endpoint a, the ratio a(r)/a_end still lies in [1/2,3/2]. The
position formula therefore has the same positive weight with one common
minus sign, allowed by replacing xi by -xi. The exceptional layers are
the initial and focus layers in this elapsed clock.

Under Galilean kinetic scaling the phase becomes

    x_0+(T_*-t_0)v_0
      +r^(1+sigma)[xbar+((T_*-t_0)/r^sigma-tbar)vbar],

and the increment argument has the same factor r^(1+sigma). The new
focus is any real `(T_*-t_0)/r^sigma`; restricting focuses to a fixed
physical interval would not suffice for iteration. CFO's uniformity in
all real focuses discharges this requirement. Extending b in its global
phase variable and time retains closure. Setting k to lambda outside a
base-velocity ball would not do so and is correctly excluded.

### 5. Essential norms and the local Holder conclusion use actual laws

For t!=T_* and fixed v, the map from (x,w) to
`(x+a(t)v,a(t)w)` is an invertible affine map. Fubini therefore pulls a
null exceptional set of a Borel representative of b back to a joint null
set of (t,x,v,w), despite a(t) tending to zero near the focus. The focus
time itself is a null time slice. Symmetrization, clipping and the
single-time coefficient repair preserve the equation almost everywhere.

At each fixed physical cutoff the full process is additive stable
velocity noise plus finitely many residual proposals on a compact time
interval. Conditional on their complete configuration, its last
proposed time is strictly before a fixed positive endpoint almost
surely. The post-proposal state depends only on the past baseline;
the remaining independent integrated baseline has a full kinetic
density. This argument tolerates position-dependent acceptance and
also applies at the focus. Tonelli gives avoidance of spacetime null
sets by full and stopped occupation from every deterministic start.
No uniform joint-density constant is extracted from this argument.

After essential-bound exterior clipping, the two signed normalized
functions `g=1 +/- u+H(t+1)` are nonnegative supersolutions almost
everywhere. On comparison bases a velocity cutoff G=chi g equals g and
satisfies `L_k G<=L_k g`, because all receiving g values are nonnegative.
Replacing only small physical increments by lambda costs
`e_delta <= C(Lambda-lambda)||D_v^2G|| delta^(2-sigma)` on fixed compact
comparison regions. Adding `e_delta(t+1)` supplies the almost-everywhere
supersolution for the actual cutoff law. Its bounded Borel operator
expression has an exceptional set with zero actual occupation, so the
stopped classical comparison holds from every start, including at the
focus. Nonnegative velocity overshoots are retained.

The complete CB2–CB6 bridge uses only full ellipticity, confinement,
open-box accessibility, Markov restart, PO and this stopped comparison.
Its half-measure constant is therefore uniform in delta and T_*.
Letting the classical-test error tend to zero gives the one-scale
oscillation estimate. NB2 clipping changes only the source; the exact
Galilean formula above keeps every rescaled coefficient in the same
proper subclass. Its tail exponent below sigma and Euclidean conversion
give CFH4.1. No extremal coefficient is selected and no limit of the
cutoff processes is taken. Continuity and the comparison itself include
interior focus-time points.

## SOURCE_AND_HYPOTHESIS_CHECKS

The following identities were verified in the workspace. Dependency
uses are restricted to the indicated results.

| Source | Blob | Use |
| --- | --- | --- |
| `spatially_homogeneous_fourier.md` | `e9de79a9fab9997e16dfa03e76c0e0ac93eed51e` | SHF1–SHF6, with every changed weighted/baseline interface reconstructed above |
| `spatially_homogeneous_holder.md` | `4f9f9b7dc6469c18380ea19ba3edc80bf86cf2ec` | XH2–XH5 actual cutoff AC, essential-source and local iteration interfaces |
| `spatially_homogeneous_audit.md` | `5390dd238389ffc1d1f07faf90875a9381ce8fb4` | Prior complete audit by this same reviewer, disclosed as prior involvement |
| `scalar_coupling_probe.md` | `45292c4a2feb92d0188446803beb88193493c48b` | SCP1–SCP6, especially deterministic common baseline and uniformly finite residual |
| `focusing_coupling_probe.md` | `d23a8fa861a6001693c303b3f300c2a46d23c454` | FC5 all-dimensional scalar-state coupling |
| `conditional_holder_bridge.md` | `2cd23572809bca17986841017590f6810fba2d10` | CB1 PO and CB2–CB6 comparison-to-oscillation route; no CB7b selector |
| `projected_hitting.md` | `74d190becf40462d9a469b9a74a21972569cb871` | PH1–PH2 large-set hitting and confinement |
| `nonlocal_bridge.md` | `98b0ccf67dd52113fa215e4a5e93707b4d44edf3` | NB2 full clipping, iteration and Euclidean conversion |
| `time_dependent_reference_holder.md` | `637abb483ddb16c1a524b6b7055de737e41ed35e` | TR3–TR4 last-proposed-jump AC and actual-kernel comparison |

The already audited purely geometric covering result in CB5 is used in
its stated form. No PDE regularity theorem for a different kernel class
is imported. The dependencies are acyclic: scalar coupling gives
weighted Fourier cancellation, the normalized closed phase gives spatial
density away from two time layers, that gives PO, and actual-kernel AC
supplies the separate essential-source comparison before the existing
geometric bridge and tail iteration are applied.
