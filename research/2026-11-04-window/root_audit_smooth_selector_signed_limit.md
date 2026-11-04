# Independent reconstruction of CSL

Date: 2026-11-04. Reviewer: `/root`.
Subject: `challenge_smooth_selector_signed_limit.md`, frozen Git blob
`11a28b6ac5c30d043c2068c73d5369eeec0cda7c`.
Result: NO GAP FOUND in the stated auxiliary result. The exact target remains
unresolved.

I read CSL1--6 in full and reconstructed the following interfaces.

1. The midpoint is `(lambda+Lambda)/2` and the oscillating half-width is
   `Lambda/2`, so the tanh row is between `lambda/2` and
   `Lambda+lambda/2`. The inequality
   `y tanh(y/eta)>=|y|-C eta` loses only `C eta r^(-sigma)` per unit time.
   The original coarse coefficient k remains in its original interval.
2. At fixed r and eta there are finitely many potential proposals. Until the
   first discrepant acceptance, the two fields' laws have exactly the same
   state and proposal mark. Uniform convergence on compact source/receiver
   sets bounds the acceptance discrepancy. Phase and mark tails are paid
   before taking n to infinity. This proves path-space TV convergence
   without a rough-coefficient SDE continuity assertion.
3. A positive integrable phase weight times finite coarse mark measure is a
   finite reference measure with separable L1. Weak-star subsequential
   compactness therefore applies to the bounded original rows. An ordinary
   integrable density test is a legitimate weighted test after division by
   the positive weight.
4. The finite proposal construction has an additive stable kinetic interval
   after its last proposal before each deterministic t>0. Conditioning on
   the potential clock and its past gives an absolutely continuous phase
   law. The signed occupation thus has a dt dz density. The coarse test
   `j delta^2 U` is integrable by the global alpha-growth bound and a beta
   moment, with alpha<beta<sigma.
5. In the exact-agreement coupling the rough n-dependent k is evaluated at
   identical states, so no coefficient continuity is smuggled into the
   limit. The disagreement event is paid by Cauchy--Schwarz using
   `2alpha<beta`; the phase, mark, exit and endpoint tails have the indicated
   polynomial bounds. The native source tends uniformly to zero.
6. The signed identity is passed through its endpoint and finite coarse
   terms. No singular core generator of continuous U is asserted to exist.
   Keeping the actual weak-star row in CSL9 is essential. Fixed eta can be
   chosen small enough once at a fixed r to preserve a positive gate.

The surviving functional is not shown to be small or nonpositive. In
particular the actual weak-star coarse row cannot be replaced with a
convenient realizing row of a viscosity sandwich, and the old TSC occupation
budget has not been evaluated under this new law.
