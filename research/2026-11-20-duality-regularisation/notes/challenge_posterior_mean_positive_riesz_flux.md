# A posterior-mean gauge for the established positive Riesz matrix flux

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **PMF34**.
Status: proved auxiliary operator identity, with a full-row measurable
matrix and no change of the physical jump law. This is an alternative
explicit representation of the range already proved in PMP5, not a new
regularity theorem or a new order/dimension range.

## P1. Prior result and exact scope

The complete prior source
`research/2026-10-30-second-window/clock_exact_positive_matrix_potential.md`,
blob **acee395e411e60a62718f520ee30ed6fba4bf6bd**, already proves a
positive finite-scale matrix flux in every dimension and order, and its
full Riesz-potential limit whenever `d+sigma>2`. Its proof uses the SDK
weak dilation identity. The earlier positive Taylor proof at
`research/2026-10-30-window/root_positive_riesz_flux_representation.md`,
blob **25c02c2cf7231b903ba6a001ce7b90b949aace81**, imposed `sigma>1`;
PMP5 already removed that unnecessary restriction in dimensions at
least two. The present proof must not be reported as that extension.

Here the gauge is the inherited posterior-mean Gaussian-tilt martingale.
The needed construction and ellipticity are recorded in PMG34,
`duality_posterior_mean_bridge_global_receiving_kernel.md`, exact blob
**28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**. The full-row Palm chart
FPC34, **d05b22bd34f2d9a132ad34081ee10e68aa004e40**, and the universal
kernel identity FPK34, **f871b3e9fd1011d03dd496fe453e90452a2ca0a8**,
provide another derivation. The direct martingale proof below avoids
having to extract individual signed terms from FPK's compensated sum.

Write `a=sigma/2 in (0,1)`, and let gamma_q be the Gaussian density
with covariance qI. Choose c_a so that

    c_a int_0^infinity q^(-1-a) gamma_q(w)dq
                                      =|w|^(-d-sigma).       (P1)

Freeze a measurable even row k with `lambda<=k<=Lambda`. No derivatives
of k and no relation between departure and receiving rows are assumed.
For compact smooth phi define the centered physical generator

    L_k phi(v)=int k(w)|w|^(-d-sigma)
                [phi(v+w)-phi(v)-1_(|w|<=1)grad phi(v).w]dw. (P2)

Evenness makes the choice of centered truncation immaterial.

## P2. Positive PMG matrix kernel

Set

    h_q(xi)=P_q k(xi),
    V_q(xi)=xi+q grad log h_q(xi),
    J_q(xi)=D V_q(xi)=I+q D^2 log h_q(xi).                  (P3)

The Gaussian conditional-covariance identity gives

    l I<=J_q<=L I,  l=lambda/Lambda, L=Lambda/lambda.       (P4)

Indeed `J_q=q^(-1)Cov(W | xi)` for the probability proportional to
`k(w)gamma_q(w-xi)dw`; comparison with gamma_q bounds every directional
variance below and above. Thus V_q is a global bi-Lipschitz
diffeomorphism. Evenness gives V_q(0)=0, so

    l|xi|<=|V_q(xi)|<=L|xi|.                             (P5)

Define the positive scalar kernel

    R_a(q,xi)=int_0^infinity(q+ell)^(-1-a)gamma_ell(xi)dell.
                                                               (P6)

For w!=0 put xi_q(w)=V_q^(-1)(w) and

    P_k(q,w)=R_a(q,xi_q(w)) h_q(xi_q(w))
                  J_q(xi_q(w))^2/det J_q(xi_q(w)).       (P7)

This is a symmetric positive matrix. There are structural constants
0<c<C<infinity such that

    c R_a(q,w)I<=P_k(q,w)<=C R_a(q,w)I.                  (P8)

For completeness, changing ell to c_0^2 ell shows

    R_a(q,c_0 w)=c_0^(2-d)
         int_0^infinity(q+c_0^2 ell)^(-1-a)gamma_ell(w)dell.

For c_0>=1 its ratio to R_a(q,w) lies between
`c_0^(-d-2a)` and `c_0^(2-d)`. The analogous bounds hold for c_0<=1.
Apply this with (P5), radial monotonicity, lambda<=h_q<=Lambda and
the determinant bounds in (P4). This proves (P8) for every q>0
and almost every w, with constants independent of the row.

## P3. Direct exact generator factorization

At each fixed theta>0, tilt a physical Brownian path of duration theta
by k at its endpoint. Its endpoint density is
`k(w)gamma_theta(w)/m(theta)`, where m(theta)=P_theta k(0).
At elapsed variance ell and remaining q=theta-ell, its raw coordinate
xi has density `gamma_ell(xi)h_q(xi)/m(theta)`. The conditional endpoint
mean is V_q(xi), starts at zero and has quadratic-variation matrix
`J_q(xi)^2 dell`. Itô's formula therefore gives exactly

    int k(w)gamma_theta(w)[phi(v+w)-phi(v)]dw
      =(1/2)int_0^theta dell int gamma_ell(xi)h_(theta-ell)(xi)
             J_(theta-ell)(xi)^2:D^2phi(v+V_(theta-ell)(xi))dxi.
                                                               (P9)

The identity is valid for bounded measurable k. The bridge is smooth
before its endpoint, its bracket is uniformly bounded, and martingale
convergence supplies the genuine endpoint. No Markov assumption on a
larger physical kinetic law is used.

Multiply by c_a theta^(-1-a), integrate theta, and change variables
to (q,ell). Changing xi to w=V_q(xi) yields formally

    L_k phi(v)=(c_a/2)int_0^infinity dq
                         int P_k(q,w):D^2phi(v+w)dw.    (P10)

The next paragraph proves the needed absolute Fubini, so (P10) is not
an unverified exchange of two conditionally convergent expressions.

Suppose d+sigma>2. Tonelli and the elementary Gaussian integral give

    int_0^infinity R_a(q,w)dq
      =(1/a)int_0^infinity ell^(-a)gamma_ell(w)dell
      =C_R |w|^(2-d-sigma),

    C_R=2^(a-1)Gamma(a+d/2-1)/(a pi^(d/2)).             (P11)

The condition d+sigma>2 is exactly the convergence condition at
ell=infinity. Since sigma<2, this spatial kernel is locally integrable.
For each fixed v and compact smooth phi, (P8)--(P11) imply

    int dq int ||P_k(q,w)|| |D^2phi(v+w)|dw<infinity.    (P12)

One may first integrate (P9) over compact theta bands and then pass to
the full range using (P12). The physical endpoint side converges to
(P2) by the even second-difference bound at small increments and the
finite stable tail at large increments. This proves (P10).

Define

    N_k(w)=c_a int_0^infinity P_k(q,w)dq.               (P13)

Then the exact no-remainder identity and matrix bounds are

    L_k phi(v)=(1/2)int N_k(w):D^2phi(v+w)dw,
    c_*|w|^(2-d-sigma)I<=N_k(w)<=C_*|w|^(2-d-sigma)I.  (P14)

For a constant row k=a_0, V_q(xi)=xi and J_q=I. Thus
`N_k=a_0 c_a C_R |w|^(2-d-sigma) I`, checking the scalar stable
normalization and both factors 1/2. This gauge need not equal PMP's
SDK matrix pointwise; both have the same double divergence and the
same uniform Riesz comparison.

## P4. Actual forward measures and the surviving obstruction

The construction is measurable in an arbitrary measurable family of
frozen rows. Gaussian convolution gives joint measurability, while
the unique uniformly bi-Lipschitz inverse is jointly measurable.
For a finite actual population mu with its own history-dependent row,
define the receiving-velocity matrix flux by

    F(v)=int N_(k_z)(v-v_0)mu(dz),
    g(v)=int |v-v_0|^(2-d-sigma)mu(dz).                 (P15)

These are locally finite receiving-velocity measures, with no spatial
density assumption. The Riesz kernel is locally integrable and bounded
away from its origin; finiteness of mu suffices on compact receivers.
Disintegration gives F=A g with structural positive bounds on A.
The exact forward equation is

    (partial_t+v.grad_x)mu=(1/2)div_v div_v(A g)
                                      +the original retained source. (P16)

The time and transport derivatives still act on mu; the positive
matrix acts on its Riesz potential g. This is the same substantive
obstruction explicitly retained in PMP4--6. Applying a local kinetic
Aleksandrov or Harnack theorem to g would require deriving its own
transport equation and paying its full mixed commutator. Neither
(P14) nor positivity alone does that.

## P5. A dimension-lift observation, not a finite one-dimensional flux

The divergence of (P11) when d=1 and sigma<=1 is real. It does not
create a finite positive one-dimensional full matrix potential.
At the TARGET level only, a theorem established in d=2 for the full
permitted class would imply its d=1 instance by a direct lift.

Let k_1(t,x_1,v_1;w_1) be a one-dimensional multiplier and put

    C_sigma=int_R(1+r^2)^(-(2+sigma)/2)dr,
    k_2(t,(x_1,x_2),(v_1,v_2);(w_1,w_2))
                   =C_sigma^(-1) k_1(t,x_1,v_1;w_1),
    f_2(t,x_1,x_2,v_1,v_2)=f_1(t,x_1,v_1),
    h_2(t,x_1,x_2,v_1,v_2)=h_1(t,x_1,v_1).            (P17)

On the two-dimensional target cylinder, |x_1|<1 and |v_1|<1, so all
values and the original equation are available. Full increment
evenness of k_2 follows from that of k_1. Integrating w_2 gives

    int_R |(w_1,w_2)|^(-2-sigma)dw_2
                          =C_sigma |w_1|^(-1-sigma). (P18)

Using centered second differences justifies this reduction absolutely
at a classical point; the full stable receiving tails are retained.
Consequently f_2 satisfies exactly the lifted equation, with ellipticity
tuple (2,sigma/2,lambda/C_sigma,Lambda/C_sigma). Its global velocity
bound and source bound do not increase. Restricting a d=2 Euclidean
interior Hölder estimate to x_2=v_2=0 proves the desired d=1 estimate,
with only the permitted one-dimensional tuple dependence.

This is a conditional reduction between target dimensions. It does
not prove the d=2 estimate and does not repair the fractional-mass
transport issue in (P16).
