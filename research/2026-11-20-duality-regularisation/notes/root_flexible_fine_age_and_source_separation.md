# A flexible fine-age diagonal leaves a much larger admissible age bulk

Date: 20 November 2026. Author: `/root`.
Identifier: **FFD34**.
Status: native fine-face estimate, compatible joint parameters, and
explicit source-versus-potential scale separation. Independent audit
requested. The residual signed matrix history remains open.

## 1. Inputs, carriers, and why another fine estimate is useful

Use the literal ZBU32 heights and original ODP/ZDH law, and GAP34's
GLOBAL pair inequality, exact **1d0b18639888913d2b5d41dc89ba2df8a4af8664**:

    H_0(t,z)+H_1(t,z')
       >=G_alpha(d0(z,z')),
    G_alpha(r)=[2exp(-c0 alpha)-1-r^alpha]_+/alpha,
    d0(z,z')=(|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8). (FFD1)

The root reread its complete geometric proof and the relevant exact
ZBU/SDH inputs. Retain the original immutable initial cohort I and
its passive live measures nu_i(t). The common physical carrier is
mu_t=nu_0(t)+nu_1(t), of mass at most one. The original own-height
budget is

    E[H_I(t,Z_t); live]<=A_T+o_j(1),  0<=t<=T,       (FFD2)

with a fixed structural A_T (one may use A T in the exact native
limit). True exits are kept as the original finite-cap exit errors,
and the classical index j is sent to infinity FIRST at all fixed
parameters. No endpoint is resampled or replaced.

The observer in inverse-forecast phase coordinates is the same
independent Gaussian with heat matrix b Gamma_r built from the future
exogenous residual clock on (t,t+r]. At a fixed physical time its
future clock is independent of the incoming physical law; the same
argument also applies when past clocks are retained and then averaged.
Write H_r(nu_0,nu_1) for the averaged Hellinger affinity after this
observation. All claims below concern this actual physical fine face,
not an operational interior population.

The direct inverse-power pair bound in SDH used an exponentially tiny
age in 1/alpha. The own-height budget gives a different fine estimate.
It permits a much larger age exponent and hence a larger legal
intrinsic-potential amplitude, while retaining the same coarse face.

## 2. Low own-height cores have a quantitative phase separation

Let m>=max(1,c0), alpha m<=1/16, and set

    rho_m=exp(-8m).

Using exp(-8alpha m)<=1-8alpha m+32alpha^2 m^2 and
exp(-c0 alpha)>=1-c0 alpha gives

    G_alpha(rho_m)>=8m-2c0-32alpha m^2>=4m.         (FFD3)

Thus the two SAME-TIME sets

    C_i(t,m)={z:H_i(t,z)<=m}

are separated by d0-distance strictly greater than rho_m: a point
from each set at smaller distance would contradict FFD1 and 2m<4m.
There is no physical-velocity restriction and no exterior correction
is omitted. FFD2 gives the passive bad-core mass bound

    sum_i nu_i(t)(C_i(t,m)^c)<=A_T/m+o_j(1).        (FFD4)

The metric d0 satisfies the triangle inequality: the spatial power
1/(1+sigma) is subadditive and the outer l8 norm obeys Minkowski.
Consequently adding noises of d0-size at most rho_m/4 to the two good
cores leaves their output supports disjoint.

For two finite measures of total combined mass at most one, if their
output densities can each be written as a good part with disjoint
supports plus bad parts of total mass e_bad, then

    H(output_0,output_1)<=C sqrt(e_bad).             (FFD5)

This follows by expanding the square root into the three terms having
at least one bad factor and applying Cauchy--Schwarz. It does not
require a density of either original physical measure.

## 3. The true fine observer has a uniform logarithmic estimate

For N=(N_x,N_v) with conditional covariance 2b Gamma_r, the ordinary
stable-mixture tail bounds, averaged over the original future clock,
are

    P(|N_v|>c rho)<=C b^a r rho^(-sigma),
    P(|N_x|>(c rho)^(1+sigma))
          <=C b^a r^(1+sigma) rho^(-sigma(1+sigma)),
    a=sigma/2.                                      (FFD6)

They follow from the stable clock Laplace exponent and Gaussian
subordination: the velocity mixture has scale r^(1/sigma), and
int_0^r u^2 dS_u has stable scale r^((1+sigma)/a).
Only the stated tail inequalities, already used in SDH, are needed.
The fixed constants c make these two events cover d0(N)>rho/4.

Combine FFD4--6, condition first on the permitted future clock, and
then use concavity of the square root when averaging it. For a fixed

    B>8sigma+2,       r_m=exp(-B m),                 (FFD7)

one obtains, uniformly in t and then in the original j-first limit,

    H_(r_m)(nu_0,nu_1)<=C_T m^(-1/2)+C exp(-c_B m). (FFD8)

The first term is the actual low-height-core complement. This is a
uniform estimate for the original passive cohorts even though neither
is asserted to have a phase density. It is stronger for the present
parameter purpose than using the inverse-power pair bound alone.

## 4. Transfer to the capped power-feature physical populations

Let the feature cap be M>=C/alpha and let

    g_i=(1+tau rho_M(H_i))^(-p),
    rho_M(h)=Mh/(M+h),       0<p<=1,
    eta_i=g_i mu_t.

The sum of the two distances to the passive cohorts obeys

    sum_i ||eta_i-nu_i||_TV
          <=C_T[p+alpha^p+alpha]+o_j(1).             (FFD9)

Here TV denotes the total variation norm of a signed measure. For the
own feature, `1-(1+x)^(-p)<=p log(1+x)` and Jensen, followed by FFD2,
give `E(1-g_I)<=p log(1+tau A_T)+o_j(1)`. For the opposite feature,
use the same-state sum floor S_alpha comparable to 1/alpha. On
H_I<=S_alpha/2 the other height is at least S_alpha/2 and its capped
feature is at most C alpha^p. The complementary probability is O(alpha)
by FFD2. This proves FFD9 on the TRUE common physical carrier.

Every common observation contracts total variation. The elementary
inequality `(sqrt a-sqrt b)^2<=|a-b|`, followed by Cauchy--Schwarz,
therefore transfers FFD8 to the actual power-feature fine face:

    E_power(t,r_m)
       <=C_T[m^(-1/2)+sqrt p+alpha^(p/2)+sqrt alpha]
                                     +C exp(-c_B m)+o_j(1). (FFD10)

No operational conditional mean has been substituted for this physical
face. In particular, the alpha^p term in FFD9 is a FINE-FACE error;
VSB's cancellation of that floor from the source budget does not
remove it here.

## 5. A legal diagonal with age exponent much larger than p

Put

    L=log(1/alpha),       m_alpha=log L,
    M_alpha=alpha^(-K),   K>1,
    p_alpha=c_p log L/L,  c_p>0,
    epsilon_fine,alpha=exp(-B m_alpha)=L^(-B),
    delta_alpha=c_w log(m_alpha)/m_alpha,            (FFD11)

where B satisfies FFD7 and c_w B<1/4. All declarations are for alpha
sufficiently small that m_alpha>=max(1,c0), alpha m_alpha<=1/16,
and 0<delta_alpha<1. Use the actual age weight

    w_alpha(r)=(R/r)^delta_alpha.

At the fine face,

    w_alpha(epsilon_fine)
       =m_alpha^(c_w B+o(1)).                       (FFD12)

The m_alpha^(-1/2) term in FFD10 consequently still tends to zero.
All other terms do also: sqrt p is of order sqrt(log L/L),
alpha^(p/2)=L^(-c_p/2), and the noise tail is exponentially small
in m_alpha. Hence

    w_alpha(epsilon_fine) int_0^T psi(t)
                              E_power(t,epsilon_fine)dt ->0. (FFD13)

The same conclusion holds for passive cohorts, without the feature
comparison terms. The coarse weight remains exactly one. Also
`int_epsilon^R w_alpha(r)dr<=R/(1-delta_alpha)` and delta_alpha->0.
Thus the previously proved coarse own-height lower bound and the
physical initial/terminal/exit bookkeeping remain valid. At fixed R,
choose its physical terminal discount exactly as in the existing
rectangle, and take j FIRST at each finite alpha and positive age.

The CTA coefficient remains nondegenerate because
`p_alpha^2 log(1+tau M_alpha)->0`, while `p_alpha L->infinity`.
The CWT age integration gives the same favorable bulk

    delta_alpha int psi w_alpha E_base dt dr/r.     (FFD14)

Only its permitted numerical diagonal has changed. In particular the
terminal residual region can be chosen using
`vartheta_alpha^(1-a)<=delta_alpha/(4C_*)`, just as in CWT.

## 6. The useful source-versus-potential separation, and its limit

The new exponent satisfies

    p_alpha/delta_alpha^N ->0

for EVERY fixed finite N. More generally VSB34 v2, exact
**462a7f83638590d849d77dd1b12a590759237a51**, proves that the complete
matched original scalar birth is O(p_alpha), with the harmless
additional term O(p_alpha alpha^(p_alpha+1)). Therefore for any fixed
C_*,N<infinity, if c_p C_* K<1 then

    delta_alpha^(-N) U_alpha^(C_*p_alpha)
                    [total matched original birth] ->0,
    U_alpha=1+tau M_alpha.                           (FFD15)

Indeed its leading bound is a fixed power of log L times
`L^(c_p C_*K-1)`, with additional logarithms; the exact initial-floor
remainder has a further factor alpha. Thus finite inverse powers of an
intrinsic-potential amplitude comparable to delta_alpha can be afforded
on an ALREADY MATCHED native height source. No claim is made for a
source multiplied by an unproved clock weight.

For example an EBI/ICT added critical base debit of size
`C epsilon_pot int psi w E_base/r` can use a fixed small part of FFD14
by choosing epsilon_pot=c_pot delta_alpha. Its associated common-Gaussian
action debit is then small as well. Unlike the earlier exponentially
fine diagonal, this choice leaves p_alpha much smaller than every fixed
power of epsilon_pot. Positive intrinsic and scalar-coefficient reserves
still carry their genuine epsilon_pot factors.

FFD15 does NOT assert that the actual signed matrix work has acquired
such a factor. A coefficient term independent of the native height
source is not paid merely by choosing this diagonal. The remaining
operational/source comparisons must be proved with their exact tests,
mark rates and positive allocations. This note provides a larger legal
parameter range and a rigorously vanishing physical fine face, not the
missing strict residual-history inequality or the target theorem.
