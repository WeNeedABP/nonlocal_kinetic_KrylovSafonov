# Audit of exact velocity-fiber dispersion for the existing carrier

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Source: `notes/the_existing_singular_carrier_can_have_exact_velocity_fiber_dispersion.md`,
RFD version 1, exact Git blob
`01247222d44e74581368a4be0da26e4e6631f58d`.

Verdict: **PASS as an exact consequence of the stated RVP path law.**
No correction requested. This audit does not reconstruct the older
RLO singular-law construction or supply a native failure field.

## Reconstructed arguments

- Read RVP in full at its stated exact input and checked the RFD
  conditioning against RVP7. The initial Student velocity remains
  independent of the entire inherited Y path and birth time before
  the displayed birth shift. The stochastic integral of the integer
  shift is zero; hence V_t=V_*+A_t and X_t=B_t+PK-hV_* are exact.
  Conditioning afterward on the already defined path introduces no
  future-dependent choice of the process.

- The branch K=k is equivalent to
  U+(k-1)P<h_s V_*<=U+kP. Substituting the unique solution
  V_*=(B_t+Pk-x)/h gives exactly
  -1<C_x+(a/h)k<=0. The admissible integers form one half-open
  consecutive interval of length h/a. For 0<a<=h/3 it contains at
  least three integers; this remains true at the exact endpoint
  h/a=3. No sparse subset of branches has been discarded.

- Each branch has spatial Jacobian h, so the density and normalized
  weights in RFD4 are correct. Positive r and the nonempty integer
  interval make this conditional spatial density positive for every
  x. Adjacent velocity nodes are separated by exactly P/h.

- Every admissible node has an admissible neighbor. The bounded
  logarithmic gradient of r and h>=h_min bound that neighbor's weight
  below by c_r times its own. Thus every normalized atom is at most
  1/(1+c_r). An interval of radius P/(4h_max) contains at most one
  node because its length is at most half the minimal spacing.

- The small-ball estimate is uniform in the inherited path, x, and
  allowed birth cohort. It is first applied to the normalized
  conditional fiber, then mixed against the ACTUAL path posterior
  given X=x. This order justifies RFD7 and avoids multiplying
  unnormalized fiber estimates by the wrong denominator.

- Endpoint multiplication by g(V_t) preserves the neighbor ratio
  using L_r+L_g. A further path factor bounded above and below changes
  the ratio by its structural bounds; arbitrary path factors are
  correctly excluded from that stronger statement. The old-source
  interval inequalities ensure every cohort is genuinely positive
  age while satisfying a<=h/3.

- FVC's elementary all-center small-ball implication supplies the
  asserted median and squared transport lower bounds, including
  their extended-integral interpretation. Conditional singularity
  of velocity under RVP's outgoing null carrier does not conflict
  with separated conditional masses. No conditional density is
  inferred from the dispersion bound.

## Scope retained

The result is one-dimensional, matching the inherited RVP law.
The constants depend on its fixed period, positive remaining-horizon
interval, and logarithmic-gradient bounds. The note neither proves
this exact-fiber property for the actual native failure population
nor supplies OBV/FST's same-field derivative substitution. Its
coercivity conclusion and its limitation are both supported.

Dependencies checked for this audit: RVP
`84fecb4a1221fbe7e15d40527bbe12e2fd4581a1` in full, and FVC
`51672f7ed7c6f88610ddb4c0b660290f45356397` in full, with only its
elementary conditional small-ball implications used here. The older
RLO input is retained as RVP's explicit assumed established source.
