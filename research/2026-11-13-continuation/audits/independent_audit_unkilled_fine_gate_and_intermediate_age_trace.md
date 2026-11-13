# Independent audit: un-killed LCP fine gate and intermediate-age trace

Date: 2026-11-13 UTC. Reviewer: /root/current_bound.

Exact source: LFT v1, Git blob
5f5cc9d684c412384c09b203d8d293236b22860b,
notes/unkilled_lcp_fine_gate_and_intermediate_age_source_trace.md.

Dependencies checked:
LCP v2 648b60757b8a97b5c3246fbb844c3058e4225924, read in full;
SAC v1 8cb7aba2f85ab5f2476d59afb802e22eeabde1df, especially SAC16--23;
STB v2 8a30f8d9d82ae97508e65ba65730ba696582dc91, previously independently
audited in 6ca2ffc47079e6c33f76a212b1e40f537319f374;
the LFB same-prior layer-cake and LCP same-field interfaces.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.** The localization
of the actual immutable fine budget is valid, and the scalar pulse
countertest has exactly its stated limited scope. The intermediate-age
trace and the complete M physical current remain open.

## 1. One actual classifier, with the correct latent variables

The original birth S is still an observed coordinate. Therefore the
current physical time S+c is available to the STB spacetime classifier.
The later additive source time S+c-a is used only to prove that the
current observation is close to a true low/high point; it is not added
to the observation.

The single nearest-level classifier J_z works on the ordinary branch,
on every latent source age, and on their unrevealed sum. Its
classification loss upper-bounds the Brier risk of that sum. The
argument does not add separately optimized branch risks or compare
posteriors fitted on different populations.

At a current parent with D_alpha(c)<=b alpha z, a spatial observation
error smaller than one quarter of the level separation suffices.
At a true earlier source parent, the same assertion uses the full
spacetime displacement a+|O-X_(c-a)|. These are exactly the two
applications of the same deterministic STB level sets.

## 2. Mass and displacement bookkeeping

For fixed horizons and sufficiently large z, LCP's exact normalization
N_L=1+sigma log[z/Z(L)] is uniformly comparable to log z.
The source measure is the actual K_ell+ velocity receiver followed by
the unchanged full natural evolution. Its fixed-width receiver moment
and the complete natural path moment bound give the required integrated
beta moment uniformly over its fixed source-age range.

The whole accumulated source has deterministic mass O(log z), and
normalization by N_L removes that factor. Its current-point observation
error therefore has moment C tau^beta, including the actual velocity
and the TBC copy. The ordinary logarithmic branch has the same bound
because all its additional velocity scales are at most the fixed
ell_+. Markov's inequality at radius exp(-gamma z) gives the displayed
summable error.

For a<=tau^eta, the true-parent displacement moment is
C(a^beta+tau^beta). The exact source mass is
sigma log[z/Z(tau+tau^eta)], bounded for fixed eta in (0,1).
After normalization, its displacement contribution is bounded by
C exp[-(eta-gamma)beta z]/log z, which is summable.
No instantaneous field-work estimate or removed tail is used here.

## 3. The three paid bands and the exact remaining one

For the ordinary branch, change L to c=L-tau before integrating the
bad-level indicator in z. Its integrated layer cake is bounded by
(b alpha)^(-1) E int D_alpha(c)dc. The count-free part of SAC16 pays
this, and 1/log z is bounded by 1/log z_-.

For the recent band, change L to the TRUE parent time s=L-tau-a
before layer cake. The receiver preserves X,I and S. The inner
age-kernel has mass bounded by LFT3, so the same ordinary parent
fidelity applies. There is no conditioned or shrinking source fiber.

For fixed old ages a>=a_0, the path representation has weights
f(L-R_k). Since Z>=1 on the relevant interval,
f'(u)=-sigma[Z(u)-1]/[u^2 Z(u)^2]<=0.
Thus every such weight is at most f(a_0). The current indicator
remains correlated with the actual count. SAC16 pays precisely that
correlated product after layer cake. Independence is neither needed
nor asserted.

The remaining intermediate band is exactly the positive threshold
quantity LFT5. It is an upper bound on the corresponding classifier
loss, not an equality with the optimal Brier risk. Campbell at the
actual additive events, followed by the deterministic changes
c=L-tau and a=c-s, gives LFT6 after nonnegative enlargement of the
time strip. In this calculation B_s is the actual additive receiver
and P_(s,s+a) is its full continuation.

For a>=tau^eta, tau/a tends to zero uniformly, so f(a+tau) is
comparable to f(a). With r=Z(a), f(a)da=-sigma dr/r, and the lower
age boundary becomes r=eta z+O(1). This reconstructs LFT7 with the
correct logarithmic rather than exponential age weight.

At a=0 the source preserves the spatial decoder and bit, so ordinary
fidelity pays its z trace. Integrating the full source trace in
ordinary da and dz gives the actual current-time counted fidelity
by Campbell, hence the second stated trace bound. That da control
becomes exponentially weighted dr and does not pay dr/r.

The LCP11--14 same-field estimates are only phase-field fidelity.
They permit the displayed C d_j per-z substitution of I by SAME U/F,
but give no theta modulus for those fields and do not remove LFT7.

## 4. The scalar pulse satisfies exactly the claimed weak interfaces

Let M_alpha=alpha^(-r_*), 0<r_*<1, and b_alpha=e^(-2M_alpha).
The smooth pulse starts strictly after the first Poisson mark and
has pathwise support length at most alpha. It is adapted and continuous.
Consequently its count-weighted time integral is at most
d_0 alpha(1+N_H/kappa) pathwise; expectation is O(alpha).
Each conditional future time integral is also bounded by d_0 alpha.
Since the process is continuous and adapted, its value at a source
mark is predictable for compensation. The first source value is zero.
The asserted integrated literal-birth scalar bound follows.

Interpolation between its amplitude and Lipschitz bound gives
[D_alpha]_(C^gamma)<=C d_0 b_alpha^(-gamma).
For gamma=alpha/(1+sigma), alpha M_alpha tends to zero. One fixed
sufficiently small d_0 therefore makes that Holder constant at most
one for all sufficiently small alpha.

For z in [M_alpha/2,M_alpha], tau^eta is much larger than 2b_alpha
and much smaller than alpha/2. Also b alpha z tends to zero.
Thus the pulse is equal to d_0 and above the threshold throughout
the indicated age interval. On the fixed current strip the first
Poisson time has density kappa exp[-kappa(c-a)], uniformly bounded
below by a fixed positive multiple of kappa. Keeping only its
nonnegative contribution gives the stated lower bound.

The exact kernel integral is
sigma log[Z(tau+tau^eta)/Z(tau+alpha/2)]
 =sigma log z-sigma log log(1/alpha)+O(1).
As log z is of order log(1/alpha) on this z interval, division by
N_L of order log z leaves a positive constant. Integration over the
interval of length M_alpha/2 gives the claimed c M_alpha lower bound.
For small alpha these ages also lie below any fixed a_0, so this is
indeed an intermediate-age contribution.

This pulse is not constructed from a deterministic spatial decoder
along an admissible kinetic path, and it has no claimed native
small transport/jump-work identity. It therefore rules out only the
scalar-interface implication stated in the source. It does not
supply a kinetic counterexample, a lower bound on the true Brier
risk, or a refutation of the remaining native fine gate.

## 5. Endpoint and continuation scope

The final iterated-log averaging observation is conditional on
choosing a floor family for which
D_alpha=int_(z_-)^M dz/[z log(e+z)] actually diverges.
For example, M=alpha^(-r) with fixed 0<r<1 and
z_-=log(1/alpha) has this property. A pair of fixed polynomial
floors z_-=alpha^(-r_0), M=alpha^(-r_1) would instead give a bounded
normalization asymptotic to log(r_1/r_0); it must not be silently
used for the asserted divergent averaging. LFT states the divergence
as a required condition, and does not claim it for every floor choice.

Even after the threshold trace is paid, LCP's complete actual M
physical current must still be bounded with its own same-predictor
negative forms and native errors. LFT neither closes that current
nor alters its physical source row. Its useful new result is the
precise localization: ordinary, exponentially recent, and fixed-old
pieces are paid; the intermediate source-age trace remains.
