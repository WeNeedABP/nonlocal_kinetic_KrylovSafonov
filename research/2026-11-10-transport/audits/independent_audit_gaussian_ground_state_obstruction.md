# Independent audit of the Gaussian ground-state source obstruction

Date: 2026-11-10 UTC. Auditor: `/root/repository_recovery`.

Candidate: `../notes/gaussian_ground_state_radial_sign_and_source_moment_obstruction.md`.
Frozen candidate Git blob: `168205caa00d62c97fa820a40b997721b621bdc2`.
The candidate was read completely, and every Gaussian-specific calculation
below was reconstructed independently.

**Verdict: NO_GAP_FOUND in the stated auxiliary identities and source-start
moment obstructions.** This does not rule out every Gaussian construction
and does not refute the original Holder target.

## 1. Potential and law

For g(v)=c_B exp(-|v|^2/(2B^2)), direct expansion gives

    delta_w^2 g(v)/g(v)
       =2[exp(-|w|^2/(2B^2))cosh(v.w/B^2)-1].

Since cosh>=1, its negative part is bounded by
2(1-exp(-|w|^2/(2B^2))). Integrating with the centered factor 1/2
and q<=Lambda gives the lower potential bound C Lambda B^(-sigma)
with the stated sign and scaling. The potential is bounded on every
bounded velocity set. The fixed-horizon likelihood is bounded from
above by g_max/g(V_0) times exp(C H), so the positive local martingale
is a true martingale, as in the already supplied FGT principle.

The ratio g/(epsilon r) is bounded, permitting a genuine product
subchannel after reducing c_B. The transformed source is indeed the
constant reset with receiver r g/int(r g). The candidate correctly
retains the unbounded small-mark ratio at large incoming velocities;
no polynomial-weight uniform small-mark estimate is imported.

## 2. Full drift and radial sign

Pairing w and -w in the full first-moment integral gives GMO4 with
the negative sign and no missing factor two. Near zero its paired
integrand has order |w|^2 for each fixed v, hence is integrable for
sigma<2. At infinity the shifted Gaussian pays the whole tail.

For the radial scalar product,

    (v.w)sinh(v.w/B^2)>=(v.w)^2/B^2.

The isotropic Gaussian-tempered stable second moment has scale
B^(2-sigma), so division by B^2 gives exactly B^(-sigma)|v|^2
in GMO5. The matrix representation is symmetric positive and has
that lower ellipticity bound. For a general radial decreasing weight,
the sign of h(v+w)-h(v-w) is opposite to that of v.w; original
increment evenness therefore proves GMO6. Subtracting the centered
constant reset from the generator adds +a_*v to the full residual
drift. This correction is retained.

## 3. Constant-row asymptotics

Multiplication by g(v) cancels the incoming ratio. For the drift,
the kernel becomes (y-v)|y-v|^(-m) against the fixed Gaussian g(y).
When |w|<=R/4, the paired gradient estimate along v plus or minus
theta w is exponentially small in R, multiplied only by a polynomial.
When |w|>R/4, the normalized magnitude is bounded because m>1;
the normalized vector converges to -e for v=Re at each fixed y.
Dominated convergence gives -q_0 G e R^(1-m).

For the quadratic rate the kernel is |y-v|^(2-m). Its near-v
singularity is integrable because sigma<2. On the complement the
normalized kernel is bounded for m>=2, and is bounded by a Gaussian-
integrable multiple of 1+|y|^(2-m) when m<2. This gives
q_0 G R^(2-m). Rotation symmetry supplies uniformity in e.
The polynomial residual-reset correction is negligible in the first
asymptotic.

For a general even q, the same paired near-field estimate and the
far-field upper bound prove g(v)|b_res(v)|<=C<v>^(1-m).
The radial inward component has a nonnegative integrand before q is
inserted, so replacing q by lambda gives the asserted lower magnitude.

## 4. Drift integrability thresholds

Against the natural transformed source r_g=r g/a_*, the p-th drift
moment has radial asymptotic

    exp((p-1)R^2/(2B^2))
                    R^(d-1-m+p(1-m)).

It diverges for every p>1. The source-start failure is therefore
actual, already for a constant admissible original row. In that row
b_res is continuous; right continuity of the residual path and Fatou
show that deleting age zero does not create a uniform finite bound
over ages tending to zero.

For p=1 the radial power is R^(-d-2sigma), which is integrable.
The logarithmic factor has asymptotic R^(2 alpha). Its exact finite
range is alpha<(d+2sigma-1)/2; equality gives R^(-1) and logarithmic
divergence. These reproduce GMO9--10.

The general-row envelope also gives
log(e+|b_res(v)|)<=C(1+|v|^2). Therefore the endpoint-weighted
Orlicz expression is bounded when 2 alpha<=m-1. Keeping the endpoint
g in the product-start likelihood, and the actual no-reset factor,
transfers that supremum to bounded residual age intervals. A positive
alpha exists because m>1. Thus the Gaussian drift retains a genuine
uniform-integrability estimate even though the stated Lp estimate is
lost. The candidate distinguishes these conclusions correctly.

## 5. Quadratic rate and the alternative source

The quadratic source-rate radial power is R^(1-d-2sigma). It is
integrable exactly when d+2sigma>2; at equality it diverges
logarithmically. The finite reset contribution has a finite Gaussian
source second moment and cannot cancel an infinite residual rate.
This is an instantaneous-rate obstruction, not a contradiction to a
finite time-integrated budget with short high-velocity residence.

If the ORIGINAL product receiver is instead Gaussian of width A,
the transformed source contains the product of that Gaussian and g_B.
The drift p-moment then has exponential factor
exp([(p-1)/B^2-1/A^2]R^2/2), which proves the stated sufficient
range p<1+B^2/A^2. The candidate does not claim necessity at the
borderline or an estimate at later ages. Such a product source is
dominated by the stable original row after scaling its incoming
amplitude, because its polynomially weighted Gaussian product is
bounded over both incoming and receiving velocities.

No occupation, covariance, or communication conclusion is obtained
from these calculations. They support exactly the candidate's decision
that changing only the ground-state tail, while retaining the natural
receiver, does not improve the indicated source-start moment interface.
