# Independent audit of the actual physical age coarse entropy endpoint

Date: 2026-11-03. Auditor: `/root/intrinsic_pairing`.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.** Candidate:
`root_physical_age_coarse_entropy_from_source_coupling.md`, Git blob
`09a30699710e351de160326ddc26c66e71ca1350`.

The explicit pure-jump convention, zero symmetric-truncation drift,
and absence of a continuous velocity martingale are retained from the
corrected candidate. The full-row Student conclusion and the finite-second-jump-moment
Gaussian conclusion both reconstruct. The result concerns the same
ordinary and genuine source-age spatial populations. It requires no
initial phase moment. The fixed-age fine-observation limit remains unpaid.

## ACA1. The source disintegration has the correct original past

The finite source is a genuine constant-compensator channel of the
original physical law. For a predictable test of its PREhistory,
source compensation gives exactly lambda_0 ds times the original
deterministic-time past law. Its conditional mark distribution is Gamma.
The physical source posthistory is retained, including the true mark.

To use a conditional future estimate, enumerate the genuine source
stopping times, apply that estimate after each event with its actual
posthistory, sum, and then disintegrate the resulting finite marked
measure. This proves the required estimate on almost every actual
source record. It is not conditioning on a future number of events or
constructing a transition kernel at an unsupported state.

For each incoming history at deterministic s, a second independent
ordinary future can be drawn from the original conditional law on that
same history. Its averaged endpoint marginal is precisely mu_t. This
only uses regular conditional probabilities on the original path space;
the row may depend on its complete predictable history.

Write u=t-s. Both terminal positions have the same incoming ballistic
term X_s+u V_pre. The difference is therefore exactly

    X_t^src-X_t^ord=u w+R_src-R_ord.

This cancellation removes any need for a moment of X_s or V_pre.
Only increments AFTER the actual posthistory or ordinary prehistory
are estimated. Path-law proximity or regular dependence of the future
on initial velocity is never assumed.

## ACA2. Full-row fractional transport cost

For any R>0, split future increments at mark size R/2. The probability
of at least one larger mark is bounded by C u R^(-sigma). On its
complement the compensated small-mark martingale has quadratic
variation at most C u R^(2-sigma), giving the same maximal-tail bound
by Doob. Increment evenness cancels the finite-annulus drift. Thus

    P(sup_future |V-V_start|>R | actual past)
                            <=min(1,C u R^(-sigma)).

Integrating this tail proves the stated conditional q-moment estimate
for every 0<q<sigma. The argument works also at sigma<=1: it does not
integrate the first moment of the large stable jumps.

Multiplying the increment supremum by u and retaining the source mark
then gives

    E|X_t^src-X_t^ord|^q
             <=C_q[B^q u^q+u^(q+q/sigma)].

The genuine normalized age mixture has lag density
`c exp(-cu)/m_(h,t)`, 0<u<t. Its q-moment integration is exactly the
Gamma-integral estimate in ACE5, including the denominator m_(h,t).

## ACA3. Student observation, arbitrary priors, and exact mass correction

For the Cauchy-type density
`g(x)=c_d(1+|x|^2)^(-(d+1)/2)`, the Hessian of log g is globally
bounded and its score integrates to zero. A small deterministic shift
therefore has KL cost at most C|delta|^2. The pointwise quadratic
ratio inequality at large shifts gives the bound
`C log[2(1+|delta|^2)]`. These combine into

    KL(g_ell(.−x)||g_ell(.−y))
                         <=C_(d,q)|x-y|^q/ell^q

for every 0<q<=2. There is no moment assumption on either latent prior.

Give both joint experiments the SAME latent coupling pi and use the
two shifted kernels for the observation. Data processing contracts
their joint KL to the observation marginal KL. This proves ACE8 with
the actual explicit coupling; it does not compare two different
ordinary posterior priors.

Writing `n=lambda_0 m nu`, direct substitution into the centered
entropy gives

    H=lambda_0 m KL(nu*g||mu*g)
          +lambda_0[m log m-m+1].

The last bracket is between zero and 1-m for 0<=m<=1. The factor m
cancels the coupling denominator exactly, yielding ACE10. At t=0
the zero-age convention gives H=lambda_0, consistent with the retained
missing-mass term. Positive buffers and ell/h->infinity have the
claimed vanishing centered entropy.

The conversion to psi entropy is also valid:

    -r<=psi(r)-r log r<=1.

For the upper inequality use log(1+r)<=r and
`r log(1+1/r)<=1`; the lower is immediate. The ordinary recent mass
then gives the fixed additive equilibrium constant. Only the centered
ACE entropy, not the uncentered psi entropy, is asserted to vanish.

## ACA4. Gaussian constants and absence of initial second moments

Under the second-jump-moment bound M2 and zero symmetric-truncation
drift, every future velocity INCREMENT is a conditional square-integrable
martingale. By Cauchy--Schwarz in time,

    E|integral_0^u (V_(s+r)-V_s)dr|^2
                                  <=M2 u^3/2.

Choose the two actual futures conditionally independently given the
incoming history and source mark. Each integrated increment has zero
conditional mean. All cross terms with one another and with u w
vanish. Thus

    E|X_t^src-X_t^ord|^2<=b2 u^2+M2 u^3.

The lag integrals are 2h^2 and 6h^3 before the factor 1/m. Gaussian
shift KL is exactly the squared displacement divided by 2ell^2.
Consequently ACE12 has precisely the coefficients

    lambda_0[b2 h^2+3M2 h^3]/ell^2
                         +lambda_0 exp(-t/h).

The notation W2 is used only for this finite transport cost between
the two probabilities. Individual marginal second moments may be
infinite; the common incoming velocity already canceled. This is
explicit in the candidate and is legitimate.

## ACA5. Scope which remains attached

The Student observation is not identified with the reflected stable
copy entering EWR. The Gaussian observation is an observation of the
original law; no Gaussian replacement process is introduced.

The bounds deteriorate when ell->0 at fixed h. They do not imply a
uniform fine posterior entropy, the additive-constant RBE current
bound, a normal lift of the age current, or a spatial-overlap theorem.
The layer-cake analysis LCG and its explicitly base-level calibration
are compatible with this limitation. The actual full-phase/source
structure is still needed to cross from the coarse to the fine endpoint.

The audit reconstructed ACE1--7 directly and checked its inherited
age/current conventions against RBE
`5007e48bfa7d942b4b23831442a2ebb1693fe592` and LAC
`e66b02c47e844a23d47258155a76a595dac243a4`. No external theorem about
endpoint densities, strong flows, or initial moments was imported.
