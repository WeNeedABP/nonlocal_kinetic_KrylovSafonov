# Physical transport against the bounded density entropy: the exact Fisher leg

Date: 2026-11-19. Author: `/root/adjoint_duality`.

Status: auxiliary physical/auxiliary ledger candidate; independent audit
requested. This note proves the correct-carrier transport estimate for
one FIXED scalar direction and quantifies its honest killed-cohort scale.
It does not replace an adaptive maximum Hessian by a smooth one, or
replace an ordinary velocity moment by a density-weighted relative moment.

Inputs read in full:

- `duality_bounded_density_localization_and_auxiliary_entropy.md`, blob
  `2a6ee3a3b7b6122b53bd7e9b89723665b355f978` (BE), independently
  audited at `1b08747261e650da5ef65f6cc2dbcc4ad2b67104`;
- `challenge_large_mark_killing_relative_gap_and_affine_pressure.md`,
  blob `53f86b5832e0701e60a8f23cdbc1385388faf3ae` (KG), whose
  K1--K17 were independently audited at
  `../audits/duality_audit_large_mark_relative_killing.md`, blob
  `b414519d473f8a3444a11af50136d993164fbe8f`.

## 1. Fixed scalar direction, actual velocities, and normalization

Fix a constant unit direction eta in original velocity space. The
conditional prior nu below is a finite positive measure of the FULL
original V in R^d. Its scalar observation is

    f(s)=int phi_epsilon(s-eta.V)nu(dV),
    g(s)=int k_epsilon(s-eta.V)nu(dV),
    E(nu)=W int f(s)^2/g(s)ds,
    rho=nu(R^d), beta=E(nu)/(F_delta rho).            (F1)

Use q=2 and choose `m epsilon^2=1`. The Bessel shape is
`b=1-sigma/2`. At this matching scale r0,W,C0,F_delta are structural
positive constants; in particular f/g<=r0 and 0<=beta<=1. The
parameter m is fixed during every physical or auxiliary comparison.

Fix `0<alpha<1` and kappa>0. Retain BE's bounded weight

    w(r)=(r/(r+kappa))^alpha, G(r)=r w(r),
    H_local(nu)=G(rho)(1+beta)^2.                    (F2)

This local functional is convex. Indeed E is convex, and the outer
function of (rho,E) has the positive Hessian computed in BE and is
increasing in E. Its first variation is exactly BE B20.

The fixed-direction restriction matters for the physical Hessian
argument below. Taking a maximum over directions may add a singular
positive second variation in a measure direction. No uniform bound
for that new velocity leg is inferred here. A fixed direction still
has BE's full spatial-density Fisher coercivity.

## 2. Hessian of the scalar perspective on signed measure directions

For signed tangent measures zeta,zeta', write f_zeta and g_zeta for
their two linear observed densities. The exact Hessian is

    D2 E(nu)[zeta,zeta']
       =2W int [f_zeta-r g_zeta][f_zeta'-r g_zeta']/g,
    r=f/g.                                          (F3)

For any original velocity component U_j=V_j-v_*j, Cauchy under the
two positive observation kernels gives

    f_(U_j nu)^2<=f f_(U_j^2 nu),
    g_(U_j nu)^2<=g g_(U_j^2 nu).

Consequently

    D2 E(nu)[U_j nu,U_j nu]
       <=4W(r0+r0^2)int U_j^2 dnu.                  (F4)

This uses the ACTUAL conditional velocity moment. The potentially
wrong Bessel carrier is controlled here because r0 is structural at
m epsilon squared=1. It would not justify a scale-uniform transfer
with fixed m and r0 tending to infinity.

Let u(V) be the first-variation test of E. Its elementary bound is
`|u|<=W(2r0+r0^2)`, and `int u dnu=E(nu)`. On the direction
zeta=U_j nu,

    dot rho=rho mean_nu(U_j),
    dot beta=mean_nu[U_j(u/F_delta-beta)],
    |dot beta|^2<=C_b mean_nu(U_j^2).                (F5)

The mean of u/F_delta-beta is zero. These formulas need only the
second moment, with the usual truncation of U_j if initially required.

## 3. The complete velocity leg of the bounded outer Hessian

The chain rule for H_local, on any tangent zeta, is

    D2 H_local[zeta,zeta]
       =G''(1+beta)^2(dot rho)^2
          +4rho w'(1+beta)dot rho dot beta
          +2G(dot beta)^2
          +[2w(1+beta)/F_delta]D2 E[zeta,zeta].       (F6)

The first three terms form the positive outer Hessian from BE.
For the special weight, `G''rho^2<=C_alpha rho w` and
`rho w'<=alpha w`. Inserting (F4)--(F5) and applying Cauchy to the
mixed scalar term yields

    sum_(j=1)^d D2 H_local[U_j nu,U_j nu]
                        <=C_(b,alpha) w(rho)int |U|^2 dnu.     (F7)

The constant is independent of rho,kappa,epsilon and the spatial blur.
The density weight remains present on the right. Since w<=1, an
ordinary moment bounds it, but not conversely.

## 4. Exact physical transport and auxiliary spatial heat

Work in the fixed Galilean frame with incoming center v_*, and observe
only the current spatial position with a Gaussian of variance delta^2.
Let nu_y(dV) be the resulting velocity-valued density. Its mass is
rho(y). For a fixed positive spatial blur, or first under smooth
compact approximations, define

    H=int H_local(nu_y)dy,
    D_aux=sum_j int D2 H_local(nu_y)
                               [partial_j nu_y,partial_j nu_y]dy,
    M2_w=int w(rho(y))int |V-v_*|^2 nu_y(dV)dy.       (F8)

Under auxiliary COMMON spatial heat with generator Delta_y,

    partial_s H=-D_aux.                             (F9)

This includes both BE's mixed density/conditional quadratic and its
nonnegative ratio-Fisher contribution. In particular

    D_aux>=c_alpha int
                    [G''|grad rho|^2+G|grad beta|^2]. (F10)

For the actual free transport, the velocity-valued density has
transport part `partial_t nu_y=-sum_j partial_j(U_j nu_y)`.
Integrating the first variation by parts and differentiating that
test in the measure direction gives the EXACT identity

    T_H=sum_j int D2 H_local(nu_y)
                                      [U_j nu_y,partial_j nu_y]dy. (F11)

There is no conditional mean replacement in (F11). Positive
semidefiniteness of the complete Hessian, then (F7), gives

    |T_H|<=C_(b,alpha) sqrt(M2_w D_aux).              (F12)

This is a correct-carrier transport/Fisher inequality. It uses the
full Hessian, including the conditional scalar perspective part;
BE's ratio Fisher by itself would not control every mixture derivative.

To justify (F9)--(F12) beyond smooth priors, keep a positive spatial
blur, truncate the actual second-moment tail, and use the two Cauchy
estimates in Section 2 as integrable bounds. Spatial cutoffs have
boundary terms controlled by the finite mass and second moment.
The positive quadratic terms pass by lower semicontinuity. One may
also work throughout at the smooth actual stages used by the native
construction. No moment of the initial position is required.

## 5. Raw-position velocity collisions and honest large-mark exits

At a CURRENT-position observation, a velocity jump leaves rho(y)
unchanged. Only the conditional scalar perspective changes. Therefore
the complete physical collision of H is exactly

    C_H=(2/F_delta)int w(rho)(1+beta) C_E(y)dy,       (F13)

where C_E(y) is the original conditional velocity collision of E at
that output. Averaging the original row conditional on (y,V) retains
its evenness and ellipticity, because the spatial observation kernel
does not change under a velocity mark. This is an actual conditional
row, not source-receiver symmetrization.

The fixed-scale test u(V) has uniformly bounded size and source
velocity Hessian bounded by C epsilon^(-2). Thus

    |C_E(y)|<=C_b Lambda epsilon^(-sigma)rho(y),
    |C_H|<=C_b Lambda epsilon^(-sigma)R_w.            (F14)

One may retain the stronger signed scalar collision estimate instead:

    C_H<=(2/epsilon^sigma)int G(rho)(1+beta)
                              [-nu C0/F_delta+B(1-beta)].      (F15)

This has a negative near-point contribution but no universal negative
sign when the deficit is large. The simple absolute bound (F14) is
sufficient for the scale calculation below.

The first-variation formula BE B20 and the structural ratio bound now
give the sharper POINTWISE source bound

    |h_kappa(X,V)|<=C_b,alpha [S_x^*w(rho)](X).       (F16)

For KG's true exit at a mark |w|>R epsilon, the source's X is unchanged.
Evaluate (F16) at its literal receiving velocity and then integrate the
actual sending prior. The absolute exit contribution is at most

    C_(d,sigma,b,alpha) Lambda R^(-sigma)
                                         epsilon^(-sigma)R_w. (F17)

There is no global-density maximum or extra inverse spatial-blur cost.
The exact exit sign may still be either sign for H; (F17) is an
absolute bound at the TRUE postjump state.

## 6. What the honest recent-cohort moments actually pay

On KG's h-long alive cohort, with epsilon=h^(1/sigma) and incoming
velocity cell of diameter epsilon, its actual moment theorem gives

    M2_w(t)<=E[1_(t<tau)|V_t-v_*|^2]
                                  <=C_R M epsilon^2.          (F18)

For an auxiliary spatial heat clock s(t) of constant speed A>0,
combine (F9), (F12), (F14), and (F17). Young's inequality yields

    d/dt H(t,s(t))+(A/2)D_aux(t,s(t))
       <=C M2_w(t)/A
          +C Lambda(1+R^(-sigma))epsilon^(-sigma)R_w(t,s(t)).  (F19)

Choose `A=h epsilon^2`. Since R_w<=M, integrating for time h gives

    H_end+(h epsilon^2/2)int D_aux dt<=H_initial+C_R M.          (F20)

The initial entropy is at most 4M, even if the spatial birth measure
is singular. Its initial positive spatial blur can therefore decrease
to zero in this inequality. The auxiliary spatial variance added over
the interval is `2Ah=2h^2 epsilon^2`, precisely the natural kinetic
observation scale. This is a legitimate bounded-entropy/Fisher ledger.

To match a larger structural blur L from the relative-gap theorem,
one may instead take `A=(L^2/2)h epsilon^2`; the terminal added
variance is then exactly `L^2 h^2 epsilon^2`. Only structural
constants in (F20) change. No gap at a smaller unproved blur is used.

Its cost is CRITICAL for a fresh cohort: the resulting bound on the
integrated density Fisher is of size `M/(h epsilon^2)`. The transport
cost and velocity collision both integrate to order M on the h-long
interval. No exponent gain or unsmoothed spatial estimate is claimed.

## 7. The exact remaining relative-moment and long-history obligations

Replacing (F18) by

    M2_w<=C epsilon^2 R_w                            (F21)

would be a stronger RELATIVE density-weighted conditional moment
statement. Ordinary second or sixth moments do not imply it: they
bound the weighted numerator by a multiple of M, not by the possibly
small R_w. This note does not assert that (F21) is false under every
actual-history hypothesis; it identifies the missing implication.

Nor does the positive auxiliary heat clock in (F19) automatically
control the zero-auxiliary-age boundary at later physical times.
Running that clock backward reverses the favorable dissipation sign.
A proof of spatial absolute continuity or the target communication
estimate must address that boundary or another signed long-history
relation. Summing fresh-cohort bounds introduces their actual birth
faces and retains KG's sharp scaling cost.

The new supported statement is the complete Hessian transport identity
and its bounded, source-correct recent-cohort Fisher budget. All
coefficient, density-weight and actual-exit carriers remain explicit.
