# Audit of the global constrained-power negative part and mixed height cost

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

Exact source: `../notes/root_global_saturated_power_negative_part_and_mixed_height_cost.md`,
Git blob **36e1b38c4c07c122aae7b820390862c1c18649ce** (GNP35).
Verdict: **NO_GAP_FOUND in the stated scalar, full-mark colored-current,
and mixed Euler-height scope**.

The reviewer authored the cited SCW scalar and independently obtained
the exact scalar minimum while discussing this route; the following
review reconstructs all constants, full-tail and mixed-moment steps,
without claiming independent origin of every input.

## 1. Scalar minimum and quadratic/cap bound

The first branch of F decreases up to h. On the second branch,
`F'=exp(-z/(k-1))-M^k exp(-z)` has its unique zero at
`z_*=k(k-1)log M/(k-2)` and changes from negative to positive.
At that zero the two exponential terms agree, giving G2 exactly.
The M=1 endpoint has zero minimum at z=0.

Differentiating its negative gives
`k[1-M^(-(2k-2)/(k-2))]`; the exponent lies between 2 and 3.
Integration of `1-M^(-a)<=3(1-1/M)` proves the first G3 bound,
and `log M>=1-1/M` proves the second. On z<=h the cosh bound
gives `M z^2/(k-1)`. On z>=h, the cap bound and
`(M-1)/M<=log M<=z/(k-1)` give `3k M z^2/(k-1)^2`.
For k>=4 this is at most `6M z^2/k`. Taking the minimum with
G3 yields G4 with its stated common constant 6.

## 2. Actual Gaussian ratios and full stable integration

The Gaussian source tangent has the correct signs
`log s_+>=w.m-b_w/2`, `log s_->=-w.m-b_w/2`.
Monotonicity and the logarithmic Lipschitz constant M cost M b_w
for the pair. Independently the complete scalar floor costs
`2[1+k(M-1)]`. Combining the two genuine bounds using
`min(A+B,C)<=A+min(B,C)` proves G6; it does not replace an outer
receiver by a Taylor approximation.

The integral of `min(A(w.m)^2,B)` is a structural constant times
`A^(sigma/2)B^(1-sigma/2)|m|^sigma`. With A=M/k and
B=k(M-1)^2/M, this gives exactly the first factor in G7.
The second factor follows from the radial counterpart with
A=M kappa^2 and B=2[1+k(M-1)]. The outside factor 1/2 and row
upper bound are included in the structural constant. Conversion
to G8 uses one common factor u^(k-1), with no missing power of u.
Both expressions integrate the entire stable mark space.

## 3. Mixed Euler quantities

At a fixed height level and fixed k,
`partial_(log L)log(u_i^k)=k(1/u_i-1)`. The true Euler identities
therefore give A=2pE_L and B=partial_(log L)E_L exactly.
Since M=1/u=1+b_i/k, the first Holder comparison is precisely G10.
For the score term, the algebraic identity displayed before G11
is exact; `b_i^2/M<=k b_i` follows from M-1<=M. Holder then
gives the factor k^(-sigma/2), S^(sigma/2), B^(1-sigma/2).
Thus the mixed cost G12 follows without replacing an Euler-weighted
height by an ordinary source-height expectation.

The score m is the true backprojection conditional mean. Replacing
its square by the larger conditional joint square is legal by
Jensen; reversing that replacement is not. Zero-color sources are
handled by the original complete products and their nonnegative
incoming births, as stated.

## 4. Scope

The proof bounds the colored part of the full current from below.
It has not estimated the base current or covariance copy and has
not turned the pointwise sublinear dependence in k into a relative
entropy bound. Its retained level derivative and score energy must
still be paid on the actual law. No NCF current criterion or full
target conclusion follows solely from G12.
