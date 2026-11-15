# Audit of the auxiliary-noise small-current bound

Date: 2026-11-15 UTC. Reviewer: `/root`.

**CANDIDATE_VERSION:** NAC v1,
`../notes/lag_noise_averaging_bounds_the_small_current_at_a_power_cost_in_the_fixed_floor.md`,
Git blob `c9b0b816d5b5c5f0eb01eca99861205b1e8a981f`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** written reconstruction by root.
The lag worker derived and wrote the paired-noise argument; root
independently suggested the same pairing and the stable-order integral
improvement during development. This audit is therefore a collaborative
mathematical check, not an author-independent review of that calculation.

**VERDICT:** NO_GAP_FOUND in the degree-independent fixed-noise current,
the complete recorded-history comparison, and its stated insufficiency.
No target theorem or formal verification is claimed.

## Reconstruction

Freeze the original physical phase, history and polynomial coefficients.
Writing the loss as a nonnegative function of the observation coordinates
moves the velocity variable into the two auxiliary noise densities. A
Gaussian of variance epsilon^2 has logarithmic Hessian -epsilon^-2 Id;
the permitted rho has logarithmic Hessian bounded below. Hence along
the physical direction `(tau w,w)`, the geometric mean of the opposite
noise translates is at least

    exp[-(tau^2/epsilon^2+C_rho)|w|^2/2]

times the central density. Integrating the loss and applying
Cauchy--Schwarz proves NAC2, including zero loss.

Multiplication by the original Student ground and the arithmetic-
geometric mean inequality give NAC3. The ORIGINAL row is even in w;
it is this row that pairs the two values. The natural row has not
been treated as even. For B>=1 the actual full small-mark integral is

    int_|w|<=1 (1-exp(-B|w|^2/2))|w|^-d-sigma dw
       <=C B^(sigma/2).

Splitting at B^-1/2 proves this for every sigma in (0,2). Using only
a quadratic Taylor bound on the whole unit ball would give a weaker
estimate and is not needed.

The exact small ground-transform identity in NAC5 includes the
canonical natural drift. Its remaining potential is bounded by the
Student relative second-derivative estimate. Thus

    J_(N,sm)<=C[1+(tau/epsilon)^sigma] E_N

after full auxiliary and actual phase/history integration. LHP13a
already supplies absolute integrability at each fixed degree, so this
upper bound does not hide a conditional-coefficient localization.
Its constant is independent of N and of all history coefficients.

Adding LHP's bounded large-record killing cost and retaining the
literal negative source gives the complete upper ledger NAC8. Direct
differentiation verifies the integrating factor NAC9. The zero original
initial population and positive source on its buffered interval yield
NAC10. The source constant can indeed be uniform for epsilon<=1:
restricting |Z|<=1 keeps the source-kernel arguments in one fixed
compact. Conditional polynomial density and dominated convergence
pass the result to the unrestricted conditional Bayes risk.

## Scope and remaining obligation

NAC10 is a quantitative lower bound for one actual, recorded-jump
experiment with fixed positive noise. It is stronger than merely
showing that each fixed-degree current is finite. It does not give
a floor uniform as epsilon tends to zero.

For the simultaneous fine prefix of length M, the displayed choice
epsilon=e^-M yields only a lower bound of size

    c exp(-C exp(sigma M)).

Its product with M tends to zero. Therefore this proved comparison
cannot contradict the inherited constant integrated fine budget.
It is not a lower bound on the BEST achievable clock and does not
refute a stronger native signed estimate. A changing noise covariance
would add its actual observation generator; omitting that term would
invalidate the calculation.

Exact inputs checked: LHP v3 `47f27f763fd1cfae249dba6c43cf58dc963b0416`,
NLA v2 `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, and the exact
fine-prefix order in LFB v2 `c70dd6a3dca90da8b3718f11048982872a779bbe`.
