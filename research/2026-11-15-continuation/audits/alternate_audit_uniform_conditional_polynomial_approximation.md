# Audit of uniform conditional polynomial approximation at fixed noise

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.
Status: **CHECKED; NO_GAP_FOUND in UPA version 2's stated scope.**

Audited
`../notes/uniform_conditional_polynomial_approximation_after_fixed_observation_noise.md`,
blob `29433953709252fc1a67ea7e8d7bee506d733545`.
The abstract approximation theorem and the corrected LHP application
were checked separately. This does not provide a degree- or noise-
uniform small-jump current bound.

## Common dominating space and posterior compactness

Disintegration of a finite measure over its history marginal yields
probability fibers almost everywhere. The integrated exponential
moment gives `int m d eta<=M_1`; hence the bad-history mass is at
most `M_1/K`. The two fixed observation densities obey the stated
exponential upper bounds. The triangle inequality therefore gives
the common pointwise domination `p_H<=C m(H) w`, with one fixed
integrable probability weight w. All constants can be uniform when
epsilon stays in a compact positive interval.

The observation kernel and its first derivatives are bounded on
the whole observation space. Conditional p_H and n_H consequently
have uniform first-derivative bounds without any smoothness of the
latent prior. On good histories at least half of the prior mass
lies in the stated latent compact. Strict positivity of both noise
densities then gives a uniform lower bound for p_H on each compact
observation set. The quotient rule yields uniform local Lipschitz
bounds for b_H. The range bound [0,1] and integrability of w make
Arzela--Ascoli convergence on successive compact sets strong in
L2(w). Thus the claimed compact posterior family is valid.

## One degree before the native limit

The orthogonality proof of polynomial density is sound: multiplying
an L2(w) function by w gives a finite signed measure with a positive
exponential total-variation moment. Its Fourier transform is analytic
in a connected complex neighborhood of the real space. Zero moments
give a zero Taylor series near the origin, and analytic continuation
along real directions followed by Fourier uniqueness gives the zero
measure. This argument works in the full 2d-dimensional observation
space.

The increasing orthogonal polynomial projections converge strongly
to the identity and are uniformly bounded operators. Their convergence
is uniform on the compact posterior family by a finite-net argument.
Using those projections on good histories and 1/2 on the complement
gives measurable history-dependent coefficient vectors. The fixed
polynomial basis is integrable against w, so no conditional Gram
inverse bound is hidden in this selection.

Conditional Bayes orthogonality gives the exact excess-risk expression.
The good-history term is at most `C K M_0 e_N(K)` and the bad-history
term at most `M_1/(4K)`. Choosing K first and N second proves the
uniform theorem with the stated dependence. In particular N is
independent of every native index, the original history space and
the individual conditional prior. A fixed finite logarithmic prefix
can use the same degree by dividing its allowed approximation error
by the prefix length.

## Corrected native application

LHP version 3, blob `47f27f763fd1cfae249dba6c43cf58dc963b0416`,
now explicitly applies the causal compact birth-position/time gate
before thinning its first velocity receiver to an exponential law.
The source remains product in velocity, both source colors retain
positive mass by NCM, and every later physical transition is kept.
The auditor identified the need for this explicit gate during the
LHP review; that shared provenance is disclosed.

The corrected coordinates remove exactly the recorded postbirth
large-jump contributions. Their remaining canonical drift is bounded
and their martingale jumps are bounded by one. The exponential test
in LHP7 cancels kinetic transport; its compensated jump remainder
is bounded by a constant times the finite small-mark second moment.
The actual coefficients may depend on the entire original state,
but this bound is uniform. The compact source position and retained
exponential source velocity therefore imply LHP8 uniformly over
the native family. For bounded tau the latent variables
`A=X^o+tau V^o`, `B=V^o` satisfy UPA1 with a smaller common moment
radius. This proves the stated application without assuming that
the recorded history and corrected increments are independent.

The LHP fixed-degree small-current domination was also checked:
on the finite-dimensional polynomial space of the independent
Gaussian and exponential auxiliary variables, derivatives and
compact translations have finite operator norms independent of
the phase center and the history coefficient vector. Applied to
the residual polynomial, Taylor's formula and Cauchy--Schwarz pay
its full compensated small generator by its own squared auxiliary
norm. These constants depend on N and epsilon; UPA does not remove
that dependence. Root's separate LHP version-specific audit supplies
the complete current record.

## Necessity of positive fixed Gaussian noise

For the alternating-bit example on [-1,1], every fixed-degree cross
moment of the centered bit tends to zero, while the polynomial Gram
matrix remains fixed positive definite. The independent second
noise coordinate cannot improve prediction: integrating a polynomial
over that noise leaves a polynomial of no larger degree in the first
coordinate. The degree-N risk therefore tends to 1/4 at zero noise.

For epsilon_k=o(1/k), choose a boundary thickness r_k with
epsilon_k<<r_k<<1/k. The mass near the O(k) cell boundaries is
O(k r_k), and the Gaussian exceptional displacement tends to zero.
The unrestricted classifier risk tends to zero. The finite observed
moment and cross-moment matrices converge to their zero-noise limits,
so the fixed-degree risk still tends to 1/4. The latent exponential
moments remain uniformly bounded. This confirms the exact failure
of uniformity as epsilon tends to zero, without suggesting a kinetic
counterexample.

The theorem repairs the degree-before-index approximation order at
fixed positive noise. Its remaining small-current/fine-clock order
is correctly left open, and the authoritative target is unresolved.
