# A logarithmic recent-age transport covariance debit at every order

Date: 2026-10-30. Author: `/root/age_entropy`.
Status: written proof; independent audit requested. This uses the exact
bounded-jump source reduction GMS. It does not assert original full-tail
exponential moments, nor a zero-blur entropy bound.

## 1. Exponential moments on the fixed GMS law

Use GMS's actual law on one fixed horizon `[0,T]`: initially `|V0|<=M`,
all velocity jumps have size at most `R`, the row is predictable and even,
and its compensated quadratic-variation rate is at most
`C Lambda R^(2-sigma)`. The no-large-jump change of law and the readable
bit are exactly those of GMS; no additional path replacement is made here.

For a coordinate vector `e` and any fixed `a>0`, the exponential
compensator of `e.(V-V0)` satisfies

    int_(|w|<=R) [exp(a e.w)-1-a e.w]k_t(w)nu(dw)
                  <=C a^2 exp(a R) R^(2-sigma).       (LTC1)

This follows from `|exp(z)-1-z|<=z^2 exp(|z|)/2` and is finite at every
stable order below two. The corresponding nonnegative exponential local
martingale is a supermartingale. Stopping at the first passage above a
level therefore gives an exponential maximal-tail bound. Apply it to both
signs of every coordinate, then integrate a slightly smaller exponential.
For every fixed `a>0`, after changing the constant in (LTC1),

    E exp(a sup_(t<=T)|V_t|)<infinity.                (LTC2)

All constants may depend on the fixed `M,R,T,a,d,sigma,Lambda`.
They are independent of the recent age. The same argument is conditional
on any retained history, with a multiplicative factor `exp(C_a|V_s|)`
for the initial velocity at that stopping time.

Since the GMS population satisfies `rho<=mu<=2rho`, its spacetime
occupation has

    B_a:=int exp(a|v|)mu(dt,dx,dv)<infinity.          (LTC3)

Its compact increment births have a finite exponential source moment:
the receiving velocity is the prevelocity plus `w` with `|w|<=R`, and
the source is weighted by `(q/2)W<=q/2`. Integrating the conditional
future estimate from (LTC2) against that source also gives a uniform
exponential moment for the actual normalized recent cohorts. In
particular GMS's already proved uniform global second-moment bound

    N_2:=sup_(0<h<=h0) int |v|^2 C_h(dt,dx,dv)<infinity             (LTC4)

is retained. The actual source window and its positive future horizon
are unchanged.

## 2. A general observation inequality

Let finite phase/history priors `mu,nu` satisfy

    0<=nu<=mu/h,       nu(all)=L>0,
    int exp(a|v|)dmu<=B_a,
    int |v|^2dnu<=N_2.

Pass both priors through ANY common observation kernel. It may observe
physical time and position with a common smoothing, and may also retain
a noisy velocity or any common history information. Let `m,n` denote
the output measures, `r=dn/dm`, and let `b_m,b_n` be the conditional
means of the ORIGINAL velocity. Thus the actual transport fluxes are
`J=m b_m`, `K=n b_n`, and `0<=r<=1/h`.

Conditional Jensen gives

    int m exp(a|b_m|)<=B_a,       int n|b_n|^2<=N_2.   (LTC5)

Put `ell_h=log_+(B_a/(L h))`. Then

    int |K-rJ|^2/n
      <=2N_2+(2L/a^2)[ell_h^2+2ell_h+2].             (LTC6)

This is uniform in every observation width and makes no monokinetic
or same-row assumption. On `n=0` the integrand is defined to be zero.

To prove it, Markov and the cap imply for every `u>=0`

    n{|b_m|>u} <=min(L,h^(-1)B_a exp(-a u)).

Integrating `2u` times this inequality, split at `u=ell_h/a`. The first
part is at most `L ell_h^2/a^2`. The exponential tail contributes at
most `(2L/a^2)(ell_h+1)`; if the logarithm is truncated to zero, the
same bound follows directly from `B_a/h<=L`. Hence

    int n|b_m|^2 <=(L/a^2)[ell_h^2+2ell_h+2].

Finally use `|b_n-b_m|^2<=2|b_n|^2+2|b_m|^2` and
`|K-rJ|^2/n=n|b_n-b_m|^2`.

In particular GMS supplies, on its SAME actual source population,

    int |K_h-r_h J|^2/n_h <=C[1+log^2(1/h)]           (LTC7)

for small positive ages at every `0<sigma<2`. The estimate applies
also after the Cauchy velocity observation used in OCE. Its noise has
infinite variance, but (LTC5) concerns the latent original velocity,
whose moments are already paid by GMS. No noise variance is invoked.

## 3. Exact use in the age entropy identity

For RAD's truncated entropy, let

    F_h=int_(r>A) n|grad_x log r|^2,
    P_h=int (K-rJ).grad_x phi_A'(r).

The smooth convex replacement in OCE has the same estimate up to a
fixed derivative constant. Cauchy--Schwarz and Young give

    h |P_h|
       <=(eta h/2) F_h
          +C eta^(-1)h[1+log^2(1/h)],       eta>0.    (LTC8)

Common spatial heat smoothing increasing at speed `eta` supplies the
negative relative-Fisher term that can pay the first summand. The
remaining age-integrated debit satisfies

    int_0^delta C eta^(-1)h[1+log^2(1/h)]dh
       <=C eta^(-1)delta^2[1+log^2(1/delta)]           (LTC9)

for small `delta`. The exact physical-time traces and source terms stay
present. GMS independently pays the global spatial boundary exhaustion.
No statement here changes a recent cohort's conditional collision row;
OCE's separately proved signed collision estimate permits those rows
to differ.

## 4. Remaining zero-blur obligation

This replaces the former `1/h` covariance coefficient by a logarithmic
square on a genuine all-order reduction of the exact failure law.
It pays only the coefficient of the gradient. In particular (LTC8)
contains spatial relative Fisher information unless auxiliary heat
smoothing is used. Keeping that smoothing retains positive spatial
variance; sending its speed `eta` to zero loses (LTC9)'s bound.

The RSE/GMS/EPD contradiction would require an upper bound for the
UNBLURRED signed transport production, in the fixed-age smoothing limit
before the age cutoff is removed. A favorable estimate along a joint
age/observation diagonal cannot replace that order of limits. The
full kinetic dynamics must still pay the remaining gradient or produce
a signed cancellation. No uniform recent-base entropy, spatial density,
or unrestricted Holder estimate is claimed.

Dependencies: GMS `geometry_global_moment_source_reduction.md` for the
actual bounded-jump law, source and moments; RAD/RTE for the exact
age/physical balance; OCE `flux_observed_collision_entropy_bound.md`
for its separate observed collision calculation. Sections 1--2 prove
the additional exponential-moment and logarithmic covariance steps.
