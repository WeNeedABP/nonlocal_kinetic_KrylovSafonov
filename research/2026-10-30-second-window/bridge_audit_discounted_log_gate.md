# Audit of the discounted logarithmic current gate

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited corrected file: `clock_discounted_logarithmic_current_gate.md`,
Git blob `a90ce3d90940162518c9cd5096096f0b22d6f76b`.
Verdict: **NO GAP FOUND in the logarithmic divergence criterion and
payment of the additional finite-base-channel birth current.** The full
signed-current upper estimate, its Fisher budget and its chronological
edges remain open. The base-channel wording in DLG6 was clarified during
this audit consistently with corrected EWB.

## 1. Direct collision inequality and entropy regularization

The inherited Gaussian inequality `c_f>=-C_R f_R`, zero collision mass,
and positive-part bound apply to each actual positive population
separately. They require only its even stable upper bound, so differing
history-conditional rows are allowed. The pointwise split in DLG6 is
correct: positive collision inflow costs at most log M where r>=1;
negative collision outflow below r=1 is bounded by `C_R n log_-(r)`.
Since `r log_-(r)<=1/euler`, this costs at most C_R mass(m)/euler.
The old collision contribution `-r c_m` costs at most C_R mass(n).
No lower bound on r or multiplicative M enters this upper estimate.

For `phi_epsilon=(r+epsilon)log(r+epsilon)-epsilon log epsilon`,

    phi_epsilon-r phi_epsilon'
                     =epsilon log(1+r/epsilon)-r in [-r,0].

The collision contribution involving its first derivative may drop the
constant one using integral c_n=0. The same sign split bounds its negative
logarithm because `r log_-(r+epsilon)<=r log_-(r)`. The positive logarithm
is bounded by log(M+epsilon). Thus the regularized chain rule has the
required uniform upper collision bound. If an actual negative term tends
to minus infinity, no equality of separately divergent terms is needed:
replace collisions by their upper bound before taking the limit.

## 2. Correct transport sign and exact discount cancellation

For a relative entropy integral m phi(r), its transport contribution is
`integral phi''(r) grad_x r.(K-rJ)`. The fixed velocity Gaussian gives
`K-rJ=R² m grad_v r`, proving DLG3 with its positive mixed-current sign.
The whole source coefficient for phi=r log r is -r, so its positive
source can indeed be dropped from an upper inequality.

The recent source/death contribution is exactly

    h^(-1)[mass(S)+integral S log r-mass(n)-integral n log r].

After time integration and rearrangement this gives DLG9, including the
source/death mass difference and the terminal term -h D_T,e. The terminal
entropy is at least minus mass(mu_T)/euler. The fixed terminal margin
makes the source/death mass difference exponentially small. In particular,
no O(1) birth constant survives after the cancellation.

At fixed h,e,R, the relative Fisher estimate follows pointwise from
`D log r=D log n-D log m` and n<=M m. Each ordinary Gaussian-observed
Fisher is bounded by the inverse observation variance times its mass.
Cauchy--Schwarz therefore makes the absolute mixed current integrable,
and dominates its regularized denominators r+epsilon. The other entropy
and death expressions converge using boundedness of r on [0,M] and
continuity of r log r at zero. For the birth term it suffices to retain
its positive logarithm, which is bounded by log(M+1). This proves the
stated epsilon passage without assuming an absolute negative-log bound
for positive collision inflow.

## 3. Source logarithm, ordered limit, and necessary divergence

The fixed-source density a_S has every finite moment with respect to
the old Gaussian-observed measure. Since its base lies on E, Holder
with exponents 1/(1-theta),1/theta bounds `integral S r^theta` by a
constant times `N_h(E)^theta`. The inequality
`log_+r<=r^theta/theta` then proves DLG10 at fixed positive R.

For each fixed h, the spatial observation is a common channel of the
same old finite measure. Its bounded density ratio approaches r in
probability under that old measure. Bounded continuous composition with
r log r proves DLG11. The same convergence transfers to S because
S<<m, and log_+ is bounded on the capped interval. This gives the source
limit with no shrinking-neighborhood estimate for E. Taking the lower
limit of the signed current is in the correct direction in DLG12.

If the exact-base entropies were bounded above along a sequence h->0,
their uniformly bounded negative parts would bound
`integral m r_h log_+r_h`. This is a superlinear integrability bound on
one fixed finite measure, hence yields uniform integrability and a weak
L1 subsequence. Narrow convergence of the actual discounted populations,
preserved by the fixed Gaussian velocity channel, identifies that limit
as the transverse source. Testing the weak L1 limit against the bounded
indicator 1_E contradicts the escape estimate and S(E)=L>0. Thus DLG13
and the necessary signed divergence DLG14 follow exactly.

## 4. What the logarithmic test pays for an endpoint-birth current

The corrected DLG6 uses a finite BASE channel before endpoint acceptance,
as required by EWB/DBP6. Its total additional current energy is O(1/h)
with that base rate. Uniform covariance ellipticity compares inverse-
covariance energy with the ordinary squared-current perspective.
Common Gaussian observation decreases this perspective by conditional
Jensen. Replacing the added birth population in the denominator by the
larger total recent population only improves the bound.

The logarithmic entropy multiplier is grad log r. Cauchy--Schwarz and
Young therefore give exactly

    |integral K.grad log r|
       <=epsilon integral n |grad log r|²
                              +(4epsilon)^(-1)integral |K|²/n.

No power of the cap appears. This proves DLG16 whenever the matching
positive Fisher term is actually available. It is not a construction
of that Fisher budget and does not identify operational integration
with physical time. The incoming-history posterior, left and right
source distinction, d tau death term and terminal-start spatial trace
remain unpaid, as stated.
