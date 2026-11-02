# A constant kinetic lower channel at near-extreme independent triple contacts

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: exact contact-neighborhood inequality. It preserves the actual
center row and pays unmatched rows using the same solution's extremal
range. Contact creation and a quantitative propagation/contradiction
argument remain open.

## ETC1. Independent phase coordinates and their transport

Let -1<=f<=1 solve the original classical equation at the three bases
`z_+,z_-,z_0`, with source bounded pointwise by H_0 there. Define

    F=f(t,x_+,v_+)+f(t,x_-,v_-)-2f(t,x_0,v_0),
    Y=(x_+-x_-)/2,       H=(v_+-v_-)/2,
    E_x=(x_++x_-)/2-x_0, E_v=(v_++v_-)/2-v_0.

These are independent coordinates together with (t,x_0,v_0). The
full three-particle transport in these coordinates is exactly

    T_3=partial_t+v_0.grad_(x_0)+H.grad_Y+E_v.grad_(E_x). (ETC1)

No spatial receiver jumps have been introduced. At E_x=E_v=0 this
reduces to the midpoint geometry of TPM, but the comparison is made
on independent triples so unmatched actual jumps remain admissible.

Let a positive localized maximum of

    F-P(t,x_0,v_0,Y,H)-Xi(E_x)-A phi_delta(E_v)       (ETC2)

be attained at an interior spatial/velocity contact, over a backward
time interval including its terminal face. The receiving comparison
must hold globally on the admitted velocity fibers. Here P is smooth
near the contact and has a global second derivative bound M in the
velocity variables (v_0,H); its full stable generators in those
variables must be finite. A bounded smooth P is sufficient. Xi is
smooth, and phi_delta is the ECD regularized alpha-power, 0<alpha<sigma.
Assume the same three values are near the common global bounds:

    f(z_+),f(z_-)>=1-eta,       f(z_0)<=-1+eta.      (ETC3)

## ETC2. Exact lower channels preserve both defects

Every endpoint row contains lambda nu. Split that amount equally into
the following two constant joint channels:

    synchronous: (w_+,w_-,w_0)=(w,w,w), intensity (lambda/2)nu(dw);
    opposite:    (w_+,w_-,w_0)=(w,-w,0), intensity (lambda/2)nu(dw).

The endpoints consume exactly lambda nu each. The center consumes
only (lambda/2)nu, leaving its true nonnegative residual row
`K_0-(lambda/2)nu`. The endpoint residuals are `K_+-lambda nu` and
`K_--lambda nu`. No row or source is discarded or replaced.

Both channels preserve E_x and E_v. The synchronous channel changes
only v_0, and the opposite channel changes only H. Therefore their
combined generator on the contact cost is exactly

    (lambda/2)(L_nu^(v_0)+L_nu^H)P.                 (ETC4)

The original coordinate compensators agree with these two directional
generators. Symmetry of nu also verifies this directly with centered
second differences. This is a constant kinetic operator in the full
doubled variables `(x_0,Y;v_0,H)`, rather than in separation alone.

If only the opposite channel of full intensity lambda is wanted,
one instead obtains `lambda L_nu^H P` and leaves the entire center
row residual. The following proof applies to either choice.

## ETC3. Every unmatched row has a capped favorable sign

At the high endpoint, its actual centered increment is at most 2eta.
At the low center, the favorable signed quantity `-2 Delta_w^2 f`
is at most 4eta. Independently changing one receiving velocity in
the global contact ETC2 bounds each of these same signed quantities
by the corresponding centered increment of its cost.

For an endpoint jump, H changes by plus or minus w/2 and E_v by w/2.
For a center jump, v_0 changes by w and E_v by -w. Thus each centered
cost is at most

    C_alpha [M+A delta^(alpha-2)] |w|^2.             (ETC5)

The Xi term is unchanged by every velocity jump. Stable evenness
allows these centered bounds to be integrated without a hidden
linear compensator. ECD's exact quadratic-cap calculation then pays
the SUM of all three residual operator contributions by

    C_(d,sigma,alpha) Lambda eta^(1-sigma/2)
                           [M+A delta^(alpha-2)]^(sigma/2). (ETC6)

In particular, the center's whole remaining actual row is present
with its favorable minus-two sign. Merely bounding the uncapped
defect generator, as in TPM7, would miss the additional shared-value
cap in ETC3.

One may use the separate endpoint/center deficits instead of eta.
Since `4-F=(1-f_+)+(1-f_-)+2(1+f_0)`, total triple deficit at most
eta implies the same estimate with a structural constant.

## ETC4. The resulting precise contact inequality

The forward-time contact derivatives give `T_3 F>=T_3(cost)`. Use the
actual three PDEs, the exact baseline receiving comparison ETC4,
the residual bound ETC6, and the source sum bounded by 4H_0. The result
is

    (partial_t+v_0.grad_(x_0)+H.grad_Y)P
           +E_v.grad_(E_x)Xi
       <=(lambda/2)(L_nu^(v_0)+L_nu^H)P+4H_0
          +C Lambda eta^(1-sigma/2)
                             [M+A delta^(alpha-2)]^(sigma/2). (ETC7)

Every term is evaluated at the one actual contact. The defect transport
term is displayed, not assigned an unspecified bounded constant. At
E_v=0 it vanishes; at a soft contact its size must be paid using the
chosen Xi and a proven defect bound. Other localization terms belong
inside P and are paid through their derivatives and full generators.

The essential-norm convention may be handled by the inherited
separated-tail cutoff and continuous extremal envelopes. This can
select admissible contact rows, and then the same selected rows must
be used consistently in the channel/residual decomposition. The
constant lower channels remain available for every such row.

## ETC5. Exact open interfaces

If eta and delta obey ECD3 and the remaining terms are controlled,
ETC7 approaches a constant-coefficient kinetic contact inequality.
This is a conditional analytic input, not an asserted limiting PDE
for every midpoint triple. One must prove that actual maximizing
triples have the required quantitative near-extremal values, that
their midpoint-defect transport is negligible, and that the resulting
estimate propagates enough information to contradict oscillation.

A near-maximal high-minus-low PAIR does not automatically provide a
midpoint triple with two high endpoints and one low center. Nor may
one normalize different fibers separately to manufacture ETC3. These
are genuine remaining geometric obligations. No spatial density,
forward maximum principle for rough rows, or arbitrary source trace
is used or concluded here.
