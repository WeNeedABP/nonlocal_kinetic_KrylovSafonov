# Exact-change verification of NVR26 version 2

Date: 2026-11-17 UTC. Reviewer: /root/fourier_contrast.
Verdict: **NO_GAP_FOUND in the version 2 changes.**

Target: `notes/root_covariance_normalized_velocity_regression_and_exact_pressure_gate.md`,
NVR26 v2 blob `3201ef28484914371134c38004d526e36dec8ffa`.
Preserved v1: `9076534d2c74641282dcd294fae3d4d1a6f0c625`.

I read the complete v1 source and retrieved and compared the complete
v2 source. The only mathematical change is the stronger exact residual
comparison and its resulting collision coefficient. The complete
physical collision and transport identities are unchanged.

The added pointwise identity is

    p_y-E_y tilde_e^2
      =A(A-1)b^T Sigma b+(2A-1)zeta|b|^2>=0,

where A=1+rho and p_y=Var_y U-c^T(A Sigma+zeta Id)^(-1)c.
It follows directly from c=(A Sigma+zeta Id)b and is correct.
Thus E tilde_e^2<=P. Inserting this in the same full-row Young
estimate changes 4C_L/rho to 4C_L/A in NVR13 and NVR14.
Both replacements and their retained work/square coefficients are
correct.

The old 4C_L/rho estimate was a valid weaker bound for rho>0.
The revised prose correctly removes the claim that a small rho
necessarily worsens the physical collision clock. It continues to
record that the scalar-risk coercivity rho/(1+rho) degenerates and
that the residual-pressure current is unpaid. No target closure is
inferred from the sharper clock.

The appended NML provenance is accurate. The complete inherited NML
v2 source, blob `4e3c82f3e99140dcb5623cce6f500514d923e758`,
was read during this run. It already supplies the path-moment range
and the exact fixed-dimensional lift; the native law must be rebuilt
in the fixed lifted dimension.

I authored NRC26, the source of this improvement, so this document
is an exact-change verification rather than an independent discovery
or blind audit. The parent independently reconstructed NRC's complete
collision/source/birth-edge proof in
`audits/root_audit_sharp_normalized_clock_literal_source_and_birth_edge.md`,
blob `96718a0a0ccc389ad5ca1cc4345064ced927d157`.

The v2 correction is accepted with the unchanged full-law, positive-
parameter, moment, observation and source limitations of the proof.
The unrestricted target remains unresolved.

Storage: GitHub blob only during the execution-server outage.
Parent owns tree, commit and publication.
