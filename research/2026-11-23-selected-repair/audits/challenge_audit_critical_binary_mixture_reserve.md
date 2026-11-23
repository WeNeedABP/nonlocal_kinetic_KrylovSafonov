# Independent audit of CBM37

Date: 23 November 2026 UTC. Auditor: `/root/proof_frontier`.
Source: `../notes/potential_critical_binary_mixture_fractional_reserve.md`.
Exact source blob: `7ff24a39e045a2ef6785674610c0577fe934452a`.
Verdict: **NO_GAP_FOUND in the stated fixed-configuration critical-limit theorem**.

## Scope and independence

I read the complete frozen source and reconstructed its rate functions,
posterior limits, pointwise pair positivity, and full stable cone estimate.
I authored the earlier PFD posterior-pair identity and contributed to the
fixed-mass extension in RPS; those inputs are disclosed. CBM's direct
finite-configuration proof, tie-cone weights, and uniform limiting cone
constant were checked separately here. This audit does not upgrade the
result to a uniform finite-p theorem or a native selected history.

## Checks

1. The finite Gaussian experiment has positive observed colored density,
   despite zero source features. The log ratio has at most linear growth,
   so every fixed-p backprojection is finite. The relaxed current is
   nonnegative, smooth and quadratic at zero, and bounded by two at large
   marks. Its full stable integral is therefore defined without subtracting
   infinite positive terms.
2. The finite log-sum-exp rate is uniformly `-phi+O(p)`. The difference
   of the two squared-distance minima is continuous, piecewise affine,
   and of at most linear growth. This gives the Gaussian Laplace tail
   control needed for B6. In particular `H(c)=0` at every colored source
   follows from `phi(y)<=|y-c|^2/2` and `phi(c)=0`.
3. At each original base output `x_j/sqrt(p)+Y`, the base posterior
   concentrates on its own distinct atom. Tied nearest colored atoms
   are selected by the leading Gaussian linear score; the exceptional
   ties lie on finitely many null hyperplanes. Fixed prefactors do not
   survive that leading comparison. The rescaled score difference is
   bounded by the fixed source hull, so B8 is a legitimate dominated
   convergence statement. B10 retains the exact old Euler source weights.
4. The sourcewise factor in B3 tends to the H-rate with its old source
   weight. The resulting B12 pair is nonnegative because its cross is
   bounded by both one and the square root of its incoming term. This
   is a same-slice decomposition and does not create a pair process.
5. The trial colored source gives the correct physical projected vector
   `a=L^T(x_j-c)`, while transverse separation stays in `I_j`. On the
   adverse angular cone, radii proportional to `|a|` for small `|a|`
   and fixed radii for large `|a|` give the displayed constants with
   room. The stable masses are respectively proportional to
   `|a|^(-sigma)` and one. Positivity permits discarding other marks.
6. The exact change of variables is `J_p/p^(sigma/2)=int
   Bcal_p(Lt/sqrt(p))nu_sigma(dt)`. Fatou applies to nonnegative
   prelimit currents. Restoring a scalar physical covariance block
   gives the factor `kappa^(sigma-2)` multiplying Fisher.

## Limits of the verdict

The lower constant is independent of each fixed finite configuration,
but the p needed to see it is not uniform as positions, masses, or source
features vary with p. Exponential rarity and nonbinary height costs alter
`H(c)=0`. CBM explicitly identifies those gates. Neither rough rows,
native source budgets, actual optimizer selection, nor complete observer
copy payment follows from this audit.
