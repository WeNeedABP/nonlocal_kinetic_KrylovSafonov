# Audit of the un-killed characteristic entropy rectangle

## CANDIDATE_VERSION

Complete `characteristic_entropy_all_sigma.md`, CEA1–CEA4,
Git blob `84b462917e05d9e24ddf11c0cd4ad7ee7ca29c21`.

## REVIEW_MODE_AND_ACTUAL_PROVENANCE

Separate written review by `/root/profile_reviewer`, 2026-10-24.
The reviewer read the entire frozen candidate and reread the complete
SVE and GP dependencies, reconstructing the load-bearing identities.
The author is `/root/theorem_interface`. The reviewer did not author
CEA, but has extensive repository context and previously audited GP.
The parent identified the no-first-moment passage as the new issue.
This is not a blinded review, formal verification, or external expert
certification. No second complete reviewer is claimed here.

## SCOPE_CHECKED_AND_NOT_CHECKED

Checked: d=1, every fixed `0<sigma<2`, actual globally defined un-killed
kinetic laws with a full lambda-stable baseline and a finite residual
proposal process, arbitrary initial probability independent of future
drivers, and arbitrary measurable even coefficient within the fixed
ellipticity interval. No first moment of the initial law or velocity
process is required.

The conclusion is the stated conditional entropy rectangle for
`p_h=S_h J_4 mu`, with its exact signed mixed flux retained. All terms
are finite on every rectangle with positive auxiliary lower endpoint.
The constants are uniform in the physical cutoff, coefficient
complexity, initial law, and auxiliary lower endpoint.

Not checked or claimed: killed/source laws, a rough limiting-process
construction, a bound or absorption of the mixed flux, projected
occupation, or the full Hölder target. Constants need not be uniform
as sigma tends to 0 or 2.

## VERDICT

**NO_GAP_FOUND** in CEA1–CEA4 and the exact un-killed scope.

## ISSUES

No material issue found. In the characteristic continuity argument,
one also uses strong continuity of the shear group on L1: continuous
compactly supported functions prove it directly, and density extends
it to all L1 functions. Combined with the proved L1 continuity of
p_h, this supplies the stated characteristic initial trace without
any velocity moment.

## MOST_FRAGILE_STEP_RECONSTRUCTED

### 1. Distributional smoothing does not import a velocity moment

For the explicit probability kernel
`j_4(v)=(1+|v|) exp(-|v|)/4`, direct differentiation gives
`|j_4'|<=j_4` and `|j_4''|<=j_4`. Hence, for the probability phase
kernel `G_h=S_h J_4`,

`||delta_w^2 G_h||_1 <= min(w^2,4)`.

This follows for the quadratic bound by integrating the second
derivative along the increment and for the constant bound by the
triangle inequality. The original even collision term therefore
defines a Bochner L1 function C_h with norm at most

`(Lambda/2) integral min(w^2,4)|w|^(-1-sigma) dw < infinity`.

The bound is independent of h and the prior. Fubini is justified by
this absolute estimate, and each centered difference has integral
zero, so `integral C_h=0`. No transpose symmetry is used.

The actual process gives the weak equation against compact smooth
tests. The convolution of such a test with G_h, together with its
needed derivatives, decays rapidly in position and exponentially in
velocity, at each fixed h. Consequently its transport derivative
`v partial_x` is bounded and vanishes at infinity. Multiplying by
ordinary expanding phase-space cutoffs approximates it in the
supremum norms of the function, its transport derivative, and its
second velocity derivative. Terms where the derivative hits a
cutoff also vanish by the decay. Even collision operators are
bounded in the sum of the function and second-velocity-derivative
supremum norms. This passes the weak equation using only unit mass,
not an integral of |v| against the prior.

For the Gaussian covariance

`c [[h^3/6,-h^2/3],[-h^2/3,h]]`,

the velocity moment of the kernel is
`c h^2 partial_x S_h/3-c h partial_v S_h`.
The Bessel multiplier `(1+eta^2)^(-2)` gives
`v j_4=-4 partial_v R_v j_4` with the stated Fourier convention.
The commutator `v partial_x(G_h*mu)-G_h*(v partial_x mu)` is the
spatial derivative of the velocity moment of G_h convolved with mu.
It is therefore exactly

`(M_h-c partial_vv)p_h-4 partial_x partial_v R_v p_h`.

Here `M_h-c partial_vv=c h^2 partial_xx/3-c h partial_xv`.
The signs and the coefficient four agree with CEA2.2. All its
right-hand terms have finite L1 norm at fixed h from kernel derivative
bounds; none contains the unsmoothed velocity as a multiplying factor.

### 2. Weak transport gives an L1 absolutely continuous characteristic law

The actual process is stochastically continuous. Translation is
continuous in L1 for the fixed kernel G_h and the translation
difference has norm at most two. Dominated convergence in probability
therefore proves `p_h(t)` is L1-continuous. The shear
`S_t f(x,v)=f(x+t v,v)` is an L1 isometry and is strongly continuous,
so `p_tilde(t)=S_t p_h(t)` has its initial L1 trace as well.

The change of variables has determinant one. On bounded time
intervals, a transported compact test stays compact in phase space.
Thus the distributional smoothed equation becomes
`partial_t p_tilde=F_tilde`, with F_tilde Bochner integrable in L1.
Subtracting its time integral leaves a distribution constant in time.
Testing against a countable determining family of compact tests and
using the initial trace identifies that constant. This proves the
L1 Duhamel formula at every time for the continuous representative.
It proves L1 absolute continuity without requiring either
`v partial_x p_h` or `v p_h` separately in L1.

The density is between zero and `C_c h^(-2)`. On this bounded
interval, `Psi(u)=(1+u)log(1+u)` has bounded derivative and vanishes
at zero. The L1-valued absolute continuity permits the scalar
almost-everywhere characteristic chain rule, followed by Fubini:
`|Psi'(p_tilde) F_tilde|` is integrable. Integrating in phase space
and using the unit Jacobian gives CEA3.2. Positivity and boundedness
of the characteristic representative can also be imposed first at
rational times and then extended by its pointwise absolute
continuity. No transport boundary term has been suppressed.

### 3. Entropy pairing and the two-time rectangle

At fixed h, smoothing gives integrable derivatives and finite
Gaussian Fisher bounds. These justify the displayed diffusion
integrations by parts with expanding cutoffs. The mixed pairing is
absolutely integrable at fixed h: `partial_v R_v p_h` is L1 and
`partial_x log(1+p_h)` is bounded. The same bounds are uniform on
every compact auxiliary interval `[epsilon,1]`.

Self-adjointness of the Gaussian and Bessel kernels moves the
collision pairing onto
`Q_h=S_h J_4 log(1+p_h)`. The explicit Bessel derivatives give
`||Q_h,vv||_infinity<=2`; also
`0<=Q_h<=log(1+C_c h^(-2))`. Splitting centered differences at
unit increment proves the absolute collision entropy bound
`C_(sigma,Lambda,c)(1+|log h|)` for every `0<sigma<2`.
The constant component of Psi' contributes zero because the
collision and all derivative terms have zero integral.

The diffusion term M_h has negative entropy sign. The retained
negative vertical diffusion `-c partial_vv p_h` has positive
entropy contribution, bounded by c since `|p_h,v|<=p_h` and
the mass is one. The mixed derivative has the positive sign and
coefficient four in CEA4.2 after one spatial integration by parts.

Differentiating the Gaussian multiplier in auxiliary time gives
`partial_h p_h=B_h p_h`, with `B_h<=M_h`. Therefore

`integral_epsilon^1 E_(M_h)(p_h) dh
 >= H(p_epsilon)-H(p_1)`.

The coarse entropy is uniformly bounded. The initial entropy obeys
`H(p_h(0))<=1+log(1+C_c h^(-2))`, since
`Psi(u)<=u[1+log(1+||p_h||_infinity)]` and the mass is one.
This logarithmic bound is integrable down to h=0, including for
arbitrary singular or heavy-tailed initial laws. Integrate the
physical entropy identity over `[0,T]` and then auxiliary time,
discard only nonnegative terminal entropy, and apply the preceding
bounds. The remaining term is exactly the signed flux in CEA1.1.
No assertion about its uniform size is made.

## SOURCE_AND_HYPOTHESIS_CHECKS

The complete frozen dependencies read for this review were:

| Source | Git blob | Use |
|---|---|---|
| `smooth_velocity_entropy.md` | `3253de03ad11673a6fbecbe7ab49e7a863259454` | Explicit J4 identities and original collision pairing |
| `gaussian_potential_entropy.md` | `1250a73807037f7152c27bba472effe6ada60165` | Gaussian covariance, M_h, B_h and commutator conventions |

The killed/source statement in SVE3 is not needed to establish this
un-killed extension: the weak-to-characteristic and entropy steps
were established directly above. Neither the positive-potential
restriction sigma>1 nor the Bessel posterior coefficient theorem
is used. The unchanged exact research target remains unresolved.
