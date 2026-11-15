# Version-specific review of the many-satellite Shannon obstruction

Date: 2026-11-15 UTC. Reviewer: /root/independent_route.
Status: **CHECKED / NO_GAP_FOUND in the stated auxiliary scope**.
This is a written mathematical check, not formal verification.

## Binding and collaborative provenance

Reviewed the complete MSN version 1 note,
`../notes/lag_many_light_satellites_make_the_shannon_source_negative_at_every_order.md`,
Git blob `6c85c5498a6ccf7a064f6d43390b94508dceab8a`.

The reviewer supplied the mixed-Hessian formulation and found numerical
negative Cauchy examples. The reviewer and lag worker then concurrently
derived the one-dimensional many-satellite argument; the logarithmic
spacing schedule and a balanced-source extension were also discussed
before this review. Root supplied the dimension extension. This is
therefore a coauthor's version-specific verification, not an independent
blind discovery. The checks below reconstruct the complete written
d-dimensional proof, including all denominators and tails.

## 1. Finite functional and actual positive source direction

For a fixed compact finite positive prior, critical-kernel comparison
bounds log P by C+d log(2+|x|). The full probability face has a finite
logarithmic moment. Thus F=int Q log P is an ordinary finite real number.
The two-color identity B=F(total)-F(color zero)-F(color one) has only
finite terms and the mixed derivative in MSN3 is algebraically correct.

Positive endpoint atoms give the uniform bounds

    p_s K_y/P <= p_s/m_y,
    p_y K_s/P <= p_y/m_s,
    K_s K_y Q/P^2 <= Q/(m_s m_y).

They also hold along the finite segment mu+t delta_y, with Q bounded
by one fixed integrable density. This proves the mixed derivative's
continuity. The first derivative's logarithmic term is dominated as
above. Integrating the mixed derivative in t therefore gives MSN5
for a positive, single-color source. It is not a signed source or an
unjustified interchange of infinite output entropies.

## 2. The positive terms are bounded independently of the satellites

Using only P>=K_0+2K_y is valid because all added satellites are
positive. On |x|<=L/2, K_y/P<=C L^-d(1+|x|)^d, while the
complementary ratio is at most 1/2. The complete stable tail gives
O(L^-beta). The analogous argument around y pays the second term.
Integrating the truncated d-th moment gives exactly the three cases
in MSN7: L^-beta, L^-d log L, or L^-d according as beta is below,
equal to, or above d. No untruncated d-th moment is used.

## 3. The grid estimate retains every parent in the posterior

There are N=m^d satellites of mass epsilon=L^-d, with
L=m(log m)^2. The rectangular grid has minimum separation comparable
to L/m, which tends to infinity. Unit balls around its centers are
therefore disjoint for sufficiently large finite m. All their distances
from either endpoint are bounded above and below by positive multiples
of L, with constants depending only on the fixed dimension.

For a point in one such ball, a grid shell of index radius r contains
at most C_d r^(d-1) other centers, each at distance at least
c_d(L/m)r. The critical decay therefore gives

    sum_(k!=j) K(x-z_k) <= C(m/L)^d log(2+m).

Multiplying by epsilon yields

    C L^-d (log m)^(1-2d),

which is o(L^-d) in every integer dimension d>=1. Including the
endpoint terms and the center's own term proves P<=C_* L^-d on
all unit balls. Thus the denominator contains the complete prior;
there is no favorable deletion of the other satellites.

On each ball the face density Q is at least c epsilon by the positive
unit-ball lower bound of p. Together with K_0,K_y>=c L^-d this gives
a lower bound c L^-d for the negative Hessian integrand. Restricting
that nonnegative integrand to the disjoint balls is legitimate and
gives Neg>=c N/L^d=c(log m)^(-2d). This exceeds every positive bound
in MSN7, because those decay as a positive power of m, possibly
multiplied by a logarithm. Hence MSN16 holds for one sufficiently
large finite m at every fixed d and beta>0.

The order of choices is sound: fix d,beta; choose one finite m and
its finite grid; then choose one sufficiently small positive opposite
color mass n. No infinite grid, zero source mass, or changing structural
tuple is used as a purported counterexample.

## 4. Balanced sources and priors

Each fixed original cluster has two positive compact color measures.
Critical-kernel comparison makes their potential ratio globally bounded
above and below. Translating and reversing colors preserves uniform
ratio bounds independently of the separation R; summing the clusters
preserves those bounds. The source log term is therefore uniformly
bounded against its probability face.

The original source atom supplies a uniform inverse-mass bound for
both rational source ratios. Same-cluster face terms converge by fixed
integrable domination. For the other cluster, translating the variable
back to that cluster leaves a fixed integrable face density, a local
positive denominator, and a source kernel tending pointwise to zero.
Dominated convergence therefore pays the entire remote tail. This
proves that both source derivatives converge to the same strict negative
value. Equal source masses and equal total prior color masses are exact
after the bit-reversed doubling. They do not rely on an approximate
balance or a discarded remote face.

## 5. Finite compensation and precise scope

The centered Shannon perspective is integrable by the NCD signed-shift
bound and the compact-prior ratio bounds. Differentiating at positive
reference age gives a partial_a D=B-MH, with the ordinary centered
signed mass integral equal to zero. This agrees with the checked SSN
calculation in every dimension. The finite compensated entropy is the
integral of the positive face over a finite logarithmic age interval.

For the fixed finite construction, the same endpoint domination is
uniform on a positive age neighborhood. Stable faces have a common
integrable tail there. The source derivative is consequently continuous
in age, and its strict negative value persists on a sufficiently short
nonzero age interval. MSN18 follows by differentiating that finite
integral. The balanced construction has the same properties.

The theorem rules out universal positive-source monotonicity of this
Shannon repair for every reference order and dimension. It supplies no
actual low-work kinetic population, no synchronized near-bit field,
and no bounded classical solution contradicting the target. The proof
correctly retains those limitations. No remaining mathematical gap was
found in MSN1--18 at the reviewed bytes.
