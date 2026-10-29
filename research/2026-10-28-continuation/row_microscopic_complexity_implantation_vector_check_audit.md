# Independent audit of microscopic complexity implantation

Date: 2026-10-28. Reviewer: `/root/audit_row/vector_entropy_check`.

## Frozen source, scope, and verdict

**CANDIDATE_VERSION:** `row_microscopic_complexity_implantation.md` (MCI),
Git blob `c574a5832b4e02b3e6f9dd3d25353de359333894`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** Separate-agent reconstruction of
the complete candidate and its stated local interfaces, without using
another audit's verdict as evidence. This reviewer previously reconstructed
HCO's matrix argument and read its complete current source again here.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Checked the centered-difference bound,
exact measurable implanted coefficients, actual finite-interlacing law,
conditional velocity-row retention at time scale ell^sigma, actual and
alive conditional-row averaging, independence from logarithmic annulus
length, parameter choices, and the conditional adaptation of ROR's
stopped-martingale passage. Read ROR, MRP, TBI, DHO, HCO, and DSC in full
for these interfaces. STF's production of the original classical sequence,
STE's sharp range estimates, and DSC's inherited viscosity contact theorem
remain expressly imported inputs. Their complete earlier proof chains
are not independently certified here. No existence of a sharp-failure
profile, exact prelimit LSP law, or target counterexample is established.

**VERDICT: NO_GAP_FOUND** for the revised candidate in this scope.

**ISSUES:** One necessary scope correction was requested and verified.
The initial version, `380f50c040750c6fe48c6f04eb06a82bf5f37977`, did not
explicitly require lambda<Lambda for its divergence claim. At equality,
c=0 and the constant coefficient has zero approximation error. The final
source explicitly imposes 0<lambda<Lambda in MCI2 and states that MCI1
alone permits equality. No other repair is required.

Supporting source versions inspected:

| Source | Git blob |
|---|---|
| DHO, `row_actual_law_hadamard_obstruction.md` | `6feda55220e1e56fe0c65e2bfe8a53c0cb861296` |
| HCO, `row_balanced_hadamard_complexity_obstruction.md` | `78ad0825dc8fa7073de79c2deb43c4d2aee95dba` |
| ROR, `row_original_classical_martingale_realization.md` | `e1d7c45d9de47a7899638bd64c6e40d005e209c3` |
| TBI, `truncated_baseline_interlacing_density.md` | `289c16f3fa2521eea1e591e26979c92315bf116f` |
| DSC, `../../direct_same_time_contact_overlap_reduction_20261027a.md` | `52f3a6d31e45c9a9a6929c5ef13cd18dcc0c441c` |
| MRP, `../../sharp_profile_relaxed_martingale_realization_20261027a.md` | `74b07ee9ef94a56ec8cd337d53bcc21f7a6770ff` |

## Local generator perturbation

The comparison concerns two FINAL increment-even multipliers in the same
interval, agreeing outside |w|<r. Their difference is even and bounded
by Lambda-lambda. Thus

    (L_new-L_old)f(t,x,v)
      = (1/2) int delta_w^2 f(t,x,v)
                       (k_new-k_old)(t,x,v,w) nu(dw).

The Hessian assumption on the velocity r-neighborhood covers both
segments from v to v+w and v-w. It gives |delta_w^2 f|<=H|w|^2, so

    |(L_new-L_old)f|
       <= [(Lambda-lambda) H omega/(2(2-sigma))] r^(2-sigma).

This is an absolutely integrable difference of the principal-value
generators. No derivatives of either coefficient appear. The estimate
bounds the entire ball, hence also the simultaneous annulus implant and
the replacement by lambda below eta. It is independent of the annulus
inner radius, its logarithmic length, and its subdivision count. An
arbitrary nonsymmetric alteration would not have this estimate, but MCI
requires final evenness and its actual radial construction has it.

The function is not altered. Its contacts and modulus therefore do not
need a stability argument. The new equation has the old source minus
this generator difference. For each individual W_j its finite Hessian
norm can be paid by choosing r_j sufficiently small; no uniform Hessian
bound is assumed or produced.

## Actual construction and the conditional maximal estimate

The Hadamard implant is Borel, radial in w, and has values lambda or
Lambda. The modification below eta is radial and lies strictly below
the implant, because eta<r exp(-L). At each fixed parameter choice eta
is strictly positive, even if extremely small.

The additive lambda baseline below eta and independent finite Lambda
proposals above eta give TBI's exact conservative recursion. Acceptance
uses the preproposal phase. Its accepted compensator is the stated
multiplier times nu(dw)dt, its symmetric velocity drift is zero, and
there is no continuous velocity martingale. The finite proposal rate
can grow without affecting any subsequent estimate, since those use
the accepted stable upper bound rather than the proposal rate.

TBI's positive-age density interface applies with fixed cutoff. After
conditioning on the independent proposal skeleton up to deterministic
t>0, the final positive interproposal segment has additive kinetic noise
independent of its starting state and possessing a smooth density. This
proves phase absolute continuity even from singular initial positions.
There is no density constant uniform in eta, and none is needed here.

Here is a direct reconstruction of MCI2.2. Split all ACTUAL velocity
jumps at a=ell/32. The conditional expected number of jumps larger
than a before tau is at most C tau ell^(-sigma). The compensated
martingale of jumps of size at most a has conditional second moment
at most C tau ell^(2-sigma). Its conditional Doob inequality therefore
bounds the probability that its supremum exceeds ell/8 by
C tau ell^(-sigma). The finite annulus compensation has zero vector
integral by increment evenness. Outside the large-jump event, the full
velocity increment is this small-jump martingale.

All assertions are valid conditional on F_0: multiply the compensator
and martingale identities by an arbitrary F_0 event. Future controls
need not be independent of the initial state. Combining the bounds
gives MCI2.2 with a structural constant independent of N,L,r,eta.
The candidate only uses ell<=1; eventually every increasing N sequence
has this property. The same split also works for larger ell if needed.

Choose theta so C theta<=1/4 and tau_N=theta ell^sigma. The middle half
of a row has distance ell/4 from its boundary. Consequently the event
sup_(t<=tau_N)|V_t-V_0|<=ell/8 keeps its first coordinate inside that
row throughout the interval. Its conditional probability is at least
3/4. Since the middle-half initial mass is at least

    q_* ell/2 = q_* a/m = p_*/m,

the mass of each actual current row is at least beta0/m, with
beta0=3p_*/4. The row bound holds at every deterministic t in the
retention interval, not merely at selected observation times.

## Conditional-row algebra and arbitrarily deep annuli

At a good deterministic time let E_i be the actual current-row event,
with w_i=P(E_i)>=beta0/m, and put W=omega L. Conditional expectation
over E_i and normalized log-polar integration over radial column j
give

    a0+cS_ij=A_i+d_j+<b_i,C_j>+E_ij.

The angular term becomes a row constant because it is independent of
increment radius. The deterministic common-increment field becomes a
column constant. Strong measurability and boundedness give Bochner
averages b_i,C_j with their original norm bounds. Their pairing factors
because C is deterministic; b and A may depend on the full actual past.
This would not hold for an unrestricted path-dependent C.

Jensen with cell mass W/m gives

    |E_ij|^2 <= m/(w_i W)
       E[1_(E_i) int_(cell j) |e_t(w)|^2 dmu_log(w)].

The row events and radial columns are disjoint. Summing yields
||E||_F^2<=m^2 D_t/(beta0 W). The error-infinite case already satisfies
the desired lower bound. In the finite case the balanced matrix removes
the constants, A_i, and d_j. For Q_ij=<b_i,C_j>, finite-row Hilbert
operators give ||Q||_*<=m M_b M_C=mR even in infinite dimension.
Since ||S||_op=2sqrt(N) and ||S||_F=m,

    c m^2 <= 2sqrt(N)mR+m||E||_F,
    c <= R/sqrt(N)+sqrt(D_t/(beta0 omega L)).

This is exactly MCI2.4. It is valid almost everywhere in time for the
measurable decomposition; integration gives MCI2.5. A deterministic
velocity jump time has zero probability, and dt-a.e. evaluation may
equivalently use the predictable pre-jump phase.

Taking N_j->infinity and L_j=j/tau_(N_j) gives, for EVERY fixed finite R,

    expected time-integrated error
       >= beta0 omega j (c-R/sqrt(N_j))_+^2 -> infinity.

The sequence N_j does not depend on R, and decompositions can be
chosen anew for each j. Independently choose r_j<=1/j small enough
that its Hessian-paid generator error is at most 1/j, then choose
0<eta_j<r_j exp(-L_j). Each eta_j and proposal rate remains finite.
Logarithmic cost and generator size are therefore simultaneously
controlled in the opposite directions claimed.

## Most fragile application step: retain the cost before exit

In MCI3 the DSC receiving law is uniform on one fixed nondegenerate
absolute-velocity annulus. Its first-coordinate marginal is bounded
below on a fixed interval: in d>=2 one can take a small ball contained
in the annulus and an interior interval of that ball's projection;
in d=1 take an interval inside one annulus component. This interval
need not be centered at zero. The initial tag and the two spatial
atoms do not change this velocity marginal. Their joint phase support
lies in a fixed compact, uniformly in the sharp-profile parameter.

On the row-retention event the FULL velocity, not merely its first
coordinate, stays within ell/8 of V_0. For ell<=1 it therefore stays
in a fixed compact and |X_t-X_0| is at most a fixed constant times
tau_N. Decreasing theta if necessary makes this displacement smaller
than a fixed margin. All sufficiently large ROR boxes contain this
fixed phase neighborhood, so the event implies tau_ROR>tau_N.

In particular the argument retains, row by row,

    P(V_t^1 in I_i, t<tau_ROR)>=beta0/m.

It does NOT subtract a single global exit-probability error from each
shrinking row mass. That subtraction could destroy the estimate as
m grows; the conditional retention event avoids it. Conditioning the
matrix calculation on these alive row events preserves every factor
bound and every cancellation. Jensen then bounds the matrix error by
the occupation error with 1_(t<tau_ROR). Thus the full stated lower
bound is paid within the region where the classical residual is
controlled.

## Conditional ROR passage and exact limits of the obstruction

Fix one alpha and its original classical sharp-profile approximants,
as supplied by the imported STF hypotheses. ROR2 gives globally bounded
extensions W_j, local convergence to u(-t,z), finite individual jets,
an existing residual tending to zero on growing stopping boxes, and
the global bound C_T R_j^alpha. The implant changes only the coefficient.
MCI1 adds at most 1/j to the residual. Essential-source exceptional
sets are still null for actual time occupation by the fixed-cutoff
TBI density argument.

Uniform stable characteristics give the same beta moments and exit
probability C_T R_j^(-beta). Actual overshoot values of W_j are kept.
The stopped colors satisfy the same growth bound by the phase supremum
and have uniformly bounded fourth moments when 4alpha<beta. Their
vanishing drift and uniform integrability therefore still pass to a
true martingale u(-t,Z_t) along joint path/control subsequences.

This uses ROR's unrestricted compactness and stopped-martingale
argument, NOT its class-preserving row-budget conclusion. The implanted
prelimit coefficients need not retain ROR1.1. The full stable control
space U in MRP4 is nevertheless compact, and its smooth-test generator
continuity and predictable barycenter construction remain applicable.
No uniqueness or equality with the old actual path law is required.
The imported STE range and unchanged initial near-binary data then
give MRP's O(alpha) limiting bracket and clipped BV-source budgets.
At finite j one has stopped processes with a vanishing residual, not
an exact LSP sharp law. A subsequent alpha->0 limit is a separate
step; it does not turn the divergent prelimit costs into a limiting
cost lower bound.

Indeed for m(dw)=(1 wedge |w|^2)nu(dw), uniformly at every base,

    int |k_new-k_old| dm
       <= (Lambda-lambda) omega r_j^(2-sigma)/(2-sigma) ->0.

On every fixed increment annulus the perturbation is eventually zero.
Every fixed smooth compact test also has a uniformly vanishing generator
perturbation. Thus the large critical-logarithmic error can disappear
entirely in the actual relaxed-control limit. This is the precise
reason MCI obstructs a uniform raw PRELIMIT budget from the stated
realization package while leaving a budget obtained after limiting,
a scale-selected criterion, or a different choice of realization open.
It gives no irregular bounded classical solution and no counterexample
to the authoritative unrestricted Holder estimate.
