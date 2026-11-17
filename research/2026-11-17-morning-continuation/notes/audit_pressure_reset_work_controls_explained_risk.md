# Actual reset work controls the affine-explained Brier component

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **REB27**, version 1.
Status: exact auxiliary identity; no boundary or target closure claimed.

Use the ordinary full-feature/partial-position prior of PCM/PJF/SLO.
At fixed positive noise, set

    B=E p(Y)(1-p(Y)),
    R=E e^2,
    K_aff=E[b(Y)^T Sigma(Y)b(Y)]=B-R.

Keep the actual constant-rate a_* reset with centered receiver eta_D,
whose full velocity covariance is C_eta. Its complete jump bracket is

    Gamma_reset(V)=a_*[C_eta+V V^T].

Conditioning on Y and writing mu=E[V|Y] gives the EXACT work

    J_reset
      =a_* K_aff
        +a_* E[(b(Y) dot mu(Y))^2]
        +a_* E[b(Y)^T C_eta b(Y)].                 (REB1)

Since the reset is a genuine component of the complete row,

    BOX: J>=J_reset>=a_*(B-R),
         B<=R+J/a_*.                               (REB2)

No conditional covariance floor is needed for this inequality once the
affine fit has been defined. Every physical receiving velocity is kept.
The identity has no inverse observation-width constant. It also holds
for projected velocity features, replacing V,mu,Sigma,C_eta consistently
by their P projections. A noncentered receiver would instead use its
mean in the square; the native receiver is centered as stated.

Together with the exact color-continuity identity

    B'=-2 int rho (P c) dot grad p dy,

REB2 is a useful constraint for compensated kinetic pairings. It does
not permit the complete work to be spent twice. Nor does it bound the
Student lower-noise flux: at a product edge b=0, B=R, J_reset=0,
while BFE gives examples with positive boundary flux.

Pairing SLO's slope equation merely with b returns SEP's original risk
ledger. In particular REB2 alone does not produce a new positive spatial
gradient term, remove common derivative terms, or replace an incoming
source by a current-prior product law. All these obligations remain.

Sources: PCM27 `6cc817637fb8b69842e01e71e1bdaba4457a3731`; PJF27
`0352461eec735d72ba6aaee31b351df48c361325`; SLO27
`678d7bdfc3a702ec8bba83f0303fa0d83488ab94`; ZAF26 v2
`d2c5c15fb8a85feff665ae64adb598835bb55ad9`; NVR26 v2
`3201ef28484914371134c38004d526e36dec8ffa`. The exact reset bracket and
affine orthogonality are the only ingredients of REB1--2.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
