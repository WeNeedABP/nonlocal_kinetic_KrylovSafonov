# Independent audit of FCP

Date: 2026-11-04. Auditor: `/root/kinetic_regularization`.
Target: `root_finite_clock_power_occupation.md`, frozen Git blob
`feac4a3d752890436a3c837a011a8dc894611e09`.
Supporting FBN: `root_finite_clock_block_nonconcentration.md`, frozen
`316f22e67ff9972e564def01900697857bfdecff`.
Supporting BMK: `d9479933fac674a83de5cc395096947959744770`.

Verdict: **NO_GAP_FOUND in the stated finite-activity occupation
estimate.** This audit reconstructs the proof below. It does not extend
it to an infinite small-mark component or assign a forward PDE to the
retrospective success population.

## A. Actual clock bounds and deterministic domination

The lower subchannel or total-rate compensator bounds give the stated
conditional no-event bounds, even while other marks occur. They follow
by applying the compensator identity to the survival indicator. The
last-quarter bound is conditioned at that quarter's actual left
endpoint, then averaged. These steps do not condition on a future rate
path or make accepted marks independent.

FBN's successive-event domination is sufficient for every fixed count
n: a deterministic measure upper bound for the next marked event can
be iterated at actual stopping births, retaining the ordered time
simplex. The terminal no-additional-event factor is at most one.
Removing the count cap does not alter any fixed-n inequality. Summing
the resulting kernels is justified by nonnegativity.

## B. Phase determinant, factorial, and Gaussian enlargement

On the phase good event, the first and last jumps lie in the first and
last quarters. Their time difference is at least tau/2. For fixed jump
times, the map from their two marks to endpoint `(X,V)` has determinant
`|s_n-s_1|^d`. No choice depending on the mark values is needed.

The product density upper is `C^n epsilon^(-n(d+2))`; integrating n-2
other marks gives `C^n epsilon^(d(n-2))`; the determinant costs tau^(-d);
and the ordered time simplex has volume tau^n/n!. With tau=m epsilon^2,
the product is exactly

    C A^n epsilon^(-4d) m^(n-d)/n!.

The endpoint support has velocity radius nR epsilon and position radius
nR epsilon tau around the actual free-flight source. The covariance
enlargement D_(m,n) has square-root determinant

    C n^(2d) epsilon^(4d)(m+C_*)^d.

Its normalized support radii remain bounded. Conjugation by
`diag(epsilon(tau+h_0)I,epsilon I)` bounds the source BMK covariance
uniformly, so D_(m,n)-Q_tau is positive semidefinite for a structural
constant B. Additional independent convolution contracts L^p. This
proves the coefficient in FCP9 with no hidden exp(Cn^2) loss.

The polynomial Poisson moment sum is finite and bounded by
`C(1+m)^(2d)exp(Am)`. Because m>=1, the remaining factor
`(m+C_*)^d/m^d` is structural. This establishes FCP4 for phase.

## C. Spatial determinant and the remaining ordered simplex

The selected d marks can be chosen by a deterministic rule depending
only on the ordered mark sequence. Their determinant is at least
c epsilon^d by the class assumption. For fixed marks and all other
times, the selected time variables map linearly and invertibly to the
endpoint position. The remaining n-d times retain their mutual order.
Their enlarged domain has volume tau^(n-d)/(n-d)!, even though the
constraints involving the eliminated times depend on the endpoint.
Discarding those additional constraints is a valid upper bound.

The resulting power is

    C M_0^n epsilon^(-3d) m^(n-d)/(n-d)!.

A partition over selected index tuples can contribute n^d, which is
only a polynomial loss. The enlarged spatial Gaussian has volume scale
`[n epsilon(tau+h_0)]^d`; it is a further convolution of the spatial
projection of the actual source BMK copy. The projected L^b estimate
uses the unchanged velocity second moment and the determinant-one
free-flight shear. Its constants are independent of m,n.

After putting j=n-d, the sum is a fixed polynomial Poisson moment in
M_0 m, times a fixed polynomial in m. It is bounded by C exp(C_2 m).
Thus FCP4 also holds in the spatial class.

The support normalization `R epsilon<=1` in the cited BMK can always
be met first by the fixed structural rescaling `(X,V)/max(R,1)`.
This preserves time and the exact kinetic identity and changes all
norms only by structural factors. No restriction on epsilon beyond the
stated one is needed.

## D. Source time, success layers, and interpolation

For every fixed m, the deterministic source is `s=t-m epsilon^2`.
The copied density is a density of the actual law at s with the
specified shear and Gaussian convolution. Translating source time to
target time and restricting to `m epsilon^2<t<1` preserves its
integrated norm bound.

The first-success events at a fixed target are disjoint. Their
non-nested nature is harmless: a first success at m>=2 still implies
failure of the available block m-1. Therefore its actual occupation
mass is at most C exp(-c_0(m-1)), while domination by the good-m block
gives the L^b bound C exp(C_2m). Interpolation with

    1/q=1-theta+theta/b,
    theta C_2<(1-theta)c_0

gives a summable exponential L^q bound. Positive measure domination
ensures that each first-success layer has a density, so this
interpolation is applied to the actual layer density, not merely to an
upper envelope with a potentially much larger mass.

At a target with k=floor(t/epsilon^2), failure of all available blocks
implies failure of block k. Integrating C exp(-c_0k) over the time bands
of width epsilon^2 and adding the initial band proves the O(epsilon^2)
positive remainder. Every target is accounted for exactly once.

## E. Scope retained

The verdict concerns a power occupation estimate for the two precise
finite-clock classes. Fixed deterministic mark domination is needed
for the spatial time-Jacobian calculation; a bounded continuous mark
density is needed for the phase mark-Jacobian calculation. Infinite
additional smaller jumps invalidate the affine endpoint formula.

The first-success label looks backward over a target-dependent family
of intervals. Its associated regular population is not asserted to be
an adapted killed process with a bounded birth source. Therefore this
audit does not derive a forward equation for that population, a strong
averaging compactness theorem for it, or the original Holder result.
TJK separately uses the monotone actual counter N>=3 in the phase class
to obtain such a forward interface; that is a distinct construction.

