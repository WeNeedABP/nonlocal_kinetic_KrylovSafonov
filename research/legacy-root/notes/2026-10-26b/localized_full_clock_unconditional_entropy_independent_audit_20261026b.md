# Independent audit of continued-phase, reset-color localization

Date: 2026-10-26. Auditor: `/root/alternative_analysis/flatness_independent`.
Result: **NO_GAP_FOUND in the stated localized auxiliary balance and
paid-error reduction**. The signed passive current and target conclusion
remain unresolved.

Frozen candidate: `localized_full_clock_unconditional_entropy_20261026b.md`
(LUC), hash `e0123876ccc4c6439038930739f4d0b5b178e521`.
The complete candidate and its amendments were inspected, together with
the complete final NCL source
`near_extremal_exit_color_localization_20261026b.md`, hash
`7e42801245a34540bcb5cb80d109c6537602c90c`. UCF, DFB, DAC, DCF, SCM,
GPJ and the original SCI classical-test interface were already inspected
in full and reconstructed in this auditor's preceding reports.

Related authorship is explicit: this auditor wrote SCM/GPJ, proposed
DFB's Gaussian L1-BV repair, and discussed the smooth extension and BV
localization with LUC's author. The auditor did not author or edit LUC
or NCL. The present audit reconstructs their application rather than
treating previous author/reviewer labels as evidence.

## LUA1. Actual law, hidden variables, and original stopped budgets

The core lies strictly inside the classical region. The actual phase
law before its geometric exit is the existing SCI approximation. At
that stopping time, concatenating fresh admissible additive stable noise
constructs a continuing phase law without solving a new rough SDE.
Its predictable velocity kernel retains increment evenness and stable
bounds. There is no added velocity drift or continuous martingale.

All current kernels and update rules use the PRE-JUMP flag, i.e. A_(r-)
at a jump. The display A_r=1_(r<rho) describes the post-event alive
process; its left limit is understood in every predictable current
coefficient. The Gaussian observer sees phase only. Neither I, the flag,
nor the actual clock is added to the observed record. This preserves
the unconditional posterior problem and avoids a cemetery-label
information source.

Geometric exit rho and the integration cap tau=rho wedge T are correctly
separated. The cap alone does not reset the color or kill phase. The
original stopped first moment and Ito square identity give

    E|I-F_tau|<=delta,
    E int_0^tau Gamma_K(f)dr<=3delta.

Conditioning first on I proves these for a mixed low/high population;
the physical time t_star-r is common to both. The SCI consistency error
is included in e and hence delta. No derivative bound uniform over
solutions, exit-law density comparison, or future-event conditioning
is used.

For a jump exit, |I-f_pre|^2<=2|f_post-f_pre|^2+2|I-f_post|^2.
The compensator of the second term is the single original retained
exit-deficit expectation. Consequently

    E int_0^T Gamma_b dr<=2(3delta)+2delta=8delta.

After exit the true current color is constant I, so its jump energy is
zero. Nonjump resets are not included in this Levy jump energy. Actual
velocity overshoots retain their original f value when paying the
deficit before resetting; replacing that value prematurely would not
justify this estimate.

## LUA2. Smooth reference branches and the endpoint correction

The cutoff chi equals one on a neighborhood of the alive core and is
supported inside a slightly larger classical region. The extension
F^I=I+chi(f-I) is globally bounded and has finite individual derivatives
needed for the Gaussian estimates. It is only a TEST extension. The
actual continued phase and its true color are unchanged.

At a pre-alive current, hold this smooth branch through the frozen
reference update. At a pre-dead current hold the constant I, including
after any later spatial re-entry. This pre-jump branch convention is
necessary: comparing a dead label with F^I at a re-entered position
would introduce an unprovided error.

For a staying endpoint, the reference and actual colors coincide. For
an exiting endpoint their difference is chi_post(I-f_post). Its L1
norm after Gaussian convolution is therefore bounded by its ordinary
expected absolute size, independently of the covariance. Exact
directional disintegration and original first-exit compensation give

    int_0^T int_S int r_(theta,q)(P_r)nu(dq)m(dtheta)dr
       =E[1_(jump exit,rho<=T)|I-F^I(rho,Z_rho)|]<=delta.

All expectations are on the SAME original pre-exit law, now inside the
continued construction. The equality does not assert a new receiving
law or condition the original law on successful exit.

The frozen smooth branch gives the repaired Gaussian density estimates

    ||delta p||_1<=min(2,Cq ell),
    ||delta q_sm||_1<=min(2,C_f q(1+sqrt(ell)+ell)).

The proof differentiates the smooth branch times the translated Gaussian
twice in the scalar current displacement, using oddness and E W^2<=L^2q.
No derivative of the kernel, alive indicator, or prestate map is taken.
The additional true endpoint correction has integrated L1 variation
at most delta. Thus the actual nonsmooth reset color need not itself
have globally bounded velocity derivatives.

An arbitrary smooth extension would not preserve this deficit bound.
The special convex extension toward I is essential. Its generator
discrepancy LF^I-Lf plus its remaining reset-to-I correction equals the
ORIGINAL exit flux used later, so the extension is not silently treated
as the true post-exit f.

## LUA3. Nonjump resets, singular time measures, and atoms

The separate measure M_nonjump contains exactly exits with Delta Z_rho=0.
It includes continuous spatial exit, any continuous velocity-boundary
hitting, and a geometric time-boundary exit. It excludes every actual
phase jump exit. Its expected total variation is at most delta by the
same original terminal deficit. It need not be absolutely continuous
in time.

At a nonjump reset the phase has not changed. Gaussian observation of
two coupled colors on that same phase therefore gives

    |R(b)-R(c)|<=2E|b-c|.

For an atomic reset this is the EXACT finite entropy difference, not
its first variation. In density notation p is unchanged, and the atom
contains both its linear colored-density term and its quadratic term;
the displayed Lipschitz estimate pays both at once. There is no claim
that the quadratic term vanishes or belongs to Gamma_b.

For the continuous part of the BV reset measure, the perspective chain
rule has coefficient 2m, bounded by two. Thus the complete entropy
measure attributable to nonjump resets has total variation at most
2delta at each covariance and 2W(H-h_0)delta on the rectangle.

At the physical endpoints, use the usual right-continuous Stieltjes
convention: integration over (0,T] retains an actual geometric reset
atom at T and agrees with the post-reset value Ubar(T,h). The initial
states lie in the admitted interior, so there is no unrecorded initial
reset atom. A cap at T without geometric exit contributes no reset.
The final candidate now states this convention and the predictable
pre-jump-flag convention explicitly, in agreement with its retained
time atoms and four entropy edges.

## LUA4. The true Gaussian BV chain rule and diagonal passage

The continued phase law has full probability mass and a positive
Gaussian-smoothed density. After comoving transport removal, its
unconditional Gaussian state density is L1 absolutely continuous. On
the alive branch the material color derivative is the original
d_r-L_K f, bounded individually on the compact core; on a dead branch
it is zero. The smooth current reference contributes the full
integrable Gaussian generator from LUA2. Its true endpoint correction
contributes an additional L1-integrable AC term in physical time.
The nonjump reset measure supplies the remaining L1-valued BV part.

This reconstructs the true colored-density evolution by the stopped
product Ito formula, with branch changes retained explicitly. The
hidden flag alone creates no phase source. It is not a declaration
that the reset label is a globally classical phase function.

The cone inequality

    |q_1^2/p_1-q_0^2/p_0|<=|p_1-p_0|+2|q_1-q_0|

controls absolute observation-integrated variation. Fubini then permits
the scalar BV perspective chain rule, including the continuous singular
part and exact atoms. The AC actual-jump generator uses the unconditional
mixture FIRST VARIATION. Its negative finite-channel defect is computed
with the TRUE endpoint reset color. GPJ bounds the full defect by
original Gamma_b plus C/h after copied expectation, so it is integrable
on positive-horizon rectangles. No phase moment is needed.

The mild coordinate identity still applies to a latent law: only the
observed phase is linearly transformed, while I and the flag stay
hidden. Actual and copied directions match along r+h constant. The
same-copy inequality D_h>=D_(h_0) supplies a single inverse-norm
dominator with all moments, as in the repaired DFB argument.

For the new BV part, the expected reset variation is a deterministic
finite measure after averaging the actual law and is independent of the
copied clock. At each fixed h>0 that clock has no jump atom almost surely.
Fubini against the expected reset measure therefore permits the diagonal
partition limit even for singular or atomic reset-time distributions.
At a reset atom the limiting integrand is its exact entropy difference,
continuous in positive Gaussian covariance and uniformly bounded by
twice the corresponding reset mass. No temporal regularity of the
measurable kernel or reset-time density is assumed.

## LUA5. Source sign and absence of double counting

At an alive prestate, the actual full current seam satisfies

    int J_b m(dtheta)nu(dq)=L_K f+R_exit,
    R_exit=int_(exit)(I-f_post)K.

For each fixed branch I, the exit-flux integrand has one sign. Original
compensation thus gives E int|R_exit|dr<=delta. The continuous material
color derivative is d_r-L_K f, not -d_r-L_K f. Adding its entropy
first variation and the common-covariance linear seam therefore leaves

    eta=A d_r+R_exit,
    E int|eta|dr<=Te+delta<=2delta.

The POSITIVE source sign +Sbar_eta in LUC5.3 is correct. Since the
posterior predictor of b lies in [0,1], its rectangle cost is at most
4WH delta. The extension decomposition merely proves integrability;
its discrepancy and reset correction combine to this single original
flux. There is no second jump-exit entropy seam.

The initial copied insertion still cancels the entire copied generator,
and the unconditional mixture still supplies its full negative defect.
The remaining clock terms are exactly UCF's terms evaluated on the
same continued latent prior. A non-Markov observed phase marginal is
harmless: the prestate-dependent predictable kernel and hidden law,
rather than an invented phase-only Markov kernel, are used throughout.

## LUA6. The copied lower edge and its honest exit-probability loss

At fixed physical r, choose one deterministic [0,1]-valued phase
extension g_r equal to original f on the alive core. This is possible
for both populations because they share the same physical clock. The
label equals this phase function on every alive path, so

    E Var(b_r|Z_r)<=E|b_r-g_r(Z_r)|^2<=P(rho<=r).

After exit, re-entry does not invalidate the bound: both labels are
bounded, and only the dead probability is charged. Also
|E b_r^2-E I|<=2E|b_r-I|<=2delta.

For independent Gaussian noise with covariance tending to zero in
probability, data processing gives R<=E(E[b|Z])^2. For the reverse
limit, use the posterior variational formula and approximate E[b|Z]
in L2 of the arbitrary phase law by bounded continuous functions.
Vanishing Gaussian noise preserves these bounded test expectations by
tightness and continuity. This proves the lower-edge limit without
phase moments, including its copied/amplitude averaging. Consequently

    R_0(r)>=E I-2delta-P(rho<=r).

The four positive-h rectangle edges remain present. The separate bound
P(rho<=T)<=CT requires starts in a fixed smaller compact, a sufficiently
short structural horizon, and no arbitrary additional early source
stop. Fixed velocity-margin maximal bounds then exclude position exit
on the good-noise event. The candidate expressly keeps this probability
separate from delta; it is not an O(delta) source-energy payment.

## LUA7. Paid reduction and final scope

All current estimates used after the chain rule allow arbitrary hidden
priors and bounded terminal colors. They require neither a smooth
phase-only reset label nor an observed alive flag. The true endpoint
color and its Gamma_b are the same in DCF, the absolute SLC payment,
the coefficient-one defect replacement, and the disclosure estimates.
Since E_b<=8delta, they cost C sqrt(H T delta)+C H delta. Adding the
AC source and nonjump BV costs preserves this scale uniformly in h_0.

Thus the local exit/color-source obligation IS paid in this specific
continued-phase construction, with its explicit lower-edge
exit-probability loss. No original triggering jump, nonjump reset,
time atom, or entropy boundary is discarded. The actual kernel and
original stopped deficit remain the source of every budget.

The retained full-clock passive expression still has no established
sign or structural upper estimate on the actual evolving priors. Its
whole negative diffusion and favorable mixture defect remain, but that
fact alone does not prove spatial information loss, projected overlap,
oscillation decay, or the target Holder estimate. The individual SCI
consistency limit remains in its original order and supplies no uniform
classical derivative estimate. Within this precise auxiliary scope, the
final frozen LUC candidate reconstructs without a remaining gap.
