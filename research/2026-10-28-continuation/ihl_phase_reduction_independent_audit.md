# Independent audit of the exact and nilpotent phase reductions

Date: 2026-10-28. Author: /root/ihl_audit.
Verdict: NO GAP FOUND in the scoped PLE and NFR implications.

Sources read in full:

* `phase_pencil_exact_lower_dimension_embedding.md`, source
  `6f6532aac7e0831b461f9fd278ebe258e3974547`.
* `phase_pencil_nonnormal_full_target_reduction.md`, source
  `0f79c8fd927179a1d4277fb0b3ddb882931d04f7`.
* LAR at `3eff0f0e04d5e4cc4e589cece157b439af17d12e`, independently
  checked in `ihl_lipschitz_reduction_independent_audit.md`.

## A. PLE is an exact classical embedding

For C=[[I,0],[0,0]] and D=[[0,0],[I,0]], the concatenated matrix
[C D] has full row rank, while D-tC=[[-tI,0],[I,0]] has rank m
at every complex or real t. Direct multiplication gives the stated
phase (x_A-tv_A,v_A) and the nonzero symplectic commutator. Recovery
of (x_A,v_A) from this phase and t is exact.

Integrating the passive jump block gives the stated positive finite
constant c times |u|^{-m-sigma}. The lifted amplitude is even in the
full 2m-dimensional increment and has exactly the stable interval
[lambda_m/c,Lambda_m/c]. Any base values outside the original
equation region, if needed for a global kernel definition, can be
assigned the constant amplitude without affecting the equation.

For the lifted function, absolute integrability of centered second
differences pays Fubini. At each equation base, local C2 velocity
regularity gives the small-u bound on a sufficiently small receiving
neighborhood; boundedness pays its complement. No regularity of the
original far exterior is needed. Transport and collision therefore
match the original m-dimensional equation exactly. Domain projection
and restriction to passive coordinates zero pay the complete-domain
and Holder-seminorm claims. Supremum/essential-supremum norms agree.

The elementary pencil block count in PLE3 is consistent: a right
block has one more column than row and a left block the reverse, so
a square singular pencil has equally many of each. Full row rank of
[C D] excludes only a zero-index left block; the displayed pair has
m left index-one blocks and m right index-zero blocks. No analytic
conclusion is imported from that algebraic classification.

## B. NFR pays the nonnormal limiting interface

The nilpotent focal coordinate gives exactly

    B_N=v_B+x_A/N-tv_A/N,
    A_N=x_B+(t/N)x_A-(t^2/N)v_A.

Both errors are O(1/N) uniformly over the entire unit equation
cylinder. LAR supplies an amplitude with a finite individual global
base Lipschitz constant, so evaluations at the slightly displaced
base are legitimate even near the equation boundary. The constructed
2m-dimensional kernel depends only on (t,z,w), is fully increment-even,
and obeys the dimensionally adjusted stable bounds independently of N.

The same centered-difference integration as in PLE yields the exact
m-dimensional operator with the displaced amplitude acting on g at
its actual current base. The amplitude difference is at most CL/N.
Global classical phase localization gives a finite individual Hessian
bound for all needed small receiving increments. Thus its integral
error is bounded by (CL/N)(||g||_infinity+H_g), uniformly on Q_d.

The hypothesized estimate is applied to the SAME g-lift for every N.
Taking N to infinity only removes this explicit individual residual;
it does not pass an arbitrary Borel composition to a limit. The
resulting structural estimate for g is independent of its chosen
Lipschitz constant and Hessian bound. Restriction to x_A=v_A=0 is an
isometric copy of the full lower-dimensional interior. LAR's already
audited patch argument then returns the unrestricted original target.

## C. Scope retained

PLE proves an unconditional algebraic/classical reduction: a theorem
for all full-row-rank phase pairs would contain the unrestricted
problem in half the dimension. NFR proves a conditional implication
whose premise is a Holder estimate UNIFORM along the indicated
unbounded nilpotent focal family. Neither proves that premise or the
unrestricted target. A fixed safe-interval coordinate identity for
one regular pencil supplies no missing uniformity along such a family.
