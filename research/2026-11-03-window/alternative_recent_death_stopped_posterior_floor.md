# Recent deaths preserve the weighted posterior floor on almost all surviving outputs

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete new actual-law auxiliary theorem; independent audit requested.

The pointwise WPD floor does not automatically survive an arbitrary
terminal selection. For a genuine stopping rule there is a sharper
interface than deleting its entire lost population. At each velocity
threshold, restart from the population alive at the beginning of the
short forcing window. Only deaths during that window need be deleted.
Their integrated cost is the window length times the death probability.
Layer cake makes the total error `O(ell Pdeath)`, rather than
`O(Pdeath)`. This preserves a covariance floor except on a small
weighted spacetime-output set, uniformly as the copy scale decreases.

## RDP1. Exact law, stopping and observation scope

Retain the actual law and kernel hypotheses of WPD1: dimension
`d>=1`, order `0<sigma<2`, `X'=V`, pure-jump velocity with no
continuous velocity martingale, zero symmetric-truncation drift,
and a predictable increment-even full row between
`lambda |z|^(-d-sigma)` and `Lambda |z|^(-d-sigma)` at every mark.
The row may depend on the entire actual past. No initial phase or
velocity moment is assumed.

Let `tau` be any genuine stopping time on this ORIGINAL conservative
law, possibly using extra randomness known in its filtration. The
underlying full path continues after `tau`; it is not replaced by
a new future. Put

    H_t=1_(t<tau),             p_d=P(tau<=T).

The statement concerns the ordinary surviving population. It does
not silently include the moving linear-age or BCM path multiplier.
No atomlessness of the death clock is required for the estimates
integrated in physical time below.

Use the fixed weight `w(v)=(1+|v|^2)^(-1)` and WPD/PSD's positive
heavy spatial observation kernel `g_ell`. Its tail order is
`0<beta<=sigma`, with the stated relative derivative bounds; the
exact isotropic stable spatial copy is included. Define

    rho_H(t,y)=E[H_t w(V_t) g_ell(y-X_t)],
    pi_H(t,y;dv)=E[H_t w(V_t)g_ell(y-X_t)1_(V_t in dv)]/rho_H(t,y).

On `rho_H>0`, this probability has finite second moment, because
`w`, `|v|w`, and `|v|^2w` are bounded. Write its covariance as
`Sigma_H` and its robust one-dimensional decoding loss as

    D_H(t,y)=inf_(|e|=1,b in R)
                    int min(1,|e dot v-b|^2) pi_H(t,y;dv).    (RDP1)

It is measurable: a countable dense family of directions and centers
gives the same infimum by dominated continuity. On zero-density
outputs its value can be set arbitrarily.

Fix `0<t_*<T`. There are structural `ell0,c,C>0` such that the
following conclusions hold when `0<ell<=ell0` and
`epsilon ell^(sigma/(1+sigma))<=t_*`, with the fixed structural
`epsilon` used in WPD. All constants are uniform in the stopping
rule and in its death-time distribution.

For every Borel spacetime-output set `E` in `[t_*,T] x R^d`,
and every Borel unit direction `e(t,y)` and center `b(t,y)`,

    int_E rho_H int min(1,|e dot v-b|^2) pi_H dt dy
       >= c Psi_sigma(ell) int_E rho_H dt dy - C ell p_d,    (RDP2)

where

    Psi_sigma(ell)=ell                         if sigma<1,
                   ell log(1/ell)              if sigma=1,
                   ell^(2/(1+sigma))           if sigma>1.

In particular, for a structural `c0>0`,

    int_(D_H<c0 Psi_sigma(ell)) rho_H dt dy
           <= C [ell/Psi_sigma(ell)] p_d,                  (RDP3)

and outside this exceptional set

    Sigma_H(t,y) >= c0 Psi_sigma(ell) Id.                  (RDP4)

The exceptional mass is `O(p_d)` for `sigma<1`,
`O(p_d/log(1/ell))` at `sigma=1`, and
`O(p_d ell^((sigma-1)/(sigma+1)))` for `sigma>1`.
These are weighted spacetime-output masses, not probabilities at
every fixed physical time.

## RDP2. The genuine history restart at each velocity threshold

Let `r_*`, `a`, `epsilon` and the tail constants be those in WPD6,
decreasing the fixed `r_*` if necessary so that `a r_*<=1`.
For

    r_min=ell^(1/(1+sigma)) <= r <= r_*,
    h_r=epsilon ell/r,

the proof of WPD15--18 applies over an available interval of exactly
length `h_r`. It gives, for any genuine incoming history at `t-h_r`,
the weighted terminal tail at threshold `a r` with coefficient
`c ell r^(-1-sigma)`. This is the single-threshold forcing-window
statement; it does not require a new initial phase moment.

Condition on that actual incoming history, multiply by its known
nonnegative flag `H_(t-h_r)`, and average. The row on the following
interval remains the original row. Thus, with

    rho_pre,r(t,y)=E[H_(t-h_r) w(V_t) g_ell(y-X_t)],

the true original continuation satisfies

    E[H_(t-h_r) w(V_t)g_ell(y-X_t)
                         1_(|e dot V_t-b|>a r)]
          >= c ell r^(-1-sigma) rho_pre,r(t,y).            (RDP5)

The direction and center can be arbitrary Borel functions of the
terminal observation coordinates `(t,y)`: for each such coordinate
they are deterministic test parameters, and the WPD constants are
uniform in both. Conditional versions and countable approximation
give the common measurable statement. This is not conditioning on
future survival or on a no-refresh event.

The difference between this history-selected continuation and the
actually alive terminal population is the positive density

    q_r(t,y)=E[(H_(t-h_r)-H_t) w(V_t)g_ell(y-X_t)].          (RDP6)

Since the indicator is decreasing, `rho_pre,r>=rho_H`. Subtracting
at most `q_r` from the left side of RDP5 therefore gives

    E[H_t w(V_t)g_ell(y-X_t)1_(|e dot V_t-b|>a r)]
        >= c ell r^(-1-sigma) rho_H(t,y)-q_r(t,y).          (RDP7)

All velocities in RDP6 are those of the continuing ORIGINAL path
at the terminal time `t`. They are not replaced by the velocity
at the death time or by a fresh post-death dynamics.

## RDP3. Exact recent-death accounting and layer cake

The normalization of `g_ell` and the bound `w<=1` give

    int_(t_*)^T int q_r(t,y) dy dt
      <= E int_(t_*)^T 1_(t-h_r<tau<=t) dt
      <= h_r P(tau<=T)=h_r p_d.                           (RDP8)

Boundary conventions for `H_t=1_(t<tau)` can change only endpoints
of these time intervals and hence not this integral. The estimate
also covers death atoms, source-caused deaths and randomized stops.
An initial death contributes no later interval because all the
incoming times here are nonnegative. No independence of `tau`
from the underlying jumps is used.

Multiply RDP7 by `2a^2 r` and integrate from `r_min` to `r_*`.
For any scalar error `z`,

    min(1,|z|^2)
       >= int_(r_min)^(r_*) 2a^2 r 1_(|z|>a r) dr.

The positive term in RDP7 becomes

    c ell int_(r_min)^(r_*) r^(-sigma) dr * rho_H,

which is bounded below by `c' Psi_sigma(ell) rho_H` after reducing
the fixed `ell0`. The negative term has integrated cost at most

    C int_(r_min)^(r_*) r h_r p_d dr
          = C epsilon ell (r_*-r_min) p_d <= C' ell p_d.   (RDP9)

The cancellation of `r` against the recent-window length is the
gain. Integrating over any Borel `E` only decreases this positive
error bound. Tonelli applies throughout to the nonnegative tails
and error densities. This proves RDP2.

To prove RDP3, on its indicated set choose a measurable approximate
minimizer from the countable dense test family, with error less
than a fixed small multiple of `Psi_sigma(ell)`. If `c0` is small
enough, its left side in RDP2 is at most half the positive mass
term. Absorbing that term proves RDP3, and then approximation gives
the exact infimum version. Finally every actual squared error is
at least its clipped version. Choosing a minimum-eigenvalue
direction and its weighted mean proves RDP4.

## RDP4. Immutable colors and concrete stopped-law applications

The same proof works with a fixed nonnegative weight `zeta<=1`
known at the initial history, by replacing every `H_s` with
`zeta H_s` and `p_d` with `E[zeta 1_(tau<=T)]`. In particular it
applies separately to either immutable binary color. This is still
a genuine history-only selection at the beginning of every short
window. An arbitrary terminal or moving-age weight is not included.

For the ordinary RFC fidelity stop, `p_d<=C/K`, so the exceptional
weighted output mass in RDP3 is at most

    C K^(-1) ell/Psi_sigma(ell).

For the ordinary RVC fidelity-plus-velocity stop it is at most

    C (K^(-1)+R^(-sigma)) ell/Psi_sigma(ell).

The constants and actual stop conventions are those of RFC/RVC;
their own source/death chart identities are not altered. In
particular this removes the crude estimate that would divide the
ENTIRE death mass by `Psi_sigma(ell)` before passing to fine copy.
The new estimate is uniform in the profile parameter whenever the
displayed death-probability estimate is uniform.

This supplies a surviving-law covariance floor on most output mass.
It does not bound the inverse total observed density, pay the live
posterior transport residual in QTG, or identify RHF own-chart work
with copied-information work. It leaves all those separate gates
unchanged and does not assert a zero-noise covariance floor.

## Exact proof inputs

- WPD, `alternative_weighted_pointwise_decoder_all_dimensions.md`,
  `c465ab198d25b3592c4e65e8d1080c038608efbc`, especially the
  actual conditional forcing-window proof WPD15--18.
- Its independent audit,
  `communication_audit_weighted_pointwise_decoder.md`,
  `e50466705f3e6ea30c575e8e878824be9824d510`.
- RFC, `pairing_randomized_fidelity_continuous_clock_transfer.md`,
  `5f5d0ffd7dba356623fee72f2c4e773e7ca0dc2d`.
- RVC, `pairing_randomized_fixed_velocity_binary_work.md`,
  `0bdf8fe8a4b11ce565e1f8fc5d3025048f9b0b64`.

The new ingredient is the threshold-dependent recent-death
chronology RDP5--9. The positive full-row forcing and all heavy-copy
relative estimates remain those of the independently checked WPD.
