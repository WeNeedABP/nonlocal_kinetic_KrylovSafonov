# A positive finite hinge reserve at every positive penalty

Date: 23 November 2026 UTC. Author: `/root`.
Identifier: **APR37**.
Status: proved finite-increment inequality and same-law current consequence;
independent audit requested. The signed-gauge propagation problem remains open.

## 1. Exact inputs and statement

Use LGR37, `challenge_localized_gray_hinge_reserve_and_complete_current.md`,
Git blob `68b66e5173ba296d528dba77fa4dbf2a2f27c958`, and root audit
`1fd41ee64c6c58e794e37e3ded763f8bd81f12b4`; HCC37,
`cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with audit
`652943deb2e74e2d1736b35bb0d978ae25e29c83`; LGI37,
`ceb68c0b727325b877f93335ab1f4cf7ca3f358b`; and LSI37,
`230800c14d2ffd018dcbcc50c7f06d5626e23cad`. All four full notes
were read before this derivation.

Retain the genuine cap heights, buffer, old minimizing decision and the
single actual feasible law. Put

    a_i(h_i)=(1-h_i/(2L))_+,
    phi(h,theta)=sum_i(2a_i(h_i)-1-s_i theta)_+^2,
    g(h)=sum_i a_i(h_i)^2,  G=1-g,
    ell_R=phi+R(g-1), R>0.

Here theta,theta' are in [-1,1], h,h'>=0, and the same identity
for phi holds across the cutoff h_i=2L. Let D_theta be the Bregman
increment of phi in theta at the FROZEN SENDER height h. Let B_joint
be the full joint (h,theta) Bregman increment of phi and B_g the
height Bregman increment of g. Then, for every finite increment,

    B_joint+R B_g >= [R/(R+4)] D_theta.                 (A1)

Unlike the earlier sufficient coefficient 1-4/R, A1 is positive
for every R>0. It includes all hinge and height-cutoff crossings.

## 2. A smooth-convex three-point proof

Write f(x)=sum_i(x_i)_+^2. Its gradient is 2-Lipschitz and it is
convex. In particular

    B_f(v,u)<=|v-u|^2,
    |grad f(v)-grad f(u)|^2<=4 B_f(v,u).                (A2)

The second inequality follows coordinatewise from
|(v_i)_+-(u_i)_+|^2<=B_(x_+^2)(v_i,u_i).

For any x,y,z the exact three-point identity, A2 and Cauchy--Schwarz
give

    B_f(y,x)=B_f(z,x)+B_f(y,z)
                         +(grad f(z)-grad f(x)).(y-z)
       <=(sqrt(B_f(z,x))+|y-z|)^2.                    (A3)

Take

    x_i=2a_i-1-s_i theta,
    y_i=2a_i-1-s_i theta',
    z_i=2a_i'-1-s_i theta'.

Thus B_f(y,x)=D_theta, B_f(z,x)=B_(joint,a)phi, and
|y-z|=2|a'-a|. A weighted scalar Cauchy--Schwarz inequality gives

    D_theta <=(sqrt(B_(joint,a)phi)+2|a'-a|)^2
       <=(1+4/R)[B_(joint,a)phi+R|a'-a|^2].            (A4)

The bracket is exactly the joint Bregman increment of ell_R in
(a,theta). This proves A1 in those coordinates.

To pass to the original heights, a_i is convex and

    partial_(a_i)ell_R=4P_i+2R a_i>=0.

The exact composition remainder is the sum of this nonnegative
derivative at the sender times B_(a_i)(h_i',h_i). It is nonnegative.
At h_i=2L both P_i and a_i vanish, so the outer derivative is zero
and the composite derivative is unambiguous. This proves A1 in h.

The coefficient cannot be improved uniformly using this argument's
data: in a one-active-hinge region the loss is a quadratic in
2 Delta a-s Delta theta. Minimizing
(2 Delta a-s Delta theta)^2+R(Delta a)^2 at fixed Delta theta
gives exactly R/(R+4) times (Delta theta)^2. Such sufficiently small
increments can lie in the interior of an actual active-cap branch.

## 3. Post-analysis addition on the actual LGI law

No new optimizer is needed to add R(g-1) after the LGI law has been
constructed. For the SAME actual row q>=a and source inequalities
A_q h_i<=-eta-delta J_i, the exact chain rule gives

    d/dt int R(g-1)dmu
      >=(R/L) int sum_i a_i(eta+delta J_i)dmu
          +R int mu(dz) int q(z,w) B_g(h',h)nu(dw).   (A5)

Every physical tail is retained. This source-only term has zero
covariance-copy current; the hinge decision is unchanged. In the
joint output/source form the last term also equals its integral
against K(y-z)dy because B_g is independent of y.

Define

    Z_(zeta,R)=Fbar-zeta int(D+u)dmu-R Gbar,
    P_theta=E_N int mu K_N int D_theta nu.

The entire joint floor a E B_1 in LGI/LSI, plus the last term in
A5, is at least a R/(R+4) P_theta by A1 and q>=a. In particular LSI
gives the complete current on this SAME law:

    Z_(zeta,R)'
       >= [a R/(R+4)] P_theta-E Copy_t F
          +int {a zeta J_j
               +(pi+zeta)[(delta+kappa_h)J_i+2eta]}dmu
          +(R/L)int sum_i a_i(eta+delta J_i)dmu
          -(C_(zeta,L)/tau) omega(Fbar),              (A6)

where C_(zeta,L)=C[Q_0+sqrt(Q_0 Q_ref/(zeta L))] and
omega(x)=x log^(sigma/2)(C/x). The complete signed repair has
already been included in LSI. No part of its larger discarded
multiplier gain is counted a second time here.

The whole copy appears once. A6 can also be used with a separately
constructed deterministic-observer LGI law and LSI's corresponding
clock, together with DGR37's actual deterministic-copy estimate.
That application requires its declared observer and its own actual
law. It is not a transfer of an RTO copy identity to a different law.

## 4. Endpoint and propagation qualification

The original source ledger gives int(D+u)dmu<=M and Gbar<=M/L.
Thus the coarse subtraction is at most zeta M+R M/L. The native
fine positive risk remains an upper bound on Z_(zeta,R).

The error in A6 is still the positive-risk clock omega(Fbar), not
omega(Z_(zeta,R)). At a first zero of the signed gauge, Fbar can
equal the nonzero gray/source charge. A positive decision reserve
and a paid copy do not by themselves exclude that first zero.
Nor may R tend to zero without tracking the clock constants in a
copy comparison using the small reserve a R/(R+4).

A1 and A6 improve a proved current resource. They do not supply
the missing signed propagation or resolve the unrestricted target.
