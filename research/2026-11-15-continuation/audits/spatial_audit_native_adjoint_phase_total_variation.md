# Independent audit: native adjoint phase-TV variation

Date: 2026-11-15 UTC. Reviewer: /root/spatial_trace.
Status: **CHECKED / NO_GAP_FOUND in DTV's stated first-variation scope.**

Exact source: `../notes/alternate_native_adjoint_variations_lose_uniform_phase_total_variation.md`,
version 1, Git blob `929bf1a3ca6000c6c98ac4f512287e6cc852eeba`.
The reviewer did not participate in this construction. The preceding
DBI first-interaction estimate was independently reviewed earlier in
`spatial_audit_dense_multifocal_first_interaction.md`, blob
`8427c4bee9f1f0663cd2de285604a16d6e3b8fc3`; no stronger DBI premise
is used here.

## Actual law and derivative

The even annuli `(5^(-j),2*5^(-j))` and their reflections are disjoint.
For finite J their union is bounded away from zero and has finite
stable intensity. At every physical mark at most one cosine is
active, so the full row has exactly the stated fixed bounds
`a_0-|epsilon|` and `a_0+|epsilon|`. All omitted marks keep the
stable baseline. The row is velocity-periodic and position-independent.

For precision, finite interlacing can retain the baseline stable
process's jumps outside this finite-intensity union and replace its
finitely many union jumps by one dominating proposal clock with
state-dependent acceptance. This treats either sign of epsilon and
does not presume that a signed perturbation is a positive jump row.
Equivalently one uses the bounded finite-rate perturbation formula.
For fixed J its operator norm is finite (it need not be uniform in J).
The resulting finite-rate expansion has a TV remainder of order
epsilon squared at each fixed time, so the signed first derivative
of the actual law exists in TV. This does not require a TV-continuous
free semigroup at atomic initial data. A bounded measurable projection
of measures commutes with this TV derivative.

The proposed compact smooth lift is valid: choose the bump positive
on an interval covering one period, so its smooth periodic sum is
strictly positive. The displayed quotient then has periodic sum
1/(2pi) and total mass one. Uniform wrapping of V is preserved by
the epsilon=0 stable law. No periodization of the physical velocity
or kinetic transport is required to test its periodic marginal.

## Fourier normalization and the lacunary norm

At output frequency l, the perturbation acting on exp(i l v) is
`-sum_j A_j(l) cos(k_j v) exp(i l v)`. Its uniform-velocity expectation
has precisely the two resonances l=plus-or-minus k_j, each with factor
one half. Stable scaling gives `A_j(k_j)=b_sigma*k_j^sigma` with
the stated positive b_sigma. Solving the actual linearized marginal
equation gives DTV4. Fourier inversion gives exactly the coefficient
`-b_sigma/(2pi*a_0)` in DTV5; there is no missing factor two.

For frequencies 5^j, a nonzero largest frequency in a signed four-term
relation cannot be canceled by at most three lower terms, whose
combined magnitude is smaller. After any equal-frequency opposite
pairs are removed, no relation remains. Therefore the fourth moment
has only the displayed self-pairings and double-pairings. In particular
the coefficients 3/8 and 3/2 in DTV6 are correct. Interpolation gives

    E|S| >= (E S^2)^(3/2)/(E S^4)^(1/2)
           >=sqrt(sum c_j^2)/sqrt(6).

Here expectation is normalized Lebesgue measure. Multiplication by
the density coefficient and integration over the full period yield
the stated total-variation NORM `b_sigma/a_0 * E|S|`. Thus DTV8 is
correct with the norm convention for signed measures (not half the
norm convention sometimes used for probability TV distance). The
positive-age lower bound on c_j is uniform in J. Projection from
full phase to wrapped velocity is a contraction, proving the same
lower bound for the full phase derivative.

## Exact consequence and limits

The positive laws themselves have norm one. Their first row-amplitude
derivatives have wrapped velocity norm comparable to sqrt(J); no
contradiction with positivity occurs. The argument rules out a
uniform intermediate phase-TV premise for the proposed DBI recursion.
It does not show growth of spatial coefficients. If X_0 is independent
uniform, conditioning on the entire autonomous velocity path leaves
X_t uniform, so every spatial Taylor coefficient is exactly zero.

No target counterexample, higher-order divergence, or failure of a
more structured velocity-frequency iteration is claimed. Those
qualifications are necessary and are retained in DTV v1.
