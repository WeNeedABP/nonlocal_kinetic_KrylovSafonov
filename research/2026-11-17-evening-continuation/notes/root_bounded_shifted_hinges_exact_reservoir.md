# Bounded shifted hinges and an exact positive native reservoir

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **BSH28**, version 1.
Status: a proposed complete auxiliary construction, awaiting independent
audit. The Gaussian signed-current obligation and the exact target remain
unresolved. This note declares its stop and its deterministic field explicitly.

## 1. The common law and the classical approximation

Use OHR28 v2's NEW outward raw-curvature row, not the older CPB folded row:

    q=m-(Lambda/2) chi_0(W_j) psi(delta_w^2 W_j/[epsilon_sel(t)r(w)]),
    lambda/2 <= q <= Lambda+lambda/2,

where epsilon_sel is positive and continuous, chi_0=+1 below 1/3 and
chi_0=-1 above 2/3, and r(w)=min(|w|^2,1). The row and initial original-bit
law are fixed before choosing observation horizons. In the classical PDE
box |x|,|v|<R_j, write

    T W_j+L_(k_j^*)W_j=g_j, |g_j|<=h_j,
    lambda<=k_j^*<=Lambda.

The fixed-alpha approximation is within eta_j->0 on the box of radius
2R_j. Globally |W_j|<=M_j<=C_H(1+R_j)^alpha, with M_j>=1.
These are exactly the CPB/DFB classical conventions. OHR's endpoint
inequality gives, when W_j<1/3 or W_j>2/3 respectively,

    -bW_j >= (lambda/4) A_W-e_j(t),
     bW_j >= (lambda/4) A_W-e_j(t),                    (BSH1)

where b=T+L_q, A_W=int|delta_w^2 W_j|nu(dw), and
e_j=h_j+(Lambda/4)epsilon_sel int r nu. Take
epsilon_sel=alpha^2/(1+t)^2 for definiteness.

## 2. A kinetic cutoff whose true receiving hinges vanish

Set R=R_j^(1/(1+sigma)) and use the smaller kinetic box

    U_j={|v|<R, |x|<R^(1+sigma)}.

For all large j it lies inside the classical PDE box. Let tau_j^kin be
its first actual exit, retaining the actual receiving phase. No reset or
boundary projection is used. Choose a smooth radial theta, zero on the
ball of radius 1/2, one outside the unit ball, and between zero and one.
Define

    C_j(x,v)=2M_j[theta(v/R)+theta(x/R^(1+sigma))].       (BSH2)

Throughout U_j, the transport derivative of the position cutoff is at
most C M_j R/R^(1+sigma)=C M_j R^(-sigma). Its velocity generator is zero.
The full stable generator of the velocity cutoff is bounded in absolute
value by C M_j R^(-sigma), uniformly over the actual upper-bounded q.
Thus

    b C_j <= C M_j R^(-sigma) on U_j.                 (BSH3)

This is why the kinetic cutoff is used: an isotropic x cutoff at R would
leave an O(M_j) transport term and would not give this construction.

Use DFB28's smooth ancient barrier B_alpha, which satisfies globally

    B_alpha>=dist(U_alpha,[0,1])+alpha,
    |T B_alpha|+int|delta_w^2 B_alpha|nu<=C_H alpha,
    E sup_(t<=H)B_alpha(Z_t)<=C_H alpha.

The maximal moment is valid under the NEW OHR row using only its uniform
upper bound. Put

    D_j=C_H alpha+C_cut M_j R^(-sigma)+h_j+C_sel alpha^2,
    B_j(t,x,v)=B_alpha(x,v)+eta_j+C_j(x,v)+D_j(H-t),    (BSH4)

with constants chosen to dominate the upper drift bounds. Then

    B_j>=dist(W_j,[0,1])+alpha everywhere,
    b B_j<=-e_j(t) on U_j.                            (BSH5)

For the first statement, inside the 2R_j classical approximation box
use the two-anchor range bound and eta_j. Outside that box at least one
kinetic cutoff equals one, so 2M_j covers the full bounded raw value.
The time term is nonnegative on the fixed strip [0,H]. The second
statement follows from BSH3 and the exact time derivative -D_j.

Let beta in (0,min(1,sigma)) be the fixed maximal-moment exponent. Choose
alpha small enough that (1+sigma)alpha<min(beta,sigma)/4. Then

    M_j R^(-sigma)->0,   M_j R^(-beta)->0.

The cutoff is nonzero only after a velocity or position excursion of at
least a constant multiple of R; the maximal beta moment therefore gives

    E sup_(t<=H) C_j(Z_t)<=C_H M_j R^(-beta)=o_j(1).

Consequently

    E sup_(t<=H) B_j(t,Z_t)<=C_H alpha+o_j(1).          (BSH6)

At every actual kinetic-box receiver, C_j>=2M_j, hence B_j>=2M_j.
This statement also holds for a continuous exit through the position
boundary. It does not require any pointwise control of an overshoot.

## 3. Two exactly bounded submartingales

For 0<delta<1/3 define the deterministic fields

    a_0=(delta-W_j-B_j)_+,
    a_1=(W_j-1-B_j+delta)_+.                           (BSH7)

The global range domination in BSH5 gives

    0<=a_i<=delta,     a_0 a_1=0,     a_0+a_1<=delta.   (BSH8)

The upper bounds use W_j+B_j>=0 and W_j-B_j<=1. The supports are
disjoint because B_j>=0 and delta<1/2. At every true box receiver both
a_i are exactly zero: B_j>=2M_j, |W_j|<=M_j, M_j>=1.

On the active lower hinge W_j+B_j<delta, so W_j<delta<1/3 and BSH1 applies.
The convex jump formula and BSH5 yield

    b a_0 >= -b W_j-b B_j >=(lambda/4) A_W.

The upper active hinge similarly has W_j>1-delta>2/3 and

    b a_1 >= b W_j-b B_j >=(lambda/4) A_W.

At an inactive sender a_i=0, its complete jump arrival is nonnegative.
At the hinge use the fixed-j Tanaka/convex approximation, retaining its
nonnegative remainder. Thus the global pre-stop assertions are

    b a_i>=0, i=0,1,                                  (BSH9)

and the positive raw-curvature term is retained on each active tail.
No source error remains in BSH9: the deterministic time correction paid
the actual h_j and selector error. This does not change the common row.

Along the stopped actual process, keep the true receiving value a_i=0
after tau_j^kin. Then A_i(t)=a_i(t wedge tau_j^kin,Z_(t wedge tau_j^kin))
is a bounded submartingale. Its terminal zero at an exit is already in
the true jump/Tanaka calculation. It is not an additional unpriced kill.

The conditional initial error obeys

    E|A_i(0)-delta 1_(I=i)|<=C_H alpha+o_j(1),          (BSH10)

where i=0 refers to the original low bit and i=1 to the original high
bit. Indeed positive-part Lipschitz continuity bounds the error by
|W_j(0)-I|+B_j(0), and the compact initial anchors give the stated bound.
No future old-law fidelity is invoked.

## 4. The positive reservoir pays both complete jump brackets

Set

    J(t)=delta^2-A_0(t)^2-A_1(t)^2.                   (BSH11)

By BSH8, 0<=J<=delta^2. Since both A_i are nonnegative submartingales,
the full square formulas give

    b J <= -Gamma_q(a_0)-Gamma_q(a_1)                 (BSH12)

before the stop, with every original stable mark and actual receiver
retained. Any additional continuous Tanaka increasing term also has
the favorable sign. The process is purely discontinuous apart from
finite variation, so the displayed jump bracket is the relevant one.
Equivalently, J plus the integrated brackets and the nonnegative
2 a_i b a_i terms is a martingale after localization.

Initially, if I=i, then

    0<=J(0)<=delta^2-A_i(0)^2
                 <=2delta|delta-A_i(0)|.

Therefore, uniformly in t<=H and with j taken to infinity first,

    E J(t)<=E J(0)<=C_H alpha delta+o_j(1),
    E int_0^(H wedge tau_j^kin)
        [Gamma_q(a_0)+Gamma_q(a_1)]dt
                    <=E J(0)<=C_H alpha delta+o_j(1). (BSH13)

There is no separate raw-overshoot correction and no additive alpha^2
reservoir error in this bounded construction. At the true exit J=delta^2;
its possible increase is included in the same nonnegative supermartingale
ledger, not dropped from BSH13.

Bounded submartingality also yields new-law future fidelity directly.
Conditional on I=i, E A_i(t)>=E A_i(0), while A_i<=delta and
A_(1-i)<=delta-A_i. Thus

    sup_(t<=H) E[|A_i(t)/delta-1_(I=i)|]
                                <=C_H alpha/delta+o_j(1). (BSH14)

This includes true exits and is proved on the new law rather than imported.

## 5. Exact observation faces and the unproved current interface

Use the two nonnegative bounded coordinates (a_i/delta)^2 in the actual
Gaussian observation, and B_2=min(Q_0,Q_1). The coarse bit-risk error is
O(alpha/delta), by BSH10 and |r^2-s^2|<=2|r-s| on [0,1].

At a fine output, if all good raw W values have diameter <1-2delta,
they cannot include both a_0-active and a_1-active senders: such a pair
would have W_low<delta and W_high>1-delta. The extra B_j only separates
the two supports further. Hence one coordinate vanishes on the entire
good set. Its square is at most one on the bad set. The fine estimate is
therefore simply the Gaussian bad-noise mass, with no raw tail weight.

Every true receiving coordinate is zero, so its removal secant for the
min-risk or positive padded power-risk is exactly zero. All underlying
particles, the common law and the original bit remain unchanged.

This leaves a particularly clean native current problem: two bounded
submartingale coordinates, disjoint at each actual phase, and the EXACT
positive supermartingale reservoir J/delta^2, of initial mean O(alpha/delta).
It does NOT prove that the Gaussian clock can spend that reservoir at
the required coefficient. Applying SGS with a constant compensation
still leaves the same inverse-logarithmic budget after delta=alpha log L,
and a time weight r^gamma weakens its available coefficient near the fine
face. No uniform signed-current closure is claimed here.

Sources: OHR28 v2 c2f42ef9e90a6543b4bff4cf436664d85c125702;
DFB28 v2 9c1127952e835436345db351fdbb8f8df5760c76;
SGS28 v1 fa1231816ea54067088e3007fc58c480fcb75fef.
The bounded inside-shift, kinetic cutoff, exact reservoir and new-law
conditional fidelity are derived in this note.

Fixed research window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
