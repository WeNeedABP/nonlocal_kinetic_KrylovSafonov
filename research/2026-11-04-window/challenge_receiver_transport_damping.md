# Receiving transport is bounded by one actual quadratic contact

Date: 2026-11-04. Author: `/root/core_challenge`.
Abbreviation: RTD. Status: proved auxiliary source test; independent
audit requested. It does not supply the missing native endpoint coverage.

This tests a concrete way to realize the CFL/GEC branching geometry
with an actual smooth velocity field. Unlike a prescribed well-shape
calibration, the receiving velocity profile below is arbitrary and its
literal nonnegative tail is retained.

## RTD1. A receiving ball with large transport must have large height

Write `nu(dw)=|w|^(-d-sigma)dw`, `0<sigma<2`, and let the original
increment-even row satisfy `lambda<=k(v,w)<=Lambda`. Fix one actual
spacetime fiber `(t,x)`. Suppose `h>=0` on the full receiving velocity
space, with adequate classical regularity and a defined full generator,
and suppose its original equation gives

    T h(v)+L_(k(v,.))h(v)<=a(v),   T=partial_t+v.grad_x.

If on a receiving ball `B_r(c)` one has

    a(v)<=a_*,             T h(v)>=a_*+M,   M>0,        (RTD1)

then

    h(v)>=c_0 M r^sigma,             v in B_(r/2)(c).   (RTD2)

Here c_0 depends only on d, sigma, lambda, Lambda and one fixed smooth
bump; no derivatives of k or of the unknown receiving profile are used.

Choose `phi(v)=phi_0((v-c)/r)` with `phi_0` smooth, compactly supported
in B_1, nonnegative, at most one, and at least one half on B_(1/2).
Every allowed row obeys

    |L_k phi|<=C_phi r^(-sigma).

Set `A=M r^sigma/(2 C_phi)`. If `h-A phi` has a negative minimum,
it attains it inside B_r because h is nonnegative and phi vanishes
outside. At that point all second differences of h dominate A times
the corresponding differences of phi. Evenness and positivity give

    L_k h>=A L_k phi>=-M/2,

contradicting `L_k h<=-M` from RTD1. Thus h>=A phi everywhere, proving
RTD2. Equivalently use the lower Pucci operator throughout, so the
argument does not select a new row or require source-row continuity.

## RTD2. One quadratic lower contact pays that receiving height

Suppose, on the SAME actual fiber, a velocity v_* satisfies

    h(v_*)=D>=0,
    h(v)>=D-b|v-v_*|^2  for every receiving v,   b>0.  (RTD3)

Assume `R=|c-v_*|>=2r`. At this source let

    S_*=a(v_*)-T h(v_*),

so `L_k h(v_*)<=S_*`. The global quadratic contact and h>=0 imply

    (delta_w^2 h(v_*))_- <=2 min(b|w|^2,D),

and therefore

    integral (delta_w^2 h(v_*))_- nu(dw)
                              <=C b^(sigma/2)D^(1-sigma/2). (RTD4)

For marks whose positive receiver lies in B_(r/2)(c), RTD2 and
nonnegativity of the opposite receiver give

    delta_w^2 h(v_*)>=c_0 M r^sigma-2D.

That mark set has stable measure at least
`c r^d/(R+r)^(d+sigma)`. Splitting the original even operator into
positive and negative curvature consequently gives

    c lambda [c_0 M r^sigma-2D]_+
                       r^d/(R+r)^(d+sigma)
       <=(S_*)_+ + C Lambda b^(sigma/2)D^(1-sigma/2).   (RTD5)

In particular,

    M <= C D r^(-sigma)
       + C (R+r)^(d+sigma) r^(-d-sigma)
                [(S_*)_+ + b^(sigma/2)D^(1-sigma/2)].  (RTD6)

Constants absorb the fixed ellipticity parameters. The case D=0 is
included: RTD3 and nonnegativity remove every adverse curvature term.
The premise is a velocity contact at the actual source; no spatial
endpoint law or convexified characteristic has been inserted.

For an essential rather than pointwise source bound, use the locally
valid UNIFORM upper source cap in each ball and at v_* (and define
S_* with that cap), rather than a representative value of a on a null
set. This version also assumes h>=0 on the full receiving velocity
space for all nearby source spacetime fibers, as supplied by the native
LPB/NPL positivity construction; positivity on only the single frozen
fiber would not justify the intervening exterior-tail passage.
Both steps can then be read with M^-. On fixed finite receiving
annuli the classical
Pucci expression is continuous in the source. The omitted negative
tail is bounded by `C h(source) R_outer^(-sigma)` because h>=0.
This allows passage to the contact before the outer-radius limit.
The transport lower bound in RTD1 is retained at the same classical
fiber. Thus the proof need not evaluate a merely Borel row on an
exceptional contact set. In native applications fix all these compact
parameters before the native index, as in CFE.

## RTD3. A smooth affine interpolation of the CFL branches is expensive

In d=1 consider any native smooth field whose transport jet at one
fiber x=0 is

    T h(v)=M(1-v^2),                |v|<=1.             (RTD7)

For example, the local affine interpolation
`h(t,x,v)=M t-M x v+psi(v)` has exactly this jet. The function psi
and all receiving values outside this local velocity interval may
be arbitrary, subject to nonnegativity and the actual full row.

Suppose the original normalized source is bounded above by a fixed C,
and v_*=1 is an actual quadratic lower contact with fixed b and bounded
height D. On B_(1/2)(0), the receiving transport is at least 3M/4;
at v_*=1 it is zero. For M sufficiently larger than C, RTD1 holds with
a receiving gap comparable to M. Taking r=1/2 and R=1 in RTD6 gives

    M <= C_structural [1+C+D+b^(sigma/2)D^(1-sigma/2)]. (RTD8)

Thus an arbitrarily large CFL/GEC expansion rate cannot be realized
by this affine smooth-velocity interpolation while keeping the native
source and one quadratic contact budget bounded. The obstruction uses
an entire receiving ball, not merely the two selected affine branches.

This is deliberately narrower than general viable coverage. A native
field may change its intermediate-velocity transport jets instead of
obeying RTD7. RTD supplies no proof that every large spatial Jacobian
or every missing endpoint must create a ball on which RTD1 holds.
Establishing such a geometric/source implication would be a genuinely
new closing step; it is not contained in the calculation above.
