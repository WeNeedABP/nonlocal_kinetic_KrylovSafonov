# Audit of the universal stationary Markov Stein realization

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited file: `root_universal_markov_stein_realization.md`, Git blob
`1f43e4e251e40b96d9b2bfac37e827fccf7dbe1f`.
Verdict: **NO GAP FOUND in the stated stationary all-parameter Markov
realization and actual progressive endpoint projection scope.** No
arbitrary-start martingale-problem uniqueness is claimed or needed.

## 1. Forms, Gaussian compactness, and the resolvent limit

The common domain H1(g) is dense in each L2(p), and the bounds on f and
tau make its form norm uniformly equivalent to the Gaussian Sobolev norm.
It is therefore closed. The weak-gradient contraction chain rule gives
the Markov property. The shifted weak equation is coercive, so its unique
solution has the stated self-adjoint resolvent identity. Equivalently,
one may define the nonnegative self-adjoint operator from the inverse of
the lambda=1 resolvent; the identity makes the definitions consistent.
The negative-part and upper-truncation tests prove positivity and the
L-infinity resolvent bound. Constants belong to the form domain and have
zero form energy; hence the semigroup preserves one and, by symmetry,
preserves p. No heat kernel or arbitrary-start diffusion theorem enters.

The Gaussian compactness estimate has the correct sign and constants.
Integration of div(z u^2 g) gives

    integral |z|^2 u^2 g = d integral u^2 g
                            +2 integral u z.grad u g,

and Young's inequality gives UMR4. Gaussian Sobolev cutoff/mollifier
density extends it to the complete form domain. The resulting uniform
L2 tails, together with ordinary compact Sobolev embedding on bounded
balls where g is bounded above and below, give compact H1(g)->L2(g).
Thus the global compactness invoked in UMR3 is valid.

For u_n solving the varying-weight resolvent equation, coercivity gives
a uniform H1 bound. Strong L2 convergence along a subsubsequence and weak
gradient convergence then suffice: for a smooth compact phi, boundedness
and L1 convergence of f_n tau_n imply strong L2 convergence of
`f_n tau_n grad phi`. The other factors are fixed smooth tests or strongly
converging L2 inputs. Multiplication by f_n converges strongly on each
fixed L2 function because f_n is uniformly bounded and converges in
measure. All terms therefore pass to the limiting weak equation. Density
extends the equation to the full form domain, and uniqueness identifies
every subsubsequence limit. This proves the full resolvent convergence,
including varying strongly convergent right-hand sides.

## 2. Semigroups and a universal stationary path-law kernel

The multipliers sqrt(f_n/f) are isometries of the varying L2 spaces into
the fixed limiting space. They and their inverses converge strongly on
L2 by uniform boundedness and convergence in measure. Their derivatives
need not be controlled: they are used only to conjugate the operators,
not to identify a common Sobolev domain for the conjugated forms.
The resolvent convergence therefore becomes ordinary strong resolvent
convergence in one Hilbert space.

For nonnegative self-adjoint operators, the scalar spectral error of the
Euler approximation `(I+tA/m)^(-m)` tends to zero uniformly over the
nonnegative spectrum. At fixed m, strong convergence of the bounded
resolvents passes their finite product. Taking m afterward proves UMR7
without any unproved coefficient convergence theorem.

The iterated stationary semigroup formula passes from the innermost test
outward by the varying-input L2 convergence. Multiplication by bounded
tests is bounded on L2, and the Markov contractions keep all intermediate
functions uniformly bounded. The final stationary integral passes by the
L1 convergence of f_n and strong L2 convergence of the bracket. Hence all
finite-dimensional distributions converge to those prescribed by P_f.
The established stationary path tightness gives continuous-path limits;
rational-time finite-dimensional distributions determine their law. Every
subsequence has the same limit, giving full-sequence convergence for each
individual f. Pointwise weak limits of the already Borel smooth-law maps
are Borel into the Polish path-probability space.

The limiting iterated formulas prove the Markov property relative to the
natural stationary past by a monotone-class argument on cylinder tests.
They also retain stationarity and reversibility. An abstract transition
kernel at every exceptional deterministic point is unnecessary: all
conditional statements are under the stationary law. For any parameter
probability pi, pointwise path-law convergence and dominated convergence
identify its joint limit as pi(df)R_f. This is consistent with, and
strengthens, the audited SDR construction.

## 3. Exact Borel generator and actual progressive projection

The distributional first-divergence identity gives, for compact smooth
phi, the integration-by-parts formula

    -A_f phi = .5 tau_f:D^2 phi-.5 z.grad phi.

The right side is bounded and compactly supported. Thus phi belongs to
the operator domain, and semigroup conditioning proves its martingale
problem under the stationary path law. Localized coordinate and quadratic
coordinate tests identify drift -Z/2 and bracket tau_f(Z)dt. The existing
continuous path law and SDR entrance argument then give the genuine
dilation martingale. Positive-time Markovness is preserved by this
invertible space/time change.

For an actual attached bridge, conditioning on its frozen prehistory and
clock gives exactly this stationary-to-dilation law. Endpoint-disintegrated
attachment makes the remaining original path independent of the auxiliary
bridge conditional on its actual endpoint. Its original-future payoff
therefore first reduces to psi(Y_1). The auxiliary past through u is the
stationary OU past through log u, so the Markov property gives UMR11 with
semigroup time -log u and the stated spatial normalization. This is the
progressive conditional expectation, not only a single-state projection.

There is no entrance-filtration gap in the stated payoff estimates. EIC's
L2 decay makes this Doob projection converge to the conditional incoming
mean as u decreases to zero, also for the ordinary right-continuous
martingale version. Its initial value in UMR12 is consequently the stated
B_0. Square-integrable martingale isometry bounds its total predictable
bracket by the conditional variance. The argument does not assert that
all martingales of the rough diffusion have a pointwise gradient
representation, nor does it infer continuity of the Doob process solely
from continuity of Y. Those limitations are correctly retained.
