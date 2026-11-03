# Deterministic cohort decay improves the stopped-mixture posterior floor at every order

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete new auxiliary theorem; independent audit requested.

FVP pays every negative variation as a death. For the genuine BCM
weight its continuous negative variation is deterministic exponential
decay of the age component. That decay can instead be included in
the known incoming history weight of each forcing window. Only
genuine stopping deaths and recent births remain. This gives a
fine-copy floor uniformly in age at EVERY stable order for the
conservative mixture, and a uniformly small stopped-law exception
when the genuine death probability is small.

## DCP1. Exact law and theorem

Retain WPD/RDP's original pure-jump kinetic law, full predictable
increment-even stable row, fixed heavy spatial kernel `g_ell`,
weight `w(v)=(1+|v|^2)^(-1)`, and positive-time buffer `[t_*,T]`.
There is no initial moment assumption. Use the actual constant-rate
source count `N` with compensator `nu dt`, and the seeded BCM weight

    Z_eta(t)=exp(-t/eta)
        +(nu eta)^(-1) sum_(source u<=t) exp(-(t-u)/eta),
    Wmix_eta(t)=1-eta+eta Z_eta(t),       0<eta<=1/2.

Let `tau` be a genuine stop, `H_t=1_(t<tau)`, and let the actual
underlying conservative original path continue after the stop.
For an immutable initial color `zeta=1_(I=i)`, or `zeta=1` for
the total population, put

    pi=E zeta,
    p_d=E[zeta 1_(tau<=T)],
    a_eta=E[zeta eta Z_eta(tau-); 0<tau<=T],
    rho_m(t,y)=E[zeta H_t Wmix_eta(t) w(V_t)g_ell(y-X_t)].   (DCP1)

An initial death is already removed by `H_0=0` and is not included
again in the strictly PRE age weight `a_eta`. No newborn caused
by the death event is included in this PRE quantity.

Let `D_m` be the robust clipped one-dimensional loss under the
normalized weighted mixture posterior, and let `Sigma_m` be its
covariance. Use the small-copy range and notation

    Psi=Psi_sigma(ell),       Xi=ell^((2+sigma)/(1+sigma))

of RDP/FVP, with all forcing windows contained after time zero.
Then for any Borel spacetime-output set `E` and arbitrary Borel
direction and center,

    Loss_m(E;e,b)
       >= c Psi int_E rho_m
           - C ell p_d-C min(ell,eta) a_eta
           - C T pi min(Xi,eta Psi).                       (DCP2)

All spacetime integrals are over the fixed buffer. Consequently,
for a structural `c0>0`,

    int_(D_m<c0 Psi) rho_m
      <= C [(ell/Psi)p_d+(min(ell,eta)/Psi)a_eta
                            +T pi min(Xi/Psi,eta)].         (DCP3)

Outside this exceptional output set, `Sigma_m>=c0 Psi Id`.
This concerns the genuine ordinary stopped BCM mixture, separately
for each immutable color and for the total. No new conditional
row is assigned to the moving age population.

## DCP2. Decay belongs in the incoming history weight

For a threshold `r` between `ell^(1/(1+sigma))` and the fixed
`r_*`, let `h=epsilon ell/r`, `s=t-h`, and
`a_r=c ell r^(-1-sigma)<=1`. Exact exponential decay gives

    eta Z_eta(t)=eta exp(-h/eta) Z_eta(s)+J_(s,t),
    J_(s,t)=(1/nu) sum_(source u in (s,t]) exp(-(t-u)/eta).
                                                               (DCP4)

Use the nonnegative incoming weight

    B_s=zeta H_s [1-eta+eta exp(-h/eta)Z_eta(s)].             (DCP5)

It is measurable in the genuine history at `s`: `h` and `eta`
are deterministic parameters of the current test. WPD's conditional
single-threshold estimate therefore applies to `B_s` on the
unchanged original future. Integrable unbounded weights are handled
by truncation at the incoming history followed by monotone passage.

The actual terminal surviving population is this old component,
minus the old mass lost at a genuine death in `(s,t]`, plus the
surviving recent birth component `zeta H_t J_(s,t)`. In particular
the old-death density is

    q_D,r(t,y)=E[zeta(H_s-H_t)
        (1-eta+eta exp(-h/eta)Z_eta(s))w(V_t)g_ell(y-X_t)],

and the recent-birth density is

    q_A,r(t,y)=E[zeta H_t J_(s,t)w(V_t)g_ell(y-X_t)].          (DCP6)

The same positive algebra as FVP gives the terminal tail

    E[zeta H_t Wmix_eta(t)w(V_t)g_ell(y-X_t)
                           1_(|e dot V_t-b|>a r)]
        >= a_r rho_m(t,y)-a_r q_A,r(t,y)-q_D,r(t,y).          (DCP7)

Thus no continuous age decay is charged as a fresh death event.
All future source marks remain actual marks. If a source causes
the stopping death, `H_t=0` thereafter, so its newborn is absent
from `q_A,r`. The old mass killed at that event is still present
in `q_D,r` and is bounded by its true PRE age value below.

## DCP3. Exact recent-time budgets

The constant source compensator, the initial measurability of
`zeta`, `w<=1`, and `int g_ell=1` imply

    int q_A,r(t,y) dt dy
       <= T pi eta(1-exp(-h/eta))
       <= T pi min(h,eta).                                  (DCP8)

To verify the first inequality, integrate the contribution of
each actual source over its possible terminal times of length
at most `h`. Its exponential integral is at most
`eta(1-exp(-h/eta))`; compensation gives
`E[zeta N_T]/nu=T pi`. This calculation does not condition on
future survival; dropping that positive flag only enlarges the
bound.

On a path with `s<tau<=t`, positivity of births strictly before
death gives

    exp(-(tau-s)/eta) Z_eta(s) <= Z_eta(tau-).

Hence the old age mass lost in DCP6 is at most

    eta exp(-(t-tau)/eta) Z_eta(tau-).

Integrating terminal times after this true death, over an interval
of length at most `h`, yields

    int q_D,r(t,y) dt dy
        <= (1-eta) h p_d+min(h,eta) a_eta.                   (DCP9)

The PRE value is essential if the death is itself a source jump:
the old contribution propagated from `s` is bounded by the
pre-source value, without the simultaneous newborn. No Markov
independence or post-death velocity replacement is used.

## DCP4. Layer cake and the two useful minima

Multiply DCP7 by the usual `2a^2 r` layer-cake weight. The positive
term is bounded below by `c Psi rho_m`.

For the ordinary part of DCP9,

    int r h dr <= C ell.

For its old age part, both estimates

    int r min(h,eta)dr <= int r h dr <= C ell,
    int r min(h,eta)dr <= int r eta dr <= C eta

hold, so its cost is `C min(ell,eta)a_eta`.

For births, the two separate bounds are

    int r a_r min(h,eta)dr
       <= C ell^2 int_(ell^(1/(1+sigma)))^(r_*)
                                             r^(-1-sigma)dr
       <= C Xi,

and

    int r a_r min(h,eta)dr
       <= C eta ell int_(ell^(1/(1+sigma)))^(r_*) r^(-sigma)dr
       <= C eta Psi.                                      (DCP10)

Taking their minimum proves DCP2. All error densities are positive,
so restricting to any Borel output set preserves these global
error bounds. Measurable approximate minimization and the finite
weighted second moment give DCP3 and the covariance conclusion,
exactly as in RDP.

## DCP5. Uniformity in age and genuine death probability

For the conservative mixture `tau=infinity`, both death costs
vanish. Thus its covariance floor fails on weighted output mass
at most

    C T pi min(eta, Xi/Psi).                               (DCP11)

Since `Xi/Psi` tends to zero at EVERY order, this is a fine-copy
conclusion uniform over all `0<eta<=1/2`. In particular it
improves the low-order limitation of the general FV death bound.

For genuine stopped mixtures, the true PRE quantity has the
uniform elementary count estimate

    a_eta <= eta p_d
             +sqrt(pi (T/nu+T^2) p_d).                      (DCP12)

Indeed `eta Z_eta(tau-)<=eta+N_T/nu`, and constant compensation
gives `E[zeta N_T^2]=pi[nu T+(nu T)^2]`; apply Cauchy--Schwarz
only to this genuine count-correlated death event. For the total
population this is `C_(nu,T) sqrt(Pdeath)` when `Pdeath<=1`.
For a fixed eta-independent stop the sharper `a_eta->0` from
KCT is also available, but no rate uniform in a changing sharp
profile is silently inferred.

For `sigma<1`, DCP3 therefore gives an exceptional mass bounded
by

    C [p_d+a_eta+T pi ell^(1/(1+sigma))].                    (DCP13)

This is uniformly small in age when the genuine death probability
is small. For RFC/RVC, their actual death-probability estimates
can be inserted, giving for example a total `O(K^(-1/2))` bound
at fixed source rate in the fidelity-stop case, plus the displayed
vanishing copy term. Taking a legal age limit at a fixed stop
recovers the sharper `O(K^(-1))` ordinary-death contribution.

For `sigma>=1`, both death coefficients in DCP3 tend to zero as
the copy scale decreases, uniformly in eta after DCP12. The
birth coefficient does as well. These remain integrated weighted
spacetime-output assertions; no pointwise-in-time survival bound
or zero-noise covariance floor is asserted.

## Scope and exact dependencies

The argument exploits the actual exponential cohort formula. It
does not apply to an arbitrary future weight or to a nonlinear
posterior-age law merely by analogy. All true source-at-death
and PRE-weight death terms are retained. The covariance floor
still does not pay inverse observed density, the live posterior
transport residual, or the positive copied heat term.

- WPD, `alternative_weighted_pointwise_decoder_all_dimensions.md`,
  `c465ab198d25b3592c4e65e8d1080c038608efbc`.
- RDP, `alternative_recent_death_stopped_posterior_floor.md`,
  `478d69dfa815241ead7a3dcee872d1626bc8653d`.
- FVP, `alternative_finite_variation_population_posterior_floor.md`,
  `dde604b3f6f689288620290986fb1481f161f917`, independently audited
  in `6f06c42c36a999d101c59633bf4d6c8236f83223`.
- BCM, `alternative_finite_clock_broad_cohort_mixture.md`,
  `207d3b3f9874271190e66aa64703f9c5b06465f9`.
- KCT, `alternative_stopped_broad_mixture_copy_current_transfer.md`,
  `e2deac5b94b709d4e98cdf6826e0b44f1d364d1e`.

The new input is the deterministic-decay incoming weight DCP5,
with the exact recent-birth and true PRE-death budgets DCP8--9.
