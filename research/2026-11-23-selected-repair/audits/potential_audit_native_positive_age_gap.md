# Independent audit of the native positive-age gap

Date: 23 November 2026 UTC. Reviewer: `/root/repository_history`.
Reviewed source: `../notes/challenge_native_positive_age_gap.md`, NPG37,
exact Git blob `04987c2b2730e74e69b6e5c04a4d732b0b81adda`.
Verdict: **NO_GAP_FOUND in the stated actual-law auxiliary lower bound.**
The estimate locates possible zeros; it does not estimate the selected
repair or prove the unrestricted target.

I read the complete candidate and reconstructed N1--N15. I also read
the complete exact DCC35 source/audit `5cf0aecc91c7266e5a5dd228a410b92bfa9ee9b6`
/ `971f57c4998fad5e06cdca9f182b39d5b36fb543`, PGC35 source/audit
`d51f6af0382a6a33828fdc439d07c9addbe04fd8` /
`80b91d9b118cb35215c0cd1029a93376a3f517d7`, RTO35 source/audit
`b892602da21bb595d11a16dc13a3cc885e57455c` /
`caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`, and CFC35
`9b4d41fb047eb8281481c3d0de39505b6f4ad87a`.
The inherited compact-anchor normalization and small own entrance are
explicit inputs here; this audit does not rederive the full earlier
STF/ZBU native construction.

## 1. Actual cohort law and moment use

RTO first fixes one deterministic common feedback. Conditioning its
entrance distribution on the immutable tag gives two ordinary laws
of that SAME row. It does not create two newly optimized rows.
Applying the globally valid original own-cap source on cohort i,
with its own small entrance, proves N5 by full Dynkin. The calculation
does not start the wrong cap at H and claim its expectation is small.

The p-moment argument in N6 is valid uniformly over the declared
annulus and classical stage. For `0<p<min(1,sigma)`, the compensated
small-jump martingale has uniformly bounded expected quadratic
variation. Doob's L2 inequality followed by Jensen pays its maximal
p moment. The large jumps have finite intensity, and the p power of
their total path displacement is bounded by the sum of their p powers.
The predictable compensator pays that sum because p<sigma. No
independent-increment assumption on q is used. Increment evenness
supplies zero symmetric-truncation drift; no first moment of the full
stable velocity is inserted. Integrating V in calendar time then
controls the position supremum.

With each own low-height event of probability at least 3/4 and each
compact phase event of probability at least 3/4, their intersection
has own-cohort mass at least 1/2 and pooled mass at least 1/4. The sets
are disjoint at H>M. This proves the actual simultaneous two-population
statement at every admitted deterministic time.

## 2. The square-determinant Gaussian gap

Expanding the double integral in N9 gives exactly
`a_0 a_1-c_h^2`, including its factor one half. On E0 x E1 the
square-root determinant is `sqrt(t_0 t_1)-ell`, whose positive lower
bound in N8 follows from `t_i>=exp(-BM/H)` and fixed B,M.

The Jensen gap equals

    2(sqrt(a_0 a_1)-c_h)
       =2(a_0 a_1-c_h^2)/(sqrt(a_0 a_1)+c_h).

Both features are at most one, so the denominator is at most `2p`.
The two orders of E0 x E1 therefore give N10 with a structural
positive constant. This uses the literal output density p and remains
valid for singular priors.

For `y=Gamma^(1/2)u`, `|u|<=1`, and a source in the phase ball K,
the whitened distance is at most `1+K/sqrt(lambda_min(Gamma))`.
Thus both numerator convolutions have the claimed determinant-scaled
Gaussian lower bound. The actual p has the global Gaussian-maximum
upper bound. The determinant factor remaining in the quotient is
cancelled exactly by the ellipsoid's volume. No covariance upper
bound, source density, or phase-overlap measure is needed. This proves
N11; the harmless constant in `1+K^2/lambda_min` is absorbed into c.

The gap is invariant under a common invertible change of source and
output coordinates, so use of the current physical chart is legal.
The fixed compact-source radius in that chart is provided by N6.

## 3. Covariance scaling, averaging and signs

Undoing the free-transport chart at time t sends a future velocity
mark to `(-(u-t)w,w)`. The substitutions `u=t+tau v` and variance
mark `r=tau^(2/sigma)r'` therefore give exactly the diagonal scaling
N12 and the capped scaled law independent of t,tau. The cap remains
attached to each mark's own time.

The positive covariance event at the lower intensity a/2 has fixed
positive probability. Poisson superposition couples every higher
admitted intensity above it in the positive-semidefinite order. For
tau<=1 the smallest entry of the scaling matrix is tau^(1+1/sigma),
so N13 has exponent `2+2/sigma`, with the correct direction. A bounded
larger horizon only changes a fixed constant. The physical law and
the compact-mass populations are independent of the realized future
covariance. Consequently averaging the ENTROPY AT EACH COVARIANCE
on this event proves N14, rather than substituting entropy of a
covariance mixture.

The restored shifted gauge is exactly

    s Ibar-sR epsilon-R(1+ell)(1-s).

PGC pays epsilon by the original gray height, while the future buffer
gives `1-s<=B b/H`; both budgets are structural in the declared fixed
horizon. Thus the lower bound loses exactly `C R/H`, not a smaller
quantity. N1 follows with no hidden dependence on R in its positive
Gaussian term.

At a zero N1 implies `exp(-C tau^(-m))<=C'/L`. Taking logarithms gives
`C tau^(-m)>=log L-O(1)`, hence `tau<=C(log L)^(-1/m)`. The source
correctly identifies this as an UPPER bound on the age of a zero.
For `L=k log H`, its log-log consequence is also correct. Combining
it with a separately certified negative fine strip yields an interval
of possible ages, not an improved inverse-age current estimate.

## 4. Scope retained

NPG excludes a fixed-positive-age crossing of the earlier abstract
rare-birth type on the actual native RTO family as H/R tends to
infinity. It does not give an occupation lower bound for high gray
heights, improve their M/L maximum tail, or bound the complete excess
current near the remaining shrinking terminal layer. No repair to
the candidate is requested.
