# A logarithmic Fourier norm controls the full passive budget for a uniform prior

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: complete auxiliary theorem, author checked; independent review
requested. The spatial prior is exactly uniform on a torus and the
initial velocity is constant. These are additional hypotheses on this
frozen experiment, not conclusions about an actual evolving kinetic law.

The full ABSOLUTE current-size/horizon budget below improves the
HCB Holder-exponent cost from inverse exponent to inverse square root
of the exponent in this restricted prior class. Its proof does not use
the false generic-prior insertion-power estimate ruled out by PIP.

Inputs read: HCB, `holder_colored_full_passive_budget_20261027a.md`
(`bc174b5a3033ba93eb9518e4b328b75780dd1621`); PIP,
`positive_current_insertion_power_obstruction_20261027a.md`
(`d189e93d21461f26ee411571a3111332b990d4ec`); and SCM,
`stable_kinetic_covariance_inverse_moments_20261026b.md`
(`7f24f574abc657cc00cd179d038bf82a651df40f`).
All Fourier and posterior estimates used here are proved below.

## UPL1. Statement, including the full directional clock

Fix d>=1, 0<sigma<2, alpha=sigma/2, and nu(dq)=c_alpha
q^(-1-alpha)dq. Use the full all-dimensional copied covariance C_h
of SCM, independent of the hidden prior and current mark. Fix
0<a_0<a_1<infinity. The hidden spatial state Y is Haar-uniform on
T^d=(R/(2pi Z))^d, its velocity is zero, and its attached color is
a deterministic function F(Y) with 0<=F<=1.

For each y, direction theta and current size q, let the current jump
be theta T_(q,y,theta)(B_q), with B_q a centered scalar Gaussian of
variance q. The maps are jointly measurable, odd, increasing, and
bi-Lipschitz, with fixed bounds

    0<ell<=T'_(q,y,theta)<=L<infinity  almost everywhere.

The canonical directional tail maps of every increment-even uniformly
stable-comparable kernel have these bounds. The estimate also permits
q dependence of the maps. No continuity in y is assumed.

Add the independent observation Gaussian of covariance 2a C_h, wrapping
only its spatial coordinates modulo 2pi. For the original pre-posterior
m, define the current first variation by the bounded expectation formula

    T_(q,theta)=E[2F(Y)(m(O_post)-m(O))
                              -(m(O_post)^2-m(O)^2)].

Normalize Haar measure to total mass one, and write

    V=integral |F-mean(F)|^2,
    L_log(F)=sum_(n in Z^d, n!=0)
                         log(2+|n|^2)|F_hat(n)|^2.

Then the ENTIRE absolute quadrant satisfies

    E_copy integral_(h>0) dh integral_(q>0) nu(dq)
          integral_(S^(d-1)) dtheta/2 integral_(a_0)^(a_1) da/a
                              |T_(q,theta)|
             <= C [V+sqrt(V L_log(F))].                 (UPL1.1)

The right side can be infinite, in which case the statement is still
valid. C depends only on d,sigma,clock normalization,ell,L,a_0,a_1.
Every finite right side proves full absolute integrability. In particular
it controls the signed current and its positive part without deleting
any current sizes, copied horizons, or negative charges.

If F is spatially C^beta with seminorm H, 0<beta<=1, then

    budget <= C V [1+sqrt((1+log_+(H/sqrt(V)))/beta)].       (UPL1.2)

For V=0 both sides are zero, and the expression involving H/sqrt(V)
is not used. The logarithmic bound is often the more useful statement.
For a kinetic color exponent eta, the spatial exponent is
beta=eta/(1+sigma), so the corresponding cost is O(eta^(-1/2)) when
the amplitude and seminorm are fixed.

## UPL2. Uniform spatial observation density removes a likelihood weight

First fix one positive covariance C in block form. Put

    B=C_xx-C_xv C_vv^(-1) C_vx,
    M=-C_xv C_vv^(-1),
    A=C_vv-C_vx C_xx^(-1) C_xv.

All three relevant covariance matrices are positive. For observation
covariance 2a C, the statistic S=O_x+M O_v modulo the torus has noise
covariance 2aB, independent of the velocity-observation noise. Its
spatial density is exactly one. Consequently

    m(O)=P_(aB) F(S),

where P_G is the torus Gaussian heat operator with Fourier multiplier
exp(-n^T G n). This identity follows directly by conditioning the
Gaussian and using Haar invariance; there is no density-ratio estimate.
The integrated pre-posterior variance is

    E_B=V-||P_(aB)(F-mean(F))||_2^2.                       (UPL2.1)

At a fixed current q,theta, the scalar jump at state y has an even
density r_y(j). The bi-Lipschitz change of variables gives

    0<=r_y(j)<=g_q(j):=(ell sqrt(2pi q))^(-1)
                                      exp(-j^2/(2L^2 q)). (UPL2.2)

The envelope g_q need not have integral one. Its constants are fixed.
For the posterior on y given S=s define

    a_j(s)=P_(aB)(r_.(j))(s),
    c_j(s)=P_(aB)(F r_.(j))(s)-m(s)a_j(s).

Both are even in j, a_j<=g_q, and conditional Cauchy--Schwarz yields

    ||c_j||_2<=g_q(j) sqrt(E_B).                          (UPL2.3)

Write Delta_z m(s)=m(s+z)-m(s) and
delta_z^2 m(s)=m(s+z)+m(s-z)-2m(s). The exact quadratic identity gives

    T_(q,theta)
       =-integral ds dj a_j(s)|Delta_(M theta j)m(s)|^2
         +integral ds dj c_j(s) delta_(M theta j)^2 m(s). (UPL2.4)

Indeed the original cross term is 2 c_j Delta_(M theta j)m;
evenness changes it to the displayed centered second difference.
Thus no nonintegrable small-jump first difference has been introduced.

Define, for a periodic g,

    D_M(g)=integral_(R^d) ||Delta_(M w)g||_2^2
                                             |w|^(-d-sigma) dw,
    Phi_M(g)=integral_(R^d) ||delta_(M w)^2 g||_2
                                             |w|^(-d-sigma) dw.

Integrating (UPL2.2) in q gives a constant times |j|^(-1-sigma).
Polar coordinates in theta then give, with ALL q retained,

    integral nu(dq) dtheta/2 |T_(q,theta)|
          <=C [D_M(P_(aB)F)+sqrt(E_B) Phi_M(P_(aB)F)].     (UPL2.5)

This step bounds the absolute value separately for each current channel,
before integration. It is stronger than representation invariance of
the sum of signed currents. The density envelope is the point where the
uniform-prior hypothesis is used together with the canonical map bounds.

## UPL3. Kinetic scaling reduces all horizons to a heat square function

Let C denote the unit-horizon copied covariance. SCM scaling gives,
in distribution,

    B_h=h^(2gamma) B,       M_h=h M,       gamma=1+1/sigma.

Only a marginal identity in law is required, since the integrand of
the desired absolute budget is nonnegative. No pathwise rescaling of
one unchanged copied clock is assumed.

Set G=aB, u=h^(2gamma),

    E_G(u)=V-||P_(uG)(F-mean(F))||_2^2,
    kappa=||G^(-1/2)M||,
    b_0=lambda_min(G),        b_1=||G||.

Rescaling w in the stable integrals gives D_(hM)=h^sigma D_M and
Phi_(hM)=h^sigma Phi_M. Also

    h^sigma dh=(1/(2gamma)) u^(sigma/2-1)du.              (UPL3.1)

For fixed C,a it therefore suffices to estimate

    integral_0^infinity u^(sigma/2-1)
       [D_M(P_(uG)F)+sqrt(E_G(u)) Phi_M(P_(uG)F)]du.

The first term is elementary by Parseval. With
r_n=(n^T G n)^(1/2), one has |M^T n|<=kappa r_n, so

    integral_0^infinity u^(sigma/2-1)D_M(P_(uG)F)du
        =C_sigma sum_(n!=0) |M^T n|^sigma r_n^(-sigma)
                                                    |F_hat(n)|^2
        <=C_sigma kappa^sigma V.                        (UPL3.2)

## UPL4. The elementary dyadic square-function estimate

Decompose F-mean(F) into orthogonal Fourier blocks F_j consisting of
frequencies 2^j<=r_n<2^(j+1), j in Z. For one block,

    ||delta_(M w)^2 P_(uG)F_j||_2
      <=C min(kappa^2 2^(2j)|w|^2,1)
                                exp(-c u 2^(2j))||F_j||_2.

Integrating in w gives

    Phi_M(P_(uG)F)
      <=C kappa^sigma sum_j 2^(sigma j)
                               exp(-c u 2^(2j))||F_j||_2. (UPL4.1)

First use finite Fourier sums. The square of the right side, integrated
against u^(sigma-1)du, has (j,k) coefficient bounded by

    C [2^(j+k)/(2^(2j)+2^(2k))]^sigma
                                      <=C 2^(-sigma|j-k|).

The discrete convolution kernel is summable, so its quadratic form is
bounded by C sum_j ||F_j||_2^2=C V. The same conclusion holds with
the additional factor b_0 u: every occupied Fourier block has
2^(2j)>=b_0/4, because all nonzero torus frequencies have |n|>=1.
The extra Gamma integral is therefore bounded by the same summable
kernel. Passing from finite Fourier sums by the displayed dominating
series and Fatou gives

    integral_0^infinity (1+b_0 u)u^(sigma-1)
                              Phi_M(P_(uG)F)^2du
                            <=C kappa^(2sigma) V.         (UPL4.2)

If kappa=0 the currents vanish and no division by it is needed.
Cauchy--Schwarz now bounds the covariance part of (UPL3.1) by

    C kappa^sigma sqrt(V J_G),
    J_G=integral_0^infinity E_G(u)/[u(1+b_0 u)]du.         (UPL4.3)

This is a square-function estimate across copied horizons. It is not a
pointwise bound by a power of one covariance-insertion loss.

## UPL5. Logarithmic color regularity and the Holder corollary

Parseval and Tonelli give

    J_G=sum_(n!=0)|F_hat(n)|^2
          integral_0^infinity (1-exp(-2u r_n^2))
                                             /[u(1+b_0u)]du.

For z>=1, splitting the scalar integral at 1/z and one gives

    integral_0^infinity (1-exp(-2z s))/[s(1+s)]ds
                                                    <=C(1+log z).

Here r_n^2/b_0>=1 and r_n^2/b_0<= (b_1/b_0)|n|^2. Consequently

    J_G<=C [L_log(F)+V log(b_1/b_0)].                    (UPL5.1)

For completeness, the Holder version can also be proved without
estimating individual Fourier coefficients. The heat-energy identity
and the Gaussian increment formula imply

    E_G(u)<=min(V,C_d H^2 (u b_1)^beta),                 (UPL5.2)

with C_d uniform for 0<beta<=1. Indeed E_G(u) is one half the
Haar-average squared difference of F across a Gaussian displacement of
covariance 4uG. The torus distance is at most the Euclidean displacement.
Integrate the minimum after setting s=b_0u. On (0,1),

    integral_0^1 min(1,A s^beta) ds/s
                              <=(1+log_+ A)/beta.

The integral on (1,infinity) is bounded by a constant. It follows that

    J_G<=C V [(1+log_+(H/sqrt(V)))/beta
                                            +log(b_1/b_0)].            (UPL5.3)

The harmless constant in (UPL5.2) has been absorbed into C/beta.
Combining (UPL3.2), (UPL4.3), and either (UPL5.1) or (UPL5.3)
proves the claimed bound for fixed copied C,a, with the remaining
covariance factors explicit.

## UPL6. Copied covariance averaging uses no positive critical moment

The block inverse identity is

    M^T B^(-1)M=A^(-1)-C_vv^(-1)<=A^(-1).

In particular

    kappa^sigma<=a^(-sigma/2)||C^(-1)||^(sigma/2),
    log(b_1/b_0)
       <=log(1+||C||)+log(1+||C^(-1)||).

SCM gives every positive moment of ||C^(-1)||. Its stable trace tail
also gives E||C||^epsilon<infinity for every 0<epsilon<sigma/2,
and hence all finite powers of log(1+||C||). Cauchy--Schwarz therefore
shows

    E_copy[kappa^sigma(1+sqrt(log(b_1/b_0)))]<infinity,

uniformly for a in the fixed positive amplitude interval. No first
moment of the stable trace or independence of the covariance factors
has been used. Averaging the fixed-C bounds proves (UPL1.1)--(UPL1.2).

All exchanges involving absolute values follow from Tonelli or from
finite Fourier/current/horizon truncations and the nonnegative bounds
above. The final estimate proves absolute convergence whenever its
right side is finite, so the signed integral is then unambiguous.

## UPL7. Exact scope relative to the obstruction and actual evolution

The estimate is compatible with the periodic PMS obstruction: its
increasing spatial scale complexity makes L_log(F) grow. The bound
quantifies that cost instead of bounding it by the color amplitude alone.
It also does not contradict the finite-atomic CFS/BFP constructions,
whose spatial priors are not Haar-uniform.

The crucial property is an exactly constant spatial observation density.
For an arbitrary prior, the shifted posterior is tested against a
different observation density and the same unweighted heat square
function is unavailable. PIP's rare-prior positive example is an explicit
warning against dropping that weight. Neither Fourier orthogonality
under Haar measure nor the prior identity is valid under a general
coefficient-dependent actual occupation law.

No actual-evolution interface preserving this uniform prior, and no
replacement inequality with controlled evolving weights, is established
here. The theorem is a restricted positive benchmark for the full
signed/absolute passive-current mechanism. The unrestricted kinetic
Holder target remains unresolved.
