# Audit of the classical-cylinder repair for bounded path correctors

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited PCR: `root_classical_cylinder_corrector_repair.md`, Git blob
`95bd907397a82270b93e66aa7fa0bdcbdca8e842`.
Audited corresponding PMC: `geometry_bounded_path_martingale_correctors.md`,
Git blob `78ccdd1bdbd98eb71c6d87ee75c8e00157dfb2b9`.
Verdict: **NO GAP FOUND in the repaired finite-classical-cylinder interface
and its uniform bounded-payoff/original-profile classifier conclusion.**
This supersedes the unsupported old premise that ancient U_alpha is C2.
No scalar-forward closure follows.

Sources read in full during this audit: MRP,
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`, blob
`24bf43568433987c8b6f000bae1ca60d227d8b25`; and ROR,
`../2026-10-28-continuation/row_original_classical_martingale_realization.md`,
blob `e1d7c45d9de47a7899638bd64c6e40d005e209c3`.

## 1. Classical approximation and pointwise row choice

MRP2 supplies bounded smooth realizations on growing cylinders with
vanishing residual and compact uniform approximation to the continuous
profile. Alternatively, ROR2 retains the original classical sequence,
cuts it off strictly inside its expanding classical region and extends
by zero. That W_j is globally phase-classical, with finite individual
derivative norms and bound C_T(1+R_j)^alpha. Its cutoff tail error tends
to zero because alpha<sigma. Fixed-factor changes in the cylinders give
the 2R receiving margin required by PCR1. ROR's later row-window
restriction is irrelevant to these approximation facts.

For the cutoff-classical alternative, W_j is globally continuous in the
phase variables, including all receiving velocities. On an inner compact,
its bounded local Hessian dominates small centered differences; its global
bound dominates the integrable large-mark tail. Consequently both Pucci
extremal integrals are continuous in the base, as is its transport/time
derivative. The a.e. interval inequalities inherited from the original
classical equation therefore extend to EVERY base in the stopping
region. The same conclusion holds for the smooth MRP realization.

The extremal rows are the measurable even lambda/Lambda sign choices
for D_w W_j. Projecting the required negative transport derivative onto
the finite interval between their two integrals, then taking the scalar
convex combination of those rows, realizes the projected value exactly.
The resulting residual has magnitude at most H_j at every stopping base.
If the interval has zero length either row works. This is a valid Borel
pointwise selection and avoids relying on phase absolute continuity of
a finite-activity process. It preserves the unrestricted original row
interval; no extra constrained-row claim is made.

## 2. Order of choices and uniform stopped overshoot

For each fixed small alpha, epsilon_j and H_j tend to zero while R_j
increases. Since 2alpha<beta and alpha<sigma, every radius/tail condition
in PCR3 can be imposed together with epsilon_j,H_j<=alpha². The choices
precede the eventual payoff.

Before the localization exit, W_j differs from U_alpha by at most
alpha², so the deterministic ancient envelope and the NEW law's own
structural maximal moment estimate bound its overshoot in L2 by
C_T alpha. On the exit event, including initial outside points, the
squared global bound costs at most
`C_T(1+R_j)^(2alpha)P(exit)<=alpha^4`. This pays the actual overshoot
value rather than discarding the exiting jump. The initial tagged
deficit follows from the original initial deficit on the approximation
region and this same global-bound/exit estimate outside it. Thus PCR4
is uniform under every subsequently selected admissible row, including
small-jump truncations.

Only after this choice is the individual Hessian of W_alpha used to
choose delta. Taylor's formula uses a slightly enlarged compact
contained in the receiving margin; taking delta<min(1,R_alpha) is
harmless. Its omitted integral is O(delta^(2-sigma)), with a finite
constant for this W_alpha. The total pointwise pre-exit drift is then
at most 2alpha², including the approximation residual. The resulting
reference has finite retained jump rate and is constructed along the
deterministic kinetic flow by measurable thinning. No derivative of
U_alpha or exceptional-base occupation theorem is used.

## 3. Bounded path corrector and cap budgets

The finite reference's natural canonical filtration consists of the
initial tagged state and its finite list of jump times and marks. The
bounded terminal payoff has the standard bounded Doob integrand xi,
with |xi|<=2 and hypothetical receiving value g_-+xi in [-1,1] almost
everywhere in the retained mark compensator. Positive lower row bounds
and equivalent finite-rate likelihood changes retain those versions.
The same argument was checked in the detailed PMC audit.

For H=W_alpha-alpha g, its new drift is exactly the bounded old W
remainder plus the paired row-change integral against D^H. The old g
drift is zero; no payoff derivative appears. Thus the NCF cap algebra
applies with the common source `2alpha²(t wedge tau)+c_*alpha log(1+t wedge tau)`.
The stopped W overshoot just proved and the bound |g|<=1 pay both cap
compensators in L1 and L2 with the stated uniform constants. All
semimartingale calculations here concern a classical bounded W and a
finite marked-process martingale. They make no claim that the ancient
continuous U lacks a continuous martingale part on its own realization.

## 4. Receiving comparison and full-law classifier passage

Inside the approximation region, the scalar cap repair, the alpha g
shift and the alpha² approximation error give precisely
`|clip G-clip U_alpha|<=2alpha+alpha²`, also at hypothetical receiving
marks. If a pre-exit departure has a receiver outside |v+w|<=2R,
then |w|>R. The ENTIRE fixed-J tail of those receivers costs O(alpha²),
without a pointwise comparison there. The post-exit physical receivers
cost at most q_J T P(exit)=O(alpha²), since clipped deficits are bounded.
Thus PCR9 follows from the stopped cap receiver bound.

The remaining small receiving ball has volume O(delta^d)<=O(alpha²).
In OLU's threshold step it costs at most C alpha/s<=C/s² in the allowed
range alpha s<=1+sigma. All comparison errors are therefore harmless
for the same fixed-s classifier, whose sharp modulus comes ONLY from
U_alpha. No sharp modulus or exact anchor normalization of W_alpha is
required. All approximations, cutoffs and radius choices were fixed
before the bounded payoff, so uniformity includes alpha-dependent
payoffs of arbitrary canonical-path complexity.

Finally the extended full control differs from the actual finite-cutoff
generator on compact smooth TESTS by O_phi(delta^(2-sigma)). The usual
actual path/control passage therefore gives a full structural kinetic
law, and the fixed-positive-noise tagged-density passage gives the
spatially readable tag. Neither W_alpha nor the Doob corrector nor its
nonlinear selector needs a limit. The corrected proof preserves the
exact continuous original profile precisely at the classifier stage
where its established properties suffice.
