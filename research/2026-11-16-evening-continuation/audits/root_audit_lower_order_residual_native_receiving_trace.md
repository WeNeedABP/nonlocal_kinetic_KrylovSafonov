# Independent audit of the lower-order residual native trace

Date: 2026-11-16 UTC. Reviewer: /root.

CANDIDATE_VERSION: LOR26 v1,
notes/challenge_lower_order_residual_native_receiving_trace.md,
Git blob 4285c7695af42592a912deba344573690d0e7be7.

REVIEW_MODE: separate-worker written reconstruction of the complete
candidate. The FNT Gaussian geometry and ground identity had already
been reconstructed independently in this run. The reviewer reopened
NLA4 in full to check the exact smooth-stage premise rather than
assuming Borel-row smoothing. This is shared-context mathematical
review, not formal verification or external certification.

VERDICT: NO_GAP_FOUND in the stated native smooth-stage proper class.
The extra uniform lower-order moment K_theta, the fixed reward gap,
and the original smooth-stage order are essential. This audit does
not add a general Borel-row existence or uniqueness theorem.

## 1. Actual pointwise smoothing and the lower-order forcing

The additive kinetic increment, conditional on the stable subordinator,
is Gaussian with covariance from the two directions (h-r,1). Its
initial-velocity derivative is along (h e_j,e_j), so the spatial
shear is included. Restricting subordinator mass to the two separated
intervals in LOR10 gives a uniform inverse bound on the rescaled
covariance. Negative moments of their masses give the stated second
Gaussian-score moment. Cauchy--Schwarz yields the pointwise initial-v
second derivative estimate, even when the terminal function has
arbitrary bounded dependence on x. Interpolating the bounded and
second-derivative estimates proves the full second-difference
Zygmund bound for every beta<2. The raw Levy normalization is
correctly included through kappa0=c_(d,sigma)a0.

Original evenness permits L_bF to be written as a paired second
increment. On small marks beta>theta makes |w|^beta<=|w|^theta;
the declared residual moment therefore pays its entire absolute
integral. On the complete large tail the residual is bounded by
a structural constant and the Levy mass is finite. This proves
LOR12 without a derivative of the coefficient. The natural row is
not treated as even: the conjugation and its canonical drift remain
exactly as in NLA.

## 2. The Volterra absorption is pointwise and noncircular

For each fixed native smooth stage, NLA4 supplies finite global
C_b^k bounds for the actual backward fields with smooth terminal
data, with constants allowed to depend on that stage. Its small
jump flow has the required derivative moments, and its large
natural row is a bounded perturbation at every C_b^k level. The
unbounded linear kinetic drift is handled by local time continuity
and localization, as specified there. Thus the individual weighted
Zygmund supremum used to start LOR's absorption is genuinely finite.

For F_i=g|U-i| the affine dependence on the fixed bit gives the exact
same-law equation. Since F_i is bounded by g, the zero-order forcing
is uniformly bounded. The paired residual bound and additive
smoothing give the displayed Volterra inequality with exponent
q*=beta/sigma<1. The beta integral is

    int_0^a (a-u)^(-q*)u^(-q*)du
           =a^(1-2q*)B(1-q*,1-q*).

After multiplication by a^q*, its supremum on [0,ell] is the factor
ell^(1-q*) used in the proof. Choosing ell from LOR6 makes its
coefficient at most one half. Absorption is legitimate because the
supremum was already finite at the fixed stage; the resulting bound
removes all of those individual derivative constants.

For an actual backward test P^g_(s,t)f_t, the argument first takes
smooth bounded terminal f_t and uses NLA4 again. It does not assert
unproved regularity for Borel terminal functions. This is sufficient
for the subsequent signed-measure duality. The estimates hold at
every initial x, so an atomic parent is permitted.

## 3. The Student envelope and the exponents

The envelope and bounded shifts give

    |delta_w^2 F(v)|<=CA min(g(v),L|w|^beta).

For g(v) comparable to <v>^(-m), m=d+sigma, splitting the v integral
at radius u^(-1/m) gives both inner and outer contributions of
order u^(2-d/m). Thus chi=2-d/m is exactly the exponent in LOR19,
and chi is strictly between one and two.

Plancherel applied to the SQUARED second difference gives the
|xi|^(2beta') seminorm for every 0<beta'<2. Its small-mark radial
integral converges precisely when beta chi>2beta'; the large marks
are paid by the ordinary L2 envelope. This verifies the full-velocity
Sobolev gain, including beta>1. Replacing the second difference by
a first-difference formula there would not have been valid.

The choices in LOR4 exist because theta<sigma and chi>1. They give
beta'>sigma/2 and beta'<beta chi/2<sigma, so p lies in (0,1/2).
Interpolation with the actual receiving L2 error raises the high
norm cost ell^(-beta chi/sigma) to power sigma/(2beta'), producing
exactly ell^(-r), r=beta chi/(2beta'). The source power is
p=1-sigma/(2beta'). These are the stated exponents.

The full constant-reference ground identity has a PLUS potential
on its right side. Expanding both energies on a finite symmetric
annulus gives that sign. The uniform truncated Student potential,
finite F energy, monotone convergence on the nonnegative weighted
energy, and dominated convergence on the potential justify the full
identity. Bounding the actual row above before symmetrizing avoids
any false sender/receiver symmetry. Integrating the same source
points and bits and applying finite-mass Jensen proves LOR7.

## 4. The actual propagated cross and the killed gain

At beta'=sigma/2, the direct envelope-to-Sobolev estimate for the
actual backward test has energy norm (t-s)^(-a), where

    a=beta chi/(2sigma) in (1/2,1).

This singularity is integrable. Minkowski in terminal time and the
same full ground identity bound the source-receiver energy of the
actual backward potential by C||f||_infinity^2. No reference future
replaces the actual law in this step: the reference only estimates
its already identified smooth-stage backward field.

On each finite physical mark annulus the cross source and its
actual evolution are ordinary finite signed measures. Cauchy--Schwarz
in the complete source/mark measure bounds their pairing with every
smooth compact full-phase test. Their total variation is the supremum
over such tests. The same bound for annular differences uses the
omitted receiving energy, which tends to zero by LOR7. Thus the
actual measures converge strongly in total variation, and only then
is the bound extended to bounded measurable tests.

Exponential killing integrates h^(-a) to Gamma(1-a)k^(a-1).
Multiplying by the recent rate k gives k^a. The zero-order term
has the smaller k^(-1) potential cost. This verifies LOR8--9 and
the compatible polynomial h choice at their precise cross-source
scope; it does not pay the separate immutable main source.

## 5. Strictness and remaining premise

The example b=epsilon A(z)|w|^gamma on |w|<=1 has infinite absolute
activity when gamma<=sigma, yet the theta-weighted moment is finite
when theta+gamma>sigma. Thus this really extends the finite-activity
trace mechanism. A finite squared residual moment also suffices
by Cauchy--Schwarz with any theta>sigma/2. In contrast, a principal
contrast persisting on all small scales violates every theta<sigma
moment, and no target assumption bounds K_theta.

The proof is uniform in individual smooth-stage derivatives, not in
a diverging K_theta. The all-order original target, general Borel-row
existence, and the remaining HBT immutable source are not established.
These limitations are explicit and remain after the audit.
