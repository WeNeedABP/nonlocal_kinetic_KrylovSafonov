# Review of the exact six-term power source chain

**SC-PSC30-A1, 18 November 2026. Reviewer: /root/repository_identity.**

**Source:** PSC30 v1, `c700e70f2b6c7163011755ad58ea450544963f86`,
`notes/forecast_exact_six_term_power_source_chain.md`.

**Outcome: NO_GAP_FOUND in the stated auxiliary scope.** I independently reconstructed the six-term algebra, concavity, mass bounds, Gaussian Hessian and full finite-jump identities, and the boundary passage. I contributed the common four-coordinate positive mixing idea during the derivation; this review is an independent verification of the frozen complete proof, not a claim of independent discovery of the identity.

## 1. Exact algebra and endpoint behavior

Expand (A_0+N_0)^p first, then expand (A_1+N_1)^p only in its A_0^p term. Finally expand T^a-M^a=N^a-B_a(M,N). This gives precisely

\[
 R_p(S)-R_p(A)=F_1-F_2+F_3+F_4-F_5-F_6,
\]

with all six terms exactly as declared in PSC (3). There is no residual product of the two B_p terms because the expansion is ordered, rather than expanding every factor symmetrically.

Each unsigned term vanishes when either complete target color is absent. For example, if S_0=0 then A_0=N_0=0, so every term contains a zero powered factor or B_p(0,0). The other color is analogous. This confirms that these are not ordinary source-flag risks with a nonzero pure-target baseline.

## 2. Concavity

The displayed Hessian of B_q is correct. Its rank-one criterion is

\[
 x^{2-q}+y^{2-q}\le(x+y)^{2-q},
\]

which holds for 0<q<1. Its first derivatives are positive, so B_q is nondecreasing.

The degree-one root of B_q is concave. The source's superlevel-set proof is valid: the unit superlevel set is convex, and normalizing two positive arguments by their root values yields superadditivity of the degree-one root.

For an additional direct check, set
b(t)=t^q+1-(1+t)^q,
C=t^{q-1}-(1+t)^{q-1},
and
A=t^{q-2}-(1+t)^{q-2}.
The sign of (b^{1/q})'' is the sign of C^2-bA, while exactly

\[
 bA-C^2
 =t^{q-2}(1+t)^{q-2}
      [(1+t)^{2-q}-t^{2-q}-1]>0.
\]

Homogeneity then gives the full two-dimensional concavity.

Each F_j is a monotone weighted geometric mean of nonnegative concave degree-one factors, with weights a,p,p summing to one. This proves all the claimed concavity, homogeneity and monotonicity statements, including F_2,F_5,F_6.

## 3. Mass estimates

B_q<=min(x^q,y^q) follows immediately from (x+y)^q>=max(x^q,y^q). Thus

\[
 F_1,F_2\le N^a M^{2p},
\]

and every other term is bounded by T^{1-p} times either N_0^p or N_1^p. Hölder gives exactly PSC (7)--(9).

When p<=1/3, a>=p. The first mass term is then at most
epsilon^p(m+epsilon)^{1-p}, since
epsilon^{a-p}m^{2p}<=(m+epsilon)^{a-p+2p}
and a+p=1-p. The claimed simplified bound follows. No fixed normalization of m is needed.

## 4. Common Gaussian and full finite-jump productions

The Gaussian matrix identity is the Hessian of the exact scalar identity after fixed linear maps into the same four coordinates. Every unsigned curvature matrix is positive semidefinite. Contraction against any positive covariance direction therefore yields the stated absolute bound.

For a homogeneous concave F,

\[
 D_F(x\mid y)=DF(y)\cdot x-F(x)\ge0
\]

by concavity and Euler's identity. Differentiating the scalar six-term identity once and subtracting its receiving value proves the full finite-jump Bregman identity. It is not a quadratic approximation and imposes no restriction on the mark size.

For a common translation Markov generator, the integral of the receiving F equals its sending integral after a change of variables. This gives the exact nonnegative production formula in PSC (16). It is a common auxiliary-channel identity; it does not assert the same formula for an arbitrary sender-dependent physical row.

## 5. Markov age versus fixed-mean dilation

The GMA/RPG covariance comparison is

\[
 0\le\Gamma'_r\le C_\sigma Q_r,\qquad
 C_\sigma=4/(2-\sigma).
\]

The integrated common drift has zero contribution to a degree-one risk. Gaussian Q production plus NEW Poisson mark production is the actual age entropy increase. The good dilation replaces Q by Gamma' and keeps that same new-mark production. Since C_sigma>=1, it is bounded by C_sigma times the true age increase.

Apply this to each unsigned F_j, integrate, discard the nonnegative initial risk, and use the final mass bound. The six-term exact identity then gives PSC (22), with no logarithmic age factor.

The prior must remain fixed during age integration. A physical-time-dependent prior is allowed only after freezing physical time before varying the horizon. The source makes this distinction correctly.

## 6. Boundary regularization

The common mixing

\[
 x_k^{(\delta)}=x_k+\delta\sum_\ell x_\ell
\]

preserves the algebra because it is applied to the same four-vector everywhere. It commutes with a common linear Markov channel. At fixed delta, all normalized coordinates are bounded away from zero, so all first variations needed in the regularized computation are bounded.

The added and base masses become the declared
epsilon+2delta(m+epsilon) and m+2delta(m+epsilon). Consequently the positive production bounds are uniform as delta decreases to zero.

For positive-mass inputs, Gaussian convolution makes each active coordinate positive at every output; derivative and Bregman expressions converge pointwise. Fatou pays the unsigned limiting productions. On a face, each term with a zero powered factor or zero B_q is identically zero along that active face. The other terms are smooth in their positive active coordinates. This avoids assigning an infinite boundary derivative to an absent color.

The exact identities hold for the active finite expressions, and their nonnegative integrated bounds justify the absolute comparison. There is no need for a uniform unregularized first-variation estimate.

## 7. Exact status

PSC proves an unweighted auxiliary Gaussian/NEW-Poisson production stability theorem for the raw binary power risk. It does not prove native height convexity, true physical receiving-reserve signs, a singularly weighted stability theorem, or a physical-row domination of the auxiliary channel.

Its stated accumulated-seed transport obligation has subsequently been addressed by PST30 v1,
`2e80b5334d8780fb3fd05042907d149b09a04bea`,
using sufficiently many auxiliary moments and conditional Hölder. That is a separate estimate, not a hidden premise of PSC.
