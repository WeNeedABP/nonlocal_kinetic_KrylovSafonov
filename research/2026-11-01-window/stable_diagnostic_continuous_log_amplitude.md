# A logarithmic amplitude comparison with coefficient tending to one

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: direct refinement of GLA/GRF; independent audit requested.
This is a static Gaussian entropy statement, not a kinetic contraction.

## CLA1. Statement

Let mu,nu be probabilities on R^k and
`0<Sigma1<=Sigma2<=kappa Sigma1`. For every p>1 there is an explicit
finite c_p depending only on p such that

    D1+c_p k<=kappa^p(D2+c_p k),                    (CLA1)
    D_i=KL(nu*G_Sigma_i || mu*G_Sigma_i).

One admissible constant is

    c_p=(p+1)/(2p(p-1))
                      -(1/2)log((p-1)/(2p)).        (CLA2)

In particular the multiplicative coefficient tends to one and the
additive error tends to zero as kappa decreases to one, with p fixed.
For finite priors and the regularized psi perspective, the consequence
is

    F_psi(Sigma1)<=kappa^p F_psi(Sigma2)
                       +c_p k(kappa^p-1)(M+N).     (CLA3)

The normalization correction has the favorable sign exactly as in GLA.

## CLA2. A flexible score bound needing only finite output entropy

First take Sigma_t=t Sigma1 and let D(t) be the corresponding output
relative entropy. GLA proves its finiteness on [1,kappa] whenever
D(kappa) is finite. The posterior-noise proof of GRF uses the latent
ratio cap only to guarantee finite D; its score estimate applies here
without that cap.

Whiten the noise using Sigma1 and t. For 0<lambda<1/2, the entropy
variational bound on the whole old posterior noise gives

    E_Q |noise_old|_(t Sigma1)^(-1)^2
        <=[D(t)-(k/2)log(1-2lambda)]/lambda.

The corresponding new noise has squared normalized moment k. The
conditional Gaussian score formulas and
`|a-b|^2<=(1+epsilon)|a|^2+(1+1/epsilon)|b|^2`
therefore imply for the relative Fisher contracted with Sigma1,

    t J_Sigma1(t)
      <=[(1+1/epsilon)/lambda] D(t)
        +k[(1+epsilon)
             -(1+1/epsilon)log(1-2lambda)/(2lambda)]. (CLA4)

Choose

    lambda=(p+1)/(4p),    epsilon=2/(p-1).

Then the coefficient of D is 2p, and the dimension coefficient is
`(p+1)/(p-1)-p log((p-1)/(2p))=2p c_p`. Thus

    J_Sigma1(t)<=2p[D(t)+c_p k]/t.                  (CLA5)

## CLA3. Heat evolution and comparison

The common Gaussian heat flow satisfies the relative de Bruijn identity
`D'(t)=-(1/2)J_Sigma1(t)` for almost every positive t. Here is a
finite-entropy justification requiring no latent moments. Whiten Sigma1,
write m_t,n_t for the smooth heat densities, and r=n_t/m_t. Choose convex
functions phi_L with phi_L(1)=phi_L'(1)=0 and

    phi_L''(r)=1_(1/L<r<L)/r.

The piecewise smooth functions can first be smoothed in their scalar
argument. They increase to `r log r-r+1` as L increases. For each
fixed L, both phi_L' and phi_L-r phi_L' are bounded. Thus the spatial
flux

    (phi_L-r phi_L') grad m_t+phi_L' grad n_t

is integrable, uniformly for t in a compact positive interval: Gaussian
convolution gives uniform L1 bounds for grad m_t, grad n_t and their
second derivatives. Time differentiation of the truncated entropy is
likewise justified by these derivative bounds and the bounded two
coefficients. The local chain rule is

    partial_t[m_t phi_L(r)]
       =(1/2) div[(phi_L-r phi_L') grad m_t
                                      +phi_L' grad n_t]
          -(1/2)m_t phi_L''(r)|grad r|^2.

Integrate over space with cutoffs tending to one. The flux boundary
vanishes by its L1 bound, giving the integrated identity between any
positive times a<b. Let L increase to infinity. Monotone convergence
applies both to the nonnegative entropies and to the dissipation
integrands. Since D(a),D(b) are finite by GLA, this yields exactly

    D(a)-D(b)=(1/2) integral_a^b J_Sigma1(t)dt.

In particular D is absolutely continuous on compact positive intervals.
CLA4 also bounds the integrand there, since data processing gives
D(t)<=D(a). There is no subtraction of infinite entropy values and no
unpaid logarithm-squared boundary term.

Combining with CLA5 gives

    [D(t)+c_p k]' >= -p[D(t)+c_p k]/t.

Therefore `t^p[D(t)+c_p k]` is nondecreasing, which proves CLA1
when Sigma2=kappa Sigma1. For a general Sigma2 between Sigma1 and
kappa Sigma1, Gaussian data processing gives

    D(kappa Sigma1)<=D(Sigma2).

This proves the stated comparison. If D(Sigma2) is finite but the
intermediate finiteness has not yet been noted, GLA applied directly
to Sigma1 and Sigma2 first gives D(Sigma1)<infinity, after which the
same argument applies. If D(Sigma2) is infinite there is nothing to
prove.

The elementary fixed choice used in GRF also yields

    D1+c k<=kappa^4(D2+c k),
    c=(1+2log2)/4,

with a smaller dimension constant but a larger exponent. Neither
form permits kappa to be infinite, so neither reaches zero Gaussian
temperature. A kinetic heat rectangle would still have to supply its
actual priors, signs, terminal source terms and any genuinely small
prefactor separately.

## CLA4. The endpoint exponent one cannot have a fixed additive constant

The following sharpness test was supplied by `/root/lower_activity`
and independently evaluated here. In dimension one take mu=delta_0,
nu=N(0,S), and Gaussian observation variance t. Then

    D_t=(1/2)[S/t-log(1+S/t)].

For every fixed kappa>1,

    D_1-kappa D_kappa
       =(1/2)[kappa log(1+S/kappa)-log(1+S)]
       =(1/2)[(kappa-1)log S-kappa log kappa]+o(1)
                                                   ->infinity.

Thus no bound `D1<=kappa D2+C_kappa` can hold for all priors, even
in one dimension at two fixed comparable positive variances. The
arbitrary exponent p>1 in CLA1 cannot simply be replaced by p=1
with a finite prior-independent additive constant.

There is nevertheless a sharp asymptotic consequence for divergent
entropy sequences with fixed kappa: CLA1 for every p>1 implies

    limsup D1/D2<=kappa    whenever D2->infinity.

Indeed take the sequence limit first, then decrease p to one. This
is a ratio statement, not the disproved bounded-additive-error claim.
Common-observation data processing also gives D1/D2>=1 whenever the
denominator is positive.
