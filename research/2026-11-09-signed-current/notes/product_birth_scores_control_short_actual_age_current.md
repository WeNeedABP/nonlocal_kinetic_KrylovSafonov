# Product birth scores control the short actual-age coefficient current

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: PSC.
Status: **written quantitative actual-cohort current estimate; independent audit requested**.

A genuine product birth with a fixed Student receiving velocity has a
copied posterior with uniformly bounded velocity derivatives, independently
of the kinetic copy age. This remains useful after a sufficiently short
ACTUAL continuation: the positive coefficient current is bounded by a
constant times its own copied risk, plus an explicit positive power of
the mean age with a polynomial copy-scale constant. This works for every
`0<sigma<2`, without a first velocity moment.

The same comparison gives a rigorous changing-mean-age fine face, equal
to the actual product-birth risk. The source inflow and the derivative
of the chosen mean age remain in the complete ledger. Neither is paid
by the current estimate proved here.

## 1. Fixed actual law, original tag, and genuine product source

Keep one unchanged common kinetic Hunt family on `[0,T]`, its ORIGINAL
initial immutable bit `I`, and the full increment-even physical row

    lambda<=q(t,z,w)<=Lambda,       q(t,z,w)=q(t,z,-w),
    nu(dw)=|w|^(-d-sigma)dw,        0<sigma<2.

The initial and ordinary laws have the usual uniform sub-sigma phase
moments on the fixed horizon. No density of those laws is assumed.
Choose fixed `0<=a<b<T`, and mark the genuine gain source

    JF(t,x,v)=kappa(v) int r_ell(v')F(t,x,v')dv',
    r_ell(v)=c_(d,sigma) ell^sigma
                         (ell^2+|v|^2)^(-(d+sigma)/2).       (PSC1)

The scale `ell>0` is fixed. The nonnegative `kappa` is smooth and
supported in a fixed incoming velocity ball, with bounded derivatives
through order two. Reduce it by a fixed positive factor so that PSC1
is dominated by the actual jump kernel. This is possible because, for
bounded incoming `v`,

    r_ell(v') <= C_(ell,R0) |v'-v|^(-d-sigma).

Thus these are marked ORIGINAL jumps. No additional reset or change
of physical row is made; no evenness of a subtracted residual row is
assumed.

Let `S` be the first event of this source after `a`, and put

    zeta_t=Law(Z_t,I;S>t),
    B_t=zeta_t J=m_t(dx,di)r_ell(v)dv,       a<t<b,
    B=1_(a<t<b)dt B_t.                                  (PSC2)

All first-source survival is retained. There are no extra receiving,
exit, or spatial selections. A Borel bit assigned only at birth does
not inherit the colored time regularity below; PSC uses the original
initial bit throughout.

Assume the fixed short-strip mass bound supplied by FPC,

    m_t(total)>=m_0>0,       a<=t<=b, a.e.               (PSC3)

where endpoint values mean the copied continuous time traces. No
per-tag lower bound is used. The smooth `kappa` can be bounded below
on a large fixed ball; the ordinary velocity tail and the bounded
source clock then give PSC3 on a sufficiently short fixed birth strip.

Choose

    0<beta<min(1,sigma),    0<delta<1,
    beta+delta<sigma.                                   (PSC4)

For example `beta=delta=sigma/3` works for every allowed sigma.
The birth product has a uniform beta moment in phase and a finite
`beta+delta` velocity moment. This does not require a `beta+delta`
moment of its spatial marginal. Its actual continuations have a
uniform beta moment by the original stable upper bound.

Use RSE's complete capped time/phase resolvent. The full true terminal
record is retained at `T`. Set

    mu_h=B R_h,
    N_(h,t)=int_((t-b)_+)^(t-a) h^(-1)e^(-u/h)
                    B_(t-u)Q_(t-u,t)du,       a<t<T.   (PSC5)

The interior measure of `mu_h` is `dt N_(h,t)`. Its cap mass is at
most `p exp(-(T-b)/h)`, where `p=B(total)`. This is the actual
exponential-age cohort of HSA, not a new semigroup applied to a
different law.

## 2. Exact observation and the two fixed velocity densities

Fix another Student density `r_H` with scale `H>0`, independent of
all native and small-age parameters. Use TFV's exact observation

    k_tau=g_tau*(D_-tau)_#r_H,
    D_-tau w=(-tau w,w),       0<tau<=1,                (PSC6)

where `g_tau` is the genuine reflected additive kinetic stable copy
with fixed amplitude `0<A_0<lambda`. It satisfies

    (partial_tau-v.grad_x)k_tau=A_0 L_nu k_tau.

All observations retain exact physical time. The ordinary interior
copied densities and posterior are

    p_i(t,o)=N_(h,t,i)*k_tau(o),  p=p_0+p_1,  u=p_1/p,
    q_(B,i)(t,o)=B_(t,i)*k_tau(o),
    q_B=q_(B,0)+q_(B,1),             u_B=q_(B,1)/q_B. (PSC7)

Use zero-mass conventions only when required. The positive kernel
and PSC3 make the reference birth density strictly positive.

The actual product receiver is essential. Since derivatives in the
observed velocity can be transferred onto `r_ell`,

    |D_v^j q_(B,i)|<=C_ell q_(B,i),       j=1,2,
    ||D_v u_B||_infinity+||D_v^2u_B||_infinity<=C_ell,
    int |delta_w^2 u_B(o)|nu(dw)<=C_ell.               (PSC8)

For the last inequality use the Hessian for small marks and bounded
values for the full receiving tail. These bounds do not differentiate
the physical row or the birth spatial marginal.

There is an additional useful spatial improvement suggested by `/root`.
Define

    K_tau=(vertical r_ell)*k_tau.

Before convolution with `g_tau`, its density is exactly

    H_tau(x,v)=tau^(-d)r_H(-x/tau)r_ell(v+x/tau).      (PSC9)

For every fixed derivative order, the Student relative derivative
bounds and convolution give

    |D_x^j D_v^k K_tau|<=C_(j,k)tau^(-j)K_tau.

This is the differential identity
`partial_x=(partial_v-D_-tau)/tau`, with the two derivatives placed
on the two DIFFERENT fixed velocity densities. In particular the
spatial derivative cost for a copied BIRTH is `tau^(-1)`, rather
than `tau^(-1-1/sigma)`.

Put `m=2(d+sigma)`. Directly from PSC9,

    H_tau(z)>=c tau^(d+2sigma)(1+|z|)^(-m).

Restricting the `g_tau` convolution to a fixed ball of uniformly
positive mass preserves this lower bound. The uniform beta moment
and PSC3 put a fixed positive amount of every `m_t` in one fixed
spatial ball. Hence

    q_B(t,o)>=c_*tau^(a_0)(1+|o|)^(-m),
    a_0=d+2sigma,       a<=t<=b.                       (PSC10)

This improves the sufficient generic-copy birth exponent in QSR18
by two. It is only a bound on a COPIED birth density.

## 3. Colored birth-time regularity with a Student receiver

SCW's copied source calculation extends to this receiver without a
first velocity moment. To see the exact reason, write

    K_o(x)=int r_ell(v')k_tau(o-(x,v'))dv'.

The source test in the killed law is `kappa(v)K_o(x)`. Its derivative
is, separately for each original tag,

    partial_t q_(B,i)(t,o)
      =int zeta_(t,i)(dx,dv)
         [v kappa(v).grad_x K_o(x)
           +(L_q kappa)(t,x,v)K_o(x)
           -kappa(v)bar kappa K_o(x)],
    bar kappa=int r_ell(v')kappa(v')dv'.               (PSC11)

The incoming multiplier `v kappa(v)` is bounded. The full even row
bounds `L_q kappa`. All receiving integrations involve a probability
density and, for a weighted estimate, its beta moment. Thus there is
no integration of `|v'|` in PSC11. In particular,

    ||partial_t q_(B,i)(t)||_(L^1)<=C(1+tau^(-1)),    (PSC12)

using PSC9. The analogous weighted-L1 estimate is finite, and the
output velocity derivatives through order two also have L-infinity
time derivative bounds of polynomial order in `tau^(-1)`.

This extends only the COPIED BIRTH-TIME part of SCW. Its arbitrary
test commutator formula involving `int r(v')v'.grad_xF(v')` is not
invoked without the integrability required by that displayed term.

## 4. Short actual motion: a fractional moment replaces the first moment

Let `E_u(x,v)=(x+uv,v)`. Split actual motion into actual-minus-free
flight and free-flight-minus-birth. The former is still given by
QSR12, with its TRUE physical continuation and row:

    (1/2)int_0^u int B_sQ_(s,s+l)(dz) int q(s+l,z,w)
       delta^2_(((u-l)w,w)) k_tau(o-E_(u-l)z)nu(dw)dl.
                                                               (PSC13)

It follows by stopped Dynkin for the backward free-flight test.
Transport cancels BEFORE expectation. Retain the true stopped endpoint
and remove localization using the bounded collision test. The beta
moment pays weighted translations, including the full large-mark tail.

For free flight, the translation bound with exponent delta gives

    ||k_tau(.-E_u z)-k_tau(.-z)||_(L^1_(1+|o|^beta))
      <=C_tau |uv|^delta
                       [1+|z|^beta+|uv|^beta].       (PSC14)

This follows by interpolating the first-derivative translation bound
and the trivial sum of two weighted norms. Averaging against the
PRODUCT birth is legitimate: `|x|^beta |v|^delta` factorizes, and the
remaining velocity power is at most `beta+delta<sigma`.
The L-infinity version uses
`min(2||k_tau||_infinity,u|v| ||grad_x k_tau||_infinity)`.
Both arguments also apply after up to two OUTPUT velocity derivatives.

For explicit sufficient powers, put

    Q=d(sigma+2),
    a_2=2+2/sigma,
    a_4=Q/sigma+2+4/sigma.                            (PSC15)

Unit-time mixed derivative bounds for the additive kinetic kernel,
followed by its exact scaling, show that the L-infinity norm of any
`D_v^j D_phase^k k_tau`, `j<=2`, `k<=2`, is at most `C tau^(-a_4)`.
Here the largest scaling is two spatial and two velocity derivatives.
The L1 norms of phase derivatives through order two are bounded by
`C tau^(-a_2)`. Fixed Student convolution preserves these estimates.

Consequently, for `0<u<=T-s`,

    ||(B_(s,i)Q_(s,s+u))*k_tau-B_(s,i)*k_tau||_1
                                  <=C tau^(-a_2)u^delta,
    max_(j<=2)||D_v^j[(B_(s,i)Q_(s,s+u))*k_tau
                                -B_(s,i)*k_tau]||_infinity
                                  <=C tau^(-a_4)u^delta. (PSC16)

The `O(u)` collision contribution is absorbed in `O(u^delta)` on
the fixed horizon. No derivative of `Q_(s,t)` in its starting state
is asserted.

For `a<t<=b`, normalize the interior density by the positive scalar

    z_h(t)=1-e^(-(t-a)/h),       ptilde_i=p_i/z_h(t).

This changes no posterior. Conditional exponential age has mean at
most `h`, and its delta moment is at most `C h^delta`. Combining
PSC11--16 gives

    max_(j<=2)||D_v^j(ptilde_i-q_(B,i))||_infinity
                                <=C tau^(-a_4)h^delta. (PSC17)

The scalar normalization is necessary at the birth start. The actual
finite measures in the entropy equation are never renormalized.

## 5. A local posterior comparison and the full coefficient current

Define

    M_0=a_4+a_0=2d+2d/sigma+2sigma+2+4/sigma,
    epsilon=tau^(-M_0)h^delta.                        (PSC18)

By PSC10 and PSC17, on `|o|<=2L`,

    max_(j<=2)|D_v^j(ptilde_i-q_(B,i))|/q_B
                                      <=C epsilon L^m.

If the right side is sufficiently small, `ptilde>=q_B/2` there.
Differentiate the quotient, using the relative velocity derivatives
of `q_(B,i)` in PSC8. This proves

    ||u-u_B||_(C_v^2(|o|<=2L))<=C epsilon L^m.         (PSC19)

For outputs `|o|<=L`, use PSC19 on marks `|w|<=L`, retaining the
full segment in the `2L` ball. The second difference of `u-u_B`
is bounded by `C epsilon L^m min(|w|^2,1)`. For `|w|>L`, bounded
values give `C L^(-sigma)` after integration. Together with PSC8,

    int |delta_w^2 u(o)|nu(dw)<=C_ell
             whenever |o|<=L and epsilon L^m<=c.     (PSC20)

For every output, the genuine-copy relative velocity scores give
the independent bound

    ||D_v^2u||_infinity<=C tau^(-2/sigma),
    int |delta_w^2u(o)|nu(dw)<=C tau^(-1).             (PSC21)

These are preserved by convolution with ANY finite actual prior.
PSC21 is used on the output tail, not replaced by a fictitious
fixed-scale score for the oblique observation itself.

The exact full residual current from EAE is

    T_h(t,tau)=int p(do)int nu(dw)
      [2 c(o,w)Delta_w u(o)
         -(bar q(o,w)-A_0)(Delta_wu(o))^2],
    c=Cov(I,q(t,Z,w)|O=o),
    bar q=E[q(t,Z,w)|O=o].                            (PSC22)

The row is still attached to the actual occupation state. Since it
is increment-even, so is `c`. Its paired linear term is exactly
`c(o,w)delta_w^2u(o)`. Since `I` is binary,

    |c(o,w)|<=C_(lambda,Lambda)u(o)(1-u(o)).

The quadratic term is nonpositive because `A_0<lambda`. Thus, with
all receiving tails and the symmetric pairing kept,

    T_h(t,tau)^+
      <=C int p(do)u(1-u)int|delta_w^2u(o)|nu(dw).    (PSC23)

The copied interior cohort has a beta moment uniformly in `h,t,tau`
on the fixed horizon. Choose `L=c epsilon^(-1/m)` when epsilon is
small. PSC20 pays the inner part by its OWN risk, and PSC21 pays
the outer part by `C tau^(-1)L^(-beta)`. For larger epsilon the
crude PSC21 bound is absorbed by the same final remainder.

For `b<t<T`, the total interior cohort mass integrates to `O(h)`:
it is bounded by a constant times `exp(-(t-b)/h)`. Apply PSC21
directly there. This includes the entire postbirth support edge.
There is no physical coefficient current after the true cap.

We obtain the main estimate, with homogeneous finite-measure risk,

    int_a^T T_h(t,tau)^+dt
       <=C_ell int_a^T Risk(N_(h,t)*k_tau)dt
                            +C tau^(-M)h^gamma,
    gamma=delta beta/m>0,
    M=1+M_0 beta/m.                                  (PSC24)

The postbirth `h/tau` term is absorbed because `gamma<1`, `M>=1`,
and `0<h,tau<=1`. Constants depend on the fixed source, observation,
moment, and birth mass bounds; they are uniform in the native index
and in the merely Borel physical row with those bounds.

PSC24 bounds the positive coefficient current of the ACTUAL short-age
cohort. It does not replace that cohort by its source in PSC22.

## 6. A rigorous changing-age fine face

The same comparison, now only in L1, proves for the COMPLETE capped
copied measures

    ||mu_h C_tau-B C_tau||_TV
       <=C[tau^(-a_2)h^delta+h+exp(-(T-b)/h)].         (PSC25)

On `a<t<b`, use the posterior-preserving normalization above and
integrate the scalar deficit `1-z_h(t)`, which costs `O(h)`.
Integrate PSC16 and the birth-time Lipschitz bound for the remaining
difference. On `b<t<T`, the total mass is `O(h)`. The final term
in PSC25 is the TRUE capped mass, kept on its separate time fiber.
The estimate is colorwise and then summed. This is a comparison of
finite observed measures, not of their normalized small-time fibers.

Bayes risk is Lipschitz for total variation because each clipped
squared-loss estimator is bounded by one. Moreover,

    lim_(tau downarrow0) Risk(B C_tau)=Risk(B).        (PSC26)

For the upper bound, the true birth posterior is a function only of
`(t,x)` by PSC2. Approximate it in birth L2 by bounded continuous
functions of `(t,x)` and ignore observed velocity. The observed
spatial displacement tends to zero in probability, including
`-tau R_H`. The lower bound follows from data processing for EVERY
positive tau. Unlike a general oblique fine-face limit, product birth
makes the residual velocity observation irrelevant to the tag.

Take

    h(tau)=eta tau^A,       0<eta<=1,
    A gamma>M.                                       (PSC27)

This also implies `A delta>a_2`. PSC24--26 give

    int_0^1 int_a^T T_(h(tau))(t,tau)^+dt dtau
      <=C_ell int_0^1 int_a^T Risk(N_(h(tau),t)*k_tau)dt dtau
                                    +C eta^gamma,
    lim_(tau downarrow0) Risk(mu_(h(tau)) C_tau)=Risk(B). (PSC28)

For an OPRT/ASR native family, the incoming support restriction in
PSC1 gives `Risk(B)<=C D`: the single ASR spatial classifier has
total error `O(D)` on ALL events, hence also on this first birth.
ASR does not require a compact receiver for that compensator bound.
Thus the changing-age fine face is `O(D)` without a `D/h` payment.
The factor eta may be made native-small in the current remainder;
the fixed source and the observation scales ell and H are unchanged.

## 7. The complete remaining ledger is still explicit

At fixed `h`, on a physical/copy diagonal `t=L-tau`, EAE gives

    d_tau r_h
      =T_h + [r_h-r_B-J_B]/h,
    J_B=int (B_t*k_tau)|u_B-u|^2.                    (PSC29)

For a changing mean age `h(tau)`, the chain rule at positive floors
has the additional term

    d_tau r_(h(tau))
      =T_(h(tau)) + [r_(h(tau))-r_B-J_B]/h(tau)
                         +h'(tau)partial_h r_h|_(h(tau)). (PSC30)

The equivalent weak rectangle identity retains the birth start,
birth end, actual physical terminal face, and both copy faces as
in EAE9. PSC24 is integrated in physical time and can be used after
averaging diagonals; it is not a pointwise-in-time current bound.
The complete cap is included in PSC25--28 but is not mistaken for
an interior physical current.

Neither the signed source difference in PSC29 nor the last term in
PSC30 is paid here. ECS already has a positive first-order whole
source action under a constant physical row, despite a small birth
refit. MRA retains the second-prior commutator when scale motion is
combined with that source action. The fast increasing schedule in
PSC27 is not the cancellation condition `h'=-1`.

Accordingly PSC supplies a usable actual-cohort coefficient-current
bound and a compatible fine face. It does not prove the required
spatial communication estimate or the unrestricted target theorem.

## Sources and provenance

The additive-copy derivative input is the UNIT-TIME statement of
Hou--Zhang, *Heat kernel estimates for nonlocal kinetic operators*,
arXiv:2410.18614v1, Theorem 1.1 and Remark 1.6:

    https://arxiv.org/html/2410.18614v1

It was checked directly on 2026-11-09. Only the unit-time bounds are
used; all time powers in PSC15 are derived from the exact Fourier
scaling. This avoids depending on the printed time prefactors in
that version. These estimates apply to the ADDITIVE copy only.

Frozen repository inputs:

- QSR v2, `quantitative_copied_source_refit_from_time_regular_birth.md`,
  `021ee2f2971ff65903a2f6c544bf7c9f722fa710`.
- SCW, `actual_source_commutator_and_copied_birth_time_regularity.md`,
  `6cb0c6842ea7db8081ee4385c8851b937975a7bb`.
- ASR, `actual_product_source_renewal_and_native_conductance.md`,
  `1eeeb144c7952306654a2a108172302157545fc4`.
- FPC, `first_product_source_cohort_native_ledger.md`,
  `df7c59b45683c4dee3b570780eceb1469e283adc`.
- RSE, `complete_resolvent_scale_markov_and_posterior_energy.md`,
  `efc2329ebdb49d3d6bd016154da3709ecf9ffa05`.
- EAE, `exponential_age_observed_entropy_and_birth_square.md`,
  `fcf4498fe632050a10d1211475ba115b0be10b3e`.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  `68c81526cb857e6d7cbc8a123e24260e9ea595f0`.
- MRA, `changing_mean_age_copied_resolvent_and_prior_commutator.md`,
  `2e6bf3bf6cf8aa7730627a47fee37f1771f4f072`.
