# Independent audit of the parabolic absolute jump-variation budget

Date: 2026-10-29. Reviewer: `/root/coupling`.
Verdict: **NO_GAP_FOUND in the stated original sharp-martingale scope.**

## PJA1. Exact sources

The complete candidate PJV was read and its proof reconstructed:

- `binary_parabolic_jump_variation_budget.md`,
  `abb71e60278f78fb2d7e642a7d64b3fe0f08eadf`.

The retained-modulus/actual-jump interface was checked against MRP,
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
`24bf43568433987c8b6f000bae1ca60d227d8b25`, in particular MRP1,
MRP5--7; and OCM8--9 in
`../2026-10-28-window/original_classical_row_budget_martingale_realization.md`,
`068d2fd8522ac6671baa878b2fabea2983697aa6`.
The estimate is for the exact continuous sharp profile realized as a
true square-integrable martingale. It is not a claim of a uniform
Holder modulus for the individual classical approximants.

## PJA2. Endpoint maximal estimate

For R=M-I, the endpoint clipping deficit and squared overshoot give
E|R_T|=O(alpha) and E|R_T|^2=O(alpha). The first uses Cauchy--Schwarz
on the overshoot; the second uses |b-I|^2<=|b-I|. Since I is initially
measurable, R is itself a true martingale. The weak L1 and L2 maximal
inequalities therefore give

    P(R^*>u)<=min(1,C alpha/u,C alpha/u^2).

Integrating below a constant multiple of alpha, between that value
and one, and above one yields E R^*<=C alpha log(e/alpha).
The endpoint p=1 BDG/Davis inequality for M-M_0 now gives

    E sqrt([M]_T)<=C E sup|M-M_0|
                  <=C E R^*<=C alpha log(e/alpha).

This step applies to cadlag martingales and includes a possible
continuous martingale part. It is a genuine gain over applying
Cauchy--Schwarz directly to E[M]_T.

## PJA3. Thinning does not require independence from the colour

A predictable acceptance a in [0,1] with deterministic total intensity
bound L selects only finitely many jumps almost surely. Adding its
independent marker coins records an actual subcount and leaves the
phase process unchanged. At an actual velocity jump, continuity of
the retained profile makes Delta M equal to the displayed receiving
increment of U. Thus

    sum_selected |Delta M| <= sqrt(N) sqrt([M]_T)

pathwise. Compensation gives the asserted expectation identity.

The counting exponential gives
E exp(theta N)<=exp[L(exp(theta)-1)] even with an adapted intensity:
its compensator is bounded by L, and the positive exponential local
martingale has expectation at most one. Chernoff with a fixed theta,
followed by summation of integer tails, pays
E[N 1_(N>2L+2)]<=C(1+L)exp(-cL) for L>=1.

On N<=2L+2 use the L1 BDG gain. On its complement use Cauchy--Schwarz
with the displayed count tail and E[M]_T<=C alpha. No independence
between N and M is inserted. This proves PJV3.3. Enlarging L beyond
the actual compensator bound is legitimate.

## PJA4. Parabolic weight and complete terminal layer

The radial stable integral of min(1,|w|^2 tau^(-2/sigma)) is a fixed
constant times tau^-1. Hence its count intensity up to T-h is bounded
by C Lambda log(T/h).

On the terminal layer the exact velocity modulus gives, after splitting
the radial integral at tau^(1/sigma),

    integral W_tau |Delta U| k nu
      <= C K tau^(alpha/sigma-1)
          [(2+alpha-sigma)^(-1)+(sigma-alpha)^(-1)].

Both denominators are uniformly positive in the stipulated alpha
range. Integrating in tau over (0,h) costs at most
C K h^(alpha/sigma)/alpha. For

    h=T exp[-2 sigma log(e/alpha)/alpha],

this is O_T(alpha), while L=O(log(e/alpha)/alpha). The main count
term is consequently O(sqrt(alpha) log(e/alpha)^(3/2)), and the
exponential count tail is smaller. This includes every receiving
mark and the entire physical time interval; no small Hessian or
unpaid terminal source norm is used.

## PJA5. Consequences and retained limitation

The centered comparison follows by the triangle inequality on its
two receiving increments, boundedness of the comparison multiplier,
the original lower bound lambda, and evenness of the actual row.
The time-dependent unweighted mark region has intensity O(1/alpha)
at h=T exp(-c/alpha). A fixed cut alpha^q has intensity O(alpha^(-q
sigma)); the resulting main term tends to zero for q<2/sigma, as
stated. The fixed critical weight has finite squared Levy norm and
therefore already has the simpler O(sqrt(alpha)) energy estimate.

PJV retains an original field increment under the original law. A
posterior covariance between the tag and the coefficient need not
contain that increment. Neither this audit nor PJV identifies those
two quantities, transfers the source to a different scalar law, or
claims that all unweighted small marks are paid. The estimate is a
new original-martingale response budget with exactly those limits.
