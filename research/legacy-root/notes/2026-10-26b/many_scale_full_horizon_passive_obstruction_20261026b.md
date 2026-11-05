# The many-scale passive obstruction survives integration over every copied horizon

Date: 2026-10-26. Authors: `/root/clock_hessian/general_prior_passive`
and `/root/clock_hessian`. The parent supplied the universal centered
Gaussian total-variation estimate in FHP1 and proposed this strengthening;
the child gives the proof and applies it to the finite-prior construction.
Status: proved auxiliary extension; independent audit requested.

Frozen input: `many_scale_passive_first_variation_obstruction_20261026b.md`
(MPF, 4cab933eb68a21f0ceec1ff1ccd7b6b34a850c75). Do not substitute the
full signed q/h quadrant for the selected q bands in the conclusion.

## FHP1. A prior-uniform integrable copied-horizon bound for one q

Let P be any probability prior with attached color 0<=F<=1. Let
Sigma=2a C_h, with a in a fixed positive compact interval. Given a hidden
prestate z, let its vertical displacement J_z=T_(q,z)(B_q) be centered,
independent of the copied observation noise, and satisfy
E J_z^2<=L^2 q. Odd L-Lipschitz maps have these properties. Let m be the
pre-observation posterior and psi_z(o)=2F(z)m(o)-m(o)^2, so |psi_z|<=2.
The passive first variation is

    T_q=E_z integral psi_z(o)
       [E_J G_Sigma(o-z-J_z e_v)-G_Sigma(o-z)]do.          (FHP1.1)

For each fixed covariance, center the translated Gaussian by its first
Taylor term and use the integral second-order remainder. Translation
preserves L1 norm, and

    ||partial_vv G_Sigma||_1
       <=C e_v^T Sigma^(-1)e_v.

Consequently

    ||E_J G_Sigma(.-J_z e_v)-G_Sigma||_1
       <=C E J_z^2 e_v^T Sigma^(-1)e_v
       <=C q/A_h,                                       (FHP1.2)

where A_h=(e_v^T C_h^(-1)e_v)^(-1). The first-order term vanishes
because E J_z=0. The trivial L1 bound is two. Averaging the conditional
joint state/observation estimate and using (FHP1.1) proves

    |T_q(P,F;C_h)|<=C min(1,q/A_h).                        (FHP1.3)

The bound is uniform over priors, labels and permitted maps. Stable
Schur scaling A_h law=h^(1/alpha)A_1 and E A_1^(-1)<infinity yield

    E_copy |T_q|<=C min(1,q h^(-1/alpha)).                 (FHP1.4)

In particular, integral_0^infinity E_copy|T_q|dh<=C q^alpha.
The exponent alpha<1 is essential for the large-h tail. Integrating this
last estimate against q^(-1-alpha)dq still gives a logarithmic divergence;
there is no arbitrary-prior full q/h bound here.

## FHP2. Uniform tails after normalizing one selected current band

Use MPF's scales h_n=q_n^alpha. For q=q_n k with k in [1,2] and
h=h_n u, multiplying (FHP1.4) by the current-band/h measure gives

    c_alpha du k^(-1-alpha)dk E_copy |T|
       <=C du k^(-1-alpha)dk min(1,k u^(-1/alpha)).         (FHP2.1)

Uniformly over every prior in MPF and every separation parameter r,

    integral_(0< u<epsilon) integral_(1<=k<=2)
                            E_copy|T| du k^(-1-alpha)dk <=C epsilon,

    integral_(u>R) integral_(1<=k<=2)
                            E_copy|T| du k^(-1-alpha)dk
                           <=C R^(1-1/alpha), R>=1.      (FHP2.2)

The log-amplitude average multiplies constants by a fixed finite factor.
These estimates justify passage from compact u intervals to ALL u>0
in MPF's hierarchical limit. In particular neither coarse nor fine hidden
clusters can produce an uncontrolled signed contribution in the remote
copied-horizon tails of one fixed selected q band.

## FHP3. Full-h limit and positive lower bound

For the exact latent experiment of MPF2 at normalized current k in [1,2]
and copied horizon u>0, retain the notation

    T=2 epsilon delta A(C_u,k,a)+delta^2 D(C_u,k,a).

MPF2 proves A>0 for every u,k,a and almost every copied covariance.
The full-h integral of A and the absolute full-h integral of D are finite.
One direct justification applies (FHP1.4) separately to the bounded
bilinear coefficients in the exact polynomial expansion: each is a finite
linear combination of first variations for bounded auxiliary labels and
fixed state-dependent maps. Equivalently, (FHP1.1--2) applied to u or u^2,
whose sup norms are one, bounds |A|+|D| by
C min(1,k u^(-1/alpha)) after copy averaging.

Therefore define finite constants

    a_infinity=c_alpha integral_0^infinity du
       integral_1^2 k^(-1-alpha)dk integral_(a_0)^(a_1) da/a
                                             E_copy A(C_u,k,a)>0,

    d_infinity=c_alpha integral_0^infinity du
       integral_1^2 k^(-1-alpha)dk integral_(a_0)^(a_1) da/a
                                             E_copy |D(C_u,k,a)|<infinity.

The compact-u convergence from MPF4, plus the uniform tails (FHP2.2),
now gives for each n,N

    lim_(r->0) integral_0^infinity dh integral_[q_n,2q_n] nu(dq)
                           integral da/a E_copy T_(N,r)
       =P(A_n=1) [2 epsilon delta_N a_infinity
                                     +delta_N^2 d_signed],             (FHP3.1)

where |d_signed|<=d_infinity. The notation A_n on the right is MPF's
active stopped-martingale indicator, not the Gaussian coefficient A.

Let Q_N be the union of the N pairwise disjoint current intervals
[q_n,2q_n]. Sum (FHP3.1), use P(A_n=1)>=p_* and N delta_N^2=kappa^2,
and choose r_N sufficiently small to approximate the finite sum within
one. Then the actual finite priors and genuine kernels satisfy

    integral_0^infinity dh integral_(Q_N) nu(dq)
                   integral_(a_0)^(a_1) da/a E_copy T_N
                      >=2 epsilon p_* a_infinity kappa sqrt(N)-C.     (FHP3.2)

This is a signed lower bound with NO omitted copied horizon for every
selected current band. It strengthens MPF's selected q/h rectangles.

## FHP4. Remaining signed distinction

Outside Q_N the construction uses a common additive Gaussian jump map.
Its passive first variation is nonpositive, by conditioning on the
pre-observation:

    T_q=-E [m(O+J)-m(O)]^2<=0

when J is independent of the hidden prestate. No uniform bound for the
aggregate magnitude of this omitted baseline over all q and h is supplied
here. Hence (FHP3.2) does not establish an unbounded FULL SIGNED q/h
quadrant integral. The already established failure of prior-uniform
positive-part and absolute budgets does not require that extra claim.

Actual physical-time evolution and the solution's original source/energy
remain absent from this frozen-prior construction. The unrestricted
Holder target is therefore still unresolved.
