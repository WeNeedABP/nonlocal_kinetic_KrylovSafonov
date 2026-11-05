# Review of the backward predictor and paid finite velocity interventions

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Sources read completely:

- `backward_posterior_predictor_energy_20261026b.md`, Git blob
  `6a8d58bfad416bc2a2019ea48dbec2c0d1a0d3b1` (BPE).
- `finite_velocity_reset_persistence_20261026b.md`, Git blob
  `cff41b1d4ff96b4af85ce383d273042f194eccf1` (FRP).

Verdict: NO_GAP_FOUND in the stated auxiliary conclusions. This is a
complete inherited-context written reconstruction, not formal verification.
The reviewer helped propose BPE's bounded-perturbation continuity argument
and the complete velocity-refresh example. FRP's changed-law energy
iteration was derived by the child and is independently checked here.

## Backward observable and actual energy

For h_r=S_(r,t)eta_t, the exact Markov/Pythagoras identity splits the
forward information loss into the squared difference eta_r-h_r and the
future conditional variance. The latter is exactly the variance increment
of the bounded martingale h_r(Z_r), for the full causal filtration.
The initial label is in that filtration, but fresh phase drivers depend
only on phase and time, so it does not change the conditional transition.

At a fixed SCI cutoff the residual is a bounded Borel jump operator.
Its pointwise Dyson/Duhamel expansion against the additive kinetic stable
semigroup is legitimate without L-infinity Bochner measurability. The
positive-time additive density is jointly continuous in L1 under its
translation and kinetic dilation. Splitting the Duhamel integral into a
short initial piece of norm at most 2 mu kappa and a positive-time kernel
piece proves joint continuity of h for r<t despite arbitrary measurable
coefficients. No uniform derivative bound is asserted.

That continuity identifies every actual phase-jump increment of the
cadlag martingale as h_r(post)-h_r(pre). The sum of squared jumps is at
most its full quadratic variation, and compensating on increasing physical
increment annuli gives the FULL original Gamma budget with coefficient
one. A hypothetical continuous martingale component is retained with its
nonnegative sign. The terminal Borel observable causes no problem: the
phase has no jump at the fixed terminal time, so phi(Z_t) is measurable
with respect to the preterminal sigma-field and bounded martingale
convergence supplies the endpoint.

## Single reset and the surviving general comparison term

The actual future mean after a velocity intervention is exactly h at its
new phase. A bounded compact velocity-increment density is dominated by
C a^sigma times the original lower stable kernel; its squared h increment
is therefore paid by the original h energy. Cauchy--Schwarz in physical
time gives the displayed square-root loss.

For binary I the prediction error is affine in the prediction:
|I-phi|=I+(1-2I)phi. Consequently the single-reset accuracy estimate uses
only the mean h and requires no domination of the receiving law.
For a general squared comparison the shifted future conditional variance
does remain; BPE5 explicitly records that term and does not give it a
false sign. Complete velocity resampling from a bounded source region
has the stated finite kernel-domination constant, with the source tail
charged separately in BPE.

## Changed occupations and iteration

FRP1 is stronger than charging every reset to one original occupation.
For ANY new binary-labelled starting law, the same actual backward h is
a bounded martingale under fresh original SCI evolution. Its expected
binary error stays constant. Its quadratic-variation budget is bounded
by E[h_a(1-h_a)], which is pointwise at most |I-h_a| for binary I.
Thus each changed law pays its OWN original-kernel energy by its current
error; no density ratio or occupation comparison is needed.

An independently uniform reset time averages that new law's unmodified
block energy. The error changes only at the reset, and the kernel
domination plus Cauchy--Schwarz gives e_new<=e+sqrt(C e/L). Actual evolution
after the reset preserves the new error. This proves the recursion for
successive deterministic blocks. The coarse exponent 2^(-m) follows by
using e<=1 at each step; it is stated only for fixed finite m.

The compact-source refresh that acts as the identity outside its source
ball satisfies the domination globally and hence has no unpaid source
tail. The note correctly retains the separate issue of how much mass
actually takes its refreshing branch.

## Exact limitation

Neither note proves that a finite intervention design makes the two
terminal spatial or phase laws overlap. The intervening dynamics are
the original rough evolution; they are never replaced by free transport.
The iteration cannot be sent to infinitely many resets using its stated
bound. The near-extremal application in these WHOLE-PHASE notes still
contains its separate exit-probability contribution; the newer absorbed
record construction needs its own backward-observable adaptation.
No unrestricted Holder conclusion is certified.
