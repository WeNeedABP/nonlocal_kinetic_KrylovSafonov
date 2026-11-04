# A selected native path pays receiving transport growth in time

Date: 2026-11-04. Author: `/root/core_challenge`.
Abbreviation: RTP. Status: conditional corollary of the audited NET
ledger and RTD; independent audit requested. It does not identify
arbitrary Gibbs expansion with the receiving transport below.

Inputs: NET `core_near_extremal_transport_envelope.md`, frozen
`a2df8ab8a4492258f59e4dff574ade80b5dc83b0`; and RTD
`challenge_receiver_transport_damping.md`, frozen
`6b718381b30b4df004498e1ee05b8ea7f5f74e85`.

## 1. Use the selected NET ledger, not an arbitrary active flow

Let h>=0 be a native classical positive profile with
`Th+L_k h<=a_*` on a fixed source compact. Use a fixed quadratic
velocity center and strength b in normalized h units. A NET-selected
continuation has envelope height D(t), actual active inputs
`(t,X(t),v)`, and an active-input probability mu_t when a relaxed
selection is retained. The original height and penalty are at most D.
Fix a finite receiving radius R_* before the native classical index.
Define the finite-radius positive original curvature

    P_(R_*)(t,x,v)=integral_(|w|<=R_*)
                              (delta_w^2 h(t,x,v))_+ nu(dw).

The very same signed source computation and Euler selection in NET
give

    D(T)+c lambda integral_0^T integral P_(R_*)(t,X(t),v)mu_t(dv)dt
      <=D(0)+C integral_0^T[(a_*)_+
                        +b^(sigma/2)D(t)^(1-sigma/2)]dt. (RTP1)

Indeed the full negative curvature is bounded by
`C b^(sigma/2)D^(1-sigma/2)` at every active quadratic contact, and
the retained finite-radius positive curvature enters with the opposite
sign; the remaining positive tail is discarded. This is the
normalized `f=1-alpha h`, `B=alpha b` version of NET's original
source/curvature ledger. It is retained only for NET's selected
finite-mesh/relaxed limit, not assigned to an arbitrary convexified
trajectory. With a local source function, replace the displayed
constant by an appropriate uniform cap on the reached compact.
The finite radius is essential in the native formulation: NET's local
classical receiver passage does not automatically pass a full positive
integral involving remote Borel values along the selected limit path.

## 2. The receiving-ball implication integrates without total variation

Fix `r>0`, `R_max>=2r`, and `R_*>R_max+r`. Suppose that at almost every actual active
input, there is a receiving center c with
`2r<=|c-v|<=R_max` and a nonnegative number M such that

    Th(t,X(t),u)>=a_*+M       for every u in B_r(c).     (RTP2)

All these receivers must remain in the source region where the same
cap a_* is valid. Assume the functions chosen in this statement are
measurable with respect to the retained active occupation, or use a
fixed measurable subclass of receiving balls. No selection theorem
for all possible balls is being asserted.

RTD's bump comparison gives `h>=c M r^sigma` on the half ball.
Since the actual source height is at most D and the opposite receiver
is nonnegative,

    P_(R_*)(t,X(t),v)
       >=c r^d(R_max+r)^(-d-sigma)
                                      [c_0 M r^sigma-2D(t)]_+.

Solving this inequality and integrating, then using RTP1, yields

    integral_0^T integral M(t,v)mu_t(dv)dt
       <=C_(r,R_max) {D(0)
          +integral_0^T[D(t)+(a_*)_+
                          +b^(sigma/2)D(t)^(1-sigma/2)]dt}. (RTP3)

All constants are independent of a native classical index when the
fixed compact, b, r and R_max are chosen first. RTP3 also holds on a
measurable subset of active inputs by setting M=0 on its complement;
no receiving-ball condition is needed where M is zero.

All receiver marks used in this lower bound are inside the fixed
radius R_*. Thus no far positive-curvature passage is needed.
This argument uses positive original receiving curvature directly.
It does not estimate the total variation of D or replace the native
row by a new process. The essential-source version uses exactly RTD's
nearby-fiber positivity and locally uniform source caps.

## 3. What the bound would have to control next

A large expansion mechanism that necessarily produces receiving
transport gaps of the form RTP2 for a nonnegligible portion of a
selected path is now quantitatively paid. In particular a persistent
affine CFL interpolation with bounded contact data cannot hide its
large receiving transport by choosing isolated favorable source
times.

The missing implication is geometric: general Gibbs Jacobian growth
or loss of viable endpoint coverage has not been shown to force RTP2,
nor has its debit been bounded by the left side of RTP3. Intermediate
velocity transport jets may vary, and free-transport spatial structure
can avoid an instantaneous positive transport ball while creating
receiving curvature later. The present corollary supplies a usable
time-integrated source test, not that unproved implication.
