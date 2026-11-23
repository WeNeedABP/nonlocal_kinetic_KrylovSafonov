# Independent audit of Gaussian signed currents and critical native scores

Date: 22 November 2026. Auditor: `/root/proof_challenge`.
Candidate: GCS35-contact,
`../notes/contact_gaussian_signed_current_and_critical_scores.md`, exact
**fc69b4205fd4ee37a6f6ac55bb3f653e0674971b**.

## Verdict

**NO_GAP_FOUND in the stated same-prior, same-base velocity-observer
scope.** I read the complete candidate, its complete GSV35 input
**bafd2578d265ddf4b6f76d3f7e2b7a497c53d15e**, and GSV's independent
audit **8e38c7a1be2a211733da5e9284a72bb0d6ce3664**. I reconstructed
C2--20, including both finite-matrix current coefficients and the
Gaussian scale derivative. No edit is requested.

This is written mathematical review, not formal verification. The
horizontal kinetic current and passage through additional spatial
convolution remain unpaid. GCS explicitly retains both limitations.

## 1. Signed full current and exact scale moments

The paired Gaussian ratio is exactly exp(-|a|^2/2)cosh(xi.a), so its
lower bound exp(-|a|^2/2) is uniform in the original Gaussian noise.
Multiplication by the nonnegative original source-square is legal.
Integration of min(|w|^2/r^2,1) against the full stable measure gives
C r^(-sigma). This reconstructs C3 without a weighted rare-noise
argument. Splitting off the constant row gives its full nonnegative
posterior Dirichlet form; all outer receivers remain present. I had
independently reconstructed this elementary observation before reading
the frozen source. The stronger signed bound does not invalidate the
previous weaker GOC estimate.

At covariance r^2 I, the scale derivative of a source kernel is
r partial_r k=(|Z|^2-d)k. The Brier Euler gradients are p^2 and
(1-p)^2; the Shannon gradients are -log(1-p) and -log p. Both
functionals are homogeneous of degree one in the two output masses.
Differentiating with these actual Euler gradients therefore gives
W=d E+r E' in BOTH cases, with no omitted posterior derivative.

The original noise is not resampled under a conditional rare-label law.
At every output, the binary conditional second moment of -log p_I is
uniformly bounded. Together with the ordinary Gaussian fourth moment,
Cauchy--Schwarz makes each fixed-scale W_H finite even if the deficit
and noise are correlated. For compact priors the differentiations and
positive-scale localization are thus legitimate.

The finite critical scale integrals, monotonicity under Gaussian
smoothing, and the bounded mass cap imply r^(-sigma)E(r)->0 at both
endpoints. For example at zero compare its value with the weighted
integral over [r,2r]. Integration by parts then yields the exact
coefficient d+sigma in C10. For arbitrary priors, restrict the original
velocity sources to expanding compact balls, retaining the SAME X and
A_r labels. Their receiving action is no larger than the full D_X.
Fixed-scale kernels and derivatives converge, and Fatou on the original
source/noise representation proves the claimed nonnegative moment
upper bounds. No unproved arbitrary-prior endpoint equality is needed.

## 2. Shannon input and the density score

I checked the complete GSV proof used by C6. Its reverse Gaussian log
comparison follows with the stated OU normalization: p'=2(p-1)<0
reverses the logarithmic-Sobolev inequality in the differentiated
logarithmic L^p norm. At correlation 1/sqrt(2), the resulting OU
expression is exactly the two Gaussian convolutions in S6. The
sourcewise dyadic log charge uses the last preceding scale with
Gaussian mean at least 1/2, and the pointwise scale comparison
P_(2r)f>=2^(-d)P_r f. It does not assume monotonicity of that mean.
The finite native receiving action supplies the limit one at scale zero.
Thus its all-scale Shannon bound is stronger than a Jensen bound on an
averaged rare error and is applicable here.

At a fixed receiving output, conditional differentiation gives
D_v A_i=-(1/r)Cov(A_r,Z|I=i,Y) and D_v log u=-(1/r)E[Z|Y].
Cauchy--Schwarz gives the squared coefficient-gradient bound by the
conditional ORIGINAL noise second moments. The reversed weights are
exact:

    u p(1-p)(m0+m1)
      =u[(1-p)p m0+p(1-p)m1]
      =E[(1-p_I)|Z|^2 | output] times u.

Since 1-p_I<=-log p_I, W_H pays this quantity. It also pays the pooled
score after conditional Jensen. The bounded coefficient difference
Delta costs at most a structural multiple. This proves C15--16,
including the actual density score term. A_r may vary arbitrarily with
r because no r derivative of that latent label is taken.

## 3. The two finite-matrix current identities

Let Delta=A1-A0 and U=p(1-p). For Shannon, direct differentiation of
the Euler tests gives the unintegrated current

    int u [A0/(1-p)+A1/p]:(grad p tensor grad p)
                         -int u Delta:D^2p.

The gradient-square matrix is
[p A0+(1-p)A1]/U=D/U. Integrating the second term by parts supplies
int u[div Delta+Delta grad log u].grad p, proving C17 with the displayed
sign. Ellipticity of D and Young's inequality yield C18.

For Brier the unintegrated expression is

    2int u[(1-p)A0+p A1]:(grad p tensor grad p)
                         -2int u U Delta:D^2p.

Integration by parts contributes an additional
2u(1-2p)Delta:(grad p tensor grad p). The sum of the two matrices is
exactly p A0+(1-p)A1=D. This verifies C19, whose matrix could easily
be confused with the pooled source average. Young's inequality costs
u U^2|V|^2, which is bounded by u U|V|^2 and hence by C15.

The fixed-scale pairings remain legitimate beyond compact priors.
For example the posterior Fisher is bounded by the sum of colored
Gaussian score energies C M/r^2. Conditional Cauchy--Schwarz bounds
all cross terms by the original joint Gaussian second moments, giving
integrable domination under compact-source restriction. Smooth output
cutoffs have vanishing boundary terms by these same integrable bounds.
Thus the compact-prior derivation and passage do not silently drop a
signed infinite expression.

For A_delta=(delta r)^(2-sigma) times a structurally elliptic normalized
matrix, multiply C18 by that factor and integrate in dr/r. C16 gives
exactly C delta^(2-sigma) D_X for the negative part. This is a genuine
all-scale payment of the rough finite-matrix current while retaining
its positive Fisher term. It does not declare that current nonnegative
at an individual scale.

## 4. Scope that survives the audit

All posterior scores are on the actual velocity-smoothed carrier while
the original base is retained. An additional spatial observation can
make velocity reveal a previously unobserved position, creating new
label-relative Fisher information. Therefore the stated bounds cannot
be inserted into a full kinetic/spatial observer merely by decomposing
its covariance. Nor does a fiberwise velocity entropy identity by itself
justify the kinetic horizontal integration by parts on a singular base.

The next use must supply that same-carrier horizontal balance or a
legitimate base regularization with its additional cost. The present
candidate pays the full Gaussian jump negative current, the density
score, and the finite-matrix coefficient terms that can be defined at
the ORIGINAL base. No unrestricted Holder conclusion is contained in
this audit.
