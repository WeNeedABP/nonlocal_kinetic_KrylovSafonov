# Independent audit of the two-state height-price calibration

Date: 20 November 2026. Reviewer: `/root`.
Candidate: `../notes/duality_two_state_height_price_and_common_costate_level.md`, THP34, exact **042dd676027b30b7c0c62b00fcb8f6c738ca06fe**.

VERDICT: **NO_GAP_FOUND** in the finite-dimensional algebraic diagnostic. This is not a native kinetic counterexample or a theorem about an actual kinetic control law.

The complete candidate was read along with the current GOC, CHR, SHM and UCO arguments. At the symmetric allocation each site has total mass one half. Its posterior is theta or 1-theta, so the total quadratic overlap is exactly theta(1-theta), not twice that quantity. The own-height cost is L theta. Symmetrizing any two-site allocation preserves its linear cost and increases the concave overlap; this proves the stated constrained optimum for the declared static class. Differentiation gives tau=(1-2theta)/L.

The exact first variations at the two sites are theta^2 and (1-theta)^2. Subtracting tau times the corresponding height gives theta^2 at both sites for both labels. Thus the phase-flat gauge has the positive time level (T-t)theta^2, and J-tau d=T theta^2. The large-allowance substitution L=1/alpha, d=alpha^(-kappa) with kappa>1/2 correctly makes this level larger than an O(alpha) error.

The candidate explicitly omits the original increment-even stable lower row, the kinetic forward evolution and the bounded original source for the heights. Its conclusion is correctly restricted: phase flatness, exact scalar duality and a subunit normalized multiplier alone do not imply zero common time level. Root's separate POC34 note tests the same issue with a genuine positive continuous observation and retains its nonnegative defect; no assumption of a zero defect has been used here.

