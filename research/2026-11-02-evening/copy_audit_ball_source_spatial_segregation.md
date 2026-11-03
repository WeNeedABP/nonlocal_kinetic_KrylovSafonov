# Recovered independent audit of ball-source spatial segregation

Date: 3 November 2026. Auditor: `/root/copy_current`.
Recovery after the executor disconnected at approximately 03:53 UTC.

Source: `entropy_ball_source_spatial_segregation.md`, frozen Git blob
`c611c2c16915bb4a17923202b9ea06457a056b70`.

Result: **NO_GAP_FOUND in BSS1--4 in their stated scope.**

The original local receipt had blob
`8bd40583e7ff884b505c585df282844456500aba`. Its exact bytes were
unavailable after disconnection. This is a transparently reconstructed
receipt of the completed independent audit, not a claimed byte-identical
restoration. The source proof and the mathematical audit result are
unchanged.

I read the full BSS source and reconstructed its actual first-event
compensation, receiving minorant, source-fidelity cost, tail estimate
and parameter choice. The original GSL/GSC source laws and the full
BVT receiver argument had also been read and audited.

For prevelocities |u|<=R and a uniform ball of radius B>R, the actual
receiving measure dominates the product of the restricted source
base measure and Lebesgue measure on |v|<B-R, with density 1/(2B).
The Radon--Nikodym minimum of the two source base measures then
gives the factor B/(B-R). The elementary inequality
|U|+|U-1|>=1 pays the overlap using the two actual postsource L1
errors. The squared version has the stated factor two. This argument
requires no spatial density or phase graph.

For the actual first-source law, the prevelocity tail has the exact
factor lambda_B/z multiplying its time integral. The normalization
z includes the same lambda_B; cancelling it gives the original
weak-sigma tail with only the bounded macroscopic survival factor
exp(lambda_B T). Thus the prevelocity-tail constant is uniform in
the growing ball and in the selected slab. No analogous postvelocity
tightness is claimed.

The uniform ball row has rate lambda_B proportional to B^(-sigma),
and lies below half the stable lower row. GSL's rare-channel fidelity
cost is consequently C B^sigma Delta, retaining the original forcing
restoration in Delta. With B=2R, the overlap is at most
C(Delta R^sigma+R^(-sigma)). Choosing R^sigma=Delta^(-1/2) gives
C sqrt(Delta), with a harmless fixed lower cutoff for R.

The channel, source law and selected slab change with this choice.
The proof does not identify them with a fixed-channel limit and
does not prove a positive overlap lower bound. Large forced
postvelocities, actual source history, original receiving values
and all stated continuation restrictions remain explicit.
