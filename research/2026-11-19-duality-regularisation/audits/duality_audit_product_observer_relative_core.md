# Independent audit: product observer and relative small-core payment

Date: 2026-11-19. Reviewer: `/root/adjoint_duality`.

CANDIDATE_VERSION: `../notes/root_product_observer_relative_small_core.md`,
Git blob `8e42b95336c7a208ce2fd5ffe9b5061a0a537612`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate, the complete
remaining-time source input `c4d19502b439f8e5c936203ae15d5316093458c6` and its
audit `90f82f2b13da1e0808a9772a3ac2674f6fb60d85`, the complete global-height
guard/source `8640beed086a04e7a13c4191372426f749e8aa2b` and its audit
`f1e25fa750647684ec760a00c74062c2bfa4cf96`. Reconstructed P2--P21, including
the exact differentiation coordinates, full-tail Jensen sign, same-observer
curvature carrier, source absorption and hard-row law construction.

SCOPE_CHECKED_AND_NOT_CHECKED: fixed declared observer/metric/guard parameters,
then the original classical limit at fixed native exponent, then its declared
outer limit; full original receiving values and source reserves retained.
No source/overlap calibration or final colour-retention inequality is
supplied by this audit.

VERDICT: **NO_GAP_FOUND in the stated auxiliary scope**, with the finite-
proposal baseline construction made explicit in Section 4 below. This is
mathematical reconstruction, not formal verification.

## 1. An even observation Hessian and the same final carrier

Scaling the Student density gives the factor ell^(sigma-2) in P2.
Its second derivatives are even, integrable and have zero integral,
so symmetrizing their convolution with bounded f gives exactly P3.
The bound uses the full absolute paired curvature at the SAME center;
no derivative of f and no original row symmetry in its base variables
is invoked.

Restricting one convolution variable to the ell ball gives
`p_ell*p_ell>=c p_ell` uniformly. Its direction is exactly the one
needed: the single earlier velocity smoothing of R_sigma F is
bounded by the double smoothing which appears in the actual source.
Triangle inequality for R_sigma through the earlier positive factors
then gives P6 with the same final product observer.

The logarithmic-score bound of p_ell passes to its double convolution
and to positive mixtures. Therefore the curvature carrier at a
receiving point within |w|<=ell is at most a fixed multiple of its
sending value. Taylor's centered-difference formula and integration
of r^(1-sigma) on the small ball give P8, including the correct
power (r/ell)^(2-sigma). Extended nonnegative values are harmless;
the asserted finite-value inequality is the one used in the source
argument. Fixed-stage semiconcavity, the cap and guard permit the
usual local BV approximation when needed.

## 2. The changing observer is differentiated in the right coordinates

The time derivative of the kernel in P9 is taken at fixed FORECAST
coordinates (Y,V). Expressing the result through X=Y-cV introduces
the additional shear term `-V.grad_X p_k`; this term would be absent
only if one incorrectly held X fixed while differentiating the
forecast convolution. P12 includes it.

Each Student dilation derivative is bounded by its density times
the logarithmic scale derivative; the double velocity convolution
inherits this after differentiating both factors. The displayed
power/logarithmic scales have `|ell'/ell|+|k'/k|<=C/c`, and the
spatial logarithmic derivative costs |V|/k=|V|/(c ell). Thus the
pointwise bound P12 is correct in the stated interpretation.

Its integral is zero before taking the absolute value, because K_c
is a probability kernel. Subtract F at the center. P10 and the
global 2beta modulus then leave the moment
`E[(1+|W_1+W_2|)(|Z|+|W_1|+|W_2|)^(2beta)]`, which is finite
since tau>3>1+2beta. This proves P13 with the stated integrable
c power. H(c) is only used to evaluate the modulus at that time;
it is not differentiated a second time in this kernel source.

## 3. Pucci Jensen sign and reserve absorption

At fixed c every observer is a translation convolution and therefore
commutes with the frozen J_c mark shift. Writing the infimum as
`(b0 D-r_*|D|)/2` gives exactly

    P^-(P_cF)-P_c(P^-F)
      =(r_*/2)int[P_c|D_F|-|P_cD_F|]nu>=0.

The one-sided upper curvature gives the quadratic mark bound for
this Jensen gap. Comparison with the unshifted random second
difference gives its second, mark-independent bound through four
uses of the global modulus. Integrating the minimum over the FULL
radial measure proves P15. Its time exponent is precisely
`-1+r0 beta(2-sigma)-(1-beta)sigma/2`, so the strict delta_*>0
condition is correct.

The global guard input retains at least lambda/8 times the full
absolute curvature of the unsmoothed transformed field. Consequently
P16 is an available source premise with its original receivers.
Physical differentiation has c=T-t, so the observer derivative is
`-(partial_c P_c)F`; P13 legitimately pays its absolute value.
The Jensen debit and this clock debit give P17.

Returning the entire core to the midpoint raises the infimum
generator by exactly `(r_*/2)int_core|delta^2 Vobs|nu`. P8 pays
this by a structural fraction of the same convolved reserve. A
fixed small delta therefore leaves half that reserve and proves
P20. No core receiving values are deleted, and the reserve is not
replaced by a differently widened observation.

## 4. Exact hard-row construction and terminal extension

On a fixed preterminal interval let r_min be the positive minimum
of r(c). A fully explicit interlacing construction is as follows:
use the deterministic Levy row equal to b0 for |w|<=r_min and ell
for |w|>r_min; on the finite-intensity outer mark set add proposals
with acceptance rate q-ell. This nonnegative rate is bounded and
Borel in the current phase. Equivalently, one can start from a
constant stable proposal process and thin/replace its finite outer
part. A full b0 stable baseline plus ONLY nonnegative additive
proposals would not suffice where q<b0; the explicit split avoids
that ambiguity in the candidate's concise wording.

Between finitely many proposals the deterministic additive process
is uniquely specified. Successive proposal acceptance using the
current state therefore gives the actual Markov law and uniqueness
even for the hard sign. Its row equals the declared q on every mark.
The whole preterminal likelihood relative to the midpoint row is
also well-defined because its modification has finite intensity.

The preterminal laws are consistent as the interval grows. Uniform
stable characteristics give finite large-jump counts and a smaller-
jump martingale with bounded integrated second characteristic on
the whole finite horizon. Hence V has a finite terminal left limit
and X its integral; assigning that limit at T introduces no
deterministic-time jump. Preterminal uniqueness fixes the terminal
extension. No continuity of the hard selector at T is needed.

For the source estimate, the smooth product observation and the
fixed-stage semiconcave source interpretation give the inequality
at every phase for almost every preterminal time. Dynkin applies
to this exact law; bounded terminal convergence from P11 and the
focusing metric passes the observation, while nonnegative original
reserves pass by Fatou. The full row is common to both entrances.

Finally `|q-b0|<=r_* 1_(|w|>r(c))` gives P21 by the complete
outer stable intensity. On [0,T/2] its integral has the stated
Q0^(sigma/2) epsilon^(-sigma) T^(-r0 sigma) scale, with no e0
factor and no smooth-sign source reaction. This remains a finite
preterminal action certificate, not a verified closing inequality
against the colour/source losses.

ISSUES: no material mathematical gap found. The exact baseline split
above is the recommended clarification of the law construction.
