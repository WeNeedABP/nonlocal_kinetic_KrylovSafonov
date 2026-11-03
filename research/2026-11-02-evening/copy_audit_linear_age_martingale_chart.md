# Independent audit of the positive linear-age tilt and raw chart

Date: 2026-11-03. Auditor: /root/copy_current.
Candidate: `entropy_linear_age_martingale_tilt_chart.md` (LMT), frozen
`40de10f98b32229ca3356010845e08fc4632d8e8`.
Verdict: **NO_GAP_FOUND** in the stated bounded-jump, finite-moment,
buffered nonatomic whole-graph scope.

## 1. Actual law, enhanced row, and exact moments

I independently reconstructed LMT1--7, including the positive density,
both flag conventions, the uniform-moment argument, and the corrected
normal-current subtraction. The path identity

    dL_t=c kappa_t(dN_t-lambda_0 dt),
    L_t=D_t+kappa_t T_h(t)>=1

gives a true positive martingale, not merely a formal solution of a
forward equation. Its terminal density therefore supplies the exact
weighted marginals B mu/M_0. For a physical source jump the density
increases by c kappa; for other physical jumps it does not jump.
Original marked compensation hence gives precisely
K+c kappa j_A/L_pre. Its conditional phase projection is
K+c kappa j_A/B, by Bayes weighting with L. Neither calculation asserts
an unsupported Markov property of the projected phase process.

The additional row is even and retains every original small mark.
Its integrated rate is at most lambda_0(e^ell-1), since D>=1.
The independent extra coloring and the single distinguished-source
mark have the same expected birth measure but different future laws;
the candidate correctly distinguishes them.

The linear age equation gives

    (partial_t+v partial_x)(B mu)
       =L_K^*(B mu)+c kappa(beta_A,post-lambda_0 mu dt).

The two terms in the last source cancel against 1; they cancel against
v precisely because the annular mark has zero first moment. Thus both
base mass and momentum are conservative. The constant mass formula
M_0=C-lambda_0 exp(-cs) is correct for the stated zero-age start, and
both genuine slab faces are retained.

The uniform moment payment uses the actual source sum. After a source
stop, the bounded-jump conditional martingale estimate bounds the later
velocity maximum by the premaximum and the bounded source mark.
Compensation is then applied only to this predictable premaximum.
The age kernel integrates to at most one. This proves LMT13 without
an artificial power of c and also pays the first position moment.
No claim about a uniformly bounded age-path supremum is needed.

## 2. Raw chart and current normality

I checked the applicable scope in PPA1--7,
`rank_pressure_pair_anchor.md`, frozen
`edf5e14170a5fa5d78ca7ba857409183757c7848`, and the exact current
identities in MEC/TNC:

- `rank_physical_minty_entropy_current.md`,
  `0a5de89675a4fa7b169949f60adc026adeedf2a9`;
- `rank_threshold_integrated_normal_current.md`,
  `a6df6797bf4dc522d7da34c4478637094c281c0f`.

The every-time nonatomic buffered assumption, explicit in the final
LMT1, is required by this invocation. It transfers under the positive
tilt. The enhanced law has the needed predictable even row and finite
upper constant at each fixed h, together with the paid moments.

The raw hinge has distributional Hessian [[P,-j],[-j,rho]]>=0.
For a compact smooth eta, let rho_eta,j_eta denote its moment pair and
pi=rho P-j^2. The two needed symmetrized bounds are

    |rho j_eta-j rho_eta| <= Lip(eta) pi,
    |rho_eta P-j j_eta|
        <=[2||eta||_infinity+Lip(v eta)] pi.

The second follows from
w eta(v)-v eta(w)=(w-v)(eta(v)+eta(w))-(w eta(w)-v eta(v)).
Both eta and v eta are globally Lipschitz. Consequently these estimates
require no bound on the velocities in the population. The cumulative
source includes BOTH B L_K eta and the annular addition, and is bounded
by C_eta(1+c). The adjugate inequalities
(1+rho)/J<=1 and |j|/J<=1/2 then prove the claimed compact-entropy
Lipschitz bound in the raw chart.

The normality step has two separately paid ingredients. First, the
constant normalization W=M_0 Law_Q changes its Minty chart by
M_0 Id+(1-M_0)G_Q. The differential eigenvalues lie between
min(1,M_0) and max(1,M_0); the displayed inverse formula is correct.
This is a legitimate bi-Lipschitz chart transition and is quite
different from an arbitrary state-dependent reweighting.

Second, the removed finite-annular vertical current is normal, not
only finite in mass. Its threshold-integrated hinge generator is
(1/2) int w^2 j_A nu, and the total variation of its threshold
derivative is at most int |w|j_A nu. Both are finite. Its base-only
chart push preserves vertical direction and commutes with threshold
differentiation. Subtracting it from the enhanced TNC current therefore
leaves a normal ORIGINAL-row own-chart current, with positive original
hinge flux and the exact signed phase boundary. The operation does
not give a mass-additive positive-subcurrent relation.

## 3. Distinguished source and original postfuture

The terminal decomposition into the initial-age branch, terminal
background branch, and sum of weighted original source events is
exact. With the initial-age branch declared ALREADY born, the unborn
path marginal at time t is D(t)P/M_0. The remaining future-source
weight has conditional expectation lambda_0(kappa_b-kappa_t); adding
the terminal background yields exactly D(t).

Thus in the enlarged flag filtration the untagged physical row before
birth remains K, and the distinguished row is c kappa j_A/D(t).
At that single marked jump the flag flips; the path weight thereafter
is the past-measurable constant c kappa_tau. Its conditional future
is the ORIGINAL selected future. This is a genuine stopping-time mark
in its new flagged law, not an asserted stopping time in the old
unaugmented filtration. The exact flag marginals are D mu/M_0 and
kappa a_h mu/M_0. The alternative convention which initially treats
T_h(s) as unborn has denominator T_h(s)+D(t), as the candidate states,
and must not be mixed with the cleaner displayed flag marginals.

## 4. Certified scope

The note supplies an honest positive auxiliary path law, conserved raw
moment chart, finite own-chart ORIGINAL-row current, and a distinguished
source with the actual original postfuture. These are stronger than
formal weighted-phase bookkeeping.

It does not identify the born-only lifted current with a normal
positive restriction of the total current. The mixed tag-difference
pressure term is not canceled by the symmetric full-population pair
formula. No original-chart transfer, additive logarithmic receiving
bound, or unrestricted target closure is certified by this receipt.
