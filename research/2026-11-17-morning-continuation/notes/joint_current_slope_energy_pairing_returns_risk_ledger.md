# The slope-energy pairing returns the affine-risk ledger exactly

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **SEP27**, version 1.
Status: exact identity; this pairing is parked as a source of new
coercivity. No target conclusion is claimed.

Use the ordinary full-feature/partial-position notation and hypotheses
of SLO27 v1, blob `678d7bdfc3a702ec8bba83f0303fa0d83488ab94`.
In particular c=Sigma b, g=grad p-K^T b, and the complete slope equation
is retained. Define the raw Brier risk and explained affine component

    B=int rho p(1-p)dy,
    K_aff=int rho b^T Sigma b dy,
    R=B-K_aff.

Assume the pairings below are integrable; at fixed positive noise they
can first be performed with the same moment and output cutoffs as in
the full risk ledger. The identities then pass under its existing
moment/score bounds. This note concerns the actual ordinary cohort,
without an external source.

The continuity and color equations give

    B'=-2 int rho (P c) dot grad p dy.                (SEP1)

Differentiate K_aff using the material derivative and SLO4. Since T_j
is symmetric, the exact result after one spatial integration by parts is

    K_aff'
      =2 int rho b^T Sigma D_t b
        +int rho b^T Xi b
        -2 int rho b^T K P Sigma b
        +2 int rho sum_j b^T T_j partial_j b.         (SEP2)

Now pair SLO6 with 2 rho b and integrate. The pressure-divergence term
becomes the SAME transport current T=2 int rho H:grad b. Substituting
SEP2 gives

    K_aff' +2 int rho (P c) dot grad p
                          =2 int rho b dot f-int rho b^T Xi b+T. (SEP3)

In particular the two terms involving K cancel exactly, because
g=grad p-K^T b. The full third-moment pairing is part of K_aff'; it
does not disappear as a favorable remainder.

Using SEP1 and R=B-K_aff, SEP3 becomes

    -R'=T+2 int rho b dot f-int rho b^T Xi b.          (SEP4)

The definitions of f and Xi give, without an estimate,

    2 int rho b dot f-int rho b^T Xi b
                     =2E[e b(Y) dot L_Q V]-E[b^T Gamma_Q(V)b].  (SEP5)

Thus SEP4 is precisely the original immutable ZAF affine-risk ledger.
The slope-energy pairing adds no independent positive spatial term.
In particular its apparent Sigma-gradient contribution cannot be
retained as a new lower bound while dropping the simultaneous derivative
of the raw Brier risk.

This calculation is useful as an audit test for any proposed
hypocoercive closure. A genuinely different pairing must keep enough
derivative information to escape SEP4, while still paying the full
third-moment and pressure terms and any literal incoming-parent source.
The SLO unspent normal-noise and centered-intercept squares remain
available, but this first pairing does not control them.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
