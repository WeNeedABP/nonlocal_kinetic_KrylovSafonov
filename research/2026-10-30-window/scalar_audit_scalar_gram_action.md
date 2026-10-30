# Independent audit of scalar Gram decay with finite quadratic action

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Verdict: **NO_GAP_FOUND** in
cutoff_scalar_gram_quadratic_action.md (GQA),
ae9105d05414ada52e2324c29c989b9ae4b5a1a8, read in full.
Root proposed the Gram mechanism; fixed_cutoff reconstructed its
actual-law interfaces. This is a separate reconstruction.

## GSA1. The density is built from the given law

The backward likelihood has theta=a0/k-1, uniformly bounded and bounded
away from -1. Its pathwise square action under the GIVEN law is

    integral theta^2 k nu dt
       =integral (k-a0)^2/k nu dt <=(a0/lambda)A.

For a stochastic exponential Z with bounded theta and deterministic
accumulated square-action bound B, the exact identity

    Z^2=Ecal((2theta+theta^2)*(N-m)) exp(theta^2*m)

has a nonnegative local-martingale first factor. Localization therefore
gives a uniform L^2 bound exp(B) for the stopped densities. This proves
uniform integrability and unit mean, including conditionally on the
retained initial sigma field. The stated logarithm has a square-
integrable compensated part and an absolutely integrable compensator
part, so its value is finite and the terminal likelihood is strictly
positive. No expectation-only action estimate is used in this step.

The compensator under the backward change is a0 nu dt. Its physical
small-mark drift correction is absolutely integrable by Cauchy--Schwarz,
using the finite time horizon, the square action and
integral_(|w|<=1)|w|^2 nu(dw)<infinity. It vanishes by increment evenness.
No large-jump first moment is invoked. Transport is a path identity;
the absence of a continuous martingale part is preserved by equivalence.

Deterministic symmetric stable characteristics then identify the scalar
Levy increments relative to the full retained filtration, by the
conditional exponential-martingale identity. They are independent of
the initial phase, whose law is unchanged. This verifies the scalar
reference for each given actual law without rough-generator uniqueness.

Under that equivalent reference law the forward reciprocal density
has theta=k/a0-1 and action exactly A_T<=A. The same square identity gives
E_0|Z-1|^2<=exp(A)-1. Infinite activity is paid by square-integrable
truncation/localization and the strictly positive logarithm, not by
assuming a finite jump count.

## GSA2. Infinite horizons and scalar continuations

With a deterministic bound on total action over the infinite horizon,
the likelihood martingales have uniformly bounded second moments. Their
compensated logarithms have bounded total expected quadratic variation,
and their finite-variation logarithm terms have finite total variation.
Thus the limiting densities are finite and strictly positive. This
gives equivalence on the increasing full-time sigma field. Alternatively,
a finite-horizon density can simply be retained while independent scalar
increments are appended under both laws. Both extensions stated in GQA
are justified, with their distinct hypotheses kept explicit.

## GSA3. The temporal Gram kernel really decays uniformly in the initial law

For t>=s>=tau under the scalar law,

    X_t-X_s=(t-s)V_s+integral_s^t(t-r)dL_r.

The second term is independent of the full past at s. The first term
contains the fresh stable L_s, independent of V_0. Their characteristic
functions therefore give the displayed bound

    |K_n(t,s)|<=exp[-a0 c_(d,sigma)tau |n(t-s)|^sigma].

The possible characteristic function of the initial velocity has modulus
at most one. No assumption on its moment or density is needed. The same
estimate with t,s reversed follows by complex conjugation.

The absolute row AND column integrals of this kernel on any observation
interval in [tau,infinity) are bounded by

    C_sigma(a0 c_(d,sigma)tau)^(-1/sigma)|n|^(-1).

For the complex Hilbert-space adjoint, expanding the squared norm of
the integrated exponential produces K_n or its conjugate according to
the inner-product convention; the same Hermitian quadratic form and
absolute Schur estimate result. The elementary 2ab<=a^2+b^2 proof uses
both integral bounds. Duality therefore applies to every F in L^2(P0),
including a nonadapted full-path likelihood correlated with all phases.
Taking F=Z-1 proves the asserted temporal response bound.

## GSA4. Shell scaling and exact remaining scope

For an arbitrary predictable perturbation on |w| comparable to delta,
the pathwise action is bounded by C epsilon^2 H delta^(-sigma).
At H=delta^sigma it is O(epsilon^2), and |n|=delta^(-1-sigma)
makes the time-integrated Fourier response O(epsilon^2 delta^(1+sigma)).
Dividing by an interval length H gives O(epsilon^2 delta), as stated.

The observation age tau remains positive, but there is no scalar-only
buffer assumed for the actual law. The scalar Gram damping is used
after constructing the scalar reference from that actual law.
The full accumulated action must nevertheless be bounded pathwise.
Infinitely many fixed-cost shell bursts need not satisfy that condition;
small pointwise amplitude or a different Fourier/mark norm does not
replace it. The theorem supplies no such cascade bound and no complete
resolution of the research target.
