# A positive original-matrix Brier action with a risk-log Gaussian score debit

Date: 2026-11-19. Author: regularisation_challenge.

Status: new exact static Gaussian lemma and its local coherent-bridge consequence.
Independent audit requested. The full physical rectangle, its coarse face,
and the integrated native history debit are not claimed to close.

## P1. Prior countertests and the changed remainder

The complete sources BSC27
**e75cb8bc2feddc02a91a5f5df781fd7a7b57de7f** and BMD27
**ad21732cb341a66153401a9793230ac64c037db4** were read before this calculation.
They disprove certain coefficient-potential completions with a remainder
C kappa B. In their asymmetric Gaussian overlap examples,
log(M/B) is of the same order as the squared standardized separation.
The remainder below is instead
\[
 C\kappa B\log(eM/B).
\]
It is therefore compatible with those countertests. No coefficient
potential or posterior coefficient differentiability is assumed.
The weighted-Gaussian-moment step is the same risk-log mechanism as FPL,
**4ae5439b1002d838a3bdda3de6b1d0026a988dc0**, now applied to the complete
matrix Brier flux with its favorable principal part retained.

## P2. One fixed common Gaussian observation

Let two finite nonnegative latent measures have total mass M>0.
A latent point includes a centre Z in R^m, a binary population index i,
and a symmetric matrix A in R^(d by d), with
\[
 \lambda I_d\le A\le\Lambda I_d.
\]
The two measures may be overlapping weights on one original history
measure; the index i is then only a disjoint-union bookkeeping label.
No independent coefficient resampling is performed.

Observe
\[
 Y=Z+N,\qquad N\sim N(0,2C),\quad C>0,
\]
using one common Gaussian independent of the complete latent point.
Let L be an m by d matrix and D=L^T\nabla_y. Put
\[
 n_i(y)=\int G_C(y-Z)\,d\nu_i,\quad n=n_0+n_1,\quad
 \beta=n_1/n,\quad r_\beta=\beta(1-\beta),
\]
\[
 m_i(y)=\int A G_C(y-Z)\,d\nu_i,\quad A_i=m_i/n_i,
\quad A_{\rm rev}=\beta A_0+(1-\beta)A_1,
\]
\[
 B=\int n r_\beta,\qquad F=\int n|D\beta|^2,\qquad
 \kappa=\|L^T(2C)^{-1}L\|.                                    \tag{P1}
\]
The populations with zero total mass are treated by limits. In the
nontrivial case Gaussian positivity makes all conditional quantities
well-defined. In particular A_rev remains between lambda I and Lambda I.

The directional Gaussian score is
\[
 \Xi=-\tfrac12 L^TC^{-1}N.
\]
Unconditionally it is centred Gaussian with covariance
L^T(2C)^{-1}L, independently of the latent prior. Define the conditional
scores
\[
 s_i=E[\Xi\mid Y,i],\qquad
 T_i=E[A\Xi\mid Y,i],\qquad
 s=(1-\beta)s_0+\beta s_1.
\]
Direct differentiation of the Gaussian kernel gives
\[
 D\beta=r_\beta(s_1-s_0),\qquad
 \operatorname{div}_D m_i=n_iT_i.                              \tag{P2}
\]

## P3. Exact positive principal part

Consider only the action of the local matrix flux
\[
 \dot n_i=\frac q2\,D_jD_k(m_i)_{jk},\qquad q>0.
\]
The homogeneous Brier risk is E(n_0,n_1)=B. Its first variations are
\[
 E_{n_0}=\beta^2,\qquad E_{n_1}=(1-\beta)^2.
\]
Integration by parts, first with positive Gaussian regularization and
compact cutoffs, gives
\[
 \dot B
 =q\int[(1-\beta)\operatorname{div}_Dm_1
                         -\beta\operatorname{div}_Dm_0]\cdot D\beta
 =q\int n\,D\beta^TA_{\rm rev}D\beta
                         +q\int {\cal R}\cdot D\beta,           \tag{P3}
\]
where
\[
 {\cal R}
 =n r_\beta\{T_1-T_0-A_{\rm rev}(s_1-s_0)\}
\]
\[
 =n r_\beta\{
    \operatorname{Cov}(A,\Xi\mid Y,1)
   -\operatorname{Cov}(A,\Xi\mid Y,0)+(A_1-A_0)s\}.              \tag{P4}
\]
To verify the coefficient of the positive square, expand
A_1s_1-A_0s_0-A_rev(s_1-s_0)=(A_1-A_0)s.
Thus the reverse posterior coefficient A_rev, not the ordinary average,
is the principal matrix. This is consistent with BMD1.

The cutoff passage can also be formulated directly as the Gaussian-smoothed
distributional action of the bounded first variations. The estimates below
make all first-derivative pairings finite. No latent first moment is needed.

## P4. Minority-weighted Gaussian noise pays the complete remainder

Since ||A||<=Lambda,
\[
 |\operatorname{Cov}(A,\Xi\mid Y,i)|^2
 \le4\Lambda^2 E[|\Xi|^2\mid Y,i],
 \qquad
 |s|^2\le E[|\Xi|^2\mid Y].
\]
Consequently
\[
 \frac{|{\cal R}|^2}{n}
 \le C\Lambda^2 n r_\beta^2
       \{E[|\Xi|^2\mid Y,0]+E[|\Xi|^2\mid Y,1]\}
\]
\[
 \le C\Lambda^2\{
    \beta n_0 E[|\Xi|^2\mid Y,0]
   +(1-\beta)n_1 E[|\Xi|^2\mid Y,1]\}.                         \tag{P5}
\]
Normalize the total latent mass by M and set
\[
 U=1_{\{i=1\}}(1-\beta(Y))+1_{\{i=0\}}\beta(Y).
\]
Then 0<=U<=1 and EU=2B/M. The right side of P5, after integration,
is C Lambda^2 M E[U|\Xi|^2].

A centred Gaussian vector with covariance bounded by kappa I satisfies,
for every random 0<=U<=1 on the same probability space,
\[
 E[U|\Xi|^2]\le C_d\kappa\,EU\,\log(e/EU).                     \tag{P6}
\]
No independence of U and Xi is required. For example, integrate
E[U1_{|\Xi|^2>t}]<=min(EU,C_d exp(-c_dt/kappa)),
or use the exponential moment of |Xi|^2/kappa.
Applying P6 in P5 yields
\[
 \boxed{\displaystyle
 \int\frac{|{\cal R}|^2}{n}
 \le C_d\Lambda^2\kappa B\log(eM/B).}                          \tag{P7}
\]
Since 0<=B<=M/4, the displayed logarithm is positive. The B=0 convention is
the continuous limit.

Young's inequality in P3 therefore proves
\[
 \boxed{\displaystyle
 \dot B\ge\frac{\lambda q}{2}F
       -C_d\frac{\Lambda^2}{\lambda}\,
                   q\kappa B\log(eM/B).}                     \tag{P8}
\]
This is an all-contrast bound for the original matrix flux. The matrix
label may depend on every latent history variable and on the current
bridge state. Gaussian observation alone supplies the score estimate.

## P5. Backward Gaussian copy and coherent square-root populations

Suppose, on a current Stein bridge with fixed q and fraction s,
the base covariance is qA_s and two bounded backward martingales h_i
give the squared populations p_s h_i^2. Their exact local equations are
\[
 \partial_s(p_sh_i^2)
 =\frac q2 D_w^2(A_sp_sh_i^2)
   -\operatorname{div}_w(2q p_sh_iA_s\nabla_wh_i)
   +q p_s|\nabla_wh_i|_{A_s}^2.                               \tag{P9}
\]
This is the local product rule; no gradient of A_s is introduced.
After the same observation, denote the vector currents by J_i and the
nonnegative birth densities by b_i. Conditional Cauchy--Schwarz gives
\[
 \frac{|J_i|^2}{n_i}
 \le4q\Lambda\,b_i.                                          \tag{P10}
\]
The last inequality uses A_s^2<=Lambda A_s before observation.

Let the observation heat covariance decrease with fraction as
\[
 C_s=b\,[q(1-s)LL^T+\Gamma],\qquad b>0,\quad\Gamma>0,
                                                                    \tag{P11}
\]
where Gamma is fixed across this current bridge. The exact copy in the
observed equation is -bq Delta_D n_i. Its Brier contribution is -2bqF.

The current contribution is
\[
 -2\int[(1-\beta)J_1-\beta J_0]\cdot D\beta.
\]
For every eta>0, P10 and Cauchy--Schwarz bound it below by
\[
 -\eta q F-C\Lambda\eta^{-1}\int(b_0+b_1).                     \tag{P12}
\]
The direct birth contribution is
\(\int[\beta^2 b_0+(1-\beta)^2b_1]\ge0\), and may be retained or
discarded in a lower bound.

Combining P8 and P12, choosing eta=lambda/8 and b<=lambda/16, gives,
after decreasing the harmless favorable constant,
\[
 \boxed{\displaystyle
 \partial_s B\ge c\lambda qF
  -C_{d,\lambda,\Lambda}q\kappa_s B\log(eM/B)
  -C_{\lambda,\Lambda}\int(b_0+b_1).}                         \tag{P13}
\]
Thus a sufficiently small Gaussian amplitude preserves a positive
original-diffusion principal part. The current cost is the actual
square-root bracket. In a coherent-target rectangle its integrated
payment is the once-paid bracket theorem, not a source debit at every
logarithmic lag.

This is a local identity and estimate. Applying it globally still requires
the exact original bridge realization and the declared characteristic
target chronology. Those were established in the referenced bridge notes;
P13 by itself does not create a new physical process.

## P6. The exact carrier is a mirror-endpoint logarithmic carrier

For the scalar kinetic clock, L=D_r and Gamma is the future full-phase
Gramian. The d by d matrix L^T(bGamma)^{-1}L is a scalar ell times I.
Woodbury's identity gives
\[
 \kappa_s=\frac12\,\frac{\ell}{1+bq(1-s)\ell}.
\]
Therefore
\[
 \boxed{\displaystyle
 \int_0^1q\kappa_s\,ds
   =\frac1{2b}\log(1+bq\ell).}                               \tag{P14}
\]
The factor 1/2 comes from actual covariance 2C_s. Constants can be
absorbed in estimates, but the endpoint dependence cannot be discarded.

This differs pointwise from the earlier carrier
min(1,qs ell)/s. It is concentrated near the other endpoint.
Nevertheless, after conditional Jensen moves a terminal wrong-feature
upper bound outside the current fraction, the exact fraction integral
P14 is bounded by Psi(bq ell)/(2b), where Psi(x)=x below one and
1+log x above one. The explicit factor 1/(2b) is retained. It is a
structural constant only after b has been fixed as a specified positive
function of the ellipticity bounds (for example, b=lambda/16). There is
no uniform bound as b decreases to zero.
The delayed future-Gramian source theorem
**3d8fb266a0362c27cb970028b09d70b6c4cca9eb** therefore pays that
terminal feature-transfer part with its honest adaptation order.
It does not automatically pay a fraction-dependent immutable history
risk under a different observation.

## P7. Exact unresolved use

The favorable sign P13 removes the need to force antiheat to dominate
the original matrix term. It also avoids an unweighted coefficient Fisher
or a false C kappa B score completion.

To turn it into a communication rectangle one must still prove, for the
SAME observer and carrier P14, an integrated native bound for
B log(eM/B) strong enough relative to the actual coarse face. A bound that
only tends to zero on individual shrinking lag bands is not automatically
enough. The matrix label can remain correlated with the original bit and
all current history throughout.

The source-paid coherent bracket and the delayed original-profile
transfer address their stated terms. The amplitude-copy balance
counterexample **5290ce9abd85b73f285e7d89ee61e7b30f3af515** remains a warning
against paying the whole rectangle by bounded auxiliary amplitude
potentials. No complete solution or generic phase density estimate is
claimed here.
