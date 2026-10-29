# Scope erratum: stationary solutions and autonomous coefficients

Date: 2026-10-29. Author: `/root/coupling`; scope issue identified by `/root`.

The frozen NSA source
`coupling_nonlocal_adjoint_non_l2_stationary_density.md`, Git blob
`292227a25792001eea041490b653049cc5182ca5`, includes the broad scope
gloss that the repository already has Holder results for autonomous
one-dimensional coefficients. Its attribution to the stationary-solution
theorem is withdrawn. A separate, precisely applicable full-time theorem
has now been identified and checked below.

The complete source `../../stationary_holder.md`, read for this
correction at Git blob `6284deb73f74ef832b40ac7e9d3773ce692776c7`,
assumes that the UNKNOWN SOLUTION is independent of physical time.
It does not prove the full time-dependent theorem merely because
the coefficient is autonomous. Its fixed-set hitting argument is
explicitly distinguished from the moving spacetime-set question.

The separate scalar-factor entropy theorem
`../../finite_rank_nonlocal_adjoint_entropy_20261027a.md`, Git blob
`2f510031b18ab0f23d485fe1b806a6c45185c454`, gives an occupation
density for an EXISTING actual law with its specified initial moment
and factorization hypotheses. FRA8 explicitly retains an additional
hitting/covering interface before a Holder conclusion. Its density
statement must not be relabeled as the entire time-dependent theorem.

## Separate full-time scalar inclusion: CWH

The complete source
`../2026-10-28-window/entropy_approximation_channel_window_holder.md`
(CWH), Git blob `18fe82f66df4f23ec3d89ec16fe0f724f7fa3a04`, was read
in full for this correction, together with its two full-composition
audits:

- `entropy_approximation_channel_window_holder_audit.md`,
  `c2b38e559a6f92ea1d15acb3a7e87bd4244e8bdb`;
- `counterexample_probe_channel_window_holder_audit.md`,
  `3edb78f227e6a16ac8936c67af373c9198366cc4`.

Both audits record NO_GAP_FOUND in CWH's exact proper-class theorem.
This erratum verifies the following elementary inclusion in that
already audited theorem; it does not claim a new audit of every
inherited CWH dependency.

For a scalar stable multiplier

    k(t,x,v,w)=a_phys(t,x,v),   lambda<=a_phys<=Lambda,

take the singleton channel space S={*}, mu=delta_*, and
kappa_*(dr)=nu_rad(dr)=dr/r^(1+sigma). Its shell constant is

    C_0=(1-2^(-sigma))/sigma.

The conditional channel kernel is pi_r=delta_* at every radius.
For EVERY logarithmic window E set

    A_E(t,x,v,theta,*)=a_phys(t,x,v),   M=Lambda.

This is jointly measurable and even in theta. Its reference equals
the original multiplier at every radius, so CWH1.3 has B=0 for every
window, with the same deterministic geometry and constants. If a
normalized stable generator is used, absorb its fixed positive
normalization into a_phys and its physical ellipticity bounds first.

Thus CWH applies to all measurable scalar stable multipliers with
these fixed bounds, including the autonomous d=1 coefficient of NSA,
for TIME-DEPENDENT classical solutions under the authoritative target's
unchanged source, receiving-strip and local regularity conventions.
CWH3 explicitly constructs the required actual laws from the original
classical failure sequence; this is stronger than merely applying FRA
to an already available law. No coefficient derivative, stationarity
of the unknown, or unverified limiting scalar representation is being
substituted for that original-classical interface.

No formula, hypothesis, positivity argument, stationary adjoint
identity, or coefficient bound in NSA changes. The frozen mathematical
source is retained to preserve its many exact audit pins. This erratum
supersedes only the provenance of that regularity gloss and any later
summary assigning it to the stationary-solution theorem. The exact
scalar full-time conclusion has the separate CWH provenance above.

The valid interpretation of the new recurrence and clock results is
unchanged: they reject auxiliary general proof premises, produce no
bounded classical counterexample, and leave the exact unrestricted
kinetic Holder target unresolved. The coefficient's autonomy alone
does not supply a shortcut to a different conclusion.
