# Independent audit of the padded same-prior channel diagnostic

Date: 2026-11-17 UTC. Reviewer: `/root/product_current`.
CANDIDATE_VERSION: PCJ28 v1,
`notes/receiving_padded_channel_first_derivative_obstruction.md`,
blob `e3e5e0d572883cc82a92e9675dc94dee59c44f57`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: independent written reconstruction by
another active agent; no numerical or formal-proof certificate.
VERDICT: **NO_GAP_FOUND in the stated same-prior auxiliary
first-derivative obstruction.**

## Exact scope

I read the full source and reconstructed the common observation arrays,
normalizations, uniform convolution estimates, both derivative expansions
and the escort representation. This is a genuine two-cell common-prior
calculation at positive auxiliary parameters. It is not an actual
stationary family, a separated native bit, a realization of the full
FND28 vector field, or a counterexample to the target.

It excludes the particular uniform bound PCJ1, nonnegative diagonal
derivatives and identically zero curl under the displayed generic
same-prior assumptions. It does not exclude a bound that uses additional
physical-time evolution, native deficit, or a paid partially fine trace.

## Row, labels, padding and auxiliary kernel

The two cells are disjoint, even, finite-rate sets. Their rescaled stable
mass is k^sigma times a fixed finite mass. Each cosine is an exact
eigenfunction with eigenvalue `-m_j k^sigma`, and m_j is strictly
positive because its nonnegative integrand is not almost everywhere zero.

The first row value stays strictly inside the prescribed lambda/Lambda
interval; the whole complement is lambda. An additive lambda-stable
process plus finite-rate state-dependent proposals on the first cell
indeed realizes this row for each fixed k. No uniform proposal-rate
bound or actual law at positive physical age is asserted.

With B=1/2+epsilon and A=B+epsilon, both padded color arrays equal
`U=B P+epsilon R`. Their corresponding fixed-label arrays are
`M_j=B S_eta(q_j mu_k)+epsilon lambda R`.
These are precisely the RPS positive priors, with the reference label
lambda on its added component. Thus the interval bounds and
`L_2=p lambda E` are exact, including the normalization Z_k.

At eta_j=theta_j k^(-sigma), the auxiliary kernel is the distribution
of W/k for a fixed even random vector W: its Gaussian has covariance
2tau, and its finite compound-Poisson components have the stated
rescaled rates. All polynomial moments are finite. Its characteristic
function at vertical frequency one is the positive number a_*.

## Global Student estimates

For every fixed derivative order, Student derivatives are bounded by a
constant times rho. Ratios after a shift are bounded by a polynomial of
the shift. Taylor's formula can therefore be integrated against W with
a uniform rho(y) factor. Centering cancels the first-order term for
R_k, yielding the O(k^(-2)rho) error. For H_k the zero-order oscillatory
expectation is `a_* rho cos(kv)`; its amplitude Taylor error is
O(k^(-1)rho). The same estimates hold for each needed derivative of
the smooth amplitude.

Applying the finite-cell generator gives PCJ8. In particular, its total
rate is O(k^sigma), while its second moment is O(k^(sigma-2)).
The latter is the correct bound when the generator acts on a uniformly
C^2 bounded smooth test. The weighted factor
`w(A R_k)^(p-1)=A^(p-1)(rho/R_k)^(1-p)`
and its first two derivatives are uniformly bounded. Thus the crucial
self-adjoint moves onto that background are legitimate on the full
space, without a boundary remainder or an absolute high-frequency loss.

All derivatives of rho are integrable, so repeated integration by parts
gives the super-polynomial decay of Z_k-1 after its explicit delta factor.
It also gives the limit of the cosine-square integral.

## Affinity derivative

At delta=0, U=A R_k and its auxiliary derivative has size
O(k^(sigma-2)rho). Differentiating once in delta introduces either a
factor H_k beside this small derivative, or D_j H_k beside the smooth
background. In the latter term self-adjointness puts D_j on the smooth
background and again gives O(k^(sigma-2)) after integration.

For delta in a fixed neighborhood of zero, U is uniformly comparable
with rho. Its first two delta derivatives are bounded by C rho,
including the exact rational normalization. The finite-rate generator
applied to all corresponding arrays is at most C k^sigma rho. Hence
the second delta derivative of PCJ10 is O(k^sigma). Taylor's theorem
gives the stated
`O(k^(sigma-2)+delta_k^2 k^sigma)` bound.
Both terms vanish for sigma/2<b<sigma<2. Dominated convergence gives
E tending to A^p.

## Potential derivative: sign and constant

The differentiated formula PCJ12 is exact. At delta=0 its first term is
small by self-adjointness onto the smooth background, and its second
term contains D_j R_k. After another delta derivative, all terms
containing D_j R_k remain small. The term with D_j M_delta is likewise
small after the same self-adjoint move.

The two terms that can have order k^sigma are precisely the displayed
bracket in Section 6. Substitute
`M_1=D R_k-B c H_k`, `U_delta=B H_k`.
Its quadratic oscillatory part is
`-2 B^2 c H_k D_j H_k`.
Using D_j H_k's leading negative eigenvalue, this is
`2 B^2 c m_j k^sigma a_*^2 rho^2 cos(kv)^2`
up to lower order. Multiplication by p(p-1) is negative. The limiting
cosine-square average contributes one half, canceling the factor two.
The resulting K_j is exactly PCJ14 and is strictly positive.

The remaining smooth-times-oscillatory part is lower order (and can
also be moved by self-adjointness). The second delta derivative has
the stated O(k^sigma) bound by the same uniform array estimates used
for the affinity. After setting delta_k=k^(-b), the background error
divided by delta_k k^sigma is O(k^(b-2)), and the quadratic delta
error has relative size O(delta_k). Both vanish. The leading negative
term diverges because sigma-b>0.

Therefore both diagonal and cross derivatives of L_1 have the claimed
negative divergence, while every displayed derivative of E vanishes.
Since L_2=p lambda E, the stated curl diverges negatively as well.

## Common escort and final limitation

Integrating the joint kernel in PCJ16 over its latent variable yields
P_i(y). Each of the two color components consequently has mass one
half after its 2E normalization. Averaging q_j under this same measure
reproduces L_j/(pE). The positive padded priors are handled by retaining
their component labels, including the reference lambda. There is no
change of posterior between channels.

RPS bounds the first variation against a specified signed source; it
does not bound the generator's shrinking-scale rate or every derivative
of a conditional coefficient mean. PCJ therefore does not contradict
RPS or WFD. The independent fair initial bit deliberately leaves
maximal original overlap, so the calculation creates no native
small-deficit family. All these scope restrictions are explicit and
correct. No repair is requested at these frozen bytes.
