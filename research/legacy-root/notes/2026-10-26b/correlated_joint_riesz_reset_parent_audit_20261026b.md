# Audit of the correlated joint Riesz-code reset obstruction

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen source: `correlated_joint_riesz_code_reset_obstruction_20261026b.md`,
`d857d21084d4e31646cac5f35e153e2a8e6352ae`.
Verdict: **NO_GAP_FOUND in JRC1--6's fixed-torus architecture scope**.

The reviewer read the complete file and reconstructed all its steps.
The actual phase variables have zero transport derivative and velocity
jump direction `(r/epsilon,-(T-r)/epsilon)`. Joint periodicity on this
ONE fixed base torus makes their generator independent of the real
lift cell. The process is explicitly global and unstopped. A physical
exit generally destroys that quotient and is not covered here.

Each product factor has four nonconstant Fourier coefficients of
magnitude eta/2. Strong lacunarity makes all product representations
unique, including those needed for first and second moments. Thus the
products integrate to one and are positive. The separate cosine means
are plus/minus eta/2, their squares have mean one half, the same-digit
mixed cosine moment is zero, and distinct digits factor at the level
of the required moments. This gives exactly the mean, variance, and
Chebyshev separation in JRC2. The largest active digit also prevents
any nonzero diagonal Fourier mode (k,k), so the sum-angle marginal is
indeed Haar despite the almost-perfect joint code.

The original lower kernel contains the uniform annulus component with
P=2pi epsilon/T and rate `lambda 2^(-1-sigma)P^(-sigma)`. Its phase
multiplier has modulus `|sin(pi z)/(pi z)|`, with
`z=(r/T)k-(1-r/T)l`. At central ages the dominant digit contributes
at least n_j/3, while all lower digits contribute less than n_j/6.
Hence |z|>=n_j/6. The squared Fourier mass with largest digit j is
`eta^2(1+eta^2)^(j-1)`. Summing after the multiplier gives a convergent
geometric series bounded by `C eta^2/n_1^2`, uniformly in digit count,
phases, and the allowed parameter refreshes. L2-to-L1 and Markov TV
contraction transfer the bound to the actual approximate priors.

For the explicit finite-shell class the reset subtraction leaves a
nonnegative residual Markov generator. One can choose the additive
small-jump cutoff below both the original cutoff and P; then the entire
asymmetric removed annulus lies in the finite-proposal region, and its
raw finite-jump contribution is accounted for exactly. Every remaining
microscopic jump stays in the residual evolution.

The last-reset decomposition is exact. Its pre-reset law at r is the
ACTUAL unconditional law, since the future absence of reset proposals
is independent of that past and the mark at r is inserted by its
constant-rate compensator. The subsequent no-reset transition is the
common residual family. Subtracting populations and contracting TV
therefore gives JRC4.2 without any TV differentiation or false
conditioning on a no-reset past. Combining it with endpoint family
separation and inverting 1-exp(-gamma Delta) proves the stated
necessary kinetic scaling bound.

The fixed-time posterior-energy inequality is also correct. After a
reset, the minimum squared prediction loss is at least one half its
Bayes classification error, namely `(1-D_R)/4`. The square triangle
inequality then gives `(1-D_R)/8-B_pre`. This holds for every measurable
destination version of the old posterior, so no receiving-density
identification or differentiability is hidden. Under the explicit q<=1/2 and B_pre<=1/32 choices the lower bound is
at least 1/32. Original kernel energy dominates the finite reset energy. An integrated upper budget remains
an explicitly separate input.

The scope is appropriately limited to persistence of the correlated
TORUS phase family. Arbitrary finite refreshes preserve the argument
only while the same epsilon, target T, and periodic state quotient are
kept. Physical lift cells may retain other information, and a decoder
near the moving resonant line or with uncontrolled Fourier mass is
not covered. This is a genuinely correlated no-residence architecture
obstruction in the correct intrinsic regime, not a general relay theorem
or a resolution of the original Holder target.

Provenance: shared mathematical development. The child proposed the
correlated family and its nonresonant support; the reviewer proposed
the original annulus reset. Both separately reconstructed the Parseval
sum and last-reset formula after exchanging those ideas. The reviewer
then checked this completed frozen proof; no blind-discovery claim is
made.
