# Independent audit: dynamic fixed partition with strong path approximation

Date: 2026-10-27. Auditor: `/root/final_geometry`.
Candidate: `dynamic_fixed_partition_frostman_obstruction_20261027a.md`,
frozen Git blob `d80d8589cf972a0a1740b5754a637ef4c8701287`.
Disposition: accepted as an auxiliary trace-transfer obstruction, with
the explicit scope in DFP5. It is not an admissible kinetic counterexample.

## Independent reconstruction

1. **The subgroup and its measure.** For
   `G={x: dist(2^(n!)x,Z)->0}`, the triangle inequality modulo integers
   proves closure under addition and negation. The limit condition is
   Borel. Apart from binary endpoint ambiguities of measure zero,
   `dist(2^(n!)x,Z)<=1/4` asks for the two digits after `n!` to be `00`
   or `11`. For `n>=4` these pairs are disjoint, so the events are
   independent with probability one half under Lebesgue measure on a
   unit interval. Their eventual conjunction has measure zero.
   Membership in G implies that eventual conjunction. Integer
   translation then proves G is null on the line, and the countable
   union `H=G+Q` is a Borel null subgroup containing Q.

2. **One measure with all subunit Frostman exponents.** Forcing the
   digit positions `n!+1,...,n!+n` to zero puts the resulting compact
   Cantor set inside G, since its shifted fractional part is at most
   `2^(-n)`. The total forced count `F(m)` satisfies `F(m)=o(m)`.
   The fair law on all other digits assigns a binary cylinder mass
   `2^(-m+F(m))`. For each fixed `eta<1` this is at most
   `C_eta 2^(-eta m)`. A bounded number of dyadic cylinders at a scale
   comparable to an interval proves the claimed uniform interval
   Frostman estimate. The constant may depend on eta, which is allowed.

3. **The same Borel label at every approximation level.** Dyadic
   polygonal interpolation gives rational slopes and intercepts.
   Therefore `Z+P_n(t)` belongs to `H+tQ` at all times. For the other
   tag, membership of `Z+c+P_n(t)` in that set implies
   `c in H+tQ`. Because `c` is outside H, the exceptional times lie in
   the countable null union `(c-H)/b`, `b in Q\{0}`. This null set is
   independent of n and of the path. The claimed exact occupation
   label consequently survives all mixtures and all equivalent laws.

4. **Geometry, initial data, and equivalence.** Fixing the first two
   polygonal nodes to zero makes the initial velocity zero at every
   level and changes the Brownian approximation by at most its short
   initial modulus of continuity. Finite polygonal paths have
   absolutely continuous positions and cadlag piecewise constant
   velocities. Deterministic mesh refinement and Gaussian maximal
   integrability give arbitrarily small prescribed first-moment
   uniform approximation errors. Tilting only the independent level
   N preserves the initial tagged law, the law of `(Z,I,W)`, and all
   Frostman constants. Its density is everywhere strictly positive
   and bounded for each fixed n. Equivalence survives pushforward to
   tagged kinetic paths. No uniform integrability of these densities
   follows or is claimed.

5. **Positive noisy risk.** On each interval of times `[t_0,1]` with
   `t_0>0`, both tagged Gaussian convolutions have a positive common
   lower density on any fixed compact spatial interval, uniformly for
   added variance in `[0,1]`. This gives a positive lower bound for
   binary Bayes risk. Gaussian translation in L1 costs at most
   `C r^(-1) E|X-Y|`. The integrand `ab/(a+b)` has each nonnegative
   partial derivative at most one, so risk changes by at most that
   tagged L1 error. Choosing the two approximation errors to be
   `o(r_n)` proves positive noisy risk at any prescribed decreasing
   scale. Under the fixed reference law, exact visibility implies
   zero-noise trace by continuous L2 approximation with respect to
   its finite spacetime occupation measure; no Lebesgue density is
   needed for that separate fixed-law assertion.

## Scope retained by the audit

The construction deliberately has polygonal velocity jumps instead of
the original stable-comparable velocity characteristics and genuine
Gaussian reset mechanism. It therefore rules out deductions based only
on fixed-label visibility, equivalence, uniform Frostman estimates,
and even arbitrarily fast strong path approximation. It does not rule
out the desired trace estimate when the full actual dynamics are used.
That use remains the unresolved obligation in FRF/FMCa.
