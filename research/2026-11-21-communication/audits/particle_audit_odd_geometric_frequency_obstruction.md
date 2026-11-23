# Independent audit of GFO36

21 November 2026 UTC. Auditor: `/root/height_particles`.

Candidate: `../notes/direct_odd_geometric_frequency_negative_sobolev_obstruction.md`,
exact Git blob `4bc2d6c0d313a9735507cfd9630ac6cb69b899d1`.

**Verdict: NO_GAP_FOUND in the stated stationary periodic and global
real-velocity negative-regularity scope.** No fixed-compact version,
dimension deficit, spatial concentration, or backward target
counterexample is certified or claimed.

## 1. Independent source and provenance check

The auditor asked whether the older invariant-measure construction
already quantified arbitrarily small negative velocity losses. That
question preceded the author's new argument; the auditor did not
co-develop its parity, digit, or Fourier-thickness calculations.

The following exact original sources were independently fetched and
read in full for this review:

* `research/legacy-root/notes/undated/invariant_measure_probe.md`,
  `f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676`.
* `research/2026-11-03-window/alternative_common_start_phase_density_obstruction.md`,
  `bea4f5ad4d49885a09fdae9fb51b3c94de65084d`.

IM Section 2 supplies a unique smooth invariant circle density for
EVERY finite disjoint integer shell list, together with the exact
stationary Fourier equation and a rate independent of the list for
uniform destination reset. Its later qualitative frequency selection
is only used for the separate entropy and concentration statements.
Thus the candidate legitimately changes that selection to one fixed
odd geometric list without inheriting an unproved entropy claim.
CSI supplies the real full-dimensional projected construction and
the actual even-row maximal tail; its fixed accuracy is strengthened
quantitatively in GFO rather than silently reused.

## 2. Exact parity and the positive bounded fixed point

For n_j=B^(j-1), with odd B>=3, the intervals [1/n_j,2/n_j) are
disjoint. Hence the row lies in [lambda,Lambda] and is increment even.
For k!=0 the shell coefficient r_j(k) is the selected-shell integral
of (1-cos(k w)) divided by its full stable integral. Its nonnegativity
and the estimate sum_j r_j(k)<=1 follow directly, with no cancellation.

The actual Fourier stationarity identity is

    m(k)=-(delta/2) sum_j r_j(k)[m(k+n_j)+m(k-n_j)].

Since every n_j is odd, c(k)=(-1)^k m(k) changes its right side to
the positive expression in G6. Treat c(0)=1 as fixed. The map on
bounded sequences indexed by nonzero integers is affine, with
nonnegative real linear part and nonnegative boundary inhomogeneity.
Its linear operator norm is at most delta<1, including after terms
that reach zero have been removed from the variable coordinates.
Iteration from zero therefore yields a nonnegative real bounded
fixed point. Uniqueness by contraction identifies it with the actual
Fourier sequence. This verifies G7 for all integers, without assuming
Fourier positivity of an arbitrary invariant measure.

## 3. Digit paths and the stationary thresholds

For a subset S, remove its largest base-B digit first. At every step
the ratio k_S/n_max lies in [1,B/(B-1)], where q(r)/(c_sigma r^sigma)
has a strictly positive minimum. Keeping just that one nonnegative
term of the fixed-point equation gives a factor at least a_*.
After |S| steps the path reaches the fixed coordinate c(0)=1.
Therefore |m(k_S)|>=a_*^|S| exactly as stated.

All subset sums are distinct, lie between zero and B^N, and include
the empty subset. Summing their squared lower bounds gives the full
factor (1+a_*^2)^N. On that frequency interval the Sobolev weight is
at least 2^(-s)B^(-2sN). This proves G11 and the strict positive
threshold G12.

An inhomogeneous B_(2,infinity)^(-s) bound with s>0 controls the
squared L2 mass of a smooth low-frequency cutoff at radius R by
C_s R^(2s): sum the dyadic L2 bounds, or use their finite-overlap
square sum. Taking R comparable to B^N contradicts the same lower
bound. The claim is correctly restricted to the L2-based scale.
No statement about B_(1,infinity) or all positive Riesz orders is
inferred from it.

## 4. Infinite nested stationary probability

For a smooth periodic test, evenness pairs the small increments.
Each omitted shell contributes at most
C||phi''||_infinity n_j^(sigma-2), whose geometric tail is bounded
by the right side of G13. This is a uniform source-variable estimate.
It gives a continuous infinite-row generator of such a test as a
uniform limit of the finite generators.

For any weak subsequential limit of pi_N, pass its stationary test
identity using that uniform convergence and weak convergence against
the continuous limiting generator. The infinite Fourier fixed-point
map is still well defined on bounded sequences, since its row sums
are at most delta, and is still a contraction. It follows that all
weak subsequential stationary probabilities have the same Fourier
coefficients. Hence the full sequence converges weakly.

Each fixed finite subset coefficient bound passes to the limit.
In particular the single-digit coefficients stay at least a_*, so
the limiting measure cannot be absolutely continuous by the
Riemann--Lebesgue lemma. Summing the first N subset coefficients of
this one limit proves its infinite H^(-s) norm in G12. None of this
proves pure singularity or a Hausdorff-dimension deficit, and the
candidate explicitly avoids both conclusions. An infinite-row
martingale-law construction is unnecessary for these stationary
identities or for the following finite-N laws.

## 5. Literal real laws, mixing accuracy, and Fourier thickness

For each finite N, the d-dimensional coefficient
k_N(v_1/ell_N,w_1/ell_N) remains within the exact same ellipticity
bounds and is even under w -> -w. All nonconstant perturbations are
supported outside a positive mark ball, so the finite-proposal
interlacing applies. Integrating transverse marks gives
c_(d,sigma)|w_1|^(-1-sigma), hence exactly the scalar first-coordinate
generator with the fixed time factor c_(d,sigma). Its finite-shell
uniqueness identifies the projected law, rather than presuming the
full law lives on a velocity torus.

The circle destination-reset rate is gamma_d ell_N^(-sigma).
Thus G17 gives total-variation error

    exp[-gamma_d ell_N^(-sigma)t0]=(a_*/2)^N/4.

The characteristic-function error is at most twice this value. For
every subset cardinality m<=N it is at most a_*^m/2. Therefore G18
holds uniformly on the entire physical time interval [t0,T], even
for the exponentially smallest coefficient. The required ell_N is
only of order N^(-1/sigma); it does not change lambda or Lambda.

The original full even row gives the uniform maximal tail
P(sup_(t<=T)|V_t|>R)<=C R^(-sigma), after accounting for the fixed
compact initial support. Integrating this tail proves G19 for every
0<beta0<min(sigma,1). The elementary estimate
|exp(iu)-exp(iv)|<=C|u-v|^beta0 then gives G20 in all d frequency
variables, with a constant independent of N and ell_N.

At the subset frequency k_S/ell_N, the coefficient has size at least
a_*^m/2. A ball of radius c a_*^(m/beta0) therefore retains size at
least a_*^m/4. The radius constant can be chosen <=1/4, and the
centers are separated by at least 1/ell_N>=1 for large N, so these
balls are disjoint. Their contributions to the Fourier integral
have amplitude squared times volume proportional to

    a_*^(2m) a_*^(dm/beta0).

The Sobolev weight throughout their union is at least
C ell_N^(2s)B^(-2sN). Summing all subsets proves exactly G22 with
the exponent 2+d/beta0. Its exponential factor beats the polynomial
ell_N^(2s) whenever s<s_real, uniformly for t in [t0,T]. This also
proves divergence of the time-integrated squared norms.

For clarity, each finite-N real velocity density does have finite
individual L2 norm from the chosen smooth compact initial law.
The additive small-jump semigroup is an L2 contraction. At a finite
proposal its accepted and rejected density terms have combined
operator norm bounded by a fixed finite constant, since they are
multiplication followed by translation. Averaging that constant to
the Poisson number of proposals gives a finite bound depending on N.
This verifies the candidate's finite-norm convention without any
uniform claim. Smoothness follows similarly from the finitely many
smooth source coefficients, but is not required for the lower bound.

Finally, a uniform inhomogeneous B_(2,infinity)^(-s)(R^d) bound
would imply a uniform H^(-(s+eta)) bound for every eta>0. Taking
s+eta<s_real proves its stated failure in the same strict range.

## 6. Exact consequence and limitations

The construction uses one fixed smooth compact phase start, one fixed
ellipticity tuple with strict contrast, and the literal identity
X_t=X_0+integral_0^t V_r dr. It disproves a proposed uniform
arbitrarily small L2-based negative velocity loss for the unrestricted
row class, including on a positive time buffer in the global velocity
norm. The fixed tuple, common initial data, and physical normalization
are all retained.

The Fourier balls do not imply a fixed-compact localized norm lower
bound; tail probability alone would not preserve their tiny high
frequency coefficients. Nor does this construction prove spatial
occupation concentration or irregularity of backward kinetic
solutions. Those boundaries are explicit in the frozen candidate and
remain part of this verdict.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
