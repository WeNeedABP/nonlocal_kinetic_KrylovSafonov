# Audit of the full-source logarithmic receiver current

Date: 18 November 2026 UTC. Reviewer: `/root`.
Source: NLG31 v1, `notes/native_logarithmic_receiver_full_source_score.md`,
Git blob `081592e541b4c937c4023bae92010bd1c17f4404`.
Verdict: **NO_GAP_FOUND in the stated full-source Gaussian inequality
for 1<sigma<2 and its stated entropy/interpolation consequences.**
No propagation theorem or unrestricted target conclusion follows merely
from these inequalities.

## Exact source identity and scalar minimum

For h=exp(-kF), the full physical source is obtained by writing the
material derivative as -kh TF, substituting TF=bF-L_q F, and retaining
the genuine receiving h values in the product generator. With the paired
one-half convention, k delta^2 F=-log(xy). Thus the scalar integrand is
exactly the stated receiving expression plus the favorable lower bound
2c_F |log(xy)|. This uses one common F at sender and every receiver;
it does not replace F by a different own-color deficit on receiving
branches. The lower bound only uses bF<=0 if the strict term is dropped.

For fixed R, differentiating Rx-1-log x gives the unconstrained
minimizer R^(-1). Clipping it at exp(u) gives NLG3. Substituting the two
Gaussian ratios yields NLG4, including both capped tails. The b derivative
is -1 plus two terms in [0,1/2], and its limiting value is -2(1+u).
It follows that M>=f((t-u)_+)-b and M>=-2(1+u). Multiplying by the
actual q then gives NLG5 using q0 for its positive term and q1 for its
negative term. No false multiplication of a signed lower bound by q0
is involved.

## Complete stable integration

For J_sigma, integrate f twice against (u+s)^(-1-sigma). The first
boundary term vanishes because sigma>1 and f grows linearly; the second
vanishes because sigma<2 and f is quadratic at zero. Equivalently Tonelli
applied to f''=exp(-s) gives exactly
2/[sigma(sigma-1)] times the displayed integral. Its value at u=0 and
its (1+u)^(1-sigma) two-sided bounds follow directly.

The projection coefficient is the ordinary orthogonal integral of the
isotropic stable measure. The damping payment is bounded by replacing
w^T A w with kappa^2 |w|^2 and splitting at sqrt(1+u)/kappa. It equals
a structural constant times kappa^sigma (1+u)^(1-sigma/2).

The removed positive tail is at most |a| times the full first moment
outside that same radius. This is finite precisely in the stated
sigma>1 range. In the dimensionless variable
X=|a|/[kappa sqrt(1+u)], both terms have common prefactor
kappa^sigma (1+u)^(1-sigma/2), with powers X^sigma and X. Young's
inequality retains a positive half of the X^sigma term and pays a
constant multiple of the common prefactor. This proves the full-mark
bound NLG11. The entire exterior tail remains included.

## Population integration and entropy bounds

For Brier's positive first variations, the source/output measure omega
has total mass exactly E by the degree-one Euler identity. Multiplying
NLG11 by the actual positive source weights is legitimate. All additional
stopping/removal terms must still be their literal secants; the source
correctly leaves them separate. The true box limit uses NFC/CFR's
original exponential barrier convention at fixed alpha.

On the reference measure sum_i G dmu_i dy, of mass at most one, the
omega density is rho=beta_i exp(-u) in [0,1]. Since
u rho<=-rho log rho, Jensen's entropy inequality gives
int u domega<=E log(1/E), with the missing reference mass filled by zero
if necessary. Concavity of z^a for 0<a<=1 gives the second assertion.
This is a source-height estimate, not a bound on the actual phase density.

The joint exponential moment in NLG14 is uniformly finite: beta_i<=1
and exp(-u) exp(u/2)<=1, while the score before source weighting is a
Gaussian vector with covariance A and trace kappa^2. On
u+|a|^2/kappa^2<=C V, the factor
(|a|/kappa)^(2-sigma)(1+u)^(sigma-1) is bounded by C V^(sigma/2).
On its complement the joint exponential moment pays C kappa^2 E by
choosing the splitting constant sufficiently large. This reconstructs
the stated interpolation, including the exponent sigma/2.

The covariance derivative is the exact Gaussian heat derivative with
the current Brier first variations. Its absorption condition NLG15
therefore has the stated exponent. This is not FLC28's old uniform
source-score premise: the remaining loss includes the genuine factor
V^(1-sigma/2). For a log-slow Gramian with leverage
kappa^sigma approximately r^(-1) z^(beta sigma/2) and trial V=K z^m,
absorption requires beta>=m, whereas integrating the adverse clock
at that trial rate would require m-beta>=2/sigma. These conditions
are incompatible. This checks the claimed obstruction to simply
copying that bootstrap, not an impossibility theorem for other currents,
other schedules, or use of the unused strict-curvature reserve.

All parts of the candidate were read and reconstructed. The estimate
is a new complete quantified low-source interface; the exact research
target remains unresolved.
