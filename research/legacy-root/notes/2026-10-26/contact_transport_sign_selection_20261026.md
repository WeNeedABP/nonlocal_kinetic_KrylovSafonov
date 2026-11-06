# A narrow diagnostic for choosing the sign of contact transport

Date: 2026-10-26. Author: `/root/flatness_all_dimensions`.
Status: elementary exact calculation, author checked. This is a selector
diagnostic, not a target counterexample or an actual-time obstruction.

For a quadratic velocity envelope at an actual base (t,x,V), the contact
transport differs from transport along the actual velocity by

    T_(v_*) g - T_V g = (v_*-V) dot D_x g(t,x,v_*).

One might try choosing the envelope center c so that this mismatch is
nonnegative. Such a choice is not guaranteed even for smooth nonnegative
functions and the fixed interior-contact envelopes of WFC3.

Fix r_v=1/8, a=4/r_v^2, and m=1/4. Choose
0<r<min(r_v/2,sqrt(m/(2a))) and put, on |v|<=3/4,

    phi(v)=m (|v|^2/r^2) exp(1-|v|^2/r^2),
    g(x,v)=phi(v)-x dot v+C|x|^2.

The function phi(v)/|v|^2 has a positive minimum c0 on this compact
velocity ball, with its continuous interpretation at zero. Choose
C>=1/(4c0). Then g>=0 by completing the square. On a sufficiently small
spatial neighborhood of x=0, also g<=1. At x=0,V=0,

    g(0,0)=0,       D_xg(0,v)=-v.

For any center c in B_(1/2), maximize

    g(0,v)-a|v-c|^2,        |v-c|<=r_v.

If zero is outside the maximization ball, its maximizer is nonzero. If
zero is inside, choose u=r c/|c| when c!=0 and any |u|=r when c=0.
This u lies in the ball and its objective exceeds the value at zero by

    m-a r^2+2ar|c| >m/2.

Thus every maximizer v_* is nonzero. The bounded-value comparison with
v=c still gives |v_*-c|<=r_v/2, so these are legitimate interior contacts
with the same fixed receiving radius as WFC3. Every one of them has

    (v_*-V) dot D_xg(0,v_*) = -|v_*|^2 <0.

Hence choosing c along the contact's own spatial gradient can fail at an
argmax switch. A convex-mixture fixed point does not supply an individual
contact with the required sign.

Smooth bounded extensions are possible, and defining h=Tg-L_Kg for a
constant admissible kernel makes this a classical equation with finite
bounded source. No uniform small-source or vanishing actual-energy family
is claimed. Additional near-extremal actual-law information could still
give an integrated sign or transport estimate; this calculation excludes
only an unconditional pointwise selector rule.
