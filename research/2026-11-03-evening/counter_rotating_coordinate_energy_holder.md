# Coordinatewise energies with moving centers and rotating frames

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete proper-class application; independent audit requested.
Abbreviation: RCE.

The vector coalescence theorem QSH also applies when each reduced
coordinate is the sum of a squared position coordinate and a
squared velocity coordinate. Moving centers cause linear transport
terms. A moving orthogonal position frame causes quadratic terms.
A finite average over actual spatial sign choices removes BOTH
terms exactly. No derivative bound on the frame or centers enters
the resulting estimate.

## RCE1. Class, constants, and conclusion

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, and a fixed
0<a<1/(256d). Let X,V:[0,1]->R^d be C1 curves with
|X(t)|,|V(t)|<=1/4. Let O_x(t) be a C1 orthogonal matrix curve;
its angular speed is not bounded structurally. Let O_v(t) be any
Borel orthogonal matrix function, with no time regularity assumed.
Define

    xi(t,x)=O_x(t)(x-X(t)),
    u(t,v)=O_v(t)(v-V(t)),
    Y_i(t,x,v)=xi_i(t,x)^2+u_i(t,v)^2,   1<=i<=d.    (RCE1)

Assume the original bounded classical solution f satisfies

    f(t,x,v)=G(t,Y(t,x,v))                            (RCE2)

on the moving phase box

    |xi(t,x)|_infinity<2sqrt(a),
    |u(t,v)|_infinity<2sqrt(a).                       (RCE3)

This whole box lies in the original interior spatial/velocity
region by the restrictions on a and the centers. Its true exterior
remains arbitrary and bounded. The original coefficient may have
any permitted measurable dependence; it need not be a function
of Y. Put M=||f||_infinity and H=||h||_(L^infty(Q)).

Use the exact QSH exponent

    alpha_0=sigma/2,
    c_dsigma=(4d)^(-(d+sigma)/2)4^(-d/2),
    c_*=c_dsigma sigma/|S^(d-1)|,
    C_*=1/(1-alpha_0)+2/alpha_0,
    beta=min(alpha_0/2,lambda c_*/(4 Lambda C_*)).      (RCE4)

For t>=1/4, f has a uniform SAME-TIME Euclidean C^beta estimate
on the moving round phase boxes

    |x-X(t)|<=sqrt(a)/4,
    |v-V(t)|<=sqrt(a)/4,                             (RCE5)

with constant C_(d,sigma,lambda,Lambda,a)(M+H).
It is independent of X',V',O_x' and of every temporal variation
of O_v. The unknown G may depend arbitrarily on all d reduced
coordinates and physical time; no sum or product separation is
assumed.

For a full spacetime conclusion, retain a fixed common outer phase
patch inside RCE5 for the comparison time interval. One concrete
sufficient condition is

    |X(t)|,|V(t)|<=sqrt(a)/16,           1/8<=t<=1.   (RCE6)

Then on

    [1/2,1] x {|x|<=sqrt(a)/32}
                  x {|v|<=sqrt(a)/32}

the original f has a uniform Euclidean C^gamma estimate with

    gamma=beta/max(1,sigma),                          (RCE7)

and constant C(M+H). Without a fixed common patch, only the stated
same-time moving-box conclusion is claimed. For fixed centers and
fixed O_x,O_v, the direct scalar-vector time modulus improves the
spacetime exponent to beta on a corresponding fixed inner box.

## RCE2. Actual trace regularity and the sign identities

For y in the positive orthant with y_i<3a, put
`xi^epsilon=(epsilon_i sqrt(y_i))_(i=1)^d`, where
epsilon ranges over {-1,1}^d, and choose the ACTUAL sources

    x_epsilon(t,y)=X(t)+O_x(t)^T xi^epsilon,
    v_epsilon(t,y)=V(t).                            (RCE8)

Every such source is inside RCE3 and has reduced coordinate y.
Therefore

    G(t,y)=f(t,x_epsilon(t,y),V(t))                  (RCE9)

for every sign choice. This proves that G is C1 in time and in
each y coordinate on compact positive-orthant boxes, with finite
individual derivatives. It also proves continuous extension to
coordinate faces, including y=0, because the square-root trace
is continuous there. No uniform derivative estimate and no
derivative of G at a coordinate face is assumed.

At v=V(t) the actual velocity gradient of f vanishes. Indeed, at
fixed t and x the identity RCE2 is even under v-V -> -(v-V),
and f is classical at the center. Its position gradient at a
positive-y source is

    grad_x f=2 O_x^T diag(xi^epsilon) grad_y G.        (RCE10)

Write `Omega=O_x' O_x^T`. Differentiating `O_x O_x^T=I` shows
`Omega^T=-Omega`, so every Omega_ii=0. The source path satisfies

    O_x partial_t x_epsilon=O_x X'-Omega xi^epsilon.

Differentiate the actual trace RCE9 at fixed y. The V' term is
multiplied by the zero velocity gradient, and hence

    partial_t G=partial_t f
       +2 sum_i xi_i^epsilon
             [(O_x X')_i-(Omega xi^epsilon)_i]G_i.

Consequently the original MATERIAL derivative at this source is

    T f=G_t+A_epsilon,
    A_epsilon=2 sum_i xi_i^epsilon
        { [O_x(V-X')]_i+(Omega xi^epsilon)_i }G_i.    (RCE11)

All signs and the distinction between a trace derivative and a
material derivative have been retained. In particular, no
assumption X'=V and no bound on the difference V-X' is made.

The finite sign average satisfies

    2^(-d) sum_epsilon xi_i^epsilon=0,
    2^(-d) sum_epsilon xi_i^epsilon xi_j^epsilon
                                      =1_(i=j)y_i.

Thus

    2^(-d) sum_epsilon A_epsilon
         =2 sum_i y_i Omega_ii G_i=0.               (RCE12)

If O_x is fixed, the two globally opposite signs suffice. The
full 2^d average is what removes the off-diagonal terms created
by an arbitrary rotating position frame. The temporal regularity
of O_v was not used anywhere: the actual trace at v=V has u=0
regardless of that frame.

## RCE3. Exact jump pushforward and bounded comparison extension

At any source RCE8, a velocity mark w changes Y by

    z_i=(O_v(t)w)_i^2.                              (RCE13)

This increment is independent of the source signs and of y. Since
O_v is orthogonal, the stable measure |w|^(-d-sigma)dw is invariant
under w -> O_v w. Its pushforward in RCE13 is therefore exactly
the SAME time-independent QSH density

    nu_+(z)=(sum_i z_i)^(-(d+sigma)/2)
                         product_i z_i^(-1/2),       z_i>0,
    N_+(r)=|S^(d-1)|r^(-sigma/2)/sigma,              (RCE14)

where the tail uses |z|_1. This uses only the isotropic stable
lower/upper bounds. The original coefficient itself need not be
rotation invariant, even in individual coordinates, or equal at
any two source sign choices.

Choose a smooth product cutoff chi on [0,infinity)^d with values
in [0,1], equal to one when every y_i<=2a and zero if some y_i>=3a.
On its support define

    U(t,y)=chi(y)G(t,y),

and extend it by zero beyond the support in the positive orthant.
Every G value used here is attained at an actual zero-relative-
velocity source RCE8 in the original core. Thus |U|<=M.
For every source y in (0,a]^d and mark |w|<=sqrt(a), both the
actual receiver and the square-root trace defining U remain in
the asserted core, because every z_i<=|w|^2<=a and y_i+z_i<=2a.
At these marks the two receiving values agree exactly.

The discrepancy for arbitrary marks is therefore supported on
|w|>sqrt(a), and its complete row effect is bounded by
C_(d,sigma,a)Lambda M. No part of the true exterior has been
assigned a profile or silently discarded in the original equation.

## RCE4. Essential source, all sign choices, and one actual reduced row

The essential norm H must be transferred before evaluating the
equation on the null set v=V(t). Fix 0<delta_0<sqrt(a)/2.
Uniformly near all selected actual sources with y_i<=a, marks
|w|<=delta_0 remain in a compact subset of the original classical
region. Discard the TRUE tail first, at absolute cost
C Lambda M delta_0^(-sigma). The original equation now gives
inner paired-extremal inequalities almost everywhere in full
spacetime with this enlarged source bound. The inner extremals
and T f are continuous by local classical regularity and local
velocity-Hessian domination. Their inequalities consequently
extend to each selected actual source.

At those sources the retained values agree with U's lift, by
RCE13 and the cutoff geometry. Restore the bounded auxiliary
lift's tail, paying another C Lambda M delta_0^(-sigma). This
proves the following pointwise inequalities with
`H_*=H+C_(d,sigma,a)Lambda M`. No continuity of the true far
exterior, coefficient, h, or O_v is involved in this passage.

For the complete U define the scalar-vector extremals

    P(t,y)=integral [U(t,y+z)-U(t,y)]_+nu_+(z)dz,
    N(t,y)=integral [U(t,y+z)-U(t,y)]_-nu_+(z)dz,
    M^+=Lambda P-lambda N,
    M^-=lambda P-Lambda N.                          (RCE15)

The auxiliary lift at v=V has identical receiving values for w
and -w, and its positive/negative paired responses push forward
to precisely P,N, with no factor 2. The interval [M^-,M^+] is
identical for ALL actual source signs. Thus RCE11 gives

    M^--H_*<=G_t+A_epsilon<=M^++H_*                  (RCE16)

for every epsilon. Average the upper inequalities and the lower
inequalities separately. RCE12 cancels the entire center/frame
transport contribution and yields

    M^--H_*<=U_t<=M^++H_*              on (0,a]^d.   (RCE17)

Project U_t onto [M^-,M^+]. Mix the two extremizing rows with
the unique affine weight that realizes the projection, choosing
the constant lower row if the interval degenerates. This gives
a Borel k_*(t,y,z) in [lambda,Lambda] and a pointwise source h_*
with |h_*|<=H_* such that

    U_t=integral[U(t,y+z)-U(t,y)]
                               k_*(t,y,z)nu_+(z)dz+h_*.
                                                          (RCE18)

The integrals are finite on every compact positive-y source box
by the individual derivatives of U and the finite first moment
of nu_+. The projection is Borel there. This is one auxiliary
reduced equation for the SAME U. Averaging distinct original
coefficients or asserting a common original kinetic row is not
required.

## RCE5. QSH on a positive orthant and the coordinate faces

For completeness, QSH's whole-space convention imposes no hidden
extension hypothesis here. Start its two finite-cutoff chains
at y,y' with every coordinate strictly positive, inside
(0,a/4]^d. Every original and residual mark has positive
coordinates. The common reset also has positive coordinates for
both marginals. Therefore both chains stay coordinatewise above
their initial coordinates. Before the upper ambient exit they
remain in a compact subset of the positive orthant on which
RCE18 holds and all individual derivatives are bounded.

Use precisely QSH's reset cube, power cost, common stopping rule,
and order of limits. A smooth bounded cutoff that is zero on the
starting box and at least one on the upper exit set pays all true
upper exits; no lower-face exit is possible. The pre-stop gap is
bounded by da, so QSH's lower bound
on rho^beta N_+(rho) is independent of the initial distance to
the coordinate faces. The derivative used only in the omitted
small-generator error may depend on that distance; it disappears
after epsilon->0 for the fixed starts. Then eta->0. Thus every
structural norm constant is independent of how close the initial
points lie to a coordinate face.

Apply this argument on the time interval [1/8,1], with a fixed
positive elapsed-time buffer. It gives

    |G(t,y)-G(t,y')|<=C(M+H)|y-y'|_1^beta,
                y,y' in (0,a/4]^d,  t>=1/4.         (RCE19)

Continuity of the actual trace RCE9 extends the SAME estimate to
the closed cube [0,a/4]^d. No differentiability at a coordinate
face has been asserted or used. The same positive-start argument
and continuity give QSH's time exponent beta/alpha_0 for the
reduced U on a smaller cube, if that exponent is needed.

For the moving phase box RCE5, each reduced coordinate satisfies
`0<=Y_i<=|x-X|^2+|v-V|^2<=a/8`. At each fixed physical time,
the map Y is uniformly Lipschitz on this box, since the two
orthogonal matrices have norm one and the differentiated squares
have uniformly bounded arguments. Composing RCE19 with this map
proves RCE5 with a constant independent of all time derivatives.

## RCE6. Temporal regularity belongs to the actual kinetic equation

When Y varies in time, the time modulus of G at fixed y alone
does not control f(t,x,v)=G(t,Y(t,x,v)). No such inference is used.
Under RCE6, the fixed round outer patch

    |x|,|v|<=sqrt(a)/8

lies in every moving box RCE5 throughout [1/8,1], because
sqrt(a)/8+sqrt(a)/16<sqrt(a)/4. On that fixed patch RCE19 thus
supplies a uniform same-time Euclidean C^beta estimate for f.
It also supplies the corresponding kinetic same-time seminorm,
since beta<min(1,sigma) and the fixed patch has bounded diameter.

Apply the inherited STF2 same-time-to-time bridge to the ORIGINAL
kinetic equation on a smaller fixed patch. Its actual bounded
source and complete velocity tail are exactly the data used here.
For small h and t,t+h in the buffered time range, it gives

    |f(t+h,x+h v,v)-f(t,x,v)|
                           <=C(M+H)h^(beta/sigma).  (RCE20)

Use the stronger SAME-TIME Euclidean estimate to undo the shift
hv at bounded v. This costs C(M+H)h^beta. Hence the ordinary time
modulus has exponent min(beta/sigma,beta)=gamma in RCE7. Combining
it with the same-time estimate proves the stated full Euclidean
C^gamma bound. The fixed inner spatial/velocity radii and t>=1/2
provide all characteristic and time buffers; larger h are paid
by the bounded amplitude.

This temporal argument is independent of every center speed,
angular speed, and measurable velocity-frame variation. If Y is
fixed in time, direct composition of QSH's reduced spatial and
time estimates gives the stronger C^beta conclusion instead.

## RCE7. Dependencies and exact scope

The sole new analytic estimate imported here is QSH's explicit
vector finite-clock theorem:

* `root_quadratic_shear_profile_holder.md`, frozen Git blob
  `b8bea80a8992d579cbac90f4d365eb550851eb49`;
* independent reconstruction in
  `counter_audit_quadratic_shear_profile_holder.md`, frozen blob
  `3d7900f8cb0ab7ff7bc823eefd4b8e04a08ead26`.

The actual kinetic time bridge is STF2 in
`same_time_sharp_failure_profiles_20261027a.md`, recovery-source
Git blob `13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`.
Its use requires the fixed common patch explicitly retained above.

This is a genuine multidimensional, time-dependent proper class:
G may couple all reduced coordinates, and the frames may rotate
arbitrarily quickly. It remains a special identity tying every
velocity fiber to the SAME lower-dimensional function. General
kinetic solutions need not possess that identity. In particular,
the finite-dimensional receiving overlap in QSH is still available
only after the exact reduction. The unrestricted saved target
remains unresolved.
