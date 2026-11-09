# Independent audit of Gaussian tensor entropy and binary polarization

Date: 2026-11-09 UTC. Auditor: `/root/coefficient_potential`.

Frozen sources read completely:

- `notes/gaussian_fixed_tensor_entropy_and_shear_geometry.md`, blob
  `b23ab2b0d716549e79b4621a2edfae7258285b9a` (GFT).
- `notes/binary_polarization_matrix_potential_fine_face_gate.md`, blob
  `36bbd00ea2d52419a69c013eb4575ab9efbee323` (BPF).

Verdict: **NO_GAP_FOUND in the stated auxiliary bounds, exact identities,
and specified parameter-estimate obstruction**. The Gaussian matrix
entropy is not a binary current closure, and the sources explicitly
retain this distinction. The audit independently reconstructs the
algebra below; it does not re-prove the inherited FST native trace.

## 1. Gaussian domination and linear de Bruijn calculation

Completing the square gives exactly

    r_H(W-h)^2/r_H(W)=exp(|h|^2/H^2)r_H(W-2h).

The supremum of the shifted narrower Gaussian divided by the broader
one is `(1+delta)^(d/2) exp(|a|^2/(2delta H^2))`. Setting `a=2h`
therefore gives the displayed GFT3 constant. Jensen on the normalized
positive segment measure, whose matrix mark has Frobenius norm one,
proves GFT4 with the square of its total mass. The trace and color
variants use the same argument. Convexity of `||n||^2/p` passes the
bound through any common convolution.

The identity `P_+=P*_v r_(sqrt(delta)H)` is exact for Gaussians.
Hölder followed by convolution contraction proves GFT7--8. The nonlinear
color discrepancy has the stated size bound by the elementary squared
triangle inequality; no heat evolution of that discrepancy was used.

For one scalar entry, write `n=p A`. The Hessian of the perspective
`n^2 p^(p_exp-2)`, contracted against the common heat gradients, is

    p^(p_exp)[2|grad A|^2
       +4(p_exp-1)A grad A.grad log p
       +p_exp(p_exp-1)A^2|grad log p|^2].

This verifies every coefficient in GFT10. Completing the square gives
`2|X+(p_exp-1)Y|^2+(p_exp-1)(2-p_exp)|Y|^2`; minimizing over `Y`
gives the constant `2(2-p_exp)/p_exp` in GFT11. The range `1<p_exp<2`
is therefore material. At strictly positive full Gaussian covariance,
Gaussian score and bounded-shift likelihood moments justify the usual
cutoff passage for finite source measures. The stated finite-integral
qualification and lower-semicontinuity alternative are appropriate.

## 2. Signed transport and covariance geometry

In the coordinates `y=x-sv`, the actual collision direction is
`L_s=(-s Id,Id)^T`, and the time derivative of `L_s` is `-E`.
Differentiating the full covariance yields

    partial_s K=-theta L_s L_s^T
                 -beta(E L_s^T+L_s E^T).

Consequently the physical second-order tensor is accompanied by the
exact mixed term `-2beta partial_y D_s p`. The signs in GFT15--16 follow
by one integration by parts for density entropy and by the common
constant-coefficient quadratic-risk identity for the two colors.
This term has no fixed sign.

The independent shear derivative uses the same fixed physical source
and therefore exactly produces this mixed covariance derivative.
Its direction is indefinite. It cannot use the positive-semidefinite
de Bruijn inequality simply by dropping one covariance component.

The scalar determinant was recomputed directly:

    det K=beta theta h(delta_gamma^2-delta_gamma h+h^2/3)
                            +theta^2 h^4/12.

The physical-direction leverage is the upper-left matrix entry divided
by this determinant. At `delta_gamma=0` it is
`1/(beta+theta h/4)`; at `delta_gamma=h` it is
`4(3beta+theta h)/(theta h(4beta+theta h))`. Thus the stated `1/h`
loss and its Gaussian exponential likelihood consequence are real.
The smaller `h^(3/2)` shear window follows from the lower bound
`delta_gamma^2-delta_gamma h+h^2/3>=h^2/12`.

An added x covariance increasing with copy age differentiates with a
negative sign in the directed physical equation. GFT correctly keeps
that negative spatial diffusion and does not claim positivity of the
resulting phase matrix.

## 3. Binary polarization and the fine-face optimization

The matrix identity

    a||A_0||^2+b||A_1||^2-||aA_0+bA_1||^2
                           =ab||A_1-A_0||^2

gives BPF5 exactly. Therefore the leading polarization at `p=1` is
`P U||Delta||^2`, with no epsilon factor. Adding `M^2 R_p` makes the
displayed bounded-label potential nonnegative, but does not create the
missing factor. The simple scalar example in BPF verifies that this is
an algebraic issue, not merely a loose upper estimate.

The density polarization satisfies `0<=h_epsilon(u)<=epsilon h(u)`
by `1-exp(-x)<=x`. The entropy bound from small Brier risk follows by
writing the minority probability `min(u,1-u)`, applying entropy
concavity, and using `min(u,1-u)<=2u(1-u)`.

The stated kernel density exponents agree with their covariances:
the fixed vertical Gaussian plus kinetic Gaussian has determinant of
order `h^(3d)`; the ballistic spatial variant has determinant of order
`h^(2d)`; a fixed vertical kernel times a stable kinetic spatial marginal
has supremum of order `tau^(-d(1+1/sigma))`.

The optimization of `D^vartheta exp(m L epsilon)/epsilon` is exact:
its logarithmic derivative vanishes at `epsilon=1/(mL)` and its
minimum is `e m L D^vartheta`. Restricting the admissible epsilon range
cannot improve that minimum. Under the SPECIFIED raw fine scale and
`D` comparable to alpha, the resulting bound fails to tend to zero for
`vartheta<=1`. This is properly stated as a limitation of that estimate,
not a lower bound on every possible potential or every actual fine face.

## 4. Shannon current and the missing density-score term

For the colored local equations, differentiate
`H=-sum_i int P_i log(P_i/P)`. The common total-density second derivative
cancels, leaving

    partial_t H=-int P Delta u''
       +int P[(1-u)A_1+u A_0](u')^2/U.

Integrating the first term once gives BPF16 with precisely
`Delta'+Delta partial_v log P`. Subtracting physical diffusion from
the common copy heat yields BPF17. The stated Young estimate keeps the
required density-score term; it does not bound only `Delta'`.

The unit-heat derivative of the p=1 matrix polarization is

    2 int P[U(Delta')^2-2Delta A'u'+Delta^2(u')^2].

This follows by subtracting the total linear-pair gradient energy from
the two colored energies and using
`A'=(1-u)A_0'+u A_1'+Delta u'`. It contains no density-score square and
need not be nonnegative. In the p>1 formula, the pure squared total
density score has coefficient `p(p-1)` times the polarization integrand,
so its leading conditional-variance contribution is indeed only of
order epsilon. The source does not falsely declare the rest of the
polarized derivative nonnegative.

For the ballistic covariance variant, direct determinant expansion gives
`beta^2 h^2+(4/3)beta theta h^3+theta^2 h^4/12`. Loewner inversion gives
the physical leverage bound `2/beta`. Its time derivative leaves the
negative spatial diffusion. Finally Gaussian mixture semiconvexity and
integration by parts give
`int p^p_exp |partial_e log p|^2 <=(e^T K^-1 e)/(2p_exp) int p^p_exp`,
which verifies the small critical clock in BPF24. A critical clock is
not integrable merely because its coefficient is small.

## Scope preserved

The linear coefficient entropy, colorwise versions, and binary
polarization are distinct objects. The positive linear de Bruijn
dissipation does not already control the actual binary coefficient
current, its full signed shear, or a vanishing native fine face.
FPRC relaxes the physical-time derivative requirement but does not fill
those gaps. No complete target theorem or universal impossibility
result is justified by either audited source.
