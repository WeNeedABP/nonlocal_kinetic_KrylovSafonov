# Audit of the equivalent Bessel matrix flux

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited file: `clock_equivalent_bessel_matrix_flux.md`, Git blob
`db483d06a0fa9cd04d50370a720aef2332b954e5`.
Verdict: **NO GAP FOUND in the stated finite-horizon equivalent-law and
exact Bessel-flux scope.** The immutable-bit contradiction and the original
regularity target are not proved by this result.

## 1. The marked likelihood is legitimate and strictly positive

The multiplier is attached to the original Gaussian variance Q. Its
small-Q expansion is `chi_R(Q)-1=(1/alpha-1)Q/R^2+O(Q^2)`, and its maximum
is finite. Thus both the absolute compensator correction and the forward
entropy integrand in BMF3 are integrable against `Q^(-1-alpha)dQ`, for
`0<alpha<1`. At large Q the latter integrand tends to one, which is
integrable on that range. Changing variables Q=R^2 r gives the stated
R^(-sigma) scaling.

Under the original actual law, the small-Q sum of Q has finite expectation,
so the small-Q sum of absolute log chi_R is finite almost surely. There are
finitely many marks above any fixed positive variance, and each individual
log chi_R is finite. Consequently the untruncated exponential is finite
and strictly positive, even though the expectation of the large-Q negative
logarithm may be infinite.

For each finite Q truncation the intensity and likelihood ratio are bounded
on a finite-rate mark space. The finite marked likelihood is therefore a
true martingale conditionally on the initial sigma field. Its entropy under
the changed law is exactly the expectation of the predictable integral of
`chi log chi-chi+1`; the bound on the original predictable row makes this
uniformly bounded, including along histories produced by the new law.
Uniform integrability and the pathwise limit prove expectation one for
BMF4. The limit is a true likelihood martingale on all time prefixes. Finite
truncation of bounded predictable marked tests identifies the compensator
BMF6. Strict positivity implies mutual absolute continuity on the fixed
finite horizon; no inverse-entropy condition is needed.

The velocity drift assertion is understood with the stated symmetric
bounded truncation function. Its correction is absolutely integrable:
small Q contributes at most a constant times `Q * sqrt(Q)` before the
Q^(-1-alpha) factor, and large Q has finite intensity with bounded
truncation. Oddness then makes the correction zero. No assertion of an
absolutely integrable untruncated large-jump first moment is required.
The original path relation X'=V and already-established pathwise tag
identities are preserved by equivalence. This does not transport a
prelimit O(alpha) estimate quantitatively.

## 2. Exact kernel, normalization, and matrix bounds

Differentiating `alpha^(-1)r^(-alpha)exp(-r/R^2)` gives exactly the negative
integrand in BMF8. Tonelli followed by r=Qu gives BMF9. Integration in w
and the Gaussian Fourier formula yield

    Z_R=(c/alpha)Gamma(1-alpha)R^(2-2alpha),
    Psi_hat_R(xi)=(1+R^2|xi|^2/2)^(-(1-alpha)).

Equivalently the mixing variance is Gamma with shape 1-alpha and scale
R^2. This proves all moments and covariance `(1-alpha)R^2 I`. The kernel
is locally integrable in every dimension because its total mass is finite.

The same fixed SDK construction applies to every frozen row and Q.
Multiplication by the positive chi_R and integration retain the pointwise
Loewner bounds BMF11. The Itô/dilation generator identity is absolutely
integrable because `integral chi_R(Q)Q^(-alpha)dQ` is finite. Hence the
whole modified generator has BMF12, with no omitted large-variance
channel. Integrating actual history-dependent rows and disintegrating
against the positive scalar convolution gives the Borel matrix A_R and
BMF13. This step uses no Markovian replacement or source-receiver symmetry.
The common q clock need not retain its old independent intensity after
this law change; none of BMF12--16 requires that assertion.

## 3. The transport commutator and its scope

With the convention `Fourier_v(v_i f)=i partial_(xi_i) Fourier_v(f)`,

    [v.grad_x, B_R^gamma]
       =gamma R^2 sum_i partial_(x_i)partial_(v_i) B_R^(gamma-1).

Thus the sign and constants in BMF14--16 are correct. The multiplier
calculation is valid distributionally for the finite velocity measures
in the note, by localizing time and phase tests as needed. Any source is
transformed as stated. The equation is not a local kinetic diffusion:
conjugation introduces precisely the displayed mixed operator, whose
contribution still needs to be controlled.

The last paragraph's base absolute continuity refers to the (t,x)
projection: velocity convolution preserves that marginal. Full-phase
absolute continuity of g would imply this projected absolute continuity,
but it has not been established here. The local stable lower bound and
tempered large tails do not imply the original global stable lower bound.
