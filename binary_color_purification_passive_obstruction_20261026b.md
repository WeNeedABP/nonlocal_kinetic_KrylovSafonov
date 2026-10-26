# The many-scale obstruction persists for deterministic binary colors

Date: 2026-10-26. Authors: `/root` (purification construction) and
`/root/clock_hessian` (proof and scope check).
Status: auxiliary corollary; independent audit requested.

Frozen inputs: CTM `canonical_tailmap_many_scale_obstruction_20261026b.md`
(60db8d55d1130f89e1b971bfd696d85e0158b2f1) and FHP
`many_scale_full_horizon_passive_obstruction_20261026b.md`
(653720384456ed3692ba3bc63b8c25e5154eb595).

CTM's positive-part/absolute frozen-current obstruction remains true if
every actual state carries a deterministic color in {0,1}. This does not
contradict TPA/BFR: the number of phase atoms increases, and is not two.

For each fixed CTM example, write its finite prior as
sum_i p_i delta_((y_i,0)), with attached color f_i in [0,1] and canonical
current map T_i. Replace its ith atom by the two nearby atoms

    ((y_i-epsilon,0),color 0), weight p_i(1-f_i),
    ((y_i+epsilon,0),color 1), weight p_i f_i.             (BCP1)

Omit zero-weight atoms. Choose epsilon smaller than one quarter of the
least original spatial separation, so all retained states are distinct.
Give BOTH new atoms the same current map T_i, independently of their
binary color. Extend the maps measurably elsewhere, for example by the
identity. Each map is still the canonical monotone tail transport of
its own pushforward kernel, with exactly CTM's fixed ellipticity bounds.

As epsilon tends to zero, the state/color law converges to a latent
Bernoulli color at each original state, with conditional mean f_i. The
pre smoothed state density and colored density converge pointwise to
those of the original example. The limiting posterior is the original
posterior because its numerator is linear in the conditional color mean.
The same statement holds for the endpoint state/color law: the two clones
inherit the same current map, so averaging their binary colors gives
exactly f_i after the jump as well. Thus the first variation converges
to the original value for every fixed q,h,a and positive copy covariance.

One can justify convergence without any density-ratio domination: use
the bounded expectation formula

    T=E[2F(m(O_post)-m(O_pre))
                          -(m(O_post)^2-m(O_pre)^2)].     (BCP2)

The finite Gaussian mixture posteriors converge at all finite observations,
and every term is bounded. Dominated convergence then passes through
Gaussian observations, copied covariance and any compact q/h/a region.
For the full-h selected bands, FHP's prior-uniform bound
E_copy|T_q|<=C min(1,q h^(-1/alpha)) gives uniform integrable h tails.
Hence convergence also holds after integrating all h>0 and q over CTM's
finite union of compact selected current bands.

For each N choose epsilon_N sufficiently small that the total selected-band
signed integral loses at most one. The resulting ACTUAL distinct-state
binary-colored prior therefore satisfies

    integral_(Q_N) nu(dq) integral_0^infinity dh integral da/a E_copy T
                                      >=c sqrt(N)-C.     (BCP3)

Consequently the full positive-part and absolute frozen-current budgets
remain unbounded even with deterministic binary labels and one canonical
q-independent map per state. No source/energy budget or physical-time
trajectory is supplied by this purification. It also leaves the signed
contribution outside Q_N unresolved.
