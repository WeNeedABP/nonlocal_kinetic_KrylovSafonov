# Local velocity moments for actual Gaussian-born populations

Date: 2026-10-30. Author: `/root/age_entropy`.
Status: written proof; independent audit requested. This sharpens the
moment prerequisite of RCV. It does not bound the zero-blur entropy
commutator or resolve the unrestricted target.

The notation is `sigma=2s`. An actual law means a conservative kinetic
semimartingale with `dX=V dt`, no continuous velocity martingale, zero
drift for symmetric truncation, and predictable even jump multiplier
`0<=k_t(w)<=Lambda` against `nu(dw)=|w|^(-d-sigma)dw`.
No Markov property, density, or coefficient continuity is assumed.

## 1. Statement for one actual law

Let `0<beta<sigma`, `T<infinity`, and assume
`E|V_0|^beta<infinity`. For every `R<infinity`,

    E int_0^T 1_(|X_t|<=R)|V_t|^(1+beta)dt
      <= C_(R,d,sigma,Lambda,beta)
                   [E|V_0|^beta+T^(beta/sigma)+T].       (LVM1)

There is no position-moment assumption. When `1<sigma<2`, the endpoint
`beta=1` is available under the first-moment assumption, with the sharper
bound

    E int_0^T 1_(|X_t|<=R)|V_t|^2dt
      <= C_(R,d,sigma,Lambda)
                           [E|V_0|+T^(1/sigma)].        (LVM2)

These are local **spacetime** estimates. They do not assert a global
velocity second moment or a pointwise-in-time second-moment bound.

## 2. Uniform increment moments and stopped tests

For every `0<p<sigma`, the actual increment process satisfies

    E sup_(t<=T)|V_t-V_0|^p <= C_p T^(p/sigma).          (LVM3)

Here is a proof usable with arbitrary predictable rows. At a cutoff
`r>0`, the probability of a jump larger than `r` by time `T` is at most
`C T r^(-sigma)`. Until such a jump, the remaining compensated velocity
martingale has quadratic variation bounded by `C T r^(2-sigma)`.
Its drift is zero: the finite annular compensation differences integrate
an odd function against an even row. Doob's square inequality gives
the same `C T r^(-sigma)` bound for a displacement exceeding a constant
multiple of `r`. Thus

    P(sup_(t<=T)|V_t-V_0|>r)
                         <= min(1,C T r^(-sigma)).

Integrating `p r^(p-1)` proves (LVM3). At any fixed finite cutoff the
small martingale is square integrable; no moment of the discarded
large marks is used before the probability split. This proof also
applies after conditioning on any initial information.

Consequently all stopped endpoint tests below are uniformly integrable
when dominated by `C(1+sup|V|^beta)`, or by `C sup|V|` for (LVM2).
Compact phase stopping times increase to `T` by conservativity,
cadlag velocity, and continuous position. Jump overshoots are retained
and paid by (LVM3), rather than declared bounded by the stopping box.

## 3. Fractional-power test

Fix a coordinate unit vector `e`. Choose a bounded smooth nondecreasing
function `Phi_R` with

    0<=Phi_R'<=1,       Phi_R'=1 on [-R,R].

For `0<beta<sigma<2` put

    psi_beta(u)=u(1+u^2)^((beta-1)/2),
    F(x,v)=Phi_R(e.x)psi_beta(e.v).

The second derivative has the bound
`|psi_beta''(u)|<=C_beta(1+|u|)^(beta-2)`, and
`|psi_beta(u)|<=C_beta(1+|u|)^beta`. For a departure coordinate `u`
split the marks at `r=(1+|u|)/2`. On `|w|<=r`, Taylor's paired formula
gives

    |D_w psi_beta(u)|<=C_beta (1+|u|)^(beta-2)|w|^2.

When `u` is in a bounded interval the same bound follows by adjusting
the constant; when `|u|` is large all intermediate coordinates in this
Taylor formula are comparable to `|u|`. On `|w|>r`, the growth bound
gives `|D_w psi_beta(u)|<=C_beta |w|^beta`. Consequently

    |L_t F(x,v)|
      <= C_R [(1+|u|)^(beta-2) r^(2-sigma)
                                         +r^(beta-sigma)]
      <= C_(R,d,sigma,Lambda,beta).                    (LVM4)

Its large-mark integral is absolutely convergent because `beta<sigma`.
Only increment evenness and the upper kernel bound were used.

The transport contribution is nonnegative everywhere and satisfies

    v.grad_x F
      = Phi_R'(e.x) (e.v)^2(1+(e.v)^2)^((beta-1)/2)
      >= c_beta 1_(|e.x|<=R)|e.v|^(1+beta)-C_beta.     (LVM5)

Apply the actual compensated test identity at compact stops. A standard
bounded smooth truncation of `psi_beta` can be taken first; the growth,
large-jump integrability, and (LVM3) justify its removal. Equivalently
the integrable jump semimartingale formula applies directly to `F`.
The endpoint difference is bounded by

    C_R E sup_(t<=T)|V_t|^beta
         <= C_R[E|V_0|^beta+T^(beta/sigma)].

Use (LVM4), then Fatou on the nonnegative transport integrand, and finally
(LVM5). Sum over coordinate directions, using
`|v|^(1+beta)<=C_d sum_i |v_i|^(1+beta)` and
`{|x|<=R} subset {|x_i|<=R}`. This proves (LVM1).
The nonnegative derivative outside the selected spatial interval is
essential: no exterior transport integral was estimated with a wrong sign.

## 4. The exact linear test above order one

For `sigma>1` replace `psi_beta(u)` by `u`. Then

    F(x,v)=Phi_R(e.x)e.v,
    v.grad_x F=Phi_R'(e.x)(e.v)^2>=0.

The full stable generator is **exactly zero**. Its compensated small
increment is zero pointwise. Its large increment integral is absolutely
convergent because

    int_(|w|>1)|w| nu(dw)<infinity,

and the integral of `e.w k_t(w)` is zero by evenness. No principal-value
first moment at infinity is used. Formula (LVM3) with `p=1` pays the
stopped endpoint difference, including overshoots, by
`C_R[E|V_0|+T^(1/sigma)]`.

The stopped identity, followed by Fatou, therefore gives the coordinate
bound with no `+T` collision term. Summing coordinates proves (LVM2).
This computation does not introduce derivatives of the row in its base
variables.

## 5. Positive sums of old and born cohorts

Let a finite actual population on `[s,T]` be the positive sum of an old
cohort with initial phase measure `H_s` and actual continuations born
from a finite source measure `S(dr,dx,dv)`. Write

    M=H_s(all),       L=S(all),
    M_beta=int |v|^beta H_s(dx,dv),
    S_beta=int |v|^beta S(dr,dx,dv),       H=T-s.

Integrating the one-law estimates conditionally on each old/birth
input proves

    int_(s<t<T, |x|<=R)|v|^(1+beta) population(dt,dx,dv)
      <= C_R [M_beta+S_beta+(M+L)(H^(beta/sigma)+H)].  (LVM6)

For `sigma>1`, if `M_1+S_1<infinity`, the local second-moment bound is

    int_(s<t<T, |x|<=R)|v|^2 population(dt,dx,dv)
             <= C_R[M_1+S_1+(M+L)H^(1/sigma)].         (LVM7)

These estimates permit arbitrary retained birth histories and different
continuation kernels. Tonelli uses positivity. A finite total source
with Gaussian receiving velocity has `S_beta=m_gamma,beta L`; it pays
every displayed source moment automatically.

A population made solely of finitely weighted actual Gaussian births
on a finite preceding interval also has a finite old-cohort first
moment at every later time when `sigma>1`: integrate

    E_(r,x,v)|V_s| <= |v|+C(s-r)^(1/sigma)

against the birth source. Thus an old cohort genuinely retained from
that born population satisfies the premise of (LVM7). This conclusion
requires that birth representation; it is not inferred for an arbitrary
old law from its finite mass alone.

In the GRS/EBS/OBS/CVR setting, a subpopulation dominated by such a
Gaussian-born population inherits (LVM6)--(LVM7) directly. In particular
the exact recent-cohort domination `delta C_delta<=population` gives
the corresponding local moment estimate for `C_delta`, with its
explicit `1/delta` factor. No age compression is gained here.

## 6. Consequence for the RCV observation algebra

Take a compact physical time strip and a smooth compact spatial cutoff
`0<=chi<=1`. For a Gaussian-born population satisfying (LVM7), the
finite measure

    mu^chi(dt,dx,dv)=chi(t,x)population(dt,dx,dv)

has an integrable velocity square. It may be used as the prior in the
posterior-covariance calculation. If `r0=dC_delta/dpopulation` in phase,
then `0<=r0<=1/delta`, and the SAME observation of the base gives

    K_obs-r_obs J_obs = m_obs Cov(V,r0 | observed base),
    |K_obs-r_obs J_obs|^2/n_obs
      <= m_obs Var(V|observed base)(1/delta-r_obs).     (LVM8)

This identity does not require monokineticity; its velocity variance
then includes the intrinsic conditional variance. In the globally
monokinetic subcase it is precisely RCV, now with an actual paid local
second moment. A smooth local restriction retains extra source terms
`(partial_t chi+v.grad chi)population`; these are not discarded.

For a purely spatial cutoff the extra base sources are `grad chi.J`
and `grad chi.K_delta`. Their contributions to the **delta-weighted**
truncated entropy balance are bounded in absolute value by

    C_A [1+log(1/delta)]
                 |grad chi| V_population

on the cutoff annulus, for `delta<=min(1,1/A)`, using
`delta |K_delta|<=V_population`, `delta r<=1`, and
`0<=phi_A'(r)<=log(1/delta)`.
Here `V_population=int |v| population(dv)` is the actual absolute
spatial-flux measure. Its local finiteness is already paid by LFX;
(LVM7) additionally pays the squared covariance debit on the localized
prior. Integrating ages from zero to `delta_0` leaves the finite boundary
budget `C delta_0[1+log(1/delta_0)]` times that annular flux.

Neither estimate removes the common observation, estimates the
conditional-variance debit relative to its observation speed, nor
justifies restricting a normal current to its singular component.
Those are the remaining RCV/RAD obligations. In particular this note
does not turn PSH's singular-component monokineticity into a globally
monokinetic subsystem.

## Scope and exact next calculation

Above order one, the second-moment premise in a correctly localized RCV
calculation is now paid for the actual finite Gaussian-born source
population. At every order there are local velocity moments of every
order `1<p<1+sigma`, including orders strictly above two when
`sigma>1`. The next task is to use these moments in an
age/observation commutator estimate that retains the physical cutoff
sources and survives zero blur. Finite moments alone do not give the
required rate.

Sources reconstructed: LFX `cutoff_actual_local_spatial_flux_bound.md`;
RCV `scalar_recent_transport_covariance_debit.md`; RAD
`current_recent_cohort_age_direction_identity.md`; RTE
`scalar_recent_base_transport_entropy_identity.md`; CVR
`cutoff_cohort_volterra_and_reset_germ.md`, all in the preceding window.
The power-test and exact linear-test estimates above are proved here.
