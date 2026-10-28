# Independent audit of the fast-cell old-head obstruction

Date: 2026-10-28. Reviewer: `/root/reset_trace`, a separate worker.
Frozen source: `entropy_approximation_fast_cell_old_head_obstruction.md`,
blob `69fb052177b809c2359cb107c1f992072b49595c`.

Verdict: **NO_GAP_FOUND within the stated auxiliary scope**. The example
disproves a proposed uniform old-head response modulus based only on
ellipticity, old-shell count and radial locations. It does not contradict
LAR's coefficient-dependent modulus or produce a Holder counterexample.

## 1. The cell problem and its nonzero average

On the velocity circle the additive stable semigroup has exponential
supremum-norm decay on mean-zero functions after a fixed positive time.
This follows by the absolutely summable nonzero Fourier modes of its
transition density. Derivatives commute with the semigroup, and first
and second derivatives of a periodic function have zero mean. Its
negative semigroup integral therefore gives a bounded inverse from
mean-zero C2 into C2. The finite annulus operator and multiplication by
cosine are bounded on C2, so the stated projected fixed-point map is a
contraction for sufficiently small |epsilon|.

The sign and normalization reconstruct exactly. The projected equation
gives

    A_epsilon psi = cos + epsilon average(cos L_[1,2]psi)
                 = cos - c_epsilon.

At zero perturbation psi_0=-cos/a, whence
`L_[1,2]psi_0=Q(1)cos/a`. The contraction estimate gives
`psi_epsilon-psi_0=O(epsilon)` in C2, and consequently

    c_epsilon=-epsilon Q(1)/(2a)+O(epsilon^2).

The integral Q(1) is strictly positive. Thus c_epsilon is nonzero for
all sufficiently small nonzero epsilon, with no appeal to an unproved
smooth invariant-density perturbation.

## 2. Actual averaging and both path limits

The two finite-shell kernels are increment-even, positive within a common
strict ellipticity margin, and have literal finite-proposal constructions.
Their stable upper bounds are uniform in m. Neither an infinite-kernel
selection nor a coefficient differentiation argument is needed.

Under z=mw, the full constant stable generator and the fine shell acting
on psi(mv) give precisely `m^sigma A_epsilon psi(mv)`. The difference
between the symmetric truncation cutoffs has zero drift by evenness.
The old finite annulus contributes a uniformly bounded term before the
prefactor m^-sigma.

For the product `m^-sigma F psi(mv)`, the cross term is bounded by

    C m^-sigma int min(1,|w|) min(1,m|w|) |w|^-1-sigma dw.

Splitting at 1/m and 1 gives m^-sigma for sigma<1, m^-1 log m at
sigma=1, and m^-1 for sigma>1. These all vanish. All remaining generator
and transport terms have size O(m^-sigma): the compact velocity support
of F pays v partial_x F, while its C2 bounds and the stable upper kernel
pay the collision operator uniformly.

The martingale bracket also vanishes. The jump of the product is bounded
by a constant times m^-sigma times the sum of the increment moduli of F
and psi(mv). Its squared compensator integral is at most
`C_T m^-2sigma(1+m^sigma)=O(m^-sigma)`. Endpoint terms are bounded by
O(m^-sigma). This proves the claimed averaging in L2 on any fixed time
interval. Differences of interval endpoints, or smooth time cutoffs and
their limits, give the versions used in martingale identities. Multiplying
by a bounded past cylinder factor is legitimate by the L2 bound.

Uniform stable upper bounds give tightness, velocity-supremum beta
moments, and no deterministic-time jumps in subsequential limits.
For a fixed compact smooth test the direct fine-shell generator term is
O(m^(sigma-2)), which vanishes. The old term has the form covered by the
corrector averaging with `F=cos(x)L_E f`; since E is bounded, this F is
smooth and compactly supported in velocity. Therefore it converges to
`delta c_epsilon cos(x)L_E f` in the martingale passage. All remaining
generator terms are continuous. The identified finite-annulus limiting
problem is well posed by bounded perturbation/interlacing, so convergence
holds for the full family. Setting epsilon=0 gives the free old limit;
nonzero epsilon gives the stated effective coarse coefficient.

## 3. The difference is visible after spatial projection

For the effective family, the finite-annulus signed perturbation has
bounded total-variation operator norm. Its Duhamel/Dyson expansion is
analytic in theta on a fixed horizon, with an O(theta^2) remainder
uniform for bounded observables. The first derivative of E exp(iX_t)
is obtained by applying the backward free semigroup for lag s, then the
collision operator, then integrating against the free law at time t-s.

The backward observable is

    exp(ix+i s v) exp[-a s^(sigma+1)/(sigma+1)].

The shell generator multiplies it by -Q_E(s). Initial uniform position
remains uniform and independent of the entire velocity history in the
free law; the product cos(x) exp(ix) contributes 1/2. The velocity
characteristic at time t-s is pihat(s) exp[-a(t-s)s^sigma]. These factors
give FCO5.1 exactly, including its sign and all time powers.

The prescribed polynomial pi is a positive Gaussian mixture, so pihat(s)
is strictly positive. Also Q_E(s)>0 for every s>0. The derivative is
strictly negative at each t>0 and after integration over any positive
horizon. For fixed sufficiently small nonzero epsilon, choose nonzero
delta small enough that the linear theta term dominates the analytic
quadratic remainder. The time-integrated cosine observable then has a
nonzero limiting difference. Weak path convergence passes this bounded
continuous position observable, giving a definite lower bound on the
limiting spatial-occupation difference of the original two families.

## 4. Exact conclusion

The old coefficient cos(mv) changes with m. Its exceptional annulus,
amplitude bounds, ellipticity constants, and shell count stay fixed,
while the new annulus separates arbitrarily far from it. The persistent
macroscopic effect therefore rules out an old-head modulus uniform over
all such smooth old coefficients using only those coarse data. It does
not rule out a modulus for each previously fixed old coefficient, which
is precisely what LAR uses.

Both families have at most two exceptional annuli and a uniform finite
critical square-Dini budget. The source correctly treats this as an
actual fast-variable correlation and a limitation on a proposed stronger
recursion estimate, not as a singular occupation construction or a
failure of the repository's exact regularity target.
