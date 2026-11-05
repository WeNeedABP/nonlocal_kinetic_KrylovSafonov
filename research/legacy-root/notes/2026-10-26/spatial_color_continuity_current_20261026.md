# A spatial-only color identity with an energy-paid intrinsic current

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.

Pure spatial observation is unchanged by every vertical frozen-jump
endpoint seam. Its physical-time derivative has a different current.
This note gives that current exactly, separates an original-energy-paid
part from the remaining spatial mean-velocity covariance, and states
the local boundary terms. It does not turn smoothed overlap into actual
overlap.

Complete inputs read: OCS `original_color_spatial_smoothing_20261026.md`,
frozen `ca2f405f463a79a1a3baffe4ecb7025e8e4f5184`; SIC
`solution_color_interpolation_current_20261026.md`, frozen
`957a5aada3964f428f389fce9cee75af0ec5a645`; and RV1--8 frozen
`854be8fe588980b148089e34f8250469fbaabb62`.

## SCC1. Spatial continuity sees no vertical jump seam

Consider an actual pair of populations through their equally weighted
mixture, with fixed passive label L in {0,1}. In backward age r the
spatial path satisfies dX_r=-V_r dr and is continuous. Work first with
an un-killed law whose velocities satisfy |V_r|<=R, or on a region and
time interval where the formulas below have the stated integrability.
Let

    eta_r=Law(X_r),             xi_r=E[L delta_(X_r)],
    j_r=E[V_r delta_(X_r)],     k_r=E[L V_r delta_(X_r)].

Then, in distributions,

    partial_r eta=partial_x j,
    partial_r xi=partial_x k.                      (SCC1.1)

Every velocity jump, including infinitely many small jumps when the
actual construction permits them, leaves X and L unchanged. Thus no
jump generator appears in SCC1.1. The same is true if the endpoint
v+T(B_q) of a frozen jump is temporarily represented by v+bB_q: the
spatial observation and passive label have identical endpoints. This
invariance applies to the spatial projection only.

## SCC2. Exact Gaussian spatial-posterior derivative

Let g_l be the centered normal density of variance l^2. Write

    p=g_l*eta,      q=g_l*xi,      beta_l=q/p,
    j_l=g_l*j,     k_l=g_l*k,
    R_l(r)=integral q^2/p dx.

Assuming the natural distributional equations and integrability needed
for the displayed chain rule, spatial Gaussian smoothing gives

    R_l'(r)=-2 integral (partial_x beta_l)
                             [k_l-beta_l j_l]dx. (SCC2.1)

For example, bounded velocities, finite mass, Gaussian smoothing, and
a compact time interval justify this by cutoff approximation. The
perspective q^2/p has bounded first derivatives on 0<=q<=p. Differentiate
and integrate by parts once to obtain SCC2.1; the backward sign in
SCC1.1 is responsible for its minus sign.

Disintegrate the original, unsmoothed population at position x and put

    beta(x)=E[L|X=x],       a(x)=E[V|X=x],
    c(x)=E[(L-beta(x))(V-a(x))|X=x].

Let Pi_y be the posterior of X given X+lG=y. Then

    k_l-beta_l j_l
      =g_l*(c eta)+p Cov_(Pi_y)(a,beta).           (SCC2.2)

The first term is intrinsic color-velocity covariance at a single
physical position. The second is created by mixing different positions
with different spatial mean velocities and colors. This is an exact
decomposition, requiring no original density.

## SCC3. The intrinsic current has a small actual-solution budget

At a fixed time, conditional Cauchy--Schwarz and |V|<=R imply

    integral |c|^2 d eta
        <=R^2 integral Var(L|X=x) eta(dx)=:R^2 E_x(r).

Gaussian posterior differentiation gives

    partial_y beta_l
      =Cov(L,(X-y)/l^2 | X+lG=y).

Since Var(L|X+lG)<=1/4 and the unconditional Gaussian score has second
moment l^(-2),

    integral p |partial_y beta_l|^2dy<=1/(4l^2).  (SCC3.1)

Jensen for the smoothing channel also gives
integral [g_l*(c eta)]^2/p<=integral c^2d eta. Hence

    |2 integral beta_l' [g_l*(c eta)]|
                      <=(R/l) sqrt(E_x(r)).       (SCC3.2)

If, on a time interval I of length H, the same original low/high
populations and normalized solution obey OCS4's gap and outgoing-Gamma
budgets, its full-fiber predictor argument yields

    integral_I E_x(r)dr<=C delta.

Therefore the time-integrated intrinsic term is bounded by

    C R sqrt(H delta)/l.                          (SCC3.3)

The statement applies directly to alive subprobabilities with bounded
velocities, using their conditional disintegrations. Their total mass
is at most one, so SCC3.1 only improves. No posterior generator-level
dissipation identity is required. At l=delta^a with a<1/4, this error
is o(l), the scale of OCS4's lower spatial smoothing loss.

## SCC4. The local exit terms are explicit, not silently discarded

For each population killed at its OWN exit, let e_i(dr,dx) be its
space-time exit measure. For the equal mixture put
e=(e_0+e_1)/2 and e_L=e_1/2. The alive spatial equations are

    partial_r eta=partial_x j-e,
    partial_r xi=partial_x k-e_L.

After spatial smoothing, SCC2.1 acquires the exact additional measure
term

    integral [beta_l^2 (g_l*e)-2 beta_l (g_l*e_L)]dx.  (SCC4.1)

If exited samples enter distinct label-revealing cemetery states, their
posterior second moment contributes the additional mass of e_L. The
combined exit contribution is then

    integral beta_l^2 g_l*(e-e_L)dx
       +integral (1-beta_l)^2 g_l*e_L dx>=0.        (SCC4.2)

Here beta_l at the exiting age is evaluated with the corresponding
alive smoothed experiment. For exit atoms one may use the exact finite
perspective increment or a time-regularization limit; the continuous
formula is stated when the exit measure admits that differential chain
rule. In all cases revealing the exit label can only increase posterior
information. The source is bounded by total exit mass, not by delta
without another argument. A localization using this identity must retain
or separately bound it. The low intrinsic-current estimate SCC3 remains
valid on the alive occupation independently of this boundary issue.

## SCC5. What remains after removing the vertical seam

The sole interior term not paid by SCC3 is

    -2 integral beta_l'(y) p(y) Cov_(Pi_y)(a,beta)dy. (SCC5.1)

It depends only on the spatial mean velocity and spatial color. There
is no current jump-size or interpolation prior in this expression.
Nevertheless outgoing color energy does not bound it instantaneously:
a label depending only on position has zero outgoing velocity energy,
while its spatial mean-velocity covariance can be nonzero.

One can also express the full current in SCC2.1 using the additional
information gained by revealing V after Y=X+lG. Conditional Cauchy--
Schwarz gives

    |Cov(L,V|Y)|^2
       <=R^2 Var(E[L|Y,V]|Y).                     (SCC5.2)

A constant-rate uniform original velocity reset destroys this added
side information when considered in isolation. The remaining
state-dependent kernel can regenerate it from the hidden exact X;
a net estimate must account for both effects. Treating every microscopic
jump as followed by a free reset would change the actual law.

Thus pure spatial projection removes the vertical endpoint seam
exactly and pays the intrinsic color-velocity current using original
solution energy. The residual spatial mean-velocity transport term,
and the stated local boundary terms, are still unbounded. SCC alone
does not establish RV6's actual spatial overlap or the target estimate.
