# Logarithmic contacts can be relocated to prescribed velocity balls

Date: 2026-11-02. Author: `/root/direct_route`.
Status: exact local contact lemma; the spatial/initial-face interface
needed for oscillation reduction remains open.

## LVR1. Positive functions and their exact logarithmic equation

Let u_i>=0, i=0,1, be classical on the relevant source neighborhood
and nonnegative on all receiving velocity fibers. Each has its OWN
actual even stable-comparable row and obeys

    T u_i=L_(Ki)u_i+h_i,       |h_i|<=H.

Put U_i=u_i+delta, delta>0, and F_i=-log U_i. Direct substitution gives

    T F_i=integral [1-exp(F_i-F_i')]K_i(dw)-h_i/U_i. (LVR1)

The integral is interpreted through its paired even form. Define

    A_i(w)= [U_i(v_i+w)+U_i(v_i-w)]/(2U_i(v_i)).

Then its integrand is 1-A_i(w). This is not the linear nonlocal
operator applied to F_i.

The relevant high/low application uses u_0=1-f and u_1=1+f, after
normalizing the original solution. Both are nonnegative and their
source signs are opposite; the displayed absolute source payment
keeps both. No same-row assumption is imposed on the two bases.

## LVR2. Positive nonlinear collision is sublinear in contact curvature

Suppose (t,x_0,x_1,v_0,v_1) is a maximum, over a backward time interval
and the indicated receiving velocity variables, of

    F_0(t,x_0,v_0)+F_1(t,x_1,v_1)-P(t,x_0,x_1,v_0,v_1).

Assume P's separate velocity second differences at the contact obey

    delta_w^2 P_i <= 2 kappa |w|^2

for all w (a global quadratic velocity penalty suffices). The contact
comparison and arithmetic-geometric mean give

    A_i(w)>=exp(-delta_w^2 F_i/2)
            >=exp(-kappa |w|^2).

Therefore

    (1-A_i(w))_+<=min(1,kappa |w|^2),
    integral (1-A_i)_+ K_i<=C_(d,sigma) Lambda kappa^(sigma/2). (LVR2)

This uses the FULL original row, without a cutoff-dependent missing
piece. The power sigma/2 is strictly below one.

At an interior spatial contact, the backward-time maximum gives
T F_0+T F_1>=T_pair P, where
T_pair=partial_t+v_0.grad_(x_0)+v_1.grad_(x_1).
Suppose its actual value is bounded below by -J. Then LVR1--2 imply

    sum_i integral (A_i-1)_+ K_i
       <= C Lambda kappa^(sigma/2)+J+H(1/U_0+1/U_1)=:E. (LVR3)

No independent bound on either individual time derivative is used.
At a constrained spatial boundary this conclusion is available only
after the actual normal-derivative contribution has been paid; it
must not be inferred from a formal derivative of P alone.

## LVR3. Receiving-ball control at the SAME source time and position

Fix target velocity centers c_i, a scale a>0, and 0<zeta<1/8.
Suppose |v_i-c_i|<=C_0 a. If |v_i-c_i|<=2zeta a, keep v_i unchanged.
Otherwise consider receiving velocities in B(c_i,zeta a). Their
increments satisfy zeta a<=|w|<=(C_0+1)a.

Evenness, the lower floor, and LVR3 give

    average_(v' in B(c_i,zeta a)) U_i(t,x_i,v')/U_i(t,x_i,v_i)
              <=C_(d,sigma,C_0,zeta,lambda,Lambda)[1+a^sigma E]. (LVR4)

For clarity, each unpaired ratio is at most 2 A_i(w); integrate over
the target increment ball, bound A_i by 1+(A_i-1)_+, and use its finite
annular rate. Converting the weighted integral to Lebesgue measure
uses the lower stable density on this same ball. There is no future
trajectory or occupation measure in this step.

Consequently one can choose a receiving v_i' in that ball with

    F_i(t,x_i,v_i')>=F_i(t,x_i,v_i)-log{C_*[1+a^sigma E]}. (LVR5)

This is a logarithmic loss. In particular it is not proportional to
a large coefficient ratio or to the velocity-penalty height itself.

## LVR4. Quantitative relocation for a quadratic velocity penalty

Suppose P has exactly the velocity-dependent part

    (B/a^2)(|v_0-c_0|^2+|v_1-c_1|^2),

with its other part independent of the receiving velocities at the
fixed source time/positions. Then kappa=B/a^2. Apply LVR5 to each
coordinate that needs moving, keep the already-close coordinates,
and use the original maximum comparison. It yields

    (|v_0-c_0|^2+|v_1-c_1|^2)/a^2
       <=8 zeta^2+(2/B)log{C_*[1+C Lambda B^(sigma/2)
                          +a^sigma J+a^sigma H(1/U_0+1/U_1)]}. (LVR6)

In the homogeneous equation H=0, if a^sigma J is bounded by any fixed
polynomial in B, the final term is O(log B/B). Thus a sufficiently
large STRUCTURAL B forces both contact velocities into arbitrarily
small fixed relative neighborhoods of the prescribed centers.

The same conclusion holds with source when its displayed normalized
cost is paid, for example H<=C delta a^(-sigma). No source amplification
by 1/delta is silently discarded. For opposite scalar centers c_0=a,
c_1=-a, sufficiently small zeta and sufficiently large B then give
v_0-v_1>=a. Higher-dimensional fixed centers work identically; moving
orientation fields have additional derivatives in J and require a
separate estimate.

This resolves the simple linear penalty-budget problem for contact
relocation: a penalty of height B earns a reward of order B, while
the receiving-value loss is only logarithmic in B. It does not alone
construct a contact with the required interior spatial/time placement.

## LVR5. Exact remaining oscillation issue

One can choose fixed moving spatial centers xi_i(t) with desired
velocities c_i and use penalties B|x_i-xi_i(t)|^2/r_x^2. Their transport
derivative is 2B(x_i-xi_i).(v_i-c_i)/r_x^2, which LVR6 can reduce after
relocation. A positive time penalty can then dominate the sublinear
collision cost B^(sigma/2), as in the parent's controlled-inf barrier.

However a global maximum may be on the initial time face; that can
propagate a small deficit only to an INFIMUM in a past spatial ball.
Two such near-extremes in the same ball need not occur at the same
position. Likewise restricting x_0>=x_1 introduces an unbounded normal
gradient at x_0=x_1 unless it is separately paid. LVR3 explicitly
does not authorize ignoring either boundary contribution.

Accordingly LVR supplies an exact velocity-relocation ingredient for
a possible first-contact or paired-path oscillation proof. The missing
step is a same-position or sufficiently strong measure/upper-envelope
comparison at the meeting face. Controlled-inf propagation by itself
is not a Harnack inequality or the target Holder estimate.
