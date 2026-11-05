# Endpoint-color-dependent tube entropies: signed freezing and signal conservation

Date: 2026-10-26. Author: `/root/fresh_target_attack/crossing_cycle/pair_entropy_check`.
Status: corrected exact auxiliary calculation, author-reconstructed after the
parent identified the signed-freezing argument; independent review pending.
This is not a target counterexample or a proof that all crossing cycles fail.
It reduces a broad dynamic local entropy-cycle class to scalar entropies
with an O(delta) SIGNED expected-flux error.

Complete inputs read: LCO `linear_common_observation_20261026.md`, its
complete audit, OCS `original_color_spatial_smoothing_20261026.md`, TCF
`fixed_window_tube_collision_flux_20261026.md`, and the actual-source
Legendre and complementary actual-interval probes. The calculation below
uses the same actual classical-test/approximation interface as LCO/TCF.

## PET1. Admitted local class and original color budgets

Work in d=1. Let two original backward kinetic paths have physical time
S_r=t_star-r, absolutely continuous positions X_i'=-V_i, and original
marginal generators in their joint filtration. Simultaneous common jumps
are allowed. Stop at tau<=T, retaining the triggering jump, inside a
compact equation region and while |X_1-X_0|<=l. Set

    z_i(r)=f(S_r,X_i(r),V_i(r)),    0<=z_i<=1.

The original PDE test gives

    dz_i=dM_i+b_i dr,     |b_i|<=eta,
    E [M_i]_tau<=C_E delta.                         (PET1.1)

For the signed-freezing conclusion in PET4 also retain the full original
optional gap budget

    E[z_0(rho)+1-z_1(rho)]<=2 delta

for EVERY stopping time rho<=T, with the processes stopped at their
retained exit if necessary. This follows directly from the original
nonnegative low/high gap comparisons when delta=epsilon_gap+eta T.
In particular eta T<=delta. It is stronger than just PET1.1.

Here brackets denote total quadratic variation of the martingale part;
for these pure-jump actual approximants its expectation is the usual
original outgoing Gamma budget. A shared common channel can create cross
variation, but |d[M_0,M_1]| is bounded by (d[M_0]+d[M_1])/2 in the estimates
below. The estimates also hold with continuous martingale parts included.

Let F(c,z_0,z_1) be C2 on a neighborhood of [0,1]^3, with bounded displayed
derivatives. A receiver u lies in a fixed admitted velocity interval.
Define the ORIENTED tube primitive

    B_r(u)=integral_(X_0(r))^(X_1(r))
               F(f(S_r,x,u),z_0(r),z_1(r)) dx.       (PET1.2)

This includes finite sums of smooth scalar color entropies with arbitrary
C2 weights depending on BOTH actual endpoint colors, and either tube
orientation. Receiver averaging by a fixed bounded probability density H
is allowed. Different pieces of a finite local cycle may be collected
linearly into one effective F when they use this same tube, clock and
receiver. Nonlinear expressions involving several different receiving
velocities are outside this class; their unequal transport velocities
create additional interior transport terms.

## PET2. Exact stochastic identity; no hidden cross-variation trace

Write f_i^u=f(S_r,X_i(r),u), z=(z_0,z_1), and

    A_i(r,u)=integral_(X_0(r))^(X_1(r)) F_(z_i)(f(S_r,x,u),z(r-)) dx.

At ordinary times, transport of the moving interval gives

    dB_r(u)= { (u-V_1) F(f_1^u,z) -(u-V_0) F(f_0^u,z)
              -integral_(X_0)^(X_1) F_c(f,z)(L_K f+h)(S_r,x,u) dx }dr
              +sum_i A_i(r,u) dz_i(r) +dR_r(u).    (PET2.1)

For pure-jump z, R is the sum over its jumps of

    integral_(X_0)^(X_1) [F(f,z+Delta z)-F(f,z)-F_z(f,z) dot Delta z]dx.

The pre-jump color is used in that expression. Positions and the
fixed-receiver field f(S_r,x,u) do not jump when a source velocity jumps.
Thus there is NO jump cross-variation between the tube's interior field
and the endpoint colors. Their simultaneous jumps are entirely contained
in the two-variable Taylor remainder above. Its total variation satisfies

    E TV(R(.,u))<=C l ||D_z^2 F||_infinity delta.    (PET2.2)

With a continuous martingale component, its usual Hessian bracket term
has the same bound. Also |A_i|<=l ||F_(z_i)||, so the expected endpoint-color
drift contribution is at most C l ||F_z|| eta T, and the stochastic
integrals against M_i have expectation zero after stopping. This remains
true for common original events: PET1.1 uses each FULL original marginal
kernel, and the joint Hessian estimate handles their cross variation.

For precision, no uniform bound on the TOTAL VARIATION in time of the
fixed-receiver field is asserted. For each individual classical solution
and stopped compact region that field is continuous and has finite
variation along the absolutely continuous endpoints. That is enough for
the product/Itô formula, and its potentially large finite-variation term
is retained exactly as the collision integral in PET2.1.

Consequently, after bounded deterministic or predictable absolutely
continuous clock weighting w with controlled total variation, the
boundary action differs from

    E integral_0^tau w(r) integral H(u)
       integral_(X_0)^(X_1) F_c(f(S_r,x,u),z(r-)) L_K f(S_r,x,u)
                                                    dx du dr           (PET2.3)

by at most

    C_F l [||w||_infinity+TV(w)+eta integral |w|dr
                                      +||w||_infinity delta].          (PET2.4)

The source term in PET2.1 and the endpoint-color drifts are both included.
For random w the displayed norms can be deterministic pathwise bounds.
The endpoint at tau is retained; |B_tau|<=l||F||. A usual survival weight
and smooth deterministic gate satisfy the stated conditions. No future
favorable event is inserted into an optional identity.

## PET3. Exact signal conservation

At ideal low/high colors, z=(0,1), f_0^u=0, f_1^u=1, define

    D_F=F(1,0,1)-F(0,0,1)
       =integral_0^1 F_c(c,0,1)dc.                 (PET3.1)

Subtract F(0,z) from F if desired. This changes neither F_c nor D_F;
it removes a color-independent geometric primitive whose moving-boundary
and endpoint-color terms are already accounted for by PET2. Then the
ideal boundary signal is simply (u-V_1) D_F.

Thus every exact algebraic cancellation of the interior L_K f term at
the ideal labels, valid for arbitrary possible interior color c, requires

    F_c(c,0,1)=0 for every c in [0,1],

and necessarily D_F=0. The same conclusion applies to any finite signed
sum of primitives in PET1, after combining them into its effective F.
In particular a two-direction crossing cycle cannot cancel its interior
collision coefficient pointwise while retaining a nonzero ideal
low/high signal merely by adding smooth functions of the two colors.
This is the exact scope of the no-cancellation statement. It does not
exclude a nonalgebraic signed estimate of PET2.3, a larger current class,
or cancellation using additional dynamical information about L_K f.

There is also the quantitative bound

    |D_F|<=sup_(0<=c<=1)|F_c(c,0,1)|.

A color-sensitive signal therefore requires a nonvanishing interior
collision coefficient somewhere; making that coefficient uniformly
small makes the signal at least equally small.

## PET4. A positive signed-flux freezing theorem

Let

    F_bar(c)=F(c,0,1),     G(c,z)=F(c,z)-F_bar(c),
    g(z)=z_0+1-z_1>=0.

Bounded first derivatives give |G(c,z)|<=C_F g(z), uniformly for
c in [0,1]. Apply PET2 to G itself. This bounds the SIGNED expected
collision-flux difference

    E integral_0^tau w(r) integral H(u) integral_(X_0)^(X_1)
          [F_c(f,z)-F_c(f,0,1)] L_K f dx du dr.     (PET4.1)

No absolute-value bound on its integrand is needed. Suppose the alive
source and receiving velocities are bounded, l<=1, and w is adapted,
continuous of finite variation with deterministic bounds

    sup |w|<=W_0,      TV(w)<=W_1.

The following terms in the G identity are all paid:

* Its boundary action is at most
  C_F (U+R) W_0 integral_0^T E[g(z(r wedge tau))]dr
  <=C_F (U+R) W_0 T delta, because |G|<=C_F g.
* Initial and retained terminal primitives cost at most C_F l W_0 delta.
* Its endpoint-color drift and PDE source terms cost at most
  C_F l W_0 eta T<=C_F l W_0 delta.
* Its two-variable jump/continuous-martingale Taylor correction costs
  at most C_F l W_0 delta by PET2.2.
* The clock-weight variation costs at most C_F l W_1 delta, as justified
  just below.

The stochastic integrals still have zero expectation. Consequently

    |PET4.1|<=C_(F,R,U,T,W_0,W_1,C_E) delta.        (PET4.2)

The constant is independent of spatial width, individual classical
derivatives of f, microscopic consistency cutoff, and the interior
collision amplitude. In particular ALL smooth dynamic endpoint-color
primitives in PET1 reduce, for their signed expected tube fluxes, to the
frozen scalar entropy F_bar modulo O(delta).

Here is the bounded-variation weight justification. Set
A_r=TV(w;[0,r wedge tau]), extend g by its stopped value, and let
rho_a=inf{r:A_r>=a}. The nonnegative Lebesgue--Stieltjes change of variables
gives, with the usual infinite inverse convention,

    E integral_0^tau g(z(r))dA_r
       =integral_0^(W_1) E[g(z(rho_a))1_{rho_a<=T}]da
       <=integral_0^(W_1) E[g(z(rho_a wedge T))]da
       <=2 W_1 delta.                             (PET4.3)

Each rho_a wedge T is a stopping time because A is adapted and continuous.
Any ambiguity at flat levels or the countable jump times of z affects
a null set of a. This proves the required bound even when the weight
variation is selected adaptively from the original joint filtration.
A smooth gate times a usual adapted survival weight is covered.

The distinction is important: near-constant colors do NOT give a direct
absolute estimate of [F_c(f,z)-F_c(f,0,1)]L_K f. They DO give the signed
integrated estimate PET4.2 through the same exact tube equation. Paying
dynamic endpoint-color weights therefore adds no new leading signed
collision term beyond a scalar entropy in this class.

### PET4b. Smooth original strip records need no maintained tube

The same result applies to an original pair stopped only at its common
compact-domain exit, first common observation, or T; no maintained
proximity assumption is needed. Put Y=X_1-X_0 and choose a FIXED smooth
cutoff chi with 0<=chi<=1, chi=1 on [-1,1], support in [-2,2], and
bounded derivative. Replace the G tube primitive by

    C_r(u)=chi(Y_r/l) integral_(X_0(r))^(X_1(r))
                         G(f(S_r,x,u),z(r))dx.      (PET4.4)

All stochastic, source, initial and terminal estimates above now use
|Y|<=2l on the support of chi. The only additional term is

    integral w(r) chi'(Y_r/l) (Y_r'/l) B_G(r,u) dr.

On the support of chi', |B_G|<=2l C_F g(z), while
|Y'|=|V_0-V_1|<=2R before the stop. Therefore its absolute expectation
is at most C_F ||chi'||_infinity W_0 R T delta. No total variation of
chi(Y/l), number of strip crossings, or transversality estimate is used.
It follows that

    |E integral_0^tau w(r) chi(Y_r/l) integral H(u)
       integral_(X_0)^(X_1) [F_c(f,z)-F_c(f,0,1)]L_K f dx du dr|
        <=C_(F,R,U,T,W_0,W_1,C_E,chi) delta.        (PET4.5)

Constants remain independent of l. The original LCO occupation can use
this smooth success weight directly: chi>=1_{|Y|<l}, so its mass retains
the linear lower bound; chi<=1, so both original receiving-fiber deficit
bounds remain at most delta by the same marked compensator identity.
This is a smooth variant of the record, not an assertion that an
arbitrary signed flux over the hard strip can be replaced for free.
No sharp-indicator approximation with a new boundary-layer derivative
cost is claimed.

## PET5. Scalar entropy rewriting still leaves the interior collision flux

For a scalar entropy eta(c), the usual rewrite is

    eta'(f)L_K f=L_K[eta(f)]-R_eta(f),
    R_eta(f)=integral [eta(f')-eta(f)-eta'(f)(f'-f)]K(v,v')dv'.

Convex eta gives R_eta>=0 at each base. An oriented spatial integral can
reverse this sign; even on an ordered tube the remaining L_K[eta(f)] is
an interior collision flux with the same rough-source issue. The special
choice eta_0(c)=c^2, eta_1(c)=(1-c)^2 gives effective eta=2c-1:
its two Bregman remainders cancel exactly, and its collision coefficient
is 2. PET3 shows that this familiar quadratic failure is one instance
of a general signal-preservation identity. PET4 now proves that smooth
dynamic dependence on both actual endpoint colors cannot change this
leading scalar-entropy algebra, up to the original O(delta) errors.

## Scope

This note supplies an exact actual-law extension of TCF to smooth
endpoint-color-dependent tube entropies, a positive O(delta) signed-flux
freezing theorem using full optional gap budgets, and the associated
pointwise collision-cancellation constraint. No bounded-source
actual-time example violating the missing upper comparison is constructed.
The unrestricted Holder target and the signed microscopic tube-flux
estimate remain unresolved.
