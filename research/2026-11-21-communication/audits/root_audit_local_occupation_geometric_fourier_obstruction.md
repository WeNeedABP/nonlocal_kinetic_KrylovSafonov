# Independent root audit of LGO36

Date: 2026-11-21 UTC. Reviewer: `/root`.
Frozen source: `../notes/direct_local_occupation_geometric_fourier_obstruction.md`,
Git blob `7c3c24b612927255f6c3f8873bc95534c9356009`.
Result: **NO_GAP_FOUND in the stated fixed-compact forward-law obstruction.**
The result is not a counterexample to the authoritative backward estimate.

## Exact scope and material read

I read the complete LGO36 and its exact GFO36 dependency
`4bc2d6c0d313a9735507cfd9630ac6cb69b899d1`. I independently reread
IM `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676` and CSI
`bea4f5ad4d49885a09fdae9fb51b3c94de65084d` during this run, including
the finite-shell construction and actual real-velocity maximal tails.
The new localized commutator and contraction argument were not supplied
by me. This review reconstructs them separately; GFO's earlier particle
audit is not treated as an audit of LGO's new conclusion.

## Algebra and measure checks

The slabs are disjoint because consecutive frequencies have ratio
B>=3 while their mark intervals have endpoint ratio two. Thus at each
mark the row contains at most one cosine perturbation. Its pointwise
ellipticity and full increment symmetry are exactly the target ones.
Integrating all transverse marks gives the scalar stable multiplier
with the SAME fixed positive factor in its constant and cosine parts.

The selected annuli stay away from zero for each finite N,M. A useful
explicit nonnegative interlacing decomposition is a translation-invariant
row with multiplier a0-epsilon0 on the selected slabs and a0 elsewhere,
plus the finite-rate multiplier epsilon0(1+cos(M n_j v1)) on each
selected slab. The background still has the lower bound lambda.
This validates the finite-family real process without interpreting a
signed cosine perturbation as a Poisson rate. The bounded perturbation
of the a0-stable generator remains legitimate for the separate L2
semigroup assertion.

Uniform maximal tails and the fixed compact initial support supply
one fixed box with probability at least three quarters throughout the
declared horizon. Multiplication by the fixed nonnegative eta,zeta
therefore leaves mass m0>=3/4. Neither the box nor the observation
cutoff changes the law or the physical receiving row.

For the commutator, pairing w and -w in
integral (zeta(v+w)-zeta(v)) exp(i xi(v1+w1)) k(v,w)nu(dw)
gives exactly L9. The sine term is bounded by
C min(|xi||w|,1) min(|w|,1); its radial integral on (0,1) is
integral min(|xi|r,1) r^(-sigma)dr. The cosine second difference
has an integrable C min(r²,1) bound, and all outer marks are retained.
Splitting at 1/|xi| proves the three cases in L10 uniformly in N,M.
No source derivative of the coefficient enters this calculation.

Dynkin with eta vanishing at both temporal endpoints gives L11.
The transport and eta-prime errors have uniform bounds because all
their velocity factors are on the fixed cutoff support. Dividing
by M^sigma |k|^sigma bounds the total error by C M^(-kappa) for
k!=0 and kappa=min(sigma,1)/2, including the logarithmic case sigma=1.

Every n_j is odd, so the parity transform changes the minus sign in
L11 to the positive GFO operator. Its norm on nonzero coordinates is
at most delta<1. The reference sequence is multiplied by the ACTUAL
mass m0, making the difference vanish at coordinate zero. The usual
supremum contraction then proves L13 even though the actual Fourier
coefficients are complex and need not have positive parity.

The exponential common frequency in L15 makes the uniform error at
most (3/16)a_*^N. Since a_*^N<=a_*^|S| and m0>=3/4, the stated
(3/8)a_*^|S| lower bound is conservative. Summing the distinct
zero-or-one base-B digits gives precisely (1+a_*²)^N. Taking
the largest retained frequency M_N B^N gives L17 and the exponent
in L19, with no missing factor of two.

## Localization and conclusion

For a distribution supported in the fixed interior of the auxiliary
torus chart, multiplication by a fixed smooth cutoff followed by
periodization is bounded H^{-s}(R^d)->H^{-s}(T_J^d). Equivalently,
the smooth Fourier convolution and lattice sampling argument in L18
gives that bound. The fixed support condition is essential and is
actually present here. This is not the invalid inference of an
integral Fourier lower bound from isolated large values alone.

Finite-rate bounded perturbation on L2 of the additive kinetic stable
semigroup gives finite individual finite-N norms from the common
smooth initial datum; their constants may grow with N. The Bochner
Cauchy--Schwarz estimate L21 then transfers the diverging velocity
norm to the displayed fixed-compact L2_{t,x}H^{-s}_v occupation norm.
The Besov consequence follows using any strictly larger loss still
below s_loc. The positive small-energy regime is not contradicted.

The result excludes uniformly arbitrarily small L2-based negative
velocity losses at every strict contrast. It leaves spatial-only
occupation estimates, larger structural velocity losses, and native
height-constrained estimates open. No immutable colour, bounded
classical target solution, or failure of every positive backward
Holder exponent is constructed. These scope limitations are material
and correctly retained in the candidate.
