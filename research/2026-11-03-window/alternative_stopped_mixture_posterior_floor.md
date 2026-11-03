# The finite-clock stopped mixture inherits the posterior floor by positive decomposition

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: complete corollary; independent audit requested.
The positive-decomposition argument was proposed by `/root` and
independently reconstructed here.

This applies the recent-death theorem RDP to the ordinary component
of the genuine stopped BCM mixture. The moving linear-age component
is paid by its small total mass. It is never treated as a new
original-row law or as a history-only restart weight.

## SMP1. Exact populations and mass normalization

Use the original law, fixed positive heavy observation kernel,
velocity weight `w(v)=(1+|v|^2)^(-1)`, positive-time buffer and
copy range of RDP. Let `tau` be the same genuine stop for all
populations and `H_t=1_(t<tau)`.

Let the genuine source count have constant predictable compensator
`nu dt`, with the unchanged original-row source convention of BCM.
Use its actual normalized linear-age weight

    Z_eta(t)=exp(-t/eta)
         +(nu eta)^(-1) sum_(source s<=t) exp(-(t-s)/eta),

and the mixture weight `W_eta=1-eta+eta Z_eta`, `0<eta<=1/2`.
For either immutable color, or for the total population, write
`zeta=1_(I=i)` or `zeta=1`, respectively, and `pi=E zeta`.
Define the observed weighted densities

    rho_p=E[zeta H_t w(V_t) g_ell(y-X_t)],
    rho_q=E[zeta H_t Z_eta(t) w(V_t) g_ell(y-X_t)],
    rho_m=(1-eta)rho_p+eta rho_q.                       (SMP1)

The associated velocity populations satisfy the same positive
decomposition before normalization. Put
`p_d,zeta=E[zeta 1_(tau<=T)]`.

The exact compensator and the fact that `zeta` is known at the
initial history imply

    E[zeta Z_eta(t)]=pi,
    int_(t_*)^T int rho_q(t,y) dy dt <= T pi.           (SMP2)

Indeed the seeded term has mass `pi exp(-t/eta)`, and the source
sum has expected mass `pi(1-exp(-t/eta))`. No independence between
the immutable color and future source events is needed; the
predictable constant compensator gives the equality. Killing and
the bound `w<=1` can only reduce this mass.

All weighted conditional second moments are finite. For the age
part this follows from boundedness of `w|v|^2`, the bounded
fixed-scale kernel and `E Z_eta=1`, not from an initial velocity
moment or an essential bound on `Z_eta`.

## SMP2. A selected loss inequality for the actual mixture

For any Borel spacetime-output set `E` and any Borel direction
and center `e(t,y),b(t,y)`, linearity of the unnormalized clipped
loss and positivity give

    Loss_m(E;e,b) >= (1-eta) Loss_p(E;e,b).

Apply RDP2 to the ordinary stopped population with its immutable
initial weight `zeta`. Then use the exact mass identity SMP1:

    Loss_m(E;e,b)
      >= c Psi_sigma(ell) (1-eta) int_E rho_p
                                           - C ell p_d,zeta
      = c Psi_sigma(ell) [int_E rho_m-eta int_E rho_q]
                                           - C ell p_d,zeta
      >= c Psi_sigma(ell) int_E rho_m
                 - C ell p_d,zeta-C eta T pi Psi_sigma(ell). (SMP3)

The moving age weight enters only through its actual positive
mass in SMP2. There is no conditional-row or likelihood assertion
for that weight, and no inverse-age normalization appears.

Let `D_m` be the infimum of the clipped one-dimensional losses
under the normalized mixture posterior. The same countable
measurable-minimizer argument as in RDP gives, for a structural
`c0>0`,

    int_(D_m<c0 Psi_sigma(ell)) rho_m dt dy
       <= C [(ell/Psi_sigma(ell)) p_d,zeta + eta T pi].       (SMP4)

Outside this exceptional set, the actual mixture covariance obeys

    Sigma_m(t,y) >= c0 Psi_sigma(ell) Id.                    (SMP5)

These statements hold separately for both genuine stopped colors
and for their total population, with the same structural constants.

## SMP3. Equivalent pointwise mixture explanation

Where `rho_m>0`, let

    a(t,y)=(1-eta)rho_p/rho_m.

The mixture posterior is `a pi_p+(1-a)pi_q`. On `a>=1/2` and
the ordinary RDP-good set, its clipped-loss floor is at least
`a D_p>=c Psi/2`; the covariance identity likewise gives
`Sigma_m>=a Sigma_p`. On the remaining set:

- If `a<1/2`, then `rho_m<=2eta rho_q`, whose integrated mass
  is at most `2eta T pi`.
- If `a>=1/2` and the ordinary output is RDP-bad, then
  `rho_m<=2(1-eta)rho_p`, and RDP3 pays its mass by
  `C(ell/Psi) p_d,zeta`.

This recovers SMP4--5 directly and also covers zero ordinary
density without a division convention. It makes explicit why
the age population is allowed here even though WPD itself does
not admit an arbitrary terminal age selection.

## SMP4. Relation to the actual stopped source and current identities

For RFC, the total exceptional mass is bounded by

    C [K^(-1) ell/Psi_sigma(ell)+eta T].

For RVC it is bounded by

    C [(K^(-1)+R^(-sigma)) ell/Psi_sigma(ell)+eta T].

The exact genuine source and true POST-death measures remain
those of RFC/BCM and KCT. In particular a source-caused immediate
death is not replaced by a surviving newborn. This corollary
uses the exact positive populations after those source identities;
it does not modify any source or death face.

The estimate is uniform in the age and the fine copy scale in
the stated range. It can therefore be combined with the actual
stopped copied-current transfer in KCT at its legal successive
limits. It supplies covariance on most mixture output mass,
but it does not pay an inverse observed density, a posterior
transport residual, or the positive copy-heat term. No RHF/EWR
gauge substitution or unrestricted Hölder conclusion follows.

## Exact dependencies

- RDP, `alternative_recent_death_stopped_posterior_floor.md`,
  `478d69dfa815241ead7a3dcee872d1626bc8653d`.
- Its independent audit,
  `pairing_audit_recent_death_posterior_floor.md`,
  `db0c82b58fec930ef3068b1f6703dc3f58275ba5`.
- BCM, `alternative_finite_clock_broad_cohort_mixture.md`,
  `207d3b3f9874271190e66aa64703f9c5b06465f9`.
- RFC, `pairing_randomized_fidelity_continuous_clock_transfer.md`,
  `5f5d0ffd7dba356623fee72f2c4e773e7ca0dc2d`.
- RVC, `pairing_randomized_fixed_velocity_binary_work.md`,
  `0bdf8fe8a4b11ce565e1f8fc5d3025048f9b0b64`.
- KCT, `alternative_stopped_broad_mixture_copy_current_transfer.md`,
  `e2deac5b94b709d4e98cdf6826e0b44f1d364d1e`.
