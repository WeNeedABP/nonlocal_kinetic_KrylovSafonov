# Audit of the lacunary common-selector feature obstruction

Date: 2026-10-30. Reviewer: `/root/scalar_defect`.

Reviewed source: `current_lacunary_selector_feature_obstruction.md`, Git
blob `68e877f310801d9240768d572b30389b74f45a3b` (LSF).

Verdict: **NO_GAP_FOUND at the stated deterministic field / raw coefficient
factorization scope**. This reconstructs the actual one-field construction,
its exact modulus and curvature bounds, and the Hilbert factor lower bound.
It supplies neither an ancient PDE field nor actual occupied feature samples.

## LFA1. One frequency sequence meets all requirements

Choosing `max(1,sigma)<beta<2` simultaneously makes the C1 profile sum
and the full stable-curvature sum uniformly convergent. A sufficiently
large first frequency and a sufficiently large lower ratio make
`2 sum eta_n^(-beta)` and `sum eta_n^(1-beta)` at most one half.
The curvature integral of the nth cosine is at most a structural
constant times `eta_n^(sigma-beta)`, giving the uniform bound for
every truncation P_N. Projection of the d-dimensional stable measure
onto its first coordinate has exactly the required one-dimensional
power, with a finite dimensional constant.

At mark pi/eta_n, the principal term is exactly
`-4 eta_n^(-beta) cos(eta_n v1)`. The two tail estimates in LSF3.1
sum to at most `eta_n^(-beta)/2`. Thus a cosine with magnitude at
least 3/4 leaves the stated magnitude at least
`(5/2)eta_n^(-beta)` and has its negative sign. Because beta<2,
the ratio to the mark square grows, giving a strict saturation margin.

The successive interval construction imposes only finitely many sign
constraints at each stage. An arbitrarily large next frequency places
complete periods inside every retained interval, so both signs can be
realized on closed nondegenerate subintervals. Increasing that next
frequency also satisfies the coarser-error constraint. A fixed large
lower ratio controls all later tails. The infinite sequence can
therefore be fixed once and supplies every finite sign pattern.

## LFA2. The exact sharp modulus and both repaired branches

The clipped spatial power has difference at most `min(r^alpha,1)`.
The velocity profile has difference at most
`(alpha/2)min(b,1)` by its Lipschitz and oscillation bounds.
For r,b<=1, the integral of `alpha u^(alpha-1)` from r to r+b is
at least `(alpha/2)b`, since u<=2. For r<=1 and b>=1 its smallest
increment over the relevant endpoints is `2^alpha-1>=alpha log 2`.
For r>=1 reduce to r=1. These cases prove LSF5.2 exactly, with no
extra multiplicative sharpness loss.

P_N(0) is a global maximum, so the anchors and range follow with the
correct signs. Its x-independent velocity difference gives the full
U-curvature bound at every phase state. On the entire x=0 plane the
field is in the low active branch; on the entire x=e1 plane it is in
the high active branch. The uniform oscillation bound preserves each
branch on an open spatial neighborhood, for all receiving velocities.
The repaired field there is affine in U with slope
`1/(1-2alpha)<=2`, so its full curvature is also O(alpha).
No assertion at intermediate cap corners has been used.

## LFA3. Exact row matrix and the factorization cost

The SSN product selector is constant in its branch sign on these
neighborhoods. Dividing `D_w U=alpha D_w P_N` by its soft threshold
cancels alpha. Saturation gives precisely the two matrices
`mJ+aH_N` and `mJ-aH_N`, including their signs. Strict margins and
continuity give product neighborhoods for each sampled state and mark;
finitely many neighborhoods can be reduced to make all matrix entries
hold simultaneously.

Subtracting the two state factors and dividing by two removes the
constant baseline without increasing their norm bound. Pairing the
resulting matrix with H_N gives aN^2. Its Hilbert-valued operator norm
is sqrt(N), so Cauchy--Schwarz bounds that pairing by
`N^(3/2) B0 C0`. This proves the product lower bound a sqrt(N).
For an almost-everywhere factorization, Fubini first permits a finite
selection of good states and then common good marks within the open
patches. Thus null-set modifications of the factorization do not
evade the finite matrix lower bound.

## LFA4. Exact scope

This is a sharp-field-specific obstruction to a uniform RAW coefficient
Hilbert-factor cost, even with uniformly small pointwise full curvature
of U and of the repaired field on both branch neighborhoods. It does
not identify the law of an occupied state, provide the original PDE or
ancient martingale property, or contradict a passive-action estimate
that weights the microscopic features by their actual mark effect.
Those additional dynamic premises remain available in the original
research problem and are not removed by this audit.
