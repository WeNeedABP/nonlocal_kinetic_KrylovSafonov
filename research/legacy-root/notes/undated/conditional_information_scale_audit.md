# Audit of the conditional-information scale diagnostic

Date: 2026-10-24.

## Required audit record

CANDIDATE_VERSION: `conditional_information_scale.md`, complete CIS1--CIS3,
git blob `bb0aa1d3c1fc2bec4de82d45b2c15fe1d32e9a74`. The source was read in
full and its blob hash verified before review. No candidate edits were made.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate LLM-worker written reconstruction
by `/root/profile_reviewer/potential_static_check`, reviewing a candidate
authored by `/root/theorem_interface`. The reviewer inherited substantial
project context and earlier auxiliary reviews, read `SUMMARY.md` first, and
read the complete procedure and exact target/current checkpoint. This was not
a blinded fresh-context review: the source's self-check label and prior
project audit statuses were visible. The reviewer reconstructed the identities
and scales directly, without numerical or formal verification. After that
reconstruction, parent `/root/profile_reviewer` reported its separate complete
CIS and FLF reading and independent checks of positivity, conditional
dissipation, constants, the selected-scale exponent, and the periodic-time
lift; it likewise found no gap. The parent and reviewer then shared the
fixed-scale observation and the scope clarification recorded below. The parent
also supplied the exact one-mode identity below, which this reviewer checked
directly by periodic integration by parts, and requested the additive-offset
distinction. These further observations are attributed shared reconstruction,
not a second blinded review. This is additional written scrutiny, not expert
certification or a proof-assistant certificate.

SCOPE_CHECKED_AND_NOT_CHECKED: Complete CIS1--CIS3: the smooth positive
periodic priors with one fixed Gaussian label; exact conditional vertical
Fisher and stable-entropy dissipations; their uniform two-sided estimates;
the displayed selected-scale obstruction; its actual periodic-velocity
positive-time realization; and the explicitly limited comparison with a
finite-label positive-collision majorant. The full real kinetic target,
fixed-positive-time real-space examples, continuous-label collision bounds,
physical-time signed cancellation, and absorption retaining the complete
Gaussian commutator matrix are not established here.

VERDICT: **NO_GAP_FOUND** in the stated diagnostic.

ISSUES: No material mathematical gap found. One scope clarification is useful:
the CIS3 sentence that the comparison no longer diverges at `a=2/sigma`
concerns its displayed sequence `h_n=n^(-2/a)`. It is not a claim that a
uniform pure comparison holds at or above that exponent. In fact, the
candidate's own estimates give the stronger fixed-scale failure described
below. This does not invalidate any stated negative theorem. No repair is
needed for the explicitly scoped selected-sequence conclusion.

MOST_FRAGILE_STEP_RECONSTRUCTED: Subtracting the marginal information from
the joint information retains positive quantities of orders `b^2 n^2` and
`b^2 n^sigma`, uniformly even when `b` is arbitrarily small. The subtraction
and subsequent exponent calculation are detailed below.

SOURCE_AND_HYPOTHESIS_CHECKS: The exact source, the complete research
procedure `64805277286a091ae28f0cbea6b485e5fb8ce8d3`, and the exact target in
`checkpoint.md` were read. The core CIS proof is elementary and self-contained.
For its contextual claims, the reviewer read complete `finite_label_flux.md`,
blob `fed3e4d50ee960f635f5acbc844901ab57a3c132`, particularly FLF3, and
complete `adapted_gaussian_flux.md`, blob
`caf52b5c61a8f6a28b98de50b18271cfe49fc061`, particularly AGF1. Those hashes
were checked. Only the needed Gaussian precision scaling and commutator
identity are used here; this report is not a whole-proof audit of AGF.
No external theorem or web source is needed for the checked calculations.

## Direct reconstruction

### Positivity, normalization, and generator convention

All velocity integrals use normalized Haar measure on the circle of length
`2pi`. For fixed `0<epsilon<=1/4`, each prior
`mu_n=1+epsilon cos(nv)` has mass one and lies in `[3/4,5/4]`. The real
Gaussian label has density `j`, variance one, and does not depend on `n` or
`h`. Adding that label modulo the circle gives Fourier coefficient
`rho_n=exp(-n^2/2)`.

The Gaussian observation with multiplier `exp(-h^a n^2)` yields precisely
`r=1+b cos(nv)` and `p=1+b rho_n cos(nv)`, with
`b=epsilon exp(-h^a n^2)>0`. Thus `F(eta,v)=j(eta)r(v-eta)` has total mass
one, marginal `p`, and fixed label marginal `j`. All logarithms and
information integrals used in the calculation are finite. In particular,
`log(r/p)` is bounded; the real label variable introduces no integrability
problem.

For the raw symmetric real-line kernel acting on periodic functions,
the change of variable `u=nw` gives the eigenvalue
`-c_sigma n^sigma`. The constant `c_sigma` is finite because its integrand
is `O(|w|^(1-sigma))` near zero and `O(|w|^(-1-sigma))` at infinity, and
it is strictly positive. The centered second-difference convention gives
the same eigenvalue, with no missing factor of two.

### Conditional identities and the noncancellation estimate

Expanding the square in the conditional Fisher information gives

`D_v = integral j(eta) I_v(r(.-eta)) d eta - I_v(p)`.

The cross term equals twice `I_v(p)`, because the marginal score is the
conditional expectation of the joint velocity score. Translation invariance
therefore proves `D_v=I_v(r)-I_v(p)` exactly.

For conditional relative entropy `integral F log(F/(j p))`, common stable
velocity noise differentiates the joint and marginal entropies with opposite
signs. The label factor contributes zero by conservation of each label mass.
Consequently its negative derivative is exactly
`D_sigma=E_sigma(r)-E_sigma(p)`. No factor from symmetrizing the stable
Dirichlet form is missing: `E_sigma` is defined directly as `-integral log(f)Lf`.

The Fisher estimate follows from the denominator bounds on
`1+b cos(nv)` and `integral sin^2(nv)=1/2`. For the stable entropy estimate,
put `A(b)=integral cos(nv) log(1+b cos(nv))`. Then

`A(0)=0`, and `A'(b)=integral cos^2(nv)/(1+b cos(nv))`.

Integrating the bounds on this derivative over `[0,b]` gives exactly CIS2.3
after multiplication by `b`. Both estimates are independent of the integer
frequency and remain uniform for every `0<b<=1/4`.

For `rho_n<=1/2`, the joint dimensionless factor is at least `2b^2/5`.
The marginal upper factor is at most `b^2/6`. Their difference is at least
`7b^2/30>0`. Positivity of the marginal information also gives the joint
upper bound as an upper bound on the difference. Hence, for fixed `sigma`,

`D_v comparable to b^2 n^2`,

`D_sigma comparable to c_sigma b^2 n^sigma`,

with constants uniform in both `n` and `h` in the stated range. The exact
joint-minus-marginal quantities therefore retain the asserted orders.

There is also an exact simplification, supplied by the parent and checked
directly here. For either one-mode density `f`,

`L_sigma f=c_sigma n^(sigma-2) f''`.

Periodic integration by parts therefore gives
`E_sigma(f)=c_sigma n^(sigma-2) I_v(f)`. Both `r` and `p` have the same
frequency, so

`D_sigma=c_sigma n^(sigma-2) D_v`

exactly. The positive lower bound above justifies division. This identity is
an explanatory strengthening of the candidate's two-sided estimates, not an
additional assumption.

### Quantifiers and auxiliary scaling

Fix `sigma` and `a>0`, and let `n` tend to infinity through integers with
`h_n=n^(-2/a)`. Then `h_n` tends to zero and `b=epsilon exp(-1)` is fixed.
The ratio in CIS3.1 is

`h_n^(a-1) D_v/D_sigma comparable to
 n^(2/a-sigma) = h_n^(a sigma/2-1)`.

The implicit constants may depend on the fixed stable normalization but
not on `n` or `h_n`. For `a<2/sigma`, this tends to infinity, disproving
the stated pure domination uniformly over smooth positive priors and small
auxiliary scales. Multiplying the generator by any fixed positive number
only rescales the denominator.

There is a useful stronger consequence, not required by the candidate:
at any fixed `h>0`, the same estimates give

`h^(a-1) D_v/D_sigma comparable to h^(a-1) n^(2-sigma) -> infinity`

for every `a>0`. Both dissipations then tend to zero exponentially, so this
stronger ratio obstruction does not by itself defeat inequalities with an
additional additive error. The candidate's chosen sequence avoids that
vanishing-amplitude regime. In particular, its critical-exponent sentence
must not be read as proving a positive uniform domination at `a=2/sigma`.

In contrast, along the candidate's matched sequence the weighted Fisher
quantity is comparable to `n^(2/a)`, while stable conditional dissipation
is comparable to `n^sigma`, with fixed positive amplitudes. Consequently,
when `a<2/sigma`, for every fixed finite comparison constant `C`,
`h_n^(a-1)D_v-C D_sigma` tends to positive infinity. This also defeats any
fixed additive offset. This additive-offset consequence and the fixed-scale
failure for all `a` are further reconstructed observations; the source's
stated negative claim is the narrower pure-comparison obstruction.

The periodic semigroup lift is exact: starting from `mu_n` and evolving by
`lambda L_sigma` multiplies its cosine coefficient by
`exp(-lambda c_sigma n^sigma t)`. At
`t_n=(lambda c_sigma n^sigma)^(-1)>0`, this factor is `exp(-1)`.
Thus the same bounds hold with one further fixed amplitude factor. These
physical times tend to zero; the construction makes no claim uniform away
from the initial time and is not a real kinetic probability law.

### Contextual collision threshold and the full commutator

For a fixed finite label, FLF3's log-loss argument has a constant large-jump
upper majorant. With observation conditional vertical variance comparable
to `h^a`, the small-jump Gaussian score estimate is `Cw^2 h^(-a)` for
`|w|<=h^(a/2)`. Direct integration gives

`h^(-a) integral_0^(h^(a/2)) w^(1-sigma) dw
 + integral_(h^(a/2))^infinity w^(-1-sigma) dw
 = C_sigma h^(-a sigma/2)`.

This applies to the fixed-shape adapted Gaussian covariances in question:
AGF1 explicitly gives conditional vertical variance a positive structural
constant times `h^theta`. A vertical marginal multiplier alone would not
control an arbitrary covariance's conditional precision; no such arbitrary
covariance extension is needed or established here.

The displayed majorant is integrable at zero exactly for `a sigma/2<1`.
At equality it has logarithmic divergence; multiplying it by a nonnegative
power of `1+|log h|` cannot improve integrability. This verifies the stated
conflict between these two coarse estimates. It does not prove divergence
of the actual signed collision contribution, nor provide a continuous-label
positive-collision bound.

Finally, the adapted commutator is
`M_h-D h^(a-1) partial_vv`, with its remaining terms containing an `x`
derivative. On a position-independent profile those terms vanish, and the
vertical component of `M_h` cancels the separately negative vertical term
exactly. Thus a large separate `D_v` does not contradict cancellation in
the complete Gaussian matrix. The position-uniform interpretation is a
periodic or formal homogeneous diagnostic, not a finite probability law
on the full real position space.

## Final scope

The frozen source supplies a valid exact periodic obstruction to the stated
separate conditional-information comparison. It does not refute the target
Holder estimate, a physical-time signed estimate, a continuous-label
collision estimate not proved here, or an argument retaining the complete
Gaussian commutator. No candidate, checkpoint, or summary file was modified
by this reviewer. Repository indexing and synchronization remain with the
parent/root owner.
