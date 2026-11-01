# Actual future Gram noise: an inverse-lag entropy budget

Date: 2026-11-01. Author: `/root/direct_route/audit_ock`.
Status: written auxiliary bound, independently derived; separate audit
requested. Appendix A independently audits CL1 and the fixed-shape CL2.
No two-time balance or unrestricted kinetic regularity claim is made.

Related parallel result: `lower_activity_future_gram_remainder_heat.md`
(FGR) proves the logarithmic inverse-Gram budget for the isotropic matrix
clock and pays the bounded future-birth remainder. The present note gives
the corresponding DGC rank-one directional-clock version: its additional
ingredient is the angular-cap frame in FGE3. The logarithmic Gaussian-score
estimate itself is not claimed as a new distinct result. FGR retains the
actual physical-recent and signed-response obligations, which this note
does not alter.

## FGE1. Same-prior statement with the actual future clock

Fix d>=1, 0<alpha<1, a lag ell>0, and a positive clock intensity kappa.
On (0,ell) times S^(d-1) times (0,Q0], let the ACTUAL future clock be a
Poisson random measure with intensity

    kappa du u_d(dtheta) q^(-1-alpha)dq,

where u_d is probability surface measure and 0<Q0<=infinity. Thus the
upper-truncated lower-activity clock is included, and Q0=infinity denotes
the full stable clock. Define phase vectors and the actual covariance sum

    v_(u,theta)=(-u theta,theta) in R^(2d),
    Gamma_omega=sum_(u,theta,q in omega) q v_(u,theta)v_(u,theta)^T.

The sum is finite as a matrix almost surely and is positive definite almost
surely; the proof below establishes the latter without replacing its law
by a deterministic covariance.

For every omega let P_omega=(mu_omega,nu_omega) be ANY finite same-prior
pair satisfying

    0<=nu_omega<=B mu_omega,       mass(mu_omega)<=M.

The pair is allowed to depend on the complete future clock. Let

    U_omega=G_(theta0 Gamma_omega) P_omega,       theta0>0,

where any additional common spatial Gaussian or rational velocity
convolution may be absorbed into P_omega. Such convolutions preserve the
same mass and ratio bounds. For a in [0,ell], zeta in S^(d-1), put
e_(a,zeta)=(-a zeta,zeta), and define

    L_q^(a,zeta)(U)=H(U)-H(G_(theta0 q e e^T)U).

Here H is either integral n^2/m or integral n log(n/m). Then

    E_omega integral_0^infinity
             L_q^(a,zeta)(U_omega) dq/q^(1+alpha)
       <=C_(d,alpha,kappa,B) M [ell^(-1)+Q0^(-alpha)],  (FGE1)

uniformly in a,zeta, theta0, the prior, and the additional observation
widths. Interpret infinity^(-alpha)=0. The same estimate holds after
averaging the insertion direction zeta, and if its q integral is cut off
at any finite upper endpoint.

The color dependence is explicit: one may take C_(d,alpha,kappa) B^2 M
in the quadratic case and C_(d,alpha,kappa) B M in the logarithmic case.
For signed quadratic colors |r|<=R, replace B^2 M by C R^2 M. Thus M
always denotes the denominator mass bound, not a color-weighted mass.

In particular this supplies the same-pair comparison

    averaged tilted loss
      <=averaged vertical loss+C M[ell^(-1)+Q0^(-alpha)],

and the same upper bound for their absolute difference, up to a factor
two. This is a mass-debt bound, not a multiplicative directional comparison.
It uses the actual complete small-clock covariance. No source, response,
or terminal weight is exchanged with another one.

## FGE2. Gaussian observation pays a directional loss through inverse covariance

First fix a positive definite matrix Sigma, a finite pair P=(mu,nu) with
0<=nu<=B mu and mass M0, and put U=G_Sigma P. Write f=dnu/dmu, let
X have normalized law mu/M0, and observe Y=X+Z with Z Gaussian(Sigma).
The posterior ratio is r(y)=E[f(X)|Y=y]. For any direction e, its derivative
is the conditional covariance of f(X) with the Gaussian score

    s_e=e^T Sigma^(-1)(X-Y).

The score satisfies E s_e^2=e^T Sigma^(-1)e independently of the prior;
no moment of X is required. Conditional Cauchy--Schwarz gives

    (D_e r)^2<=Var(f|Y) E[s_e^2|Y].

Using Var(f|Y)<=B^2, or the sharper Var(f|Y)<=B r for the logarithmic case,
and integrating against m gives

    integral m(D_e r)^2 <= B^2 M0 e^T Sigma^(-1)e,
    integral m(D_e r)^2/r <= B M0 e^T Sigma^(-1)e.       (FGE2)

The second integrand is assigned its limiting zero value if nu=0; otherwise
Gaussian positivity makes r>0 everywhere. Along the additional covariance
t theta0 e e^T, the heat entropy identity is

    -dH/dt=(theta0/2) integral m_t phi''(r_t)(D_e r_t)^2.

It follows by differentiating the common heat equations and integrating by
parts. Spatial cutoffs and FGE2 justify passage for arbitrary finite priors;
the Gaussian score bounds control the boundary approximations. Equivalently
one may first use smooth compact priors and pass by Gaussian convolution.
The inverse covariance decreases along this positive matrix addition, so
with

    K=theta0 e^T Sigma^(-1)e

the loss up to q is at most C_B M0 q K. Independently, r and r_t lie in
[0,B], their denominator mass is M0, and phi is bounded on [0,B] for both
phi(r)=r^2 and phi(r)=r log r. The loss is therefore at most C_B M0.
Combining these bounds gives

    0<=L_q(U)<=C_B M0 min(q K,1),
    integral_0^infinity L_q(U)dq/q^(1+alpha)
              <=C_B M0 K^alpha/[alpha(1-alpha)].        (FGE3)

This includes BOTH q endpoints. It is not a pointwise assertion that the
clock is independent of the prior: it applies after fixing omega to any
pair with the stated bounds. For Sigma=theta0 Gamma_omega,
K=e^T Gamma_omega^(-1)e, so theta0 cancels exactly.

More precisely the quadratic loss bound has C_B=B^2 up to an absolute
constant. For logarithmic entropy write r=B u with 0<=u<=1. The term
B log(B) integral m u is invariant under heat and cancels from its entropy
loss. The remaining loss is B times the loss for u, whose perspective
u log u lies in [-1/e,0]. Its global bound is therefore B M0/e, while
FGE2 bounds its derivative by B M0 K/2. This proves the linear B dependence.
The standard regularization with second derivative 1/(r+delta) has no
larger Jensen or Fisher loss than r log r, so these bounds are uniform
in delta>0. Signed quadratic colors are shifted by R to [0,2R]; the
linear and constant terms in the quadratic perspective cancel under
common heat, giving the stated C R^2 M dependence.

## FGE3. A frame extracted from the actual clock

Scale only the spatial coordinates with

    D_ell=diag(ell I_d,I_d),
    Gamma_tilde=D_ell^(-1) Gamma_omega D_ell^(-1).

Its jump vectors are w_(u,theta)=(-(u/ell)theta,theta). Select two separated
time slabs (0,ell/4) and (3ell/4,ell). Around each positive coordinate vector
e_i choose a sufficiently small spherical cap C_i. The caps are disjoint
and have fixed positive surface mass; for d=1 the cap is the positive point
of S^0. There are 2d disjoint time-angle cells.

For each cell j, let S_j be its total q mass and let b_j be the q-weighted
mean of its w vectors. The total S_j is finite and strictly positive almost
surely. Jensen for the matrix outer product gives the pathwise inequality

    Gamma_tilde >= sum_j S_j b_j b_j^T.

For the cell in coordinate cap i and slab k, the vector b_j is uniformly
close to (-t_(k,i)e_i,e_i), where t_(0,i) is in [0,1/4] and t_(1,i) is
in [3/4,1]. The closeness is controlled solely by the cap radius: replacing
theta by e_i in its q-weighted mean changes each component by at most that
radius. The 2d reference columns form independent two-by-two blocks, each
with determinant of magnitude t_(1,i)-t_(0,i)>=1/2. Their smallest singular
value is bounded below uniformly in all the t_(k,i).

Choose the caps sufficiently small depending only on d. The actual column
matrix Bmat=(b_1,...,b_(2d)) then has a uniformly bounded inverse. Thus

    Gamma_tilde >= Bmat diag(S_j) Bmat^T>0,
    v^T Gamma_tilde^(-1)v <= C_d |v|^2 sum_j S_j^(-1).

For e=e_(a,zeta), its scaled vector D_ell^(-1)e has norm at most sqrt(2)
when 0<=a<=ell. Therefore

    (e^T Gamma_omega^(-1)e)^alpha
                    <=C_(d,alpha) sum_j S_j^(-alpha),  (FGE4)

using (sum x_j)^alpha<=sum x_j^alpha. This construction uses actual
clock atoms and their actual directions; it does not insert independent
Gaussian pieces into the physical kinetic velocity process.

## FGE4. Exact stable negative moments and the retained upper cutoff

For one selected time-angle cell, write c_cell ell for its time-angle
intensity, including kappa. Its q mass S has the exact Laplace transform

    E exp(-t S)=exp[-c_cell ell Phi_Q0(t)],
    Phi_Q0(t)=integral_0^Q0 (1-exp(-tq))q^(-1-alpha)dq.

The identity x^(-alpha)=Gamma(alpha)^(-1)
integral_0^infinity t^(alpha-1)exp(-tx)dt gives its negative moment by
Tonelli. In the full-clock case,

    Phi_infinity(t)=Gamma(1-alpha)t^alpha/alpha,
    E S^(-alpha)
       =1/[c_cell ell Gamma(alpha)Gamma(1-alpha)].       (FGE5)

For Q0<infinity, split the negative-moment integral at t=1/Q0. On the
lower interval use the upper bound one for the Laplace transform, paying
Q0^(-alpha)/alpha. On the upper interval substitute v=tq to obtain

    Phi_Q0(t)>=t^alpha integral_0^1
                               (1-exp(-v))v^(-1-alpha)dv.

The latter coefficient is positive and finite. Integrating the resulting
exp(-c c_cell ell t^alpha) bound over the entire positive axis gives

    E S^(-alpha)<=C_(alpha,c_cell)
                                  [ell^(-1)+Q0^(-alpha)]. (FGE6)

This argument retains every small future clock atom and explicitly pays
the absence of all clocks above Q0. Independence between the cells follows
from the Poisson law but is not actually needed after the pathwise sum
bound FGE4; their individual marginal Laplace formulas suffice.

Combining FGE3--FGE6 and the uniform conditional mass bound proves FGE1.
Prior dependence on omega does not change the argument because the
conditional bound uses only M, while the remaining expected inverse
covariance depends solely on the actual marginal clock law.

## FGE5. Logarithmic and weighted lag consequences, and limits

Let A(ell) denote either averaged directional heat budget in FGE1. For
0<epsilon<h and a family of same-prior pairs satisfying the same cap and
mass bound at each lag, Tonelli and FGE1 give

    integral_epsilon^h A(ell)dell
       <=C M[log(h/epsilon)+(h-epsilon)Q0^(-alpha)],

    integral_0^h ell A(ell)dell
       <=C M[h+(h^2/2)Q0^(-alpha)].                    (FGE7)

These bounds are uniform as the separate spatial observation width tends
to zero. They show exactly what the actual future covariance pays: a full
stable-clock directional entropy budget with inverse-lag debt. They do not
assert that this debt vanishes on approach to the physical diagonal or that
it is integrable there without a lag weight. They give no multiplicative
control of tilted loss by vertical loss and do not handle signed future
source/response terms in the two-time identity.

The infinite small-clock activity is essential to this particular estimate.
If one deletes all future clocks below a positive lower cutoff, there is
positive probability that the chosen cells contain no atoms. The frame and
its inverse-moment estimate then fail. One must retain the remaining actual
small-clock covariance or separately justify a limiting procedure; a
zero-spatial-blur estimate uniform in a fully deleted finite clock is not
proved here. This is separate from the allowed upper cutoff Q0, which was
handled explicitly in FGE6.

The author's companion work is investigating sharpness of the inverse-lag
debt with the exact future covariance. No sharpness claim is needed for,
or imported into, this derivation.

## Appendix A. Independent audit of cluster and fixed-shape claims

Audited `direct_hsr_cluster_limits.md`, observed Git blob
`e18881c1ce30a6be61ba00cb3f184883e4ab32e0`, sections CL1 and the exact
fixed-shape CL2 only. **PASS: no material gap found.** Numerical CL3 was
not independently checked. Also read the static directional countertest
`root_directional_loss_countertest.md`, blob
`bef0667990406453aa8d8425a6030de6109b3140`, to keep its omitted future
covariance constraint distinct from the actual covariance used above.

For CL1's stable lower bound, any common extension has an energy that is
the sum of cluster energies; infimum of that sum is at least the sum of
the separate infima. Scaling a cluster gives exactly epsilon^(-2alpha).
For its upper bound, the proposed optimal bounded extensions on disjoint
fixed balls retain each internal energy, while every cross-ball source
increment has length bounded away from zero. The full stable tail then
costs O(1), uniformly in epsilon. Internal repeated sites must, as in
HSR's finite-support convention, be merged with consistent trace colors.

For the heat loss, conditioning first on the cluster label gives the
stated exact conditional-variance decomposition. The cross-cluster term
has pair weights A_k A_l/(sum A_j). Its bounded-color variance is bounded
by a constant times the sum of Gaussian-mixture geometric-mean overlaps.
Expanding those finite mixtures gives an exp(-c/q) bound from the fixed
positive intercluster separation. The full integral against q^(-1-alpha)
is O(1) at both endpoints. This proves both CL1 expansions and their
ratio consequence whenever the internal L sum is positive. It does not
apply with an increasing number of clusters or collapsing separation.

For the fixed-shape CL2, the conditional clock density is proportional to
q^(-1-beta)exp(-D_i/q), beta=d/2+alpha. The substitution U=D_i/Q makes
its density Gamma(beta,1), independent of i. Sampling I with the stable
posterior weights and then an independent U therefore gives Q=D_I/U
exactly. Hence log Q=log D_I-log U with independent summands; both the
variance addition and characteristic-function factorization follow.
The gamma noise shape cannot be sharpened by radial mixing at fixed d,
but equal-distance opposite colors still have zero clock information.
No arbitrary-color positive information bound is asserted by that claim.

## Appendix B. Independent reconstruction of the sharpness family

Audited `direct_future_gram_directional_sharpness.md`, observed Git blob
`9aa82225a99f33bb9f6cbbabb77337f95b85a08f`. **PASS: no material gap
found in FGS1--FGS7.** This audit checks its stated arbitrary-prior family,
not its identification with the special kinetic old/recent source pair.

With b_ell=ell^(1/(2alpha)) and a_ell=ell b_ell, the change of clock
variables r=ell u, q=b_ell^2 z multiplies its intensity by
ell b_ell^(-2alpha)=1. Moreover

    sqrt(q)(-r,1)=sqrt(z)diag(a_ell,b_ell)(-u,1),

which verifies the covariance identity FGS4 with every cross-covariance
retained. For the full unit-time clock, the sum of small z is finite
almost surely because integral_0^1 z z^(-1-alpha)dz<infinity. Its count
above one is finite almost surely, and the probability of any mark above
A tends to zero as A tends to infinity. Thus its largest mark is finite
almost surely. On the common unit-clock coupling, the covariance cutoff
Q0/b_ell^2 eventually exceeds that largest mark for each path when
0<Q0<infinity. The truncated covariance then equals the full covariance
exactly, not just weakly.

After x=a_ell y, the original observed spatial pair is the two labels at
-1,+1 blurred by variance c+Sigma_xx. Its velocity coordinate is the fixed
rational observation shifted by b_ell B, where (A,B) has the actual
conditional joint Gaussian covariance Sigma. To remove that small velocity
shift, integrate the absolute density difference first in velocity and then
in y. The spatial Gaussian density integrates to one for every A and latent
sign, so the result is bounded by

    E[||p_R(.-b_ell B)-p_R||_1 | Sigma].

This converges to zero by translation continuity of the fixed L1 density
and is bounded by two. Correlation between A and B does not affect the
bound. The colored submeasure has the same estimate multiplied by its
mass, so it also applies to n=m+colored measure.

The additional terminal heat q=b_ell^2 t produces displacement
(-sqrt(t)Z,b_ell sqrt(t)Z). The same argument removes its velocity part
together with b_ell B; its spatial marginal adds exactly variance t.
Thus for every fixed t>0 the claimed limiting entropy difference is
H_(c+Sigma_xx)-H_(c+Sigma_xx+t). On the ratio cone [1,2], both perspective
derivatives are bounded, making total-variation convergence sufficient
for entropy convergence. Coordinate changes preserve these integrated
homogeneous perspectives by their Jacobian cancellation.

For every finite Sigma_xx the spatial posterior color is nonconstant;
an additional nondegenerate Gaussian has an everywhere positive posterior
kernel. Strict conditional Jensen therefore makes this entropy difference
positive. Its expectation is strictly positive, while bounded mass and
ratio give domination. Restricting the terminal q integral to
[b_ell^2,2b_ell^2] multiplies the limiting positive integral by
b_ell^(-2alpha)=ell^(-1). This proves FGS7 while keeping the fixed terminal
upper cutoff Q.

Finally the common rational velocity convolution has bounded logarithmic
derivative in the stated p_R family. Differentiating that factor before
the other convolutions bounds both velocity scores, hence the velocity
Lipschitz constant of the ratio in [1,2]. The direct quadratic displacement
bound is C min(q,1); the logarithmic Jensen loss is bounded by the same
quadratic loss because its second derivative is bounded on [1,2]. This
gives the uniform vertical budget on the full q axis, proving FGS3.

Together with FGE1, the family establishes sharp inverse-lag order for
arbitrary-prior directional mass debt with the actual future covariance.
It does not exhibit one fixed physical pair saturating that debt at every
lag, nor settle its signed integration with the special source terms.
