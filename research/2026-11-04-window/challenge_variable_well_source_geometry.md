# Native source constraints for a variable velocity well

Date: 2026-11-04. Author: `/root/core_challenge`.
Abbreviation: VWS. Status: complete finite-dimensional source calculation;
independent audit requested. This extends the fixed-width four-velocity
calculation communicated by `/root/core_response` and `/root`.

The result concerns an explicit complete velocity-profile class. It
does not assert that an arbitrary sharp native field has this form.
It retains the variable width and depth, including the transport-invariant
fan escape that a fixed-width argument would miss.

## VWS1. Shape and actual equation

Work in dimension one, with `0<sigma<2`. Let phi_delta be a bounded even
smooth approximation of a capped absolute-value well. Require, for
all sufficiently small delta,

`phi_delta(r)=r`, `phi_delta'(r)=1`, for `1/3<=r<=5/3`,

and `phi_delta(r)=P0>0`, `phi_delta'(r)=0` on a neighborhood of r=5.

The functions and their first derivatives are uniformly bounded globally,
and their second derivatives are uniformly bounded on fixed neighborhoods
of these selected radii and their negatives. Their smoothing near zero
may become arbitrarily sharp in the second derivative.
For example, smooth |r| only near zero, keep it unchanged on the stated
linear interval, and smoothly flatten it to a constant before radius 4.

On a source time-space region let h,A,L,S be C1, with A,L>0, and use
the COMPLETE receiving profile

`F(t,x,v)=h(t,x)-A(t,x) phi_delta((v-S(t,x))/L(t,x))`.   (VWS1)

Suppose the original increment-even row satisfies the stable upper
bound Lambda and

`T F+L_k F=g`, `|g|<=eta`                              (VWS2)

at all admitted sources. A merely essential source bound is sufficient
by the continuity argument below. The same estimates hold with the
opposite sign before L_k, since only an absolute source bound is used.

Assume that the eight velocities

`v=S+-r_j L`, `r_1=1/2`, `r_2=1`, `r_3=3/2`, `r_4=5`   (VWS3)

lie in the classical equation region with a margin. All far receivers
in the stable integral retain the profile in VWS1. An unspecified
different exterior would require an additional tail term.

At each selected source radius the paired stable integral of phi_delta
is bounded independently of delta. Small receiving increments stay
inside a fixed smooth source neighborhood; increments that can reach
the smoothed corner have magnitude bounded away from zero; and the
tail uses the uniform height bound. Scaling w=Lz therefore gives

`|L_k F(t,x,S+-r_j L)|<=C A L^(-sigma)`.               (VWS4)

Set

`Z=eta+C A L^(-sigma)`, `kappa=L^(-sigma)+eta/A`.

Then each of the eight transport derivatives has absolute value at
most Z. For an essential source, this follows first almost everywhere
near each selected source, using the uniform receiving estimate there.
Continuity of T F,A,L extends the same bound to the selected point.
No representative of k or g is evaluated on a null set.

## VWS2. Even pair equations determine two material combinations

Write `D_S=partial_t+S partial_x` and z=(v-S)/L. Direct differentiation
of VWS1 gives

`T F = D_S h+z L h_x -(D_S A+z L A_x)phi(z)
       +(A/L)phi'(z)D_S S+A z phi'(z)S_x
       +(A/L)z phi'(z)D_S L+A z^2 phi'(z)L_x`.         (VWS5)

The even pair average at r is consequently

`E_r=[T F(S+rL)+T F(S-rL)]/2
     =D_S h-(D_S A)phi(r)
         +A[S_x+D_S log L] r phi'(r)`.                (VWS6)

The three rows `(1,phi(r),r phi'(r))` at r=1/2,1,5 are linearly
independent. The first two are `(1,r,r)`, and the last is `(1,P0,0)`;
their determinant is `-P0(1-1/2)`, up to the column sign convention.
Inverting this fixed matrix yields

`|D_S h|/A+|D_S log A|+|S_x+D_S log L|<=C kappa`.     (VWS7)

The cap radius is substantive. If all chosen radii lie in one pure
power part of the shape, phi and r phi' are proportional, and the
two material combinations cannot be separated. VWS7 does not discard
that degeneracy; it uses an actual additional receiving/source region.

## VWS3. Odd pair equations also constrain acceleration and spatial width

Divide the odd pair difference by 2rL. Formula VWS5 gives

`O_r=[T F(S+rL)-T F(S-rL)]/(2rL)
     =h_x-A_x phi(r)+(A/L^2)D_S S [phi'(r)/r]
                           +(A/L)L_x [r phi'(r)]`.    (VWS8)

The four rows

`(1,phi(r),phi'(r)/r,r phi'(r))`

at r=1/2,1,3/2,5 form an invertible matrix. The first three have form
`(1,r,1/r,r)`. Multiplying their rows by r reduces the relevant
three-column determinant to a nonzero Vandermonde determinant for
the three distinct radii. The cap row `(1,P0,0,0)` separates the
second and fourth columns. Since |O_r|<=C Z/L, inversion gives

`(L/A)|h_x|+L|partial_x log A|
                  +|D_S S|/L+|L_x|<=C kappa`.         (VWS9)

Together VWS7--9 are native-source constraints on the complete moving
well. They use the original equation at eight actual velocities and
an upper stable bound. They do not posit an arbitrary spatial drift
or infer a derivative bound from a value estimate.

## VWS4. A genuine weighted spatial-volume identity

Let x(t) solve `x'=S(t,x)` inside the region, and let J(t) be the
Jacobian of this classical spatial flow with respect to its initial
point, normalized by J(t0)=1. Then

`d(log J)/dt=S_x(t,x(t))`.

Along this same trajectory, VWS7 implies

`|d(log A)/dt|<=C kappa`,

`|d(log(J L))/dt|<=C kappa`.                            (VWS10)

With `K(t0,t)=int_(t0)^t kappa(s,x(s))ds`, the exact consequence is

`exp(-C K)<=A(t,x(t))/A(t0,x(t0))<=exp(C K)`,

`exp(-C K)<=J(t)L(t,x(t))/L(t0,x(t0))<=exp(C K)`.        (VWS11)

Thus spatial compression has a paid width change. It cannot be
introduced while treating the original profile width as an unrelated
free parameter.

For a fixed quadratic envelope coefficient B_env>0, define the
nominal linear-part pinning half-width

`P_pin=A/(2B_env L)`.

For the ideal absolute-value core, this is the necessary subgradient
condition `|c-S|<=P_pin` for the winner v=S. A bounded cap gives an
additional height restriction of order sqrt(A/B_env), which can only
reduce the actual pinning interval. Smooth-corner near-pinning has
the corresponding constant-factor version.

Equation VWS11 yields the useful relation

`exp(-2C K)<=P_pin(t)/(P_pin(t0)J(t))<=exp(2C K)`.       (VWS12)

If K is bounded, compression narrows the center pinning interval by
the same Jacobian factor, up to a controlled constant. This is a
positive geometric constraint for this profile class, not a generic
monotone-flow assertion.

## VWS5. Fixed curvature scale and the fan obstruction

If `A=B_well L^2` with a fixed positive B_well, then
`D_S log A=2D_S log L`. Equations VWS7 therefore strengthen to

`|D_S log L|+|S_x|
     <=C[L^(-sigma)+eta/(B_well L^2)]`.                (VWS13)

This holds even when L depends on both t and x. For an actual fan
`S=(x-x_k)/tau`, tau=t-t_k>0, it gives

`L^2/tau<=C[L^(2-sigma)+eta/B_well]`.                  (VWS14)

In particular if L<=1, B_well is comparable with alpha, and the
original source is at most C alpha, the ratio L/sqrt(tau) cannot
diverge. For a zero source the sharper relation is L^sigma<=C tau.
Thus this fixed-curvature-scale well cannot keep a Brownian center
inside an overwhelmingly wider-than-diffusive pinning interval during
arbitrarily short deterministic fan cells.

The statement requires all eight source velocities to remain admitted.
It is a local calculation, not a claim about wells extending outside
the equation domain.

## VWS6. Local wells with the actual native exterior retained

The complete receiving-profile assumption can be replaced by the
contact-tail lemma in NWC,
`core_native_well_branching_source_constraint.md`, frozen blob
`4ea4954f754ef893522e0df27f6987bc28d76a57`. Its NWC1--5 were read in
full and independently reconstructed for this use.

Suppose VWS1 holds only on the local velocity interval containing
the actual B_env-envelope winner v_* and all eight test neighborhoods,
up to a remainder R with `|D_v^2 R|<=C B_env` on that interval and
`|T R|<=eta_R` at the tests. Assume `|v_*-S|<=c1 L`, with the same
fixed separation from the off-corner neighborhoods as in NWC, and
0<L<=L0 for a sufficiently small fixed L0. Let D and N_* be the
ACTUAL envelope deficit and negative paired-curvature integral at
this same winner, as in NWC1.

The uniform first-derivative bound in VWS1 is used here on the center
interval containing `(v_*-S)/L`, not just at the off-corner tests.
Stationarity introduces the derivative at that winner when the
compensated increment is subtracted. This local derivative condition
was identified explicitly in the independent review by `/root/core_response`.

NWC's compensated first difference q obeys

`int |q|nu<=C(N_*+B_env+D)`.

At an off-center test u, the local well and the remainder give

`|q(u-v_*)|<=C(A+B_env L^2)`,

`|delta_w^2 F(u)|<=C(A/L^2+B_env)|w|^2`, `|w|<=r0 L`.

The proof of NWC2 now gives, without changing any receiving value,

`|L_k F(u)|
    <=C[N_*+B_env+D+A L^(-sigma)+B_env L^(2-sigma)]
    <=C[N_*+B_env+D+A L^(-sigma)]`.                     (VWS15)

For clarity, the local small marks and center subtraction cost
`A L^(-sigma)+B_env L^(2-sigma)`. The remaining translated q terms
use the same global integral at the original winner. The smooth
cutoff-linear operator costs `C|p|<=C(B_env+D)`. No global model
profile or new source row is inserted.

Consequently every matrix estimate above remains valid with

`kappa_native=L^(-sigma)
              +(eta+eta_R+N_*+B_env+D)/A`              (VWS16)

in place of kappa. For the original essential-source/Borel-exterior
convention, retain NWC5's finite-radius passage and its explicit
vanishing tail remainder in the numerator. The matrix inversion does
not remove or improve that remainder.

This extension is naturally an A-weighted source estimate. NSE pays
the integral of `N_*+B_env+D` under its own actual law when
B_env is comparable with alpha. Dividing by a much smaller A is
NOT free; VWS16 retains that factor. In the fixed relation
`A=B_well L^2`, with B_well comparable to B_env, this gives exactly
the integrated width-squared fan price used by NWC, now including
variable L and the extra cap tests that separate its derivatives.

## VWS7. Variable depth still has a real startup interface

With A and L independent, VWS7 controls `S_x+D_S log L`, not S_x
separately. The transport-invariant fan

`S=(x-x_k)/tau`, `L=K0/tau`, `A=constant`

has `S_x+D_S log L=0` and `D_S A=0` exactly. Its argument is
`(tau v-(x-x_k))/K0`, which is invariant under free kinetic transport.
It is therefore NOT ruled out by VWS7. Its nominal pinning width
is proportional to tau and tends to zero at the fan's birth. The
native source calculation preserves that startup issue rather than
declaring this legitimate cancellation impossible.

One must still show how a classical common profile could select and
maintain a coded outgoing branch through that initially unpinned layer,
or prove that the original global source prevents doing so. VWS12
also does not itself provide a common lower component for two arbitrary
native high/low path families. Those remain the exact limitations of
the present positive profile calculation.
