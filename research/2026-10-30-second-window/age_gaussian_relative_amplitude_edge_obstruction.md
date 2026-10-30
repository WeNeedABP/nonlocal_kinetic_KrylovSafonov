# A Gaussian amplitude edge that fails for relative powers

Date: 2026-10-30. Author: /root/age_entropy.
Status: exact observation-level counterdiagnostic, including the
amplitude-averaged edge. This does not construct an actual recent cohort
or a solution of the target kinetic equation.

The primary Hao–Zhang argument uses a one-sided Gaussian comparison to
control an absolute-power fine edge by the same amplitude-averaged
entropy edge. See HPR5 in
`age_hao_zhang_primary_rectangle_reconstruction.md`. The denominator of
a relative power changes this step substantially.

## GAE1. Compact latent populations and the exact posterior formula

Fix p>1 and write a=p-1. For 0<delta<1/2 let

    mu_delta=(1-delta) delta_0+delta delta_1,
    nu_delta=delta_1,
    b=log(1/delta),        S_delta=1/(4b).

Both populations have mass one and support in [0,1], and
nu_delta<=delta^(-1)mu_delta. Thus the cap has precisely the form 1/h
if h=delta; every positive velocity-moment bound is uniform.

Let g_S be the centered one-dimensional Gaussian of covariance 2S.
For theta in [1,2] define

    m_theta=mu_delta*g_(theta S_delta),
    n_theta=nu_delta*g_(theta S_delta),
    H_delta(theta)=integral n_theta^p m_theta^(1-p).

At an output sampled from the rare component,

    Y=1+sqrt(2 theta S_delta) Z,      Z~N(0,1),

the posterior probability of that component is

    pi_theta(Y)=delta g_(theta S_delta)(Y-1)/m_theta(Y).

Its log odds and the power integral have the exact formulas

    ell_theta=(theta^(-1)-1)b-log(1-delta)
                                     +sqrt(2b/theta) Z,
    pi_theta=(1+exp(-ell_theta))^(-1),
    H_delta(theta)=delta^(-a) E[pi_theta^a].          (GAE1)

These formulas are direct substitutions in the two Gaussian densities;
they do not use an asymptotic approximation to the convolution.

## GAE2. Failure of the amplitude-averaged fine-edge comparison

At theta=1, ell_1/sqrt(2b) converges to Z, so bounded convergence gives

    delta^a H_delta(1) ->1/2.                       (GAE2)

For every fixed theta>1, ell_theta/b converges in probability to the
strictly negative number theta^(-1)-1. Therefore

    delta^a H_delta(theta) ->0,      theta>1.        (GAE3)

Since 0<=E pi_theta^a<=1, dominated convergence in theta implies

    delta^a integral_1^2 H_delta(theta)dtheta ->0.   (GAE4)

Consequently there is NO constant C depending only on p and dimension
such that, for arbitrary capped populations and Gaussian covariance,

    H_delta(1)<=C integral_1^2 H_delta(theta)dtheta. (GAE5)

This failure occurs despite uniformly compact support, uniformly finite
moments, equal fixed masses, and the exact recent-cohort-style cap.
It is stronger than failure of comparison at just theta=2.

The boundary-layer rate can also be calculated. Set theta=1+z/sqrt(b).
For every fixed z>=0, the integrand E pi_theta^a tends to
P(sqrt(2)Z>z). Gaussian tail bounds and
pi^a<=min(1,exp(a ell)) supply an integrable majorant after this change
of variables: outside theta-1<=4/b, split at ell=-b(theta-1)/8 to bound
by exp(-c b(theta-1)^2)+exp(-a b(theta-1)/8), with harmless constants.
It follows that

    sqrt(b) delta^a integral_1^2 H_delta(theta)dtheta
       ->integral_0^infinity P(sqrt(2)Z>z)dz=1/sqrt(pi).

Thus the ratio in GAE5 grows asymptotically like sqrt(pi b)/2. The
unbounded factor is logarithmic in the cap, not an artefact of a large
spatial or velocity moment.

## GAE3. A pointwise quantitative version

For completeness choose 1<kappa<2/p when 1<p<2, and replace S_delta by
1/(4kappa b). Then H_delta(1)~delta^(-a), while GAE1 now has kappa/theta
in place of theta^(-1). The bound pi^a<=exp(a ell) gives

    H_delta(2)<=(1-delta)^(-a) delta^(-a p kappa/2).

Since p kappa/2<1, H_delta(1)/H_delta(2) tends to infinity at a positive
power of 1/delta. This is a separate, simpler pointwise comparison
diagnostic; GAE2 is the statement relevant to the full averaged edge.

## GAE4. Velocity-only heavy tails do not fix the phase amplitude edge

Let Sigma be any positive-definite full phase covariance parameter with
blocks Sigma_xx, Sigma_xv, Sigma_vx, Sigma_vv. Add any independent noise
supported only in velocity, even one with polynomial tails and even if
its law is allowed to depend on theta. The x marginal of the resulting
observation kernel is still Gaussian with covariance 2theta Sigma_xx.
Two-sided pointwise comparison of these full phase kernels at distinct
theta would imply the same two-sided comparison of their x marginals.
The latter is false in the Gaussian tails.

There is also a direct embedding of GAE1, rather than only this marginal
argument. Put C=Sigma_vx Sigma_xx^(-1), and use coordinates

    (x,w)=(x,v-Cx).

The Gaussian x and w noises are independent, and the added velocity
noise affects only w. Choose the two latent phase points on the graph
v=Cx, so both have the same w coordinate. Their observed distributions
then factor into the two Gaussian x components and one COMMON w law.
The common w factor cancels from the relative power and integrates to
one. The full phase relative-power comparison therefore contains GAE1
exactly. For any fixed Sigma these two phase points are bounded.

For the kinetic covariance Sigma_(0,r), this embedding can retain
bounded phase points as r decreases: choose x separation r and velocity
separation -3/2, since Sigma_vx/Sigma_xx=-3/(2r). The Gaussian detection
parameter is then proportional to 1/r. Choosing delta exponentially
small in 1/r reproduces GAE2 with compact phase support. This statement
still concerns arbitrary observed populations, not actual dynamics.

Hence a fixed small polynomial component in a VELOCITY observation
may repair velocity-kernel comparison while leaving the full phase
Gaussian amplitude step unpaid.

## GAE5. A sufficient comparison and its exact scope

Suppose two common observation kernels satisfy the TWO inequalities

    k_1<=A k_2,          k_2<=B k_1,

pointwise, with finite constants. For any positive populations,
n_1<=A n_2 and m_1>=m_2/B. Therefore

    integral n_1^p m_1^(1-p)
             <=A^p B^(p-1) integral n_2^p m_2^(1-p). (GAE6)

This is a valid relative replacement for the absolute Gaussian step.
The isotropic IMO velocity kernels at comparable radii satisfy such
two-sided comparison. Applying GAE6 to a FULL PHASE rectangle, however,
requires comparison of its full phase observation kernels. A velocity
comparison alone is insufficient by GAE4. A full phase heavy-tailed
observation would introduce its own spatial blur, current, parameter
derivatives, and source-limit obligations; none is removed by GAE6.

The counterdiagnostic rules out a generic proof shortcut. It does not
rule out a sharper amplitude estimate using additional identities of
the actual old/recent populations, a different covariance integration,
or an argument that retains the fine potential difference rather than
bounding it by a relative-power fine edge.
