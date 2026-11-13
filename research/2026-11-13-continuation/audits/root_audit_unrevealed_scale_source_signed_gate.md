# Root audit: unrevealed scale source and exact signed gate

Date: 2026-11-13 UTC. Auditor: /root.
Source: USL v1,
notes/unrevealed_scale_source_stable_debit_and_rate_weighted_commutator.md,
Git blob 25f466de084627b10a7087f61869d71e3cbd862d.
Verdict: NO_GAP_FOUND in the displayed source/current decomposition,
kernel bounds and scoped covariance diagnostic. The signed gate USL20
is not estimated or certified to close.

## 1. Populations, current signs, and the moving boundary

I read USL fully against MCS/QSM, HVR, PCB/SFS/LCT and NKT. For each
fixed inner z the seeded population begins at mu_0, not K_z*mu_0.
Its actual forward source is lambda_z(K_z*mu-nu_z). The reverse
squared-loss envelope therefore has exactly the rate-weighted loss
difference written in USL2.

The derivative of the unrevealed uniform mixture is
(nu_Z-nu_bar)/Z. Since dZ/dtau=-1/tau, its contribution is
[V_bar-Loss_u(nu_Z)]/(tau Z). The positive coefficient is one and
the negative endpoint loss is explicit. The physical square, canonical
drift, and copy current remain those of the same true-variance
observation. U is harmonic before reward. The Bellman drift is first
read at classical cutoffs; its limit is a continuous-compensator
pairing, not an assumed instantaneous Hamiltonian density.

## 2. The full convolution kernel and field error

Substitution l=e^(-z/sigma), u=|w|/l gives USL6, including its
sigma/Z factor. On the three ranges |w|<l_min, l_min<=|w|<=1,
and |w|>1, the stated lower/upper integrals give the truncated stable
comparison. On the middle range at least one fixed one-sided interval
adjacent to u=1 is contained in the integration interval. The total
mass is exactly (e^Z-1)/Z. All large tails remain.

The pointwise domination J_Z<=C Q/Z is valid also below l_min.
Cauchy--Schwarz with this domination and the total mass gives the
receiving-field substitution error C e^(Z/2) sqrt(E Gamma_QG)/Z.
The ordinary bracket budget and then Fubini give the stated integrable
tau^(-1/2)/log(1/tau) cost. No posterior or prior is changed in that
substitution.

## 3. Source expansion and the refit limitation

Expanding the squared loss after replacing G_1 by the parent G_0
gives exactly the ordinary-parent debit -D_J and the cross term
2 E_mu(u_mu-u)L_J u. The remaining R_Z is genuinely rate weighted.
Conditional expectation is taken on the parent observation O_0,
so no hidden receiving-prior substitution occurs.

Young's inequality spends only the specified fraction of this NEW
source debit. QSM's actual-prior quadratic refit gives the additive
C/(tau Z^2) bound. The physical square is untouched. Under G(Z)=Z
this bound has amplified integral proportional to int dZ/Z; it is
not a vanishing native error. The note correctly preserves this
limitation instead of treating the refit estimate as a closing clock.

## 4. The actual rate-weighted covariance diagnostic

The common Poisson marking gives the exact covariance by integrating
the product of the two exponential age kernels and the intersection
probability min(p_z,p_r). Comparable scale densities for |z-r|<=1
give a structural positive covariance on the final unit scale band
at buffered physical age. The rate-weighted density assigns that
band a fixed fraction of its mass, so its full-prefix variance has a
positive lower bound. Projection may reduce it; USL17 is not a lower
bound for a native risk or current. It correctly prevents reuse of
QSM's unweighted 1/Z chi-squared bound for this different prior.

## 5. Commutator, initial layer and work payment

Subtracting K_z*mu from the exact source equation gives
D_z'=(A*-lambda_z)D_z+(A*K_z*-K_z*A*)mu with
D_z(0)=(Id-K_z*)mu_0. The latter initial layer is essential.
In the explicitly conditional commuting calibration its propagated
form is e^(-lambda_z c)(Id-K_z*)mu_c. This demonstrates a real
cancellation of the apparent source debit, not a kinetic counterexample.

The fixed-column PCB work averages to C d_j e^Z/Z. Integrating on
the observation diagonal gives C d_j int dZ/Z. For limiting kinetic
variation this is a Tonelli statement for its continuous path measure,
not a pointwise time density. Together with the field-substitution
bound it has the claimed native payment under a compatible
amplification cap.

Every term of USL20 remains at its actual weight and prior. A closing
estimate for their signed combination, including the negative endpoint
loss, is still required.
