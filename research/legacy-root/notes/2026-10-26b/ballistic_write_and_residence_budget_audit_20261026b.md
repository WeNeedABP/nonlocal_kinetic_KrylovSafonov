# Audit of ballistic writes and the period-free residence budget

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `ballistic_write_and_static_residence_budget_20261026b.md`,
`cafb1923c769746c791e34315e198a6769796024`.
Verdict: **NO_GAP_FOUND in BWR1--5, including BWR2a's moving-time codes**.

The reviewer read the complete source and reconstructed the following.

For `Y=X+rV`, transport cancels and each original jump contributes rw.
The large-jump intensity and truncated quadratic variation are therefore
controlled by `integral r^sigma dr`, giving the stated maximal estimate.
A core interval of length a is left by every jump with `|rw|>a`, so the
compulsory hazard integrates to `c tau^(1+sigma)/a^sigma`. The selector
is one function of current time and phase; this is correlated shear
storage and removes the initial-velocity drift restriction.

For BWR2, the common initial velocity and the original stable maximal
estimate give a deterministic interval B with whole-path exit
probability at most 1/4 for each population. One of two disjoint fixed
sets has complement of measure at least R in B. The constant-density
reset subkernel into that complement is dominated by the original
kernel, since all its displacements are at most 2R. Its total intensity
is finite even when the complement contains arbitrarily small
displacements. The stopped accepted count is at most the first-exit
indicator; compensating it gives
`p>=mu t(3/4-p)`. This proves a necessary clock ratio using no sufficient
mixing-time inference and no microscopic cutoff constant.

For time-dependent disjoint sets, the same argument is applied to each
branch's time-dependent complement D_i(r). At every r their lengths
sum to at least 2R and each length is at most 2R. Thus the sum of the
two compensator bounds is at least a structural multiple of
`R^(-sigma)t[3/4-(p_0+p_1)]`. This verifies BWR2a. The assigned sets
must be common deterministic functions of time and velocity; letting
them depend on the branch's current position invalidates this common
complement-length argument, as the source states.

For BWR3, an interval of length at most one period contains at most
one full period's assigned mass. At radius R=mP the two-sided annulus
has length 2R but assigned mass at most R, proving the uniform exit
hazard. The same estimate is local at a current source for a prescribed
moving spatial/temporal periodic gate with that uniform fiber measure
bound. Later re-entry is not controlled by first-exit residence.

For BWR4, on every interval of length `1/n_(k+1)`, the diagonal cosine
square errors are summable geometric terms. Each off-diagonal pair
ending at j has frequency difference at least n_j/2; its integral is
therefore at most `C/(ell n_j)`. Summing the j-k such pairs is again
geometric. Hence the square mean of the fine sum is `(N-k)/2+O(1)`.
On the decoder set its value must exceed `(m_*/2-theta)N`, since the
first k terms contribute at most k. Chebyshev gives local density
`C_theta/N`. Applying the annular argument inside an interval of that
fine length yields the strengthened local exit rate with the stated
power of `N n_(k+1)/rho`.

These are actual full-kernel statements, retaining all microscopic
jumps. Their main new conclusion is a necessary loss for uninterrupted
residence in disjoint velocity codes, including arbitrary deterministic
time dependence. Successful final decoding after exits and correlated
spatial recovery is a weaker requirement and is not ruled out. The
classical zero-source predictor belongs to the short write; no fixed-
horizon solution counterexample is supplied.

Provenance: shared development. The reviewer discovered the period-free
and moving-time two-population argument and the thin-set annulus bound;
the child author independently reconstructed them, supplied the
ballistic selector and local decoder geometry, and wrote the proof.
The reviewer then checked the completed frozen text and its scopes.
