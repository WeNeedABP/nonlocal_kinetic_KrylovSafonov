# Strict absolute paired-curvature drift for the bounded shifted hinges

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **SAC28**, version 1.
Status: complete auxiliary strengthening of BSH28. The weighted
future-buffer/Gaussian current remains open.

## 1. Strengthen only the deterministic barrier

Use OHR28 v2 or SFR28 v1 as the one actual common row. Both have the
same endpoint raw-curvature estimates and actual bounds

    lambda_0=lambda/2,       Lambda_0=Lambda+lambda/2.

Keep BSH28's kinetic box

    U_j={|v|<R, |x|<R^(1+sigma)}, R=R_j^(1/(1+sigma)),

its true first exit, and its time-independent receiving barrier

    B0_j=B_alpha+eta_j
        +2M_j[theta(v/R)+theta(x/R^(1+sigma))].

Set c=lambda/4. The same estimates as BSH/DFB give, everywhere on U_j,

    T B0_j+L_q B0_j+c A_(B0_j)
        <=C_H alpha+C_cut M_j R^(-sigma),
    A_f=int |delta_w^2 f|nu(dw).                       (SAC1)

The x cutoff has no velocity increment. The complete absolute
second-difference bound for the velocity cutoff is C M_j R^(-sigma),
and the smooth ancient barrier has A_(B_alpha)<=C_H alpha.
Thus SAC1 holds for the ACTUAL row using only its upper bound.

Choose the deterministic coefficient

    D_j=C_H alpha+C_cut M_j R^(-sigma)
               +h_j+C_sel alpha^2

large enough for SAC1 and for e_j(t)<=h_j+C_sel alpha^2, and define

    B_j(t,z)=B0_j(z)+D_j(H-t).                         (SAC2)

The phase-constant time term has no velocity second difference.
Consequently

    b B_j<=-e_j(t)-c A_(B_j) on U_j.                  (SAC3)

Only fixed constants in BSH's timed coefficient were enlarged. The
global receiving range bound, true exit zero, and O(alpha)+o_j(1)
barrier moment are unchanged. No new actual row is selected here.

## 2. The full curvature of each hinge is paid

Let

    a0=(delta-W_j-B_j)+,
    a1=(W_j-1-B_j+delta)+,       0<delta<1/3.

As in BSH,

    0<=a_i<=delta, a0 a1=0,

and each true kinetic-box receiving value is exactly zero.

At an active lower sender, let R_0,w be the nonnegative paired convex
remainder of the positive-part map. Then

    delta_w^2 a0=-delta_w^2 W_j-delta_w^2 B_j+R_0,w,
    |delta_w^2 a0|
        <=|delta_w^2 W_j|+|delta_w^2 B_j|+R_0,w.      (SAC4)

The exact jump formula, the endpoint raw-curvature inequality, and SAC3
give

    b a0
      >=c A_W-e_j -bB_j +(1/2)int q R_0,w nu
      >=c[A_W+A_(B_j)+int R_0,w nu]
      >=c A_(a0).                                    (SAC5)

The second line uses q>=lambda/2, so q/2>=lambda/4=c.
The active upper sender has the identical proof with +delta_w^2 W_j.

At an inactive sender a_i=0 and every receiving value is nonnegative.
Thus delta_w^2 a_i>=0, its material derivative is zero away from the
corner, and

    b a_i=(1/2)int q delta_w^2 a_i nu
                >=c A_(a_i).                         (SAC6)

At a corner, use the same fixed-j convex/Tanaka approximation as BSH.
The increasing corner contribution is retained. Equivalently, the
one-sided material derivative of a nonnegative field at its zero is
nonnegative, so it cannot spoil SAC6. Therefore, in the full native
semimartingale sense before the true exit,

    b a_i>=c A_(a_i)>=0,           i=0,1.             (SAC7)

This controls the COMPLETE absolute paired curvature of the bounded
hinge itself, not merely raw A_W on its active tail.

## 3. Integrated drift, transport, and bracket budgets

Let K_i denote the full nonnegative predictable drift compensator of
the stopped a_i process, including any favorable Tanaka contribution.
SAC7 gives

    dK_i >=c 1_(pre-exit) A_(a_i)dt.

Since a0+a1<=delta and the initial correct bit coordinate is within
O(alpha)+o_j(1) of delta,

    E[K_0(H)+K_1(H)]
        =E[a0(H wedge tau)+a1(H wedge tau)]
             -E[a0(0)+a1(0)]
        <=C_H alpha+o_j(1).                           (SAC8)

Hence

    E int_0^(H wedge tau) [A_(a0)+A_(a1)]dt
                           <=C_H alpha+o_j(1).       (SAC9)

The absolute generator bound

    |L_q a_i|<=(Lambda_0/2) A_(a_i)

is immediate from the paired convention. At ordinary differentiability
points, T a_i=b a_i-L_q a_i, so its absolute transport variation is
bounded by the positive drift density plus |L_q a_i|. The singular
Tanaka part is nonnegative and is already counted in K_i. Thus the
corresponding ordinary-time transport and generator budgets satisfy

    E int [|T a0|+|T a1|+|L_q a0|+|L_q a1|]dt
                            <=C_H alpha+o_j(1),      (SAC10)

with the inherited fixed-j weak/convex convention at the hinge levels.

BSH's exact reservoir remains

    J=delta^2-a0^2-a1^2>=0,
    bJ<=-Gamma_q(a0)-Gamma_q(a1),

with E J(0)<=C_H alpha delta+o_j(1). Its true receiving value is
delta^2 and is retained. In particular

    E int [Gamma_q(a0)+Gamma_q(a1)]dt
                         <=C_H alpha delta+o_j(1).   (SAC11)

For f_i=a_i/delta, these statements become

    0<=f_i<=1, f0 f1=0, b f_i>=c A_(f_i),
    E int [A_(f0)+A_(f1)+|T f0|+|T f1|]dt
                              <=C_H alpha/delta+o_j(1),
    E int [Gamma_q(f0)+Gamma_q(f1)]dt
                              <=C_H alpha/delta+o_j(1). (SAC12)

The initial-bit conditional fidelity from BSH is unchanged.
All j errors vanish at fixed alpha and delta before any diagonal limit.

## 4. Exact robustness consequence

If an alternative even row q' on the same phase strip satisfies

    |q'-q|<=2c=lambda/2

pointwise, then

    |(L_(q')-L_q)a_i|<=c A_(a_i).

Therefore SAC7 implies

    (T+L_(q'))a_i>=0.                                (SAC13)

This is an algebraic inequality for the SAME deterministic hinge fields,
with the same barrier. If one chooses such a new common row, its actual
law and upper-row moment/stop estimates must be declared and checked;
SAC13 is not a transfer of occupation measures from q to q'. It also
does not provide a finite mark factorization of an arbitrary row.

## 5. What still needs a weighted argument

The strict paired-curvature budget alone does not bound an odd first
velocity difference at one point. A bounded profile
u(v)=1-d+d tanh(kv), evaluated at v=0, has zero paired second difference
for every mark but a nonzero odd increment; its frequency k may be large.
This is a pointwise calibration, not a full native future-strip example.

The new usable combination is: two bounded submartingale coordinates,
small original-bit error alpha/delta, exact positive square reservoir,
and strict absolute paired-curvature drift on one full law. A weighted
future-buffer current must retain the added Gaussian output and the
same original predictable source score. Replacing its first variation
by beta_max would discard the intended gain.

For an active output with B=Q_i, a nonnegative error density satisfying
S_i<=A(r)Q_i obeys the elementary bound

    Q_i^(p-1)S_i<=A(r)^(1-p)S_i^p.

Together with output Holder, this could avoid deterministic padding.
SAC does not establish such an S_i for the signed Gaussian current.
In particular it does not replace a genuine r^(-1) rate domination
by r^(-1/2); that improvement requires the future-buffer calculation.

Sources:
BSH28 v1 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3;
OHR28 v2 c2f42ef9e90a6543b4bff4cf436664d85c125702;
SFR28 v1 b3463c7ec530b48965e3a94d01c6c2ec6dc478bc;
DFB28 v2 9c1127952e835436345db351fdbb8f8df5760c76.

Fixed authorized window:
2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
