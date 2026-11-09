# Smooth actual births give a quantitative copied refit bound

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: QSR.
Status: **written quantitative source/scale refit estimate; independent audit requested**.

At a fixed positive copy scale, the actual first-source birth and its
short exponential-age descendants have a smaller-than-first-order
copied posterior refit. The same is true of the exponential versus
gamma-two receiving prior in RSE. The proof uses SCW's actual copied
birth-time regularity and a backward free-flight kernel test. It does
not differentiate the physical row, assume a phase density for the
actual law, or use a first velocity moment when `sigma<=1`.

With the polynomial lower bound of the genuine kinetic copy, the
estimate has an explicit positive power of the mean age and a polynomial
copy-scale constant. It pays these two REFIT SQUARES only. ECS, MRA,
and ZPM show why the separate copied risk increment must remain.

## 1. Exact source, moment, and copy hypotheses

Use SCW's unchanged common kinetic law on `[0,T]`, with the ORIGINAL
initial immutable tag `I`, and the full
increment-even row bounded above by `Lambda nu(dw)`,
`nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`. Fix `0<a<b<T` (allowing
`a=0` makes no change) and the genuine source

    JF(t,x,v)=kappa(v) int r_b(v')F(t,x,v')dv'.         (QSR1)

Here `kappa` is smooth, nonnegative, compactly supported in velocity,
with bounded derivatives through order two; `r_b` is a probability
density supported in a fixed compact velocity ball. It is a fixed
subkernel of the actual row, marked without changing the law. Let
`S` be its first event after `a`, and put

    zeta_t=Law(Z_t,I; S>t),
    B_t=zeta_t J,       a<=t<=b,
    B=1_(a<t<b)dt B_t.                                (QSR2)

Keep all first-source survival. No extra spatial selection, exit
killing, or receiving-dependent weight is silently inserted into
QSR2. Such modifications would require their own time regularity and
boundary terms.

In particular, a new bit assigned as `chi_R(S,X_S)` at birth would
multiply the colored birth density by a possibly Borel time/space
classifier. It does not automatically inherit the colorwise SCW time
regularity used here. QSR is not applied to that recoloring without
a separate proof of its colored birth regularity.

Choose `0<beta<min(1,sigma)` and assume the original uniform moment
bound on this fixed strip. The usual stable-upper estimate then gives

    sup_t int (1+|z|^beta)dmu_t <=M,
    sup_(a<=s<=b,0<=u<=T-s)
       int (1+|z|^beta)d(B_s Q_(s,s+u)) <=C_M.         (QSR3)

The second follows from the first because the true product receiver
has bounded velocity, the birth position is unchanged, and the actual
continuation has the same full upper stable bound. It is not a bound
on a different postbirth row.

For the quantitative statement assume also

    B_t(total)>=m_0>0,       a<=t<=b, a.e.             (QSR4)

with the endpoint values given by the copied time trace. FPC supplies
this on a fixed sufficiently short birth interval: choose `kappa`
bounded below on a large incoming ball and use the original velocity
tail together with `P(S<=t)<=||kappa||_infinity(t-a)`.
No per-tag lower bound is needed for the refit estimate.

The observation retains exact physical time and convolves phase with
one probability density `k`. Assume `k` is `C_b^2` on `R^(2d)`, its
phase derivatives through order two belong to weighted `L^1` with
weight `1+|o|^beta`, and

    k(o)>=c_k(1+|o|)^(-m),       c_k>0, m>0.           (QSR5)

All constants below keep these norms and `c_k` explicit as dependencies.
The genuine positive-age kinetic copy and TFV's fixed velocity-Student
convolution satisfy these conditions, as checked in Section 7.

## 2. Two copied laws and an initial-edge normalization

Let `R_h` be RSE's complete capped physical resolvent, with the true
time and phase frozen at `T`. Write

    mu_h=B R_h,       nu_h=B R_h^2,
    q_i(t,o)=(B_(t,i)*k)(o),       q=q_0+q_1,
    beta_B=q_1/q.                                     (QSR6)

For `j=1,2`, set the exponential and gamma-two age densities

    f_(1,h)(u)=h^(-1)e^(-u/h),
    f_(2,h)(u)=u h^(-2)e^(-u/h).

The copied INTERIOR densities of `mu_h` and `nu_h` are respectively

    p_(j,h,i)(t,o)
      =int_(delta_t)^(t-a) f_(j,h)(u)
                    [(B_(t-u,i)Q_(t-u,t))*k](o)du,
    delta_t=max(t-b,0),       a<t<T.                  (QSR7)

Define the common scalar weights and normalized densities

    z_(j,h)(t)=int_(delta_t)^(t-a) f_(j,h)(u)du,
    ptilde_(j,h,i)=p_(j,h,i)/z_(j,h)(t).              (QSR8)

The normalization is only an analytic device: multiplying both
colors by the same positive time factor does not change a posterior.
On the birth strip, `z_(1,h)=1-e^(-(t-a)/h)`. Dividing by it removes
the initial-age mass deficiency which otherwise creates a false
concentrated difference quotient at `t=a`.

Let `s_*=min(t,b)`. Under either normalized age density in QSR8,

    E u<=delta_t+2h,
    E[u-delta_t]<=2h.                                (QSR9)

For gamma two, the residual mean after conditioning on `u>=delta`
is `h+h^2/(delta+h)<=2h`; truncating further at an upper endpoint
only decreases it. The exponential case is simpler.

Write `u_(j,h)=p_(j,h,1)/p_(j,h)` for the corresponding posteriors.
At the true cap they are defined using the actual cap measures;
they are not defined by continuation of the interior density.

## 3. A copied actual-motion bound without a first velocity moment

For a phase density `f`, use the norm

    ||f||_* =||f||_(L^1)+||f||_(L^infinity)
                           +int |o|^beta |f(o)|do.

SCW's killed-generator calculation, separately for each tag, gives

    ||q_i(t)-q_i(s)||_*<=C_k |t-s|,
                    a<=s,t<=b.                       (QSR10)

Indeed its copied derivative consists of translates of `k` and
`grad_x k`, with coefficients `v kappa(v)`, `L_q kappa`, and
`kappa(v)int r_b kappa`. The first is bounded by compact support,
and the second is uniformly bounded by evenness and the full upper
row. QSR3 pays the weighted translation norms. This is the actual
first-source derivative, with the `-J^2` killing term retained;
it is not a derivative of `q`.

There is also the uniform actual-motion estimate

    ||(B_(s,i)Q_(s,s+u))*k-B_(s,i)*k||_*
       <=C_k u,       0<=u<=T-s.                     (QSR11)

Here is the point requiring care for `sigma<=1`. Put
`E_r(x,v)=(x+rv,v)`. Split the difference into actual minus free
flight and free flight minus the initial birth. The latter is a
translation integral of `v.grad_x k`, with bounded birth velocity.
For the former apply stopped Dynkin to

    Phi_l(z)=k(o-E_(u-l)z),       0<=l<=u.

Its time derivative and transport cancel BEFORE integration. The
remaining copied density difference is exactly

    (1/2)int_0^u int (B_(s,i)Q_(s,s+l))(dz)
       int q(s+l,z,w)
          delta^2_(((u-l)w,w)) k(o-E_(u-l)z) nu(dw)dl.
                                                        (QSR12)

The true stopped endpoint is retained before removing localization.
The test is bounded, and the full even collision term is bounded
using its second phase derivatives, so nonexplosion and dominated
convergence justify that removal. No expectation of `|V|` occurs.

For `|w|<=1`, divide the second difference by `|w|^2` and express it
as an average of translates of the phase Hessian of `k` in direction
`((u-l)w,w)/|w|`. For `|w|>1`, use three translates of `k`. The
measure `(1 wedge |w|^2)nu(dw)` is finite. Its large-mark beta moment
is finite because `beta<sigma`. Together with QSR3 these facts bound
the `L^1`, `L^infinity`, and weighted `L^1` norms of QSR12 by `C_k u`.
This proves QSR11 with every receiving tail retained.

Combining QSR9--11 yields, for `j=1,2`,

    ||ptilde_(j,h,i)(t)-q_i(s_*)||_*
       <=C_k(delta_t+h).                              (QSR13)

All these bounds are uniform over the actual bounded measurable row
with the stated source/moment constants. A derivative of the actual
resolvent in phase is neither used nor asserted.

## 4. The reference copied birth has a polynomial lower bound

QSR3--4 imply that a structural compact phase ball contains at least
`m_0/2` of every uncolored birth measure `B_t`. Its velocity component
is already compact; choose the spatial ball by its beta moment.
The kernel lower bound QSR5 therefore gives

    q(t,o)>=c_*(1+|o|)^(-m),       a<=t<=b,             (QSR14)

where `c_*>0` depends on `c_k`, `m_0`, the fixed receiver support,
and the moment bound. The copied time trace preserves this bound
at the endpoints. This is a lower bound on the ANALYTIC copied
birth density, not on an actual physical phase density.

## 5. A quantitative posterior-refit lemma

Suppose two pairs of nonnegative densities `p_i^(j)` satisfy

    p_i^(j)=q_i+epsilon d_i^(j),
    sum_(i,j)||d_i^(j)||_*<=A,
    q>=c_*(1+|o|)^(-m).

Let `theta=q_1/q`, `u_j=p_1^(j)/p^(j)`, and retain `beta` for the
moment exponent. Then

    int q|u_j-theta|^2<=C epsilon^(1+gamma),
    int p^(2)|u_2-u_1|^2<=C epsilon^(1+gamma),
    gamma=beta/(m+beta).                              (QSR15)

The constants depend on the displayed norm and lower-bound constants;
the statement holds for `epsilon` in any fixed bounded interval.

For completeness, the identity

    q(theta-u_j)=(q_1-p_1^(j))+u_j(p^(j)-q)

gives `q|theta-u_j|<=2epsilon sum_i|d_i^(j)|`. On `|o|<=L`,
use this twice, the `L^infinity` quotient bound, and QSR14 to obtain

    int_(|o|<=L) q|theta-u_j|^2
       <=C epsilon^2 L^m.

On the complement, use it once and `|theta-u_j|<=1`; the moment
bound gives `C epsilon L^(-beta)`. Set
`L=epsilon^(-1/(m+beta))` when `epsilon<=1`. This proves the first
estimate. For the second, use

    p^(2)|u_2-u_1|^2
       <=2q[|u_2-theta|^2+|u_1-theta|^2]
               +|p^(2)-q||u_2-u_1|^2.

Inside the ball, the last term costs at most
`C epsilon^3 L^(2m)` by the same pointwise posterior bound. Outside
it costs at most `C epsilon L^(-beta)`. The extra inside power is
`epsilon^(1+2gamma)`, which is no larger than the stated bound for
`epsilon<=1`. The total density masses and the quotient bounds cover
a fixed remaining bounded epsilon interval. No pointwise lower
bound on either `p^(j)` is needed.

## 6. Both actual copied refits and every support edge

Return to the moment exponent `beta` and put

    gamma=beta/(m+beta)>0.

The copied BIRTH refit against the current complete arrival is

    J_B(h,k)=int_a^b int q(t,o)
                       |beta_B(t,o)-u_(1,h)(t,o)|^2 do dt.

The true cap has a different observed physical time and therefore
does not change this birth posterior comparison. QSR13--15 with
`delta_t=0` prove

    J_B(h,k)<=C_k h^(1+gamma).                        (QSR16)

This includes the initial birth edge through QSR8; no artificial
right trace of a Borel copied posterior at `a` is assumed.

The copied RSE scale-receiving refit is

    J_scale(h,k)=int (nu_h C_k)
         |posterior(nu_h C_k)-posterior(mu_h C_k)|^2.

On `a<t<=b`, apply the second part of QSR15 with epsilon `C h`
and multiply by `z_(2,h)(t)<=1`. On `b<t<T`, use `s_*=b`,
epsilon `C(delta_t+h)`, and

    z_(2,h)(t)<=(1+delta_t/h)e^(-delta_t/h).

Integration of this last bound contributes `O(h^(2+gamma))`.
The true terminal gamma-two mass is at most
`p[1+(T-a)/h]exp(-(T-b)/h)`, where `p=B(total)`. Since a binary
refit square is at most one, this is a direct cap bound. Thus

    J_scale(h,k)
       <=C_k h^(1+gamma)
           +p[1+(T-a)/h]exp(-(T-b)/h).                (QSR17)

Both refits divided by `h` tend to zero. The first-source birth,
the postbirth support edge at `b`, and the true cap have all been
included. Only the posterior-preserving analytic normalizations in
QSR8 were introduced; neither actual prior was renormalized in its
entropy equation.

## 7. Genuine kinetic copy: explicit polynomial constants

The primary input is Hou--Zhang, *Heat kernel estimates for nonlocal
kinetic operators*, arXiv:2410.18614v1, Theorem 1.1 at UNIT TIME
and Remark 1.6, checked directly on 2026-11-09:

    https://arxiv.org/html/2410.18614v1

For the constant-amplitude additive stable kinetic copy, these give
smooth bounded derivatives, their integrable sub-sigma moments, and
a unit-time lower bound by the profile
`(1+|z|)^(-1-d-sigma)(1+inf_(s in[0,1])|x-sv|)^(1-d-sigma)`.
The profile is at least `c(1+|z|)^(-2(d+sigma))`. Reflection of
position gives the same facts for the repository's reflected copy.
Only this ADDITIVE copy is covered here, not the arbitrary physical
row. The input is also inherited in SFC2 through its source audit.

To avoid depending on a printed time prefactor, derive time scaling
directly from the copy's Fourier transform. Put

    Q=d(sigma+2),       m=2(d+sigma),
    a_0=d+2sigma+2,
    a_1=2+2/sigma,
    a_infty=Q/sigma+2+2/sigma.

For `0<tau<=1`, exact kinetic scaling gives the sufficient bounds

    g_tau(z)>=c tau^(a_0)(1+|z|)^(-m),
    sum_(|alpha|<=2) ||D^alpha g_tau||_(L^1_(1+|z|^beta))
                    <=C tau^(-a_1),
    sum_(|alpha|<=2)||D^alpha g_tau||_infinity
                    <=C tau^(-a_infty).              (QSR18)

The first follows from
`g_tau(x,v)=tau^(-Q/sigma)g_1(tau^(-1-1/sigma)x,tau^(-1/sigma)v)`
and `m(1+1/sigma)-Q/sigma=a_0`. The other bounds use the largest
two-spatial-derivative scaling; all lesser derivatives are included.

Convolving with TFV's `D_-tau` image of a FIXED velocity Student
probability preserves these bounds with constants depending on its
fixed scale. For the lower bound restrict that extra mark to a fixed
ball of positive probability. Its beta moment pays the weighted
derivative convolution. No spatial coarse noise is added.

Tracking the elementary estimates above gives, for example, the
nonoptimized common power

    N=a_1+2a_infty+2a_0
      =4d+4d/sigma+4sigma+10+6/sigma.

Accordingly both refit bounds can be written

    J_B(h,k_tau)+J_scale(h,k_tau)
       <=C tau^(-N)h^(1+gamma)
            +p[1+(T-a)/h]exp(-(T-b)/h),
    gamma=beta/[2(d+sigma)+beta].                    (QSR19)

The same fixed actual source and uniform moment/mass hypotheses are
kept. In particular a schedule `h=tau^A` with `A gamma>N` makes the
non-cap contribution divided by `h` tend to zero. This is a genuine
quantitative estimate for the two named refits, not a claim that the
complete copied information current is then small.

## 8. Exact remaining scope

The source term in EAE/MRA still contains
`Risk(mu_h C)-Risk(B C)`. QSR16 makes its negative birth square
smaller than first order but does NOT bound that signed risk difference.
Likewise QSR17 handles the scale receiving square, while the difference
of the two copied risks in MRA4 remains. The constant-row ECS example
is consistent with these estimates and retains a positive first-order
whole source action.

No native fixed-positive-copy overlap is transferred to a zero copy
floor by this note. The total current, the spatial transport/prior
commutator, and compatibility of a mean-age schedule with the native
fine face remain separate obligations. The unrestricted target is open.

## Frozen repository inputs

- SCW, `actual_source_commutator_and_copied_birth_time_regularity.md`,
  `6cb0c6842ea7db8081ee4385c8851b937975a7bb`.
- RSE, `complete_resolvent_scale_markov_and_posterior_energy.md`,
  `efc2329ebdb49d3d6bd016154da3709ecf9ffa05`.
- FPC, `first_product_source_cohort_native_ledger.md`,
  `df7c59b45683c4dee3b570780eceb1469e283adc`.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  `68c81526cb857e6d7cbc8a123e24260e9ea595f0`.
- SFC, `../../legacy-root/notes/2026-10-27a/standard_unrevealed_future_copy_balance_20261027a.md`,
  `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`.
- MRA, `changing_mean_age_copied_resolvent_and_prior_commutator.md`,
  `2e6bf3bf6cf8aa7730627a47fee37f1771f4f072`.
