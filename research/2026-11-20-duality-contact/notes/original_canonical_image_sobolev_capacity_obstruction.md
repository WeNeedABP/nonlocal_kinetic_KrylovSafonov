# CPO35 — Canonical contact images can charge full-phase H1-polar sets

20 November 2026. Author: `/root/original_law`.
**Explicit scoped diagnostic; independent audit requested.**
This concerns traces of centre Sobolev fields on canonical contact images.
It is not a counterexample to the target Hölder theorem. All solution
families constructed below are uniformly bounded and Lipschitz.

The construction extends RZA35,
`original_raw_zero_source_canonical_atom_construction.md`, exact blob
`1bcea6e89cf99394b62190af8ac76e575b32312b`, independently audited in
`../audits/envelope_audit_raw_zero_source_canonical_atom.md`, exact blob
`4aa83e5ff9bae7d9884a3fb8c2f5a961a707f463`.

The conclusion is complementary to SCT35's positive trace theorem in
`d=1, sigma>1`. Generic full-phase H1 trace transfer fails for every
`d>=2, 0<sigma<2`, and also for `d=1, 0<sigma<1`, even after retaining an
exact original zero-source equation and zero convex receiving gap.

## 1. The RZA solution in any spatial dimension

Fix d>=1, `0<sigma<2`, and a finite strip `0<=t<=T`. Let

    f_e(r)=sqrt(r^2+epsilon^2)-sqrt(r^2+1)+1-epsilon,
    F_e(x)=sum_(j=1)^d f_e(x_j),       a(v)=exp(-|v|^2).

Then `0<=F_e<=d`, `|grad F_e|<=sqrt(d)`, and

    D^2_x F_e=diag(b_e(x_j)-b_1(x_j)),
    b_e(r)=epsilon^2/(r^2+epsilon^2)^(3/2).

Write `nu(dw)=|w|^(-d-sigma)dw` and

    gamma_(d,sigma)=integral (1-cos w_1)nu(dw)>0,
    phi(t,v)=exp(-2gamma_(d,sigma)t)cos(v_1)
               +exp(-2gamma_(d,sigma)2^sigma t)cos(2v_1).

Again `phi_t=L_2 phi`. Its absolute full stable curvature has a strictly
positive uniform lower bound on the strip. The proof is exactly RZA's
two-dimensional coefficient norm argument: the functions
`cos w_1-1` and `cos(2w_1)-1` are linearly independent in `L1(nu)`, and
the two trigonometric coefficients never vanish simultaneously.

Choose A fixed and sufficiently large, and set

    R_e=F_e a+A phi,
    D_e=Y R_e-L_2R_e=v dot grad F_e a-F_e L_2a,
    E_e=integral|delta_w^2 R_e|nu(dw).

Both `|D_e|` and the absolute curvature of `F_e a` are uniformly bounded,
while A makes `E_e` uniformly larger than `4 sup|D_e|+1`. Consequently

    k_e(t,x,v,w)=2+(2D_e/E_e)sign(delta_w^2R_e)

is increment-even, satisfies `1<=k_e<=3`, and gives exactly

    (Y-L_(k_e))R_e=0.                                   (C1)

The original solution and its full velocity absolute curvature remain
uniformly bounded, independently of epsilon. Every receiving mark is
retained. All statements hold globally in x and v on the fixed time strip.

## 2. A spatial atom in the full-dimensional canonical image

Choose L large and fixed, and let

    q=(L/2)(|x-tv|^2+|v|^2),       Gamma_e=q+R_e.

The negative part of `D^2 R_e` is uniformly bounded; its only unbounded
part is the nonnegative spatial matrix

    a(v) diag(b_e(x_1),...,b_e(x_d)).

Thus L can be chosen so that

    D^2 Gamma_e=H_e^0+
           sum_(j=1)^d a(v)b_e(x_j)e_(x_j)tensor e_(x_j),
    H_e^0>=I,             ||H_e^0||<=C.                 (C2)

In particular Gamma_e already is convex. Every point is a genuine
original contact and the original convex receiving gap is exactly zero.
The canonical full-normal image is

    mu_e=det(D^2 Gamma_e) dx dv.                          (C3)

These assertions may all be restricted to one fixed normal rectangle:
uniform local gradient bounds contain the complete normal preimage of
each chosen physical compact in such a rectangle, while the quadratic
coercivity confines its selected contacts to a uniform compact. The
original curvature bound then pays its ordinary full-normal integral.

The determinant is separately affine in each diagonal spike in C2.
Every coefficient is a positive principal minor of H_e^0. Its term using
ALL d spatial spikes is exactly

    a(v)^d [product_j b_e(x_j)] det B_e(t,x,v),
    B_e=L(1+t^2)I+F_e(x)D_v^2a(v)+A D_v^2phi(t,v).      (C4)

At x=0, `F_e(0)=0`, so

    B_*(t,v)=L(1+t^2)I+A D_v^2phi(t,v)>=I.

The product approximate identity in C4 converges to `2^d delta_0(dx)`.
The remaining determinant terms have uniformly bounded coefficients and
involve spikes in only proper subsets of the spatial coordinates. All
terms have uniformly bounded mass on compacts. Thus any limiting canonical
image has the explicit positive component

    2^d a(v)^d det B_*(t,v) delta_0(dx)dv.               (C5)

In fact the other terms converge to measures on the corresponding proper
coordinate planes and to an ordinary density. They cannot cancel C5,
since all the principal-minor coefficients in C2 are nonnegative.

The canonical positive current remains

    partial_t mu_e+v dot grad_x mu_e=div_z^2 M_e,
    M_e=(C+YR_e)cofactor(D^2 Gamma_e) dx dv,              (C6)

with C fixed large enough that `C+YR_e>=1`. The coefficient matrix
relative to mu_e is bounded above and has a uniform positive lower bound
on its whole velocity block, since B_e is uniformly bounded above and
the velocity block of an inverse positive matrix is at least `B_e^(-1)`.
Thus C5 is compatible with the same strengthened auxiliary-current
properties as RZA. Those currents still include spatial diffusion and
are not original kinetic jump laws.

## 3. For d>=2 this component is invisible to generic H1 representatives

The set

    Sigma={x=0} x V

for a compact velocity box V has codimension d in phase dimension 2d.
For d>=2 it has zero full-phase H1 capacity. Here is a direct cutoff
verification, which also proves the failure of a uniform trace inequality.

Take a fixed smooth eta(v), equal to one on V and compactly supported in
a slightly larger box, and put `u_r(x,v)=chi_r(x)eta(v)`.

For d>2 use a smooth cutoff `chi_r(x)=chi(x/r)`, where chi is one near
zero and compactly supported. Then

    ||u_r||_2^2<=C r^d,
    ||grad_x u_r||_2^2<=C r^(d-2),
    ||grad_v u_r||_2^2<=C r^d,

all tending to zero. Yet `u_r(0,v)=1` on V.

For d=2 use the logarithmic cutoff, with harmless smooth rounding,

    chi_r(x)=1,                         |x|<=r^2,
             log(r/|x|)/log(1/r),        r^2<|x|<r,
             0,                         |x|>=r.

Its spatial Dirichlet energy is at most `C/log(1/r)`, and its squared
L2 norm tends to zero because its support has area at most `C r^2`.
The velocity derivative term tends to zero for the same reason. Thus
again `||u_r||_(H^1(R^(2d))) ->0`, while its value on Sigma is one.

Consequently the limiting measure in C5 charges a set on which an H1
equivalence class has no intrinsic trace. For the explicit representatives
above,

    liminf_(r->0) integral |u_r|^2 dmu >0.               (C7)

The failure can also be realized along the smooth prelimit measures.
Choose the cusp width epsilon much smaller than the core radius of
chi_r, for example `epsilon=r^3` in the logarithmic d=2 case. The
product spike in C4 then has a fixed positive mass where chi_r is one.
Hence C7 holds with a corresponding smooth sequence mu_e, despite
`u_r ->0` strongly in H1 and uniform bounds on every original solution
and curvature resource stated in sections 1--2.

A fixed smooth time cutoff can be included. Its derivative cost also
tends to zero, so adding ordinary H1 time regularity to this particular
example would not repair the trace.

## 4. In d=1 and sigma<1 even a full phase atom is possible

Keep the one-dimensional RZA construction and add a bounded velocity cusp:

    G_e(v)=f_e(v),
    R_e(t,x,v)=f_e(x)a(v)+G_e(v)+A phi(t,v).              (C8)

Because G_e is uniformly bounded and Lipschitz, for sigma<1 its full
absolute stable curvature is uniformly bounded:

    integral_(|w|<=1)|delta_w^2G_e| |w|^(-1-sigma)dw
                      <=C integral_0^1 w^(-sigma)dw<infinity,

and the outer integral is bounded by its height. The reference defect
now has the additional bounded term `-L_2G_e`. A larger fixed A therefore
allows the identical row correction and still gives C1 with `1<=k_e<=3`.

Choose the same large transported quadratic. Its Hessian decomposes as

    D^2 Gamma_e=H_e^0+a(v)b_e(x)e_x tensor e_x
                              +b_e(v)e_v tensor e_v,
    H_e^0>=I,        ||H_e^0||<=C.

The determinant contains the positive term `a(v)b_e(x)b_e(v)`, which
converges to

    4a(0) delta_(0,0)(dx dv)=4 delta_(0,0)(dx dv).        (C9)

All other determinant terms are nonnegative, so the phase atom survives.
The actual original source and receiving gap are still zero and the full
velocity curvature is still uniformly bounded. In this variant no uniform
positive velocity floor is claimed for the auxiliary matrix relative to
mu: the velocity Hessian spike makes that extra condition fail.

A point has zero H1 capacity in the two-dimensional phase plane by the
same logarithmic cutoff as in section 3. Thus the generic trace failure
also holds in this low-order one-dimensional regime. The argument does
not extend through sigma=1 by a uniform velocity-curvature bound, exactly
because its small-mark integral ceases to be integrable.

## 5. Exact consequence for the feature-contact programme

The H1 phase regularity of PFK/NLR centre moments is useful and remains
valid. These examples show that it cannot, solely as Sobolev regularity,
be paired with an arbitrary changing singular canonical image in the
dimensions and orders above. Even the exact original PDE, zero source,
zero receiving gap, and a bounded full velocity-curvature budget do not
give the missing generic trace inequality.

The cutoff u_r here is an arbitrary centre test, not the actual native
contact label moment. Hence the examples do not refute a trace mechanism
using further structure of that specific moment, its complementary
sharp-failure origin, or a compatible renormalized current. They identify
the precise capacity premise which such an argument would have to supply
instead of assuming it from H1 alone.

Conversely SCT35 proves such a generic compatible trace for canonical
full-normal images in d=1,sigma>1, using a strict Riesz-energy improvement.
The two statements have different, explicitly disjoint parameter scopes;
neither is promoted here to a resolution of the original theorem.
