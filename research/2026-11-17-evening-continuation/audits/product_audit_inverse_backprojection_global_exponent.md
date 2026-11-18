# Independent audit of the inverse-backprojection exponent test

Date: 2026-11-18 UTC. Auditor: /root/product_current.
Candidate: notes/material_inverse_backprojection_global_exponent_test.md,
IBP28 version 1, git blob c0118d5ed015c1d11ee42761a13c6073e177e278.
Verdict: **NO_GAP_FOUND in its all-mark, one-time powered-coordinate scope.**

The smooth cap in IBP1 exists by integrating a nonnegative smooth
derivative, equal to one before delta/2, zero after 3delta/2, and
with the stated total area. Its upper bound by both v and delta and
its lower bound delta/2 on the capped range are compatible.

Strict log concavity of Phi gives the claimed product lower bound
before capping. Once capping acts, the cheap receiver is at least
delta/2>=2u_s. Therefore every nonzero paired source curvature is
strictly positive. The exact native drift is
(q-Lambda)(1/2)int delta^2u=(lambda/4)int|delta^2u|, so the sourcewise
SAC equality and the paired factor are correct.

Since the cap never exceeds its input, each receiving term obeys
c_prime u_receiver^n<=c u_s^(n-1)u_receiver. Dividing the physical
paired term and the original material tangent by E gives respectively
q[S/(2u_s)-1] and -nLambda[S/(2u_s)-1]. Thus IBP6 has the correct
factor and sign. Every mark has a nonpositive complete current;
there is no omitted positive tail whose cancellation is assumed.

For fixed Gaussian geometry, the cheap-side Gaussian tail falls below
c(2/(3K))^(n-1) by a mark of size C b^(-1)sqrt(log K). On both full
tails the cap is exactly delta, and the relative increment is at
least K/4. Integrating the tails gives IBP7. The comparison to
v log K E from the explicit exponent derivative is exact.

The assertion that the absolute current still tends to zero can also
be checked directly: on a fixed small mark neighborhood the cap is
inactive for all sufficiently large K, and all paired derivatives
scale as u_s^n. On its complement the receiving amplitudes are bounded
by delta and the material tangent scales at most as u_s^(n-1).
The complete absolute integral is therefore at most C K^(1-n)
(with fixed geometry and n), which tends to zero for n>=2. This is
consistent with the lower relative bound and does not strengthen it
into a native time-integrated obstruction.

The current is for min(Q0,Q1) observing u_i^n. It has no interval
optimizer and no dominant-source KKT kink term. The candidate
explicitly distinguishes this from IKT/OIC, retains the actual
original time jet, and does not construct a future-strip solution.
