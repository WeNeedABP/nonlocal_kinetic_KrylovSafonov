# Independent audit of the stopped-mixture posterior floor

Date: 3 November 2026. Auditor: /root/intrinsic_pairing.
Verdict: **NO_GAP_FOUND in the stated positive-decomposition scope.**

Read completely:
`alternative_stopped_mixture_posterior_floor.md`,
blob `744453e33900aa51ff0a9c1fe37d89575aa495df`.
Its RDP premise was independently reconstructed in
`pairing_audit_recent_death_posterior_floor.md`,
blob `db0c82b58fec930ef3068b1f6703dc3f58275ba5`.
The exact BCM/RFC/RVC populations and source conventions are
unchanged.

For an immutable initial weight \(\zeta\), the constant predictable
source compensator gives
\[
 E[\zeta Z_\eta(t)]
 =E\zeta\,e^{-t/\eta}
  +\frac1\eta\int_0^t e^{-(t-s)/\eta}E\zeta\,ds
 =E\zeta.
\]
This uses initial-history measurability, not independence of the
future source count from the label. After killing and terminal
weight \(w\le1\), the integrated age mass is therefore at most
\(T E\zeta\).

For every fixed measurable output set and decoder, its unnormalized
clipped loss is linear in the positive population. Discarding the
nonnegative age contribution gives
\[
 \mathrm{Loss}_m\ge(1-\eta)\mathrm{Loss}_p.
\]
RDP's selected-loss estimate applies to this ORDINARY component.
The exact identity
\((1-\eta)\rho_p=\rho_m-\eta\rho_q\), followed by the preceding
age mass bound, gives exactly
\[
 \mathrm{Loss}_m(E)
 \ge c\Psi_\sigma(\ell)\int_E\rho_m
        -C\ell p_{d,\zeta}
        -C\eta T(E\zeta)\Psi_\sigma(\ell).
\]
The factor \(\Psi_\sigma\) on the age-mass loss is retained; it
does not become an inverse fine-copy loss.

The countable approximate-minimizer argument is the same bounded
loss argument already paid in RDP. Absorbing half the main term
gives the exceptional weighted mass
\[
 C\left[\frac{\ell}{\Psi_\sigma(\ell)}p_{d,\zeta}
                                  +\eta T E\zeta\right].
\]
The weighted second moment exists at every positive density,
because \(w|v|^2\le1\), the fixed-scale kernel is bounded and
\(EZ_\eta=1\). Thus clipped loss implies the stated covariance
floor outside the exceptional set.

The alternative posterior decomposition in SMP3 also checks.
Where the ordinary mixture fraction is below one half,
\(\rho_m\le2\eta\rho_q\). Where it is at least one half, the
mixture robust loss is at least half the ordinary robust loss,
and its covariance dominates half the ordinary covariance.
The bad-set density comparison is in the correct direction and
the zero-ordinary-density case is included in the first alternative.

At no point is the moving age weight treated as an original-row
restart weight or as a conservative change of path law. It is
used only in its true positive decomposition and total-mass
bound. Both color versions and the total version are therefore
legitimate. The actual source-caused death cancellation and
PREweight/POSTphase ledger remain those of RFC/KCT.

The result supplies a uniform covariance interface for the actual
stopped BCM population in the stated copy range. It does not
lower-bound the total observed density, prove a posterior transport
estimate or cancel EWR's positive copy heat. The inverse-density
diagnostic PIG and the conditional density-sensitive bound DMP
are fully compatible with this conclusion.
