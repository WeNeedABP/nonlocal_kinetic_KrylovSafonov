# Occupation near separable moving BV velocity graphs

Version MBV1, 2026-10-24. **Complete auxiliary candidate; self-checked,
separate review pending.** This extends the stationary graph theorem
in `stationary_bv_graph_occupation.md`, frozen
`ee7b38800dfc404a48a983d88df683e6c45fcb7a`, reviewed in
`stationary_bv_graph_occupation_audit.md`,
`16b9a091f993ae5c81217b6d3939d3988485e983`.
The added hypothesis is the separable time dependence specified below.
This is not an arbitrary measurable-graph or projected-occupation theorem.

## MBV1 — Exact statement

Use the actual stopped finite-cutoff processes of BVO1 in d=1, with
`1<=sigma<2`: a full additive lambda-stable velocity baseline,
arbitrary Borel increment-even residual rates above a positive
microscopic cutoff, and exact transport `dX=V dt`. The total kernel
lies between the stable bounds lambda and Lambda. Let D be a fixed
bounded phase-space comparison rectangle, let `|v|<=R`, R>=1, on D,
and let tau be first exit from D capped by a fixed `T<=1`.

Let a be a finite-valued Borel representative of a BV function on
`[0,T]`, and let b be a finite-valued Borel representative of a BV
function on R. Write

    g(t,x)=a(t)+b(x),
    M_t=TV_[0,T](a),           M_x=|Db|(R).

One may use the variation of canonical BV representatives; changing a
on a time-null set or b on a spatial-null set does not affect the
occupation conclusions below. No norm of a or b themselves enters.

Let alpha in (0,1) be the structural terminal velocity-barrier exponent
used in BVO, and put `kappa=sigma alpha`. If `1<sigma<2`, then

    E integral_0^tau 1_(|V_t-g(t,X_t)|<r)dt
       <=min{T,C(1+M_t+M_x) r^zeta},    0<r<=1,
    zeta=kappa(sigma-1)/(kappa+1)>0.                (MBV1.1)

At sigma=1,

    E integral_0^tau 1_(|V_t-g(t,X_t)|<r)dt
       <=min{T,C(1+M_t+M_x)
                   [1+log(1/r)]^(-kappa/(kappa+1))},
                                                   0<r<=1/2. (MBV1.2)

Constants depend only on sigma, lambda, Lambda and the fixed comparison
geometry. They are uniform in the microscopic cutoff and the graph's
variation profile. In particular the exact graph has zero occupation,
as does any countable family of such graphs. The powers and logarithmic
rate are exactly those of BVO; the new cost is the temporal variation.

## MBV2 — Smooth graph inequality with separate derivative envelopes

The checked BVO2 bound states that, for every nonnegative Borel B(x),

    E integral_0^tau B(X_t)V_t²dt <=C_R integral_R B(x)dx.
                                                               (MBV2.1)

Suppose first that g is smooth, `g(t,x)>=c>0`, `0<c<=1`, and

    |g_t(t,x)|<=A(t),       |g_x(t,x)|<=B(x),
    integral_0^T A<=A_*,    integral_R B<=B_*.

Use exactly the bounded positive hinge from BVO3,

    F_epsilon(t,x,v)=chi(v)phi_epsilon(v-g(t,x)),
    phi_epsilon=rho_epsilon*(r_+),      epsilon<c/2,

where chi=1 on `[-R-1,R+1]`, chi=0 outside `(-R-2,R+2)`, and the
nonnegative even mollifier is supported in `[-epsilon,epsilon]`.
This test is bounded independently of the size of g, because g>=c.
At every pre-exit base, its derivatives satisfy

    |partial_t F_epsilon|<=A(t),
    |v partial_x F_epsilon|<=(2/c)B(x)v².            (MBV2.2)

The second inequality holds because the derivative of the positive
hinge vanishes unless `v>=g-epsilon>=c/2`. The centered small-jump
differences retain convexity, and the bounded velocity cutoff loses
only a structural large-jump constant. Thus BVO3.2 gives

    L F_epsilon >=lambda (J_sigma*rho_epsilon)(v-g)-C_R,

with

    J_sigma(y)=integral_(|y|)^1 (w-|y|)w^(-1-sigma)dw
                     for |y|<1, and zero otherwise.            (MBV2.3)

The stopped time-dependent Dynkin formula, including the actual
bounded endpoint value at every velocity overshoot, now yields

    E integral_0^tau L F_epsilon dt
       <=C_R+A_*+(2/c) E integral_0^tau B(X_t)V_t²dt
       <=C_R[1+A_*+B_*/c].                         (MBV2.4)

The only change from the stationary proof is the first time-derivative
term in MBV2.2. The probability at each time is at most one, so its
total cost is at most `integral A(t)dt`; no occupation density estimate
is used to pay it.

Let epsilon decrease to zero, using the same nonnegative-potential
Fatou limit as BVO3. This proves

    E integral_0^tau |V_t-g(t,X_t)|^(1-sigma)dt
       <=C_R[1+A_*+B_*/c],            sigma>1,       (MBV2.5)

and

    E integral_0^tau log_+(1/|V_t-g(t,X_t)|)dt
       <=C_R[1+A_*+B_*/c],            sigma=1.       (MBV2.6)

The analogous inequalities hold for `g<=-c`, using the reflected
hinge `chi(v)phi_epsilon(g-v)`. On its derivative support `v<=-c/2`,
so MBV2.2 and all endpoint bounds remain valid.

## MBV3 — Smooth clamps, BV representatives, and optimization

Mollify a,b using nonnegative smooth kernels to obtain a_n,b_n, after
extending a constantly beyond its one-sided endpoint traces. They may
be chosen so that

    integral_0^T |a_n'|<=M_t,
    integral_R |b_n'|<=M_x,
    a_n(t)->a(t) for almost every t,
    b_n(x)->b(x) for almost every x.                (MBV3.1)

These convergence statements concern canonical BV representatives;
the permitted null-set changes are handled below.

For fixed c>0 define a smooth clamp, rather than differentiating a
nonsmooth maximum:

    C_(c,eta)(z)=rho_eta*max(z,c),       eta>0,
    g_(n,eta)^+(t,x)=C_(c,eta)(a_n(t)+b_n(x)),
    g_(n,eta)^-(t,x)=-C_(c,eta)(-a_n(t)-b_n(x)).

The even mollifier has mean zero. Consequently

    C_(c,eta)>=c,       0<=C_(c,eta)'<=1,
    C_(c,eta)(z)=z for z>=c+eta.

The negative clamp is at most -c. Both clamped graphs satisfy the
separate derivative-envelope hypotheses of MBV2 with
`A(t)=|a_n'(t)|` and `B(x)=|b_n'(x)|`. Thus MBV2.5--MBV2.6 hold with
the uniform right side `C_R[1+M_t+M_x/c]`.

For every FIXED microscopic cutoff, the actual un-killed law has an
absolutely continuous endpoint at every positive deterministic time.
As recalled and checked in BVO4, condition on the entire independent
finite residual-proposal configuration. After the last proposed time
(or the initial time if there are no proposals), the remaining additive
stable kinetic segment has an independent absolutely continuous joint
endpoint law. Mixing proves the assertion. Tonelli then makes the
space-time occupation absolutely continuous, and stopped occupation
is dominated by it. No bound uniform in the cutoff on this density is
used.

It follows that b_n(X_t) tends to b(X_t) at almost every surviving
time-probability point; spatial-null representative changes are also
irrelevant. Time-null exceptional sets for a are irrelevant directly
because occupation is integrated against dt, even without any spatial
absolute continuity. Therefore, taking eta_n down to zero, the smooth
clamped graphs converge at almost every surviving point to

    g^+(t,x)=max(g(t,x),c),
    g^-(t,x)=min(g(t,x),-c).

Fatou applied to the nonnegative lower-semicontinuous singular
potentials in MBV2.5--MBV2.6 passes their bounds to these two clamps.
This limit is performed separately for each actual cutoff process;
the final constants are uniform in that cutoff.

For `r<=c/2`, split the graph-tube event into `g>2c`, `g<-2c`, and
`|g|<=2c`. On the first two pieces the relevant clamp equals g.
The last piece implies `|V_t|<3c`. The checked integrated terminal
velocity bound gives occupation of that last event at most `C c^kappa`.
Consequently, when sigma>1,

    E integral_0^tau 1_(|V_t-g(t,X_t)|<r)dt
       <=C[c^kappa+r^(sigma-1)(1+M_t+M_x/c)].       (MBV3.2)

At sigma=1, for r<1/2, the same argument gives

    E integral_0^tau 1_(|V_t-g(t,X_t)|<r)dt
       <=C[c^kappa+(1+M_t+M_x/c)/log(1/r)].         (MBV3.3)

For small r in MBV3.2 choose
`c=2 r^((sigma-1)/(kappa+1))`. For small r in MBV3.3 choose
`c=[log(1/r)]^(-1/(kappa+1))`. These choices satisfy `r<=c/2` and
`c<=1` in their respective small-radius regimes. They give MBV1.1
and MBV1.2; the temporal-variation term decays at least as fast as
the displayed rate. Larger permitted radii are covered by the trivial
bound T and a structural enlargement of C.

The argument pays positive collision production with two explicitly
controlled derivative envelopes. It does not handle an arbitrary
time-dependent BV graph in two variables: a general spatial derivative
depending on t cannot be inserted into the time-integrated bound
MBV2.1, and an uncontrolled temporal derivative has no stated budget.
Nor do approximations of an arbitrary measurable conditional velocity
center have uniform values of M_t and M_x. The full target remains
unresolved.
