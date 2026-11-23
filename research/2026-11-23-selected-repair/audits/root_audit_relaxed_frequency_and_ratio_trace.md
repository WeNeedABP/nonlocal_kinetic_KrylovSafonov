# Audit of the relaxed frequency diagnostic and ratio trace

Date: 23 November 2026 UTC. Reviewer: `/root`.
Sources:

- GRD37, `../notes/challenge_relaxed_gaussian_current_frequency_diagnostic.md`,
  Git blob `ab8c9c389379817e742eb178ebe9ea26b749ebf0`.
- GTE37, `../notes/challenge_gaussian_ratio_endpoint_and_energy_identity.md`,
  Git blob `e6613c15b622ab91e86414378525c3866bfd84d5`.

Verdict: **PASS in their stated scopes.** The unrestricted target and
the defective selected-current comparison remain open.

I read both complete sources and reconstructed the calculations. I had
pointed out the permitted Cp-defect distinction before GRD was frozen;
that contribution is disclosed in the source and is not independent
evidence for itself. The frequency and trace calculations were checked
separately below.

## GRD: exact prior and second variation

The Gaussian posterior mean and variance in R2 are correct. The field
in R1 is positive, smooth and below the true cap under its displayed
strict bounds, and the intrinsic floor is part of the same field.

For clarity, R4 can be checked at each source by rewriting R3 as
`Ka+(1-p)K[a^(m/(m-2)) b^(-2/(m-2))]`
minus `(2-p)(Ka)^q(Kb)^(1-q)`, and then integrating against nu.
The first variations cancel identically: the coefficients of both
`Kg` and `Kg_w` are zero. The two second-order coefficients are
`1/(m-2)` and `1/(m-1)`. This also confirms that changes of nu and
the second-order term inside a do not enter the second variation.

The full stable trigonometric identities R5 follow from
`(1-cos t)^2=2(1-cos t)-(1-cos 2t)/2` and
`sin^2 t=(1-cos 2t)/2`. Averaging the Gaussian sine and cosine
squares yields exactly `T_sigma(V,omega)`. The second backprojection
has the factor `exp(-omega^2)` after squaring. These facts verify R6.

Differentiating the exact optimum f gives R7. The cancellation
`(1-p)^2 m^2/(m-2)^2=1` then yields R8 exactly. Its quotient tends
to one at fixed p as frequency tends to infinity. Hence the stated
undefective, prior-uniform relaxed comparison really fails. The
Gaussian-increment variant has the same limiting argument with
frequency exponent minus two.

At fixed frequency the epsilon derivatives have uniformly bounded
denominators and the combined small-mark Taylor bound is quadratic.
The bounded tail and `C min(w^2,1)` majorant justify the full stable
second variation. The construction first fixes p and frequency and
then chooses epsilon small; no unproved uniform Taylor remainder in
frequency is used.

The exact Fisher bound R10 is also correct, with
`omega^2 E_xi^2 <=lambda/e<=1/e`. Thus the complete Fisher demand
of this family is covered by the allowed Cp defect. The diagnostic
does not defeat a defective relaxed estimate, the actual receiver,
the native law, or the original PDE target.

Finally subtracting the scalar value at its minimizer leaves exactly
`p C_w B_m(Z',Z_*)`. The stated square lower bound follows from
convexity of `t^(m/2)` at one. This sourcewise positive remainder is
not present in the relaxed diagnostic.

## GTE: exact ratio endpoint and energy

The exponent in J2 is `m/(m-2)`, so its Gaussian perspective
coefficient is `m/(m-2)^2`. Multiplying by the exact squared
log-ratio derivative cancels that denominator and proves E3 with
coefficient m. The same computation gives E4. The backward heat
derivative of A_s cancels the outer heat operator, as in the audited
GBF argument.

The endpoint identities in E2 follow from `rho_0=P f^2` and
`R_0=f_h/f`, and from `rho_1=B nu`. The scalar inequality E6 is
weighted arithmetic-geometric mean after subtracting its square.
Substitution proves E7. At s=1, the coefficient of the integrated
ratio energy is `(1-p)m=m-2`, exactly as stated in E8.

All of these are combined finite expressions at fixed p,e>0.
Monotone heat dissipation and bounded positive input functions give
the displayed endpoint passage. No global lower bound on a shifted
perspective ratio is used, so there is no hidden `exp(-C L0)` factor
in the identity. This does not make a future coercivity constant
uniform automatically.

E8 is an exact positive decomposition of the relaxed current. Its
zero-shift derivative identifies the bridge Fisher but does not
control that derivative by the finite-shift trace. GRD explains why
an undefective uniform control is impossible. A quantitatively
defective comparison or a use of the actual receiving surplus is
still required, followed by the selected rough-row allocation.
