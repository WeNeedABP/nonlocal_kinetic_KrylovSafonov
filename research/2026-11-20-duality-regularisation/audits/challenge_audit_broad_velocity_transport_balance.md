# Audit of the broad-velocity observable bounds and fixed-shape obstruction

Date: 20 November 2026. Reviewer: `/root/native_challenge`.

Reviewed the complete BVG34 source
`notes/duality_broad_velocity_gaussian_transport_balance.md`, exact
**a92df6658c3a6cf28499f95491e23d7913cb5b7a**. This reviewer independently
derived BVG2, BVG4 and the cross-cancellation obstruction during the
joint probe. The review below additionally checks the exact threshold
which excludes every nonnegative multiplier kappa(h).

**Verdict: NO_GAP_FOUND for the stated fixed-shape Gaussian diagnostic.**

The Gaussian's inverse covariance has vv block a/(eta D0), and its
mixed derivative has L1 norm at most C/(eta h). Taylor expansion of
a centred velocity translation under the finite probability Psi_R
therefore proves BVG2. The exact commutator is positive
`[T,Psi_R*]mu=div_x int w Psi_R(w)mu(v-w)dw`.
Subtracting its zero first moment before applying the mixed derivative
proves BVG4 with the genuine 1/h factor. No density or velocity
moment of the original measure is required.

For the local diagnostic, direct Gaussian integration by parts gives
the physical commutator coefficients -eta b h in xx and -eta c in
the mixed derivative. Differentiating the ACTUAL covariance gives
the auxiliary coefficients eta a h and eta b. Their difference is
exactly BVG5, including its mixed matrix entry divided by two.

With beta=-b, positive semidefiniteness forces kappa<=beta/a. On
that range c-beta kappa>=D0/a. Also the xx entry is at most
eta h beta and the vv entry at most Lambda. Consequently
`det G_h<=eta h beta Lambda-eta^2 D0^2/(4a^2)`, proving BVG6--7.
Attempted exact cross cancellation instead gives a negative xx entry
because ac>b^2. These arguments agree and do not assume kappa is
constant in h.

The diagnostic concerns a fixed CURRENT-coordinate covariance shape,
not the instantaneous diffusion matrix in the local Aleksandrov
auxiliary heat flow, whose covariance is its h integral. Nor does it
cover a fixed endpoint-velocity floor in forecast coordinates without
its changed age faces. These scope distinctions in section 4 are
necessary and correctly retained. Source-sensitive signed identities,
changing shapes and additional auxiliary variables remain outside
the obstruction.
