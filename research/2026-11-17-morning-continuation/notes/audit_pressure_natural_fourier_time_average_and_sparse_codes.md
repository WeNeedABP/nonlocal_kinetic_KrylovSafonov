# Natural-law Fourier time averaging and a sparse spatial code obstruction

Date: 2026-11-17 UTC. Author: /root/audit_pressure.
Identifier: **NFT27**, version 1.
Status: complete auxiliary candidate; independent audit requested.

AFH already proves a time-averaged single-spatial-frequency gain for
every actual predictable ORIGINAL even row. This note extends that
gain through the exact NML natural ground change, rather than using
positive domination as if it preserved Fourier cancellation. The
extension retains bounded Feynman--Kac potentials, terminal velocity
weights, the original product birth, and arbitrary observation of the
original position coordinates. A sparse-frequency consequence rules
out a specified time-routed spatial Riesz-code architecture. No common
spatial frequency-block bound or general colored-overlap theorem is
obtained.

## 1. An original-row weighted theorem

Let (X_t,V_t), 0<=t<=H, be an existing full D-dimensional kinetic law
with X'=V and original predictable increment-even jump row q_t(w)
between fixed positive lambda and Lambda against
nu_D(dw)=|w|^(-D-sigma)dw, 0<sigma<2. There is no continuous velocity
martingale and no symmetric-truncation drift. The initial law and
its immutable initial label A may be arbitrary, with |A|<=1.

Let c_t be any real predictable process with |c_t|<=C_c, and set

    W_t=exp(-int_0^t c_s ds).

Let G be a terminal velocity function whose Fourier transform obeys

    ||G||_(A_sigma)
      =(2pi)^(-D) int_(R^D) (1+|eta|^sigma)|Ghat(eta)|deta <infinity.
                                                               (NFT1)

Use the Fourier inversion convention
G(v)=(2pi)^(-D)int Ghat(eta)exp(-i eta.v)deta; changing the sign of
Ghat has no effect on NFT1. Fix 0<t0<H. Let beta0>0 be an available
uniform scalar velocity small-ball exponent from PTC, or from the
scalar form of TPD26, and fix

    0<beta<min(beta0,1),       gamma=beta/(1+sigma).

Then, for every xi in R^D with N=|xi|>=1,

    || E[A W_T G(V_T)exp(-i xi.X_T)] ||_(L2(t0,H))
        <= C ||G||_(A_sigma) N^(-gamma/2).             (NFT2)

The constant is uniform in the actual law, initial law, initial label,
and bounded predictable c. It depends on the displayed structural
parameters, H,t0,beta,C_c. No phase density, moment, Markov property,
or conditional density is assumed. The row and its actual law remain
fixed as the observation horizon T varies.

## 2. Shifted terminal-frequency Duhamel identity

Fix a positive structural reference amplitude kappa and write

    psi(z)=int [1-cos(z.w)]nu_D(dw)=c_(D,sigma)|z|^sigma,
    D_h(xi,eta)=kappa int_0^h psi(eta+r xi)dr.

There is a structural c1>0 such that, for h>0,

    D_h(xi,eta)>=c1[h|eta|^sigma+h^(1+sigma)|xi|^sigma]. (NFT3)

To check this, rescale r=hu and divide by h^(1+sigma)N^sigma.
The ratio of int_0^1 |a+u e|^sigma du to 1+|a|^sigma, |e|=1,
has a positive lower bound: on |a|>=2 use |a+u e|>=|a|/2,
and on the remaining compact set the integral cannot vanish. This
also covers terminal frequencies opposed to the transport direction;
no false pointwise lower bound on |eta+h xi| is used.

For h=T-s apply the actual jump formula to

    W_s exp[-D_h(xi,eta)]
       exp[-i xi.X_s-i(eta+h xi).V_s].

The physical transport cancels in the phase. Evenness of q removes
the imaginary jump integral. Since A is already measurable at the
initial time, multiplication by A is legitimate. One obtains

    F(T;xi,eta):=E[A W_T exp(-i xi.X_T-i eta.V_T)]
      = exp[-D_T] E[A exp(-i xi.X_0-i(eta+T xi).V_0)]
        +int_0^T exp[-D_(T-s)] int nu_D(dw)
             [cos((eta+(T-s)xi).w)-1]
             E[A W_s(q_s(w)-kappa)
                 exp(-i xi.X_s-i(eta+(T-s)xi).V_s)]ds
        -int_0^T exp[-D_(T-s)]
             E[A W_s c_s
                 exp(-i xi.X_s-i(eta+(T-s)xi).V_s)]ds. (NFT4)

Here every D uses the same xi,eta. This is an identity for the full
actual row. Finite-annulus and path-localized jump formulas pass to
NFT4 by the bounds W<=exp(C_c H), |exp(i phase)|=1, and
int |cos(z.w)-1|nu_D(dw)=psi(z). The bounded c term is ordinary
Lebesgue integration. No velocity first moment is needed.

## 3. The actual coefficient measure and the age sum

Write xi=N e. For s>=t0/2 and each physical mark w define the complex
measure on R

    m_(s,w,xi,eta)(du)
      =E[A W_s(q_s(w)-kappa)exp(-i xi.X_s-i eta.V_s)
                                        1_(e.V_s in du)].       (NFT5)

Its total variation is bounded by a structural constant times the
ACTUAL scalar velocity marginal. PTC/TPD and layer cake therefore give

    I_beta(|m|)=int int |u-u'|^(-beta)|m|(du)|m|(du')<=C_(t0).
                                                               (NFT6)

The terminal modulation exp(-i eta.V_s) changes no total variation.
It is retained inside the complex measure; it is not removed by an
unjustified invariance of a weighted Fourier norm. The same estimate
holds for the measure with q_s(w)-kappa replaced by c_s.

The one-dimensional Riesz Fourier identity, bounded by the absolute
energy in NFT6, implies for every b>0

    int_b^(2b) |mhat(Nh)|^2 dh <= C N^(-beta)b^(1-beta). (NFT7)

For the contribution in NFT4 with s>=t0/2 and b<=T-s<=2b,
Cauchy--Schwarz in h=T-s, followed by (T,h)->(s,h), uses NFT7 on
the fixed coefficient measure at physical time s. Minkowski in the
FULL mark integral and NFT3 give

    ||R_b(.;xi,eta)||_2
      <=C N^(-beta/2)b^(1-beta/2)
          [|eta|^sigma+(Nb)^sigma]
          exp[-c1 N^sigma b^(1+sigma)].               (NFT8)

The exact mark estimate is

    int sup_(b<=h<=2b)|cos((eta+h xi).w)-1|nu_D(dw)
       <=C (|eta|+Nb)^sigma
       <=C[|eta|^sigma+(Nb)^sigma].

Taking the supremum in the mark factor has not changed the coefficient
measure with s,w fixed. The c-source contributes the same bound with
the bracket in NFT8 replaced by C_c.

Put b_N=N^(-sigma/(1+sigma)) and sum dyadic b=2^k b_N over k in Z.
The (Nb)^sigma term gives C N^(-gamma/2), exactly as in AFH.
The |eta|^sigma and potential terms give the stronger power

    C(1+|eta|^sigma)N^(-(beta+2sigma)/(2(1+sigma))).     (NFT9)

The dyadic sums converge at zero because both
sigma+1-beta/2 and 1-beta/2 are positive, and converge at infinity
by the exponential in NFT8. Extending the nonnegative squared
source-time domain to the buffered strip is legal only after taking
the square, as in AFH.

For s<t0/2 and T>=t0, the age is at least t0/2. Total variation,
the full stable mark integral, and the TWO terms in NFT3 give an
exponentially small contribution C exp(-c N^sigma), uniformly in eta:
the factors |eta|^sigma and N^sigma are absorbed by their exponential
decay. The initial term has the same bound. Consequently

    ||F(.;xi,eta)||_2
       <=C(1+|eta|^sigma)N^(-gamma/2).                (NFT10)

Fourier inversion of G and Minkowski prove NFT2. No spatial shell
integration has been performed.

## 4. Exact application to the ordinary natural original-color law

Use the NML product birth, in the same fixed dimension D:

    r(v)=c_(D,sigma)<v>^(-D-sigma),
    g(v)=epsilon_* r(v),
    a=int r(v)g(v)dv,       eta_birth(v)=r(v)g(v)/a.

The notation epsilon_* here is the fixed ground amplitude, not an
observation-noise width. NML4 gives on the unchanged original path

    dP^g/dP | F_t
      =a^(-1)g(V_t) exp[-int_birth^t (L_qg/g)(s,X_s,V_s)ds],
    |L_qg/g|<=C.                                       (NFT11)

The original law starts with r and the natural law with eta_birth.
The cancellation of the incoming g(V_birth) is essential. For the
Student ground, every integer derivative is integrable, so integration
by parts gives ||g||_(A_sigma)<infinity: choose an integer k with
2k>D+sigma and use (1+|eta|^2)^k ghat as the Fourier transform of
(1-Delta)^k g.

Apply NFT2 with G=g/a and c=L_qg/g. Let P:R^D->R^m be an orthogonal
coordinate projection. For each normalized ORIGINAL color, with all
births lying before a fixed terminal observation strip J and with a
positive uniform age buffer, its actual natural spatial characteristic
function obeys

    phi_i(T,xi)=E_i^g exp(-i xi.PX_T),
    int_J |phi_i(T,xi)|^2 dT<=C |xi|^(-gamma), |xi|>=1. (NFT12)

Use P^T xi in NFT2, whose norm is |xi|. Condition on each original
birth record only to prove the bound, and integrate that SAME original
birth measure with Minkowski. The constants are independent of the
birth position and initial history. Normalizing a color incurs no
inverse mass because each normalized birth law has the same estimate.
The independent tilted receiver is retained; arbitrary future
selection or conditioning on its realized velocity is not allowed.

The statement includes mixing the original S out of the observation.
If S is retained, the same estimate holds on each birth fiber having
the displayed fixed age buffer. Literal source inflow during J is
outside this formulation. All true exit records and subsequent marks
are left intact. This is the natural law itself, not a lower-collision
replacement and not a projected natural Markov law.

## 5. A time-routed sparse-code consequence

For one such actual original-color law, let {xi_n} be any countable
set of distinct spatial frequencies, |xi_n|>=1, satisfying

    sum_n |xi_n|^(-gamma)<infinity.

Tonelli applied to NFT12 gives

    int_J sum_n |phi_i(T,xi_n)|^2 dT
                  <=C sum_n |xi_n|^(-gamma)<infinity. (NFT13)

Thus at almost every physical time, the displayed coefficient sequence
is square summable. Arbitrary timewise choice of a subset of this
same library does not change that conclusion; no finite switching
count is assumed.

For example, suppose a spatial marginal reduced modulo a fixed torus
were, on a positive-measure set of times, a Riesz product with a subset
of fixed strongly lacunary integer vectors k_n and arbitrary phases,

    product_(n in S(T)) [1+theta_n(T)cos(k_n.y+alpha_n(T))],
    sum_(n in S(T)) theta_n(T)^2=infinity,             (NFT14)

with the usual unique signed-digit representation and a frequency
library satisfying the preceding summability condition. Each
fundamental coefficient is theta_n(T) exp(i alpha_n(T))/2. NFT14
would make the sum in NFT13 infinite at every such time, a
contradiction. This excludes the actual spatial code even if its
selected digits and phases change at every time. It does not concern
the outgoing coordinate X+(T_*-t)V with a separately chosen focus.

There is also an explicit finite-product version. If all active digits
have amplitude theta>0 and the actual spatial marginal is within
TV distance delta<=theta/8 of that product, using
TV=sup_events, every active coefficient has modulus at least theta/4.
If n(T) is the number of its active digits, then

    int_J n(T)dT <= C theta^(-2) sum_n |xi_n|^(-gamma). (NFT15)

Indeed a bounded complex character changes by at most 2delta under
the TV perturbation. The same inequality holds when the closeness is
required only on a measurable subinterval set and n is set to zero
elsewhere. No theorem identifying a generic native bit with such a
Riesz architecture is claimed.

## 6. Remaining obligation and exact provenance

NFT12 is still PER FREQUENCY. A full m-dimensional shell contains too
many modes to be summed by this proof. A dense moving library, a code
with no persistent prescribed Fourier digits, and general mutually
singular colored spatial measures remain possible at this level.
NFT13--15 do not prove spatial absolute continuity, common overlap,
or a native decoder trace, and are not a target counterexample.

The following complete sources were read:

- AFH, research/2026-11-14-continuation/notes/actual_spatial_fourier_decay_after_observation_time_averaging.md,
  f24368bf15fd78968162cf35c53affddc9630f0d, and its independent audit
  92de8f78863d81307f0c1189a515d432e6de786a: the actual coefficient
  measure, scalar velocity Riesz energy, full marks, and dyadic ages.
- TPD26, research/2026-11-16-evening-continuation/notes/root_explicit_actual_terminal_power_and_near_constant_dimension.md,
  6e9e5d8091c7a8ab3eb21ec18915d0580f7ef630: a direct scalar power
  usable in NFT6, including predictable rows and conditional restarts.
- NML v2, research/2026-11-13-continuation/notes/sharper_natural_path_moments_and_fixed_dimension_lift.md,
  4e3c82f3e99140dcb5623cce6f500514d923e758: the exact product-start
  natural likelihood and bounded potential, NML1--4.
- MRR, research/legacy-root/notes/2026-10-26b/moving_resonance_riesz_reset_budget_20261026b.md,
  1ce481fe745790989402bd066086f72cf08ea47b, and its audit
  206583e3bcb6cd0efd4068132a531b6eb2140610: the inherited distinct
  finite-orientation/reset obstruction. Its calculation is not
  relabeled as new. NFT13 instead uses actual spatial coefficients
  on one fixed sparse library with unrestricted timewise routing.

The next executable mathematical action is a common-output frequency
or native relative-risk estimate that removes this library restriction,
while keeping the physical-time coefficient measure fixed in the
oscillatory average. Replacing the full marks by a positive sum of
independent coefficient energies would reintroduce the already proved
SMT mark-selection obstruction.
