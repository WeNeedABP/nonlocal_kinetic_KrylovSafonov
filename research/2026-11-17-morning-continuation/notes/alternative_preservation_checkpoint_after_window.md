# Alternative-route preservation checkpoint after the fixed deadline

Recorded: 2026-11-17 18:35:59 UTC (observed clock).
Author: `/root/alternative_route`.
Status: preservation only; new mathematical investigation stopped.

The fixed research window was 2026-11-17 08:04:46--18:04:46 UTC.
The last clock I personally observed during the mathematical work was
15:20:27 UTC. The later interruption interval is not being counted as
active execution. Root instructed preservation only after observing that
the deadline had passed. This note saves the sole useful unfinished
derivation still present only in working reasoning; it is NOT a proved
or audited result.

## Completed work is already in the repository

All completed `alternative_*.md` notes, owned independent audits,
preserved superseded versions, calculation scripts and material numeric
outputs are under this research directory. There are no task-owned
mathematical artifacts outside the repository requiring recovery.
An owned-file inventory with Git blob hashes is saved separately as
`outputs/alternative_preservation_manifest.json`.

The newest substantial completed note is TCH27 version 2,
`alternative_original_color_tensorized_hellinger_current.md`, frozen
`23c4a61bf3d7e1a924e3880cc9b2c9ed1e13631a`. Its independent review
checked the original-color construction, independent covariance
derivatives and full-tail one-sided scope, and requested the now-made
qualification distinguishing a uniform exact-prior bound from an outer
source-fiber average. A written final TCH audit was not found at this
preservation check; its status remains review pending unless a separately
saved audit is subsequently supplied. No proof bytes were changed for
this preservation operation.

AHD27 version 2 is frozen at
`46497bb9279be318137479e524c126ba9cdb49a1`; its independent audit is
`joint_current_audit_asymmetric_hellinger_matrix_interval.md`, blob
`6fd8c85877b61f0084cd6135660f61391961ba58`.
LAP27 and CAS27 have written independent audits, and the owned audits
of HOC, MHD, AFI and BMD are also saved. The source index/overview and
publication work belong to root and were not edited here.

## Unfinished finite-jump Hellinger calculation

This was the next probe after the Gaussian tensorized current. The aim
was to test an exact finite-mark analogue of HSC/MHD before invoking a
fourth-order Taylor expansion. The following is an UNVERIFIED working
algebra record, not a theorem and not an all-mark bound.

Consider one symmetric two-node exchange with nodes y,z. Write the
positive colored masses in the form

    P_0(y)=h/r, P_1(y)=h r,
    P_0(z)=t/s, P_1(z)=t s,
    R=r/s>0.

Let the coefficient labels at y be A_0,A_1 and at z be B_0,B_1.
Define their arithmetic means and differences by

    D_y=(A_0+A_1)/2, Delta_y=A_1-A_0,
    D_z=(B_0+B_1)/2, Delta_z=B_1-B_0.

The physical exchange acts on the colored fluxes N_i=P_i a_i:
`partial_phys P_i(y)=N_i(z)-N_i(y)`, and conversely at z. Let
J be minus the resulting derivative of H=h+t. Auxiliary unit exchange
instead acts on ALL four linear arrays P_i,N_i with the same unweighted
two-node exchange. The proposed positive coefficient potential is

    M=h D_y+t D_z.

An unchecked expansion in the working reasoning produced

    J+(1/2)partial_aux M
      =-(h D_y+t D_z)/4 * (R+R^(-1)-2)
        +(t-h)(Delta_y+Delta_z)/8 * (R-R^(-1)).

For equal constant coefficient labels, the cross term disappears and
the displayed square has the expected favorable sign. That calibration
does not certify the general expansion. The relation

    (R-R^(-1))^2
       =(R+R^(-1)-2)[R+R^(-1)+2]

shows an immediate issue with a separate Young estimate: it introduces
an additional posterior-ratio factor, not only an affinity-density
Fisher quantity. Neither that factor nor the full receiving tail was
paid in this probe. No continuous-space, actual-law, native-source,
or covariance-parameter consequence has been established.

The next executable action, if this probe is resumed under a new
authorization, is to verify the four-point algebra independently and
then test whether an exact positive coefficient-channel square controls
the posterior-ratio term while retaining the full receiving gain. It
must not be imported into TCH/HGR as an already proved all-mark identity.

## Actual stopping point

The unrestricted target is unresolved. The strongest recent supported
addition is the independent-copy Hellinger construction and its
linear-Brier width/remainder interface, with the critical summed clock
and the covariance/time geometry still explicit. The research stop is
the expired fixed deadline, followed by this preservation check. Commit
and push status are root-owned and must be reported from root's verified
publication receipt, not inferred from these local files.
