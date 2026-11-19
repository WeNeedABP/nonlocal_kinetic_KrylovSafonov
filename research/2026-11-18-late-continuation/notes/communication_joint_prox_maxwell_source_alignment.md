# Maxwell gaps, actual material sources, and a focal calibration

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **JMA31**, version 1.
Status: exact local identities and a checked calibration; no general
gap payment or rough native-current passage is claimed.

The smooth cofactor theorem SMF31 v2, blob
`9a9f6cdb777bab068a06433387de8bbd9e3ad9cb`, pays the true minimizing-Y
current at one fixed spatial radius. Its unresolved native step is
that completing a discontinuous joint minimizer map fills spatial
intervals which need not consist of true minimizers. This note records
the actual source interface at such a gap. It also gives a simple
exact example showing why a zero-transversality gap at one time is
not excluded merely by free transport, while a fixed-length gap
window in that example has a large genuine receiving cost.

## 1. Exact identities between two true competing branches

Let two smooth local stationary branches (Y_a,V_a) and (Y_b,V_b)
give competing values for the SAME joint quadratic proximal problem

    U_l(t,x,c)=h(t,Y_l,V_l)
                  +(Y_l-x)^2/(2delta)+b(V_l-c)^2,
                                      l=a,b.

At a Maxwell point they have equal global minimum value. All
identities below hold where the branches are smooth; their difference
phi=U_a-U_b defines the local equality interface. Put

    q_l=(x-Y_l)/delta=partial_x U_l,
    p_l=2b(c-V_l)=partial_c U_l,
    H_l=Th(t,Y_l,V_l).

Envelope differentiation, with no approximation, gives

    partial_t U_l=H_l-V_l q_l,
    Delta q=-Delta Y/delta,
    Delta p=-2b Delta V.                                (JMA1)

Here Delta always denotes the a-minus-b difference. Consequently

    (partial_t+V_a partial_x)phi
                         =Delta H-Delta V q_b
                         =Delta H+Delta p q_b/(2b),

    (partial_t+V_b partial_x)phi
                         =Delta H-Delta V q_a,           (JMA2)

and with V_bar=(V_a+V_b)/2,

    (partial_t+V_bar partial_x)phi
                       =Delta H-Delta V(q_a+q_b)/2.      (JMA3)

The center-noise transversality is exactly

                       partial_c phi=Delta p=-2bDelta V.
                                                               (JMA4)

For example, along a smooth actual comparison trajectory selecting
branch a and with dC=sqrt(2)a_0 dB, Itô's formula reads

    d phi=[Delta H+Delta p q_b/(2b)+a_0^2 phi_cc]dt
                                  +sqrt(2)a_0 Delta p dB. (JMA5)

This is a local branch identity only. It does not replace the
conditional source after an observed crossing, and it does not
assign the ordinary-time source budget to local time on phi=0.
If Delta V=0, the first-order material interface mismatch is exactly
Delta H. A pure spatial Maxwell gap must then either have this
source contrast or propagate along the common characteristic at
that instant. No pointwise lower bound on |Delta H| follows.

## 2. Exactly transported fields and the missing initial velocity term

If h(t,y,v)=h_0(y-tv,v), then at a stationary branch

    q=h_(0,y)(y-tv,v),
    p=h_(0,v)(y-tv,v)-tq.

Thus every competing pair obeys the exact relation

    -2b Delta V-(t/delta)Delta Y
                  =Delta[h_(0,v)(Y_l-tV_l,V_l)].         (JMA6)

If h_0 is independent of v, the right side vanishes and

                    Delta V=-t Delta Y/(2bdelta).        (JMA7)

At a strictly positive time, any nonzero spatial gap in this special
case is therefore transverse to the center Brownian direction.
For general transported h_0, the initial velocity derivative in
(JMA6) is a real remainder. Free transport alone does not remove it.
Neither a scalar height bound nor an ordinary-time source estimate
controls that derivative without a further receiving/history argument.

## 3. An exact focal model: a pure spatial gap can occur at a warm time

Fix t_*>0. Choose a smooth even bounded F with 0<=F<=1, whose only
global zeroes are the nondegenerate wells r=+1 and r=-1, with F>0
elsewhere and a strictly positive limit at infinity. For M large set

    h_M(t,y,v)=M F(y+tau v),     tau=t_*-t.               (JMA8)

Then Th_M=0 exactly. The joint proximal minimization reduces to one
scalar minimization. Set

    r=y+tau v,  r_c=x+tau c,
    delta_eff=delta+tau^2/(2b).

Minimizing the two quadratic penalties subject to y+tau v=r gives

    inf_(y+tau v=r)[(y-x)^2/(2delta)+b(v-c)^2]
                               =(r-r_c)^2/(2delta_eff),
    Y=x+(delta/delta_eff)(r-r_c),
    V=c+[tau/(2bdelta_eff)](r-r_c).                     (JMA9)

Hence at r_c=0 the two equal global minima r=+r_M and r=-r_M
approach +1 and -1 as M tends to infinity, uniformly when tau ranges
in a fixed bounded interval. Their gap obeys

                  Delta V=tau Delta Y/(2bdelta).        (JMA10)

At the WARM time t=t_*, Delta V=0 while the spatial gap tends to 2.
Thus a one-time statement excluding all pure spatial gaps would be
false even for exactly transported smooth fields. This example is
not claimed to satisfy the fixed full source inequality on a
fixed-length time strip uniformly in M.

## 4. Its full receiving cost identifies the necessary time payment

For a constant permitted even row k_*>0 and the physical paired
stable generator,

    L_(k_*) h_M(t,y,v)
                  =k_* M |tau|^sigma (L_1 F)(y+tau v).  (JMA11)

This follows by the literal change of receiving increment tau w;
at tau=0 both sides are zero. Since F>=0, F(+/-1)=0, and F is
positive on a set of positive measure,

                          (L_1 F)(+/-1)>0.

The integral is finite by smoothness, boundedness and 0<sigma<2.
It depends continuously on its base point. Therefore at the true
minimizers r=+/-r_M from (JMA9), for all sufficiently large M,

    (T+L_(k_*))h_M(t,Y,V)
                         >=c_F k_* M |tau|^sigma.        (JMA12)

The positive receiving-curvature integral itself has the same lower
order there. One can see this directly by fixing a compact receiving
increment interval in r for which F(r_M+eta)+F(r_M-eta)-2F(r_M)
is uniformly positive, and then changing eta=tau w. The lower
ellipticity bound also pays that chosen positive channel. This is a
full stable scaling computation, not a censored inner-mark model.

In particular a uniform upper source bound A at these contacts forces

                    |t-t_*|<=C(A/M)^(1/sigma)           (JMA13)

for this model. An ordinary contact occupation with a receiving-work
budget C can only assign mass at most C/[M epsilon^sigma] to its
portion with |t-t_*|>=epsilon. The statement is simply integration
of the nonnegative lower bound for the actual contact receiving
channel; it assumes that this is the source actually being charged.

This demonstrates the kind of averaged time payment a general
Maxwell-gap theorem would need. It does not prove that all native
gaps have this particular scaling or that their crossing/local-time
law is absolutely continuous. Generic transverse crossing laws can
be singular in this problem, as the independently audited TCS31
example records.

## 5. Precise next obligation

The smooth SMF cofactor ledger is already closed at fixed delta.
To extend it, one must control the portion of the completed Y-current
lying in genuine noncontact jump images, or replace that completion
by a true-contact current with a retained common mass. Equations
(JMA2)--(JMA5) supply the exact material source and Brownian normal
direction at a smooth two-branch interface. A usable extension needs
an actual weighted estimate for these interfaces, including the
source contrast and receiving work, over physical time. Assigning an
ordinary-time budget to a selected interface or silently filling its
gap with nonminimizers would not prove that estimate.
