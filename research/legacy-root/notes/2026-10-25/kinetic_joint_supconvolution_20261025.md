# A joint sup-convolution that commutes with kinetic transport

Version KJS1, 2026-10-25. Author: `/root/signed_flux`.
**Author-checked exact regularization and change-of-variables identities.**
This does not establish a maximum estimate. It preserves the kinetic
transport at a joint phase contact and provides a source change of
variables without replacing the projected source by a spatial supremum.
A further estimate using the displayed Jacobian is still missing.

## KJS1 — Definition, interior contacts, and joint semiconvexity

The formulas hold in every d. Fix positive epsilon_x,epsilon_v and a
reference time t0, and write tau=t-t0. For output (t,x,v), define

    F(t,x,v)=sup_(y,w) [ f(t,y,w)
       - |x-y-tau(v-w)|^2/(2epsilon_x)
       - |v-w|^2/(2epsilon_v) ].                  (KJS1.1)

The input y may be restricted to a compact spatial subdomain of B1;
w ranges over all velocities. Assume f is continuous and bounded by
M there. The supremum is attained. Where the output x lies in this
spatial subdomain, the candidate (y,w)=(x,v) gives F>=f(t,x,v), and
any maximizing contact obeys

    |v-w|<=2 sqrt(M epsilon_v),
    |x-y-tau(v-w)|<=2 sqrt(M epsilon_x).          (KJS1.2)

Thus

    |y-x|<=2 sqrt(M)(sqrt(epsilon_x)
                                  +|tau|sqrt(epsilon_v)).

Choosing the parameters below the actual spatial and velocity margins
puts all contacts in Q. No PDE is imposed outside Q; its global
velocity values are used only as receiving data.

At fixed t set z=(x,v), z'=(y,w), and

    A_t=[[epsilon_x+tau^2 epsilon_v, tau epsilon_v],
         [tau epsilon_v,             epsilon_v]] tensor I_d.

Then A_t is positive definite, det A_t=(epsilon_x epsilon_v)^d,
and the penalty in KJS1.1 is (z-z')^T A_t^(-1)(z-z')/2.
Consequently

    F(t,z)+(1/2)z^T A_t^(-1)z

is convex as a supremum of affine functions of z. In particular,
at classical twice-differentiable points,

    D_z^2 F >= -A_t^(-1).                         (KJS1.3)

This is genuine joint phase semiconvexity, including its mixed-block
constraint, not two unrelated one-variable inequalities.

## KJS2 — Exact transport and collision comparison at a contact

Consider a point where F is differentiable in t,x,v, its maximizing
contact (y,w) is interior, and the needed derivatives of f exist.
Put psi=x-y-tau(v-w). Stationarity in y and the envelope derivative
in x give

    f_y(t,y,w)=-psi/epsilon_x = F_x(t,x,v).

Differentiating in t and using tau'=1 gives

    F_t=f_t+(v-w) dot psi/epsilon_x.

Therefore

    (partial_t+v dot partial_x)F(t,x,v)
      =(partial_t+w dot partial_y)f(t,y,w).       (KJS2.1)

This is an exact cancellation. There is no remaining (v-w) dot f_y
error. It is the reason for the time-dependent shear in the penalty.

For every velocity increment zeta, keep y fixed and shift BOTH the
output v and input w by zeta. Both penalty terms are unchanged.
Using the same contact as a competitor therefore gives

    F(t,x,v+zeta)-F(t,x,v)
           >=f(t,y,w+zeta)-f(t,y,w).

Applying this to both signs yields

    delta_zeta^2 F(t,x,v)>=delta_zeta^2 f(t,y,w). (KJS2.2)

Pull back the original kernel by this actual contact:

    Ktilde(t,x,v,v+zeta)=K(t,y,w,w+zeta).

It has exactly the same increment-evenness and ellipticity constants.
When the principal values exist classically, KJS2.1–2 imply

    T F <= L_Ktilde F + h(t,y,w).                 (KJS2.3)

No regularity or small oscillation of K has been used. For a projected
source h=g(t,y), the source remains g evaluated at the actual input
position y. It has not been replaced by sup over a neighborhood.

The present note asserts KJS2.3 at the stated classical contact points.
An appropriate viscosity formulation at nonsmooth points is a separate
routine-looking but unproved interface here; it is not silently used
in a maximum-estimate claim.

## KJS3 — The full contact map and its exact Jacobian

At any differentiability point in phase, all maximizing contacts are
identical: their gradients -A_t^(-1)(z-z') must equal D_zF. Thus the
contact map is

    Phi_t(z)=z+A_t D_zF(t,z)=(Y_t(z),W_t(z)).      (KJS3.1)

In components,

    W=v+epsilon_v(F_v+tau F_x),
    Y=x+(epsilon_x+tau^2 epsilon_v)F_x
                                      +tau epsilon_v F_v.

On a smooth branch,

    D Phi_t=I_(2d)+A_t D_z^2F,
    J_t=det D Phi_t>=0.                          (KJS3.2)

The sign follows because this matrix is similar to
I+A_t^(1/2) D_z^2F A_t^(1/2), which is nonnegative definite by
KJS1.3. In d=1 the determinant is explicitly

    J_t=1+epsilon_x F_xx
       +epsilon_v(tau^2 F_xx+2tau F_xv+F_vv)
       +epsilon_x epsilon_v(F_xx F_vv-F_xv^2).    (KJS3.3)

There is also an exact inverse relation at each smooth input contact:
stationarity in z' gives

    z=z'-A_t D_zf(t,z').                         (KJS3.4)

Hence Phi_t is injective on its differentiability/contact set whenever
f is differentiable at those contacts. Indeed the same z' on the
right of KJS3.4 cannot correspond to two different outputs z. This
injectivity uses the actual contact equation, not a presumed uniform
Jacobian lower bound.

## KJS4 — A projected source retains its integral with the coarea weight

Let E be a region on which the contact map is C1, its contacts are
interior as above, and its velocity image lies in B_R. For a nonnegative
Borel projected source g(t,y), ordinary area change of variables and
KJS3.4 give, at each fixed t,

    integral_E g(t,Y_t(x,v)) J_t(x,v) dx dv
      = integral_(Phi_t(E)) g(t,y) dy dw
      <= |B_R| integral g(t,y)dy.                (KJS4.1)

The same inequality holds on a countable union of such smooth pieces:
injectivity makes their images disjoint after removing overlaps in
the original pieces. Integrating in t preserves the bound. No source
continuity, spatial thickening estimate, or loss depending on the
oscillation scale of g appears in this identity.

A fully nonsmooth extension would require the precise area formula for
the convex-gradient contact map, including the treatment of its singular
part. This note does not discard that issue. Its asserted KJS4 scope is
the smooth-piece setting just stated, sufficient to identify the exact
candidate source weight. Likewise, an essential source bound at a
chosen contact needs an exceptional-set argument; KJS4 handles the
weighted source integral, not every unweighted contact trace.

## KJS5 — The remaining quantitative problem

The two concrete gains are simultaneous: kinetic transport commutes
exactly at the joint contact, and the full contact-map Jacobian moves
the pulled-back projected source back to its original L1 measure.
The regularization also supplies a joint semiconvex Hessian constraint.

What is not proved is an ABP, entropy, or oscillation estimate in which
this precise Jacobian controls the needed source term and all transport
boundary terms. J_t can be arbitrarily small or large; no uniform
unweighted fan-density statement follows. Free output characteristics
can still be sent to concentrating receiving families by Phi_t. A
successful use must retain J_t and derive a quantitative contact-set
estimate, with the actual collision operator and all domain boundaries.
Neither KJS2 nor KJS4 alone is a Holder proof.
