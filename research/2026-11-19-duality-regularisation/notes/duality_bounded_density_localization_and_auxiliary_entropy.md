# Bounded density localization and a coercive auxiliary spatial entropy

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: auxiliary theorem candidate; independent audit requested.
The bounded density weight retains the original-row weighted-deficit
proof while removing its inverse-density-power source bound. A separate
bounded outer conditional perspective pays the exact mixed Hessian under
spatial heat. These facts alone do not close the physical kinetic current.

Inputs read and reconstructed in this window:

- `duality_density_weighted_adaptive_deficit.md`, blob
  `57e9e47ff52ad02ae0ad31d81cbf8d525e0978fd` (DW), independently
  audited at `effe4c64a1e547537b6a49a33dab396a96b3efe3`;
- `root_moving_forecast_density_power_bound.md`, blob
  `cc6ab22c6c96a8f65c7b07a3d7188a8a9ca15f06`;
- `duality_raw_position_density_weighted_gap.md`, blob
  `1cc36f4d05e436ae240cd07092f0a5e73a20cf4c`;
- the common-source scalar reciprocal estimate in
  `root_bessel_reciprocal_source_bound.md`, blob
  `16b355f6f9e7ebe0b444a5687b4eab15ff7aa25c`.

## 1. A general positive density weight

Retain DW's rho,e,theta=e/rho, ell=F_delta-theta, scalar conditional
test u_y(V), and d_y(V)=F_delta-u_y(V)>=0. Fix a nonnegative increasing
function w(r), and set

    G(r)=r w(r),
    R_w=int G(rho),
    D_w=int G(rho)ell,
    0<=r w'(r)<=K w(r),       G''(r)>=0.              (B1)

Assume the displayed quantities are finite; the bounded example below
always satisfies this. Smoothness on r>0 is enough, because the
Gaussian rho is strictly positive.

The exact first variation is

    d_w(z)=int A_z(y)[w(rho)d_y(V)+rho w'(rho)ell]dy,
    d_w>=0,
    int d_w dmu=D_w+int rho^2 w'(rho)ell
                                           <=(1+K)D_w.        (B2)

The reference first variation is `S_x^*G'(rho)`. No weight is frozen
when differentiating these functionals.

## 2. The precise replacement for the power Holder estimate

Let `W_0(r)=int_0^r w(s)ds`. It is convex. For every translation or
probability convolution P preserving Lebesgue measure, Young's tangent
inequality gives pointwise

    w(rho)P rho<=W_0(P rho)+rho w(rho)-W_0(rho).

Jensen and invariance of Lebesgue measure imply
`int W_0(P rho)<=int W_0(rho)`. Consequently

    int w(rho)P rho<=R_w.                            (B3)

The same applies to a translation followed by Gaussian widening.
This is exactly the estimate used in DW's likelihood and Hermite
moments. It is a density-dependent inequality; it does not hold for
an arbitrary fixed rare-set multiplier.

For the reference test use the increasing function G'. Its convex
primitive is G, so the identical argument gives

    int G'(rho)P rho<=int rho G'(rho)<=(1+K)R_w.       (B4)

Both inequalities can be proved first under spatial cutoffs and then
by monotone truncation of the convex primitives if needed. They are
immediate without that issue for the bounded weight in Section 4.

## 3. Original-row collision and moving-focus relative comparison

Every step of DW's proof now applies with `rho^(p-1)` replaced by
w(rho), R_p by R_w, and p by 1+K in the SOURCE upper bounds:

1. The weighted component Bregman identity is D_w itself.
2. The exact Gaussian q-likelihood and the widened Hermite moments are
   paid by (B3), so the alpha-transfer estimate is unchanged.
3. The Gaussian-mark point comparison keeps the same lower widening
   factor `2^(-d/2)R_w`, because that factor is pointwise in rho.
4. The extra density derivative in (B2) is a nonnegative Gaussian
   convolution whose source integral is at most K D_w.
5. The large-mark negative paired part costs at most `2(1+K)D_w`.
   The small-core positive spatial-weight curvature is bounded by
   (B3), BEFORE the variable original row is bounded by Lambda.

Thus there are structural nu_K>0 and B_K<infinity such that

    Collision(D_w)>=epsilon^(-sigma)[nu_K C0 R_w-B_K D_w]. (B5)

The constants depend on K and the stable/scalar parameters, not on
the particular density threshold used below. One may use the explicit
DW threshold formulas with p replaced by 1+K. The pointwise normal
may be arbitrary Borel, and the adaptive minimum passes by the same
finite-min endpoint chain rule. Convexity of D_w is not assumed.

For a single moving focus c(t)=T0-t, the density reference has the
absolute original-row bound

    |R_w'|<=C_(d,sigma)(1+K)Lambda
                                  (|c|/delta_x)^sigma R_w.    (B6)

Indeed apply the absolute paired Gaussian Hessian estimate to its
test S_x^*G'(rho), and use (B4) after widening/translation. This is
the same actual-carrier proof as the separately audited density-power
denominator; no signed convolution is replaced by a constant row.

With delta_x=L h epsilon, epsilon=h^(1/sigma), and an h-long focus
interval, (B5)--(B6) give a terminal gap

    D_w(T0)>=gamma_K F_delta R_w(T0), gamma_K>0,       (B7)

directly at ordinary Gaussian CURRENT position. The quotient ODE is
the one in the raw-position companion, with p replaced by 1+K.
The Gaussian mark radius and L are fixed structurally. Sources are
discussed explicitly in Section 5.

## 4. A bounded soft high-density cutoff

Fix `0<alpha<1` and a density threshold kappa>0, unrelated to the
ellipticity constant lambda. Set

    w_kappa(r)=(r/(r+kappa))^alpha,
    G_kappa(r)=r^(alpha+1)/(r+kappa)^alpha.            (B8)

Then

    0<=w<=1, 0<=r w'/w=alpha kappa/(r+kappa)<=alpha,
    G<=r, 0<=G'<=1+alpha,
    G''=alpha(alpha+1)kappa^2 r^(alpha-1)/(r+kappa)^(alpha+2)>0,
    (r w')^2/[G''G]=alpha/(alpha+1)=:tau_alpha<1/2.    (B9)

Thus K=alpha in the previous sections, uniformly for every kappa.
R_w<=M. For r>=kappa the weight is at least 2^(-alpha); for
r<<kappa it is comparable to (r/kappa)^alpha. This is a soft density
localization with a relative gap and no additive error proportional
to all low-density mass. It is not a sharp Borel-set cutoff.

The geometric scalar point-deficit inequality gives

    D_w<=C C0 int G_kappa(rho(y)) R_hyp(y)dy.

Combining with (B7) yields a structural lower average of the truncated
posterior hyperplane risk relative to `G_kappa(rho)dy/R_w`, uniformly
in kappa. All source/law and positive-noise restrictions remain.

## 5. Common sources are now bounded without an inverse density power

The exact signed-source tests are d_w from (B2) and S_x^*G'(rho) for
the reference. The scalar common-source reciprocal bound gives

    |u_y(V)|/F_delta<=C[1+log_+(1/(m epsilon^2))]      (B10)

uniformly in every conditional scalar prior, y and V. This is a bound
for the SAME numerator and Bessel denominator. Together with (B9),

    0<=d_w<=C C0[1+alpha+log_+(1/(m epsilon^2))],
    0<=S_x^*G'(rho)<=1+alpha.                        (B11)

There is no factor delta_x^(-d(p-1)) here, and the bounds are uniform
in kappa and the spatial density. Actual killing and injection still
pair with these tests. The normalized gap also retains the reference
source correction, exactly as in DW W34; boundedness does not make
that correction disappear or justify future-event conditioning.

## 6. Exact auxiliary heat identity before introducing the outer potential

Freeze the physical prior, forecast c, scalar velocity smoothing,
Bessel parameters, W and F_delta. Let an auxiliary spatial heat time
s increase only the spatial Gaussian variance, with generator Delta_y.
For a FIXED constant direction eta, rho,f_eta,g_eta solve this same
spatial heat equation. The scalar perspective density satisfies

    partial_s e=Delta_y e-Q,
    Q=q(q-1)W int f^q g^(1-q)
                              |grad_y log(f/g)|^2 dv>=0.       (B12)

The integration variable v in this formula is scalar observed velocity.
Write ell=F_delta-e/rho. Direct differentiation of D_w gives

    partial_s D_w
       =int w Q-int G'' ell |grad rho|^2
                         -2int rho w' grad rho.grad ell.      (B13)

The mixed term in (B13) is real. The relative gap in (B7), by itself,
does not control it. In particular Q controls the derivative of the
numerator/potential ratio, not every derivative of the conditional
mixture weights. No Borel direction field has been differentiated to
write (B12): the adaptive passage is handled below by a maximum of
fixed-direction densities.

## 7. A bounded outer perspective controls the full mixed Hessian

Put `b=e/(F_delta rho)`, so 0<=b<=1, and define

    H_kappa=int G_kappa(rho)(1+b)^2,
    0<=H_kappa<=4M.                                  (B14)

For a fixed direction, the exact spatial-heat identity is

    partial_s H_kappa
      =-int {G''(1+b)^2|grad rho|^2
              +4rho w'(1+b)grad rho.grad b
                              +2G|grad b|^2}
        -(2/F_delta)int w(1+b)Q.                    (B15)

This follows from the Hessian of
`(rho,e)->G(rho)(1+e/(F_delta rho))^2`; its derivative in e is
`2w(1+b)/F_delta>=0`. The auxiliary time keeps all normalization
parameters fixed, so no hidden derivative of W or F_delta occurs.

Let `A=sqrt(G'')grad rho` and `B=sqrt(G)grad b`. By (B9), the
quadratic form in braces becomes

    (1+b)^2|A|^2+4(1+b)sqrt(tau_alpha)A.B+2|B|^2
      =2|B+(1+b)sqrt(tau_alpha)A|^2
                    +(1-2tau_alpha)(1+b)^2|A|^2.     (B16)

Its determinant is `2(1-2tau_alpha)(1+b)^2`, and its trace is at
most six on b in [0,1]. Thus it is at least

    c_alpha [G''|grad rho|^2+G|grad b|^2],
    c_alpha=(1-alpha)/(3(1+alpha))>0.                (B17)

Consequently, for every positive auxiliary interval [s0,s1],

    c_alpha int_(s0)^(s1) int [G''|grad rho|^2+G|grad b|^2]
       +(2/F_delta)int_(s0)^(s1)int w(1+b)Q
                              <=H_kappa(s0)<=4M.     (B18)

Spatial cutoffs justify integration on all space: the local entropy
identity has a Delta_y H density, and its cutoff error is at most
C M/R^2. Let R increase to infinity. No spatial or velocity moment
is used. Taking s0 down to zero gives the corresponding improper
nonnegative budget whenever the data are initially only measures.
The bound remains 4M and is uniform in the density threshold kappa.

## 8. Adaptive directions add favorable heat defect; they are not differentiated

For a finite set of CONSTANT unit directions eta_1,...,eta_N, let
e_j be their perspective densities and set

    e_N(y,s)=max_(j<=N)e_j(y,s),
    b_N=e_N/(F_delta rho).

Each e_j satisfies (B12). The maximum is a distributional subsolution
of the same spatial heat equation: its heat-defect measure

    Q_N=Delta_y e_N-partial_s e_N

is nonnegative and includes the active Q_j plus the nonnegative
interface contribution. This can be proved by convex smooth maxima
and passage to the limit, or by the local semiconvex/Kato formula.
On finite positive auxiliary intervals the densities are continuous,
and the local chain rule for the convex outer perspective therefore
has the SAME negative quadratic form as (B15), plus the favorable
term `-(2/F_delta)w(1+b_N)Q_N`.

Take directions from a countable dense subset of the sphere. The
pointwise conditional perspective is continuous in the direction,
so e_N increases to e_star, the adaptive envelope density used in
the earlier actual-law theorem. Dominated convergence gives the
entropy endpoints. The coercive bound (B17) gives local Sobolev
compactness for b_N; lower semicontinuity gives

    c_alpha int_(s0)^(s1)int
        [G''|grad rho|^2+G|grad b_star|^2]<=4M,
    b_star=e_star/(F_delta rho).                     (B19)

The full nonnegative heat-defect measure may also be retained through
the weak entropy inequality; it is not needed to claim (B19).
Thus the adaptive result does not commute an arbitrary Borel normal
field through spatial heat. The maximum of smooth fixed-direction
densities is taken first, and its additional diffusion defect has the
favorable sign.

## 9. Exact common-source derivative of the bounded entropy

For a fixed active direction and its u_y from (W4), the first variation
of H_kappa with respect to the ORIGINAL phase prior is

    h_kappa(z)=int A_z(y){G'(rho)(1+b)^2
                    +2w(rho)(1+b)[u_y(V)/F_delta-b]}dy.        (B20)

This includes the density derivative and the conditional quotient
derivative. Equations (B9)--(B10) give

    ||h_kappa||_infinity
       <=C_alpha[1+log_+(1/(m epsilon^2))],           (B21)

uniformly in kappa and in the spatial Gaussian width. An actual common
signed source pairs with this SAME test; for an adaptive maximum use
the legitimate endpoint-active upper chain inequality. Its source TV
cost is therefore logarithmic in the scalar regularization scale,
with no additional density-threshold or inverse spatial-blur factor.

The physical ORIGINAL collision of (B20) is a distinct term. Its
spatial Gaussian factors shift by cw under a physical velocity mark,
and its conditional coefficients depend on the prior. This note does
not assert that the favorable auxiliary quadratic form bounds that
physical collision. A bound with a fixed positive spatial blur is
available by Gaussian derivatives, but can carry inverse powers of
that blur. Removing or paying that physical cost is the next concrete
obligation for using this bounded entropy in the target problem.
