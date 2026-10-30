# Short Gaussian-born cohorts pay a sharper transport covariance debit

Date: 2026-10-30. Author: `/root/age_entropy`.
Status: written proof; independent audit requested. Range `1<sigma<2`.
The result controls the coefficient multiplying spatial relative Fisher
information. It does not control that Fisher information or remove blur.

Inputs: the actual-law definition and maximal estimate (LVM3) in
`age_local_velocity_moments.md`; the exact actual birth cohorts of CVR/RTE.
All rows may be arbitrary predictable even stable-comparable rows, and
all retained initial/birth histories remain available.

## 1. A centered short-time local second-moment estimate

Let `X'=V` be an actual law with `sigma>1`, started from deterministic
`(x0,v0)` and any fixed admissible initial history. For every `R<infinity`
and `0<h<=1`,

    E int_0^h 1_(|X_t|<=R)|V_t|^2 dt
      <= C_R [h|v0|^2+h^(1+1/sigma)|v0|+h^sigma].     (SCD1)

The constant is structural apart from the stated spatial radius. In
particular it is uniform in `x0` and the initial history. The exact
linear test is available because the full velocity increment has an
absolutely integrable first moment when `sigma>1`.

Fix a coordinate direction `e` and the same bounded monotone test
`Phi_R` as in LVM, with derivative one on `[-R,R]`. Put
`M_t=V_t-v0` and `S_h=sup_(t<=h)|M_t|`. The velocity process `M` is a
true integrable martingale: the small compensated part is locally square
integrable, the large part is integrable, its odd compensator vanishes,
and the stable maximal bound pays its stopped terminal values. Hence
`E M_h=0`. Since the full generator of `Phi_R(e.x)e.v` is zero,
the already justified LVM stopped identity gives

    E int_0^h Phi_R'(e.X_t)(e.V_t)^2 dt
       = (e.v0) E[Phi_R(e.X_h)-Phi_R(e.x0)]
         +E{[Phi_R(e.X_h)-Phi_R(e.x0)] e.M_h}.         (SCD2)

This identity keeps the martingale cancellation at the initial position.
Bounding the two endpoints separately would lose the useful factor `h`.

The first term on the right is at most

    C_R h |v0| E(|v0|+S_h)
               <= C_R[h|v0|^2+h^(1+1/sigma)|v0|].

For the second, boundedness and Lipschitz continuity of `Phi_R` give

    |Phi_R(e.X_h)-Phi_R(e.x0)|
                 <= C_R min(1,h|v0|+h S_h).

Use `min(1,a+b)<=min(1,a)+min(1,b)` and the maximal bound to obtain

    E[min(1,h|v0|+h S_h)S_h]
       <= C h^(1+1/sigma)|v0|+E[min(1,h S_h)S_h].

The final expectation is at most `C h^sigma`. Indeed, with `B=1/h`,

    E[S_h^2;S_h<=B] <=2 int_0^B r P(S_h>r)dr
                                      <=C h B^(2-sigma),
    E[S_h;S_h>B] <=B P(S_h>B)+int_B^infinity P(S_h>r)dr
                                      <=C h B^(1-sigma).

Multiplying the first line by `h` and using the second proves the bound.
The first integral is finite because `sigma<2`; the second requires
`sigma>1`. Sum (SCD2) over coordinate directions to prove (SCD1).

## 2. Uniform local second moments of normalized recent cohorts

Let a finite source be

    lambda0(ds,dx) gamma(dv),       L=lambda0(all)<infinity,

where `gamma` is standard Gaussian, and use its actual continuation
kernels, with all retained history. The source window has at least a
fixed positive future horizon. Its normalized recent cohort is

    C_delta(F)=int lambda0(ds,dx) gamma(dv)
            delta^(-1) int_0^delta E[F(s+h,X_(s+h),V_(s+h))]dh.

Integrate (SCD1) with `h=delta` against the source. With
`g_j=int |v|^j gamma(dv)`, this gives

    int_(|x|<=R) |v|^2 C_delta(dt,dx,dv)
       <= C_R L[g_2+delta^(1/sigma)g_1+delta^(sigma-1)]
       <= C_R' L,                    0<delta<=min(1,delta_max). (SCD3)

There is **no inverse-age factor** in this local second-moment bound.
It is a statement about the actual normalized cohort, not merely the
domination `delta C_delta<=population`. The latter domination remains
true and is used separately below. A smooth compact cutoff bounded by
one can be inserted without changing the estimate. No global spatial
moment of the source is needed.

## 3. An integrated covariance bound without monokineticity

Let `mu` be one fixed finite actual population on a compact physical
strip. Choose one common nonnegative smooth compact base cutoff
`0<=chi<=1`, and use the phase priors

    mu^chi=chi mu,       nu_delta^chi=chi C_delta.

Assume `delta C_delta<=mu`. For any `2<p<1+sigma`, suppose the actual
local moment from LVM is paid, and write

    P_p=int |v|^p dmu^chi<infinity,
    N_2=sup_delta int |v|^2 dnu_delta^chi<infinity,
    L_*=sup_delta nu_delta^chi(all)<infinity.

The Gaussian-born hypotheses above pay `N_2` by (SCD3); LVM pays `P_p`
from the stated old/source velocity moment. No whole-monokinetic
subsystem is assumed. Pass both priors through ANY common observation
kernel of their base variables. Denote the observed base densities or
Radon--Nikodym measures by `m,n`, their velocity fluxes by `J,K`, and
`r=dn/dm`. Thus `0<=r<=1/delta`, and posterior means satisfy
`J=m b_m`, `K=n b_n`. Then

    D_delta:=int |K-rJ|^2/n
      <=2 N_2+2 P_p^(2/p) L_*^(1-2/p) delta^(-2/p).   (SCD4)

The zero convention is used on `n=0`. All quantities exist: conditional
Jensen gives

    int n |b_n|^2<=N_2,       int m |b_m|^p<=P_p.

For `q=p/(p-2)`, Holder and the cap give

    int n |b_m|^2
       <=P_p^(2/p) (int m r^q)^(1/q)
       <=P_p^(2/p) L_*^(1-2/p) delta^(-2/p).

Now use `|b_n-b_m|^2<=2|b_n|^2+2|b_m|^2` and
`|K-rJ|^2/n=n|b_n-b_m|^2`. This proves (SCD4), uniformly in the
observation width. The argument applies to singular phase/base priors
and does not identify any common conditional kinetic row.

The exponent `2/p` can be chosen strictly below one and arbitrarily
close to `2/(1+sigma)` from above. This improves the crude `1/delta`
second-moment covariance debit in RCV on these actual cohorts.

## 4. Exact contribution to the weighted RAD balance

For the smoothed truncated entropy of RAD, let

    F_A=int_(r>A) n |grad_x log r|^2,
    P_A=int (K-rJ).grad_x phi_A'(r).

Cauchy--Schwarz followed by Young gives, for every `eta>0`,

    delta |P_A|
       <=(eta delta/2) F_A+(delta/(2eta))D_delta
       <=(eta delta/2) F_A
          +C eta^(-1)[delta+delta^(1-2/p)].          (SCD5)

If one increases the common Gaussian spatial heat variance at speed
`eta` along the physical-time/age direction, its negative relative
Fisher term pays the first term. The remaining age-integrated debit
on `(0,b)` is at most

    C eta^(-1)[b^2+b^(2-2/p)].                       (SCD6)

All physical-time traces, compact-cutoff sources, and boundary fluxes
from RTE/RAD remain. Their weighted accounting is recorded in LVM and
the source identities; (SCD5) does not delete them. A fixed positive
background with assigned zero velocity can be represented as an extra
latent atom for the observation algebra, provided its actual source
corrections are retained.

## 5. Remaining obstruction

The coefficient debit is now integrable in recent age with a positive
power margin above order one. Spatial relative Fisher information is
still unpaid without the auxiliary heat parameter. Keeping `eta>0`
observes the age-delta cohort at positive spatial variance of order
`eta delta`. Letting `eta` tend to zero reintroduces its factor in
(SCD5)--(SCD6). Therefore this estimate does not bound the unblurred
entropy in RSE or contradict the necessary signed production lower
bound in `geometry_recent_entropy_production_lower_bound.md`.

In particular a bound along a joint age/blur diagonal is not a uniform
integrability statement for the raw recent-base densities. The actual
full kinetic production must still control that spatial gradient or
supply a signed commutator cancellation. This is the next load-bearing
obligation after the short-cohort moment gain.
