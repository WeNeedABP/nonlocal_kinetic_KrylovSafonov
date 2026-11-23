# Independent audit of PAT37: relative observer tails

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/potential_poisson_association_and_relative_observer_tails.md`,
exact Git blob `27ede46d9aedd365c5cbe58ebed36077be8ba077`.
Verdict: **NO_GAP_FOUND in the stated relative risk comparison and
monotone-envelope localization**. This verdict does not supply the
unproved adverse-current domination required to use the localization.

I read the complete candidate. I previously read and independently
audited the complete USP37 source `066544f4eded3babe505acc900ebde741d4d5edb`
and EAM37 source `6310333648762c0d8f04c90a8b4b7fed6f3e59bc` in this run;
the exact audit blobs are `b8c49ba7be0d5e64522b74b7d201182e1478298c` and
`d67d1799976c17bfd507d7a5a25892e9234c7f4c`. I re-read the complete CFC35
source `9b4d41fb047eb8281481c3d0de39505b6f4ad87a` in this window and have
read the complete actual RTO source and matched audit. The independent
future covariance and actual fixed physical prior remain essential.

## Scalar monotonicity and the actual risk

At fixed time u, adding a future variance mark increases Gamma_u in
positive-semidefinite order. Thus the directional inverse block
L_u^T Gamma_u^(-1)L_u, and its normalized scalar g_u, decrease.
Both powers in A1 are strictly positive because 0<b_0<sigma:
beta_s>0 and beta_s-b_0/2>0. Their minimum is increasing in g_u.
The full nonnegative integral B_N therefore decreases under addition
of any mark. The potentially nonmonotone affine coefficient c_u is
not present in this envelope. This verifies A2 without asserting any
phasewise monotonicity of P_N or of its derivatives.

The nonnegative loss variational form is valid for quadratic Bayes
risk and for the exponential Jensen gap after subtracting its source
term: its pointwise loss is an exponential AM--GM remainder. Adding
independent Gaussian noise discards information, so the minimized
integrated loss increases. Hence J_K is an increasing functional of
the same Poisson measure. The current decision is the minimizing
decision for that covariance, not a frozen decision copied from a
different Gaussian experiment. The statement concerns risk values;
it does not differentiate this monotonicity.

## Association, normalization and tails

For every decision, multiplication by exp(-gamma P_N) places the
nonnegative loss between exp(-gamma B_N) and one times its Gaussian
value. Taking the infimum proves A5. Both exp(-gamma B_N) and J_K
are increasing. Poisson positive association therefore gives the
lower bound in A6, and Jensen gives
E exp(-gamma B_N)>=exp(-gamma E B_N)>0. The mean bound is uniform in
the cutoff and time by the literal USP envelope.

The normalized risk is J(k_N)/m_N by kernel homogeneity, and
exp(-gamma B_N)<=m_N<=1. Its upper bound is thus exp(gamma B_N)J_K.
Here the first factor is decreasing and the second increasing, so
negative association, not independence, yields A7. EAM supplies the
needed exponential integrability. This step says nothing about the
actual normalized copy being a convolution or having a sign.

The three nonnegative factors in A8 are all decreasing under mark
addition, so their product is decreasing. Harris association applies
to bounded truncations on the Poisson point measure; monotone
truncation passes to the unbounded factor with the stated moments.
The infinite intensity at small marks does not require independent
future covariances at different times. It is the association of ONE
Poisson measure with respect to addition of points.

For A10, Holder can use exponents 2,4,4 on the indicator, g_t^p and
exp(lambda B_N), respectively. The indicator contributes the square
root of EAM's stretched-exponential tail, and the other norms are
finite fixed moments. The tail exponent remains 1/(1-beta_s), with
changed constants. Combining this with A6 and A9 proves A11,
including the relative right side E J(k_N). Since the normalized
risk is larger, the same upper bound with that risk is also valid.

The formulas require fixed p,lambda,gamma and the fixed actual
observer. An arbitrary event involving a posterior or a derivative
of P_N need not be monotone, and the proof supplies no estimate for
exp(B_N g_t). Those exclusions are correctly retained. No correction
to the frozen candidate is requested.
