# A same-clock tube identity for maintained opposite labels

Date: 2026-10-26. Author: `/root/clock_variance`.
Status: exact auxiliary identity and conditional reduction, author checked.
Dimension d=1. No estimate of the final signed tube flux is proved.

## TCF1. Actual path and observation setup

Use backward physical time S_r=s_0-r and actual kinetic positions
X_i'(r)=-V_i(r), i=0,1. Velocity paths may have all original jumps and
any admitted finite-rate added resets; positions remain absolutely
continuous. On a fixed elapsed-time interval [G,G+H_*], stop at tau when
a source velocity exits [-R,R], a source position exits its admitted
interior region, or |X_1-X_0| first exceeds l, or at G+H_*.
Assume the initial admitted event E_G is measurable at time G and has
|X_1(G)-X_0(G)|<=l. Set tau=G outside E_G. Because the position gap is
continuous, the bound |X_1-X_0|<=l holds up to tau, including a stop
triggered by the gap. The whole interval between X_0 and X_1 stays
inside the equation's spatial domain.

Take 0<=f<=1 classical on the needed compact interior, with
|h_solution|<=eta and the exact target equation. Let a>=0 be a smooth
gate compactly supported in (G,G+H_*). Let

    xi_r=exp(-integral_G^r h_obs(t)dt),  0<=h_obs<=q,

be the actual bounded Cox survival factor before a final observation.
The observation receiving probability density H(u) is smooth and
supported in [u_-,u_+] strictly inside the equation's velocity domain,
with u_->R. Write c=u_--R>0. Such a separated receiving interval is
available when the source-velocity stop is chosen in a smaller box.

All added controls may depend predictably on both paths. Their rates
do not enter the identity below: no reset jumps either position.

## TCF2. Exact oriented tube transport identity

For a receiving velocity u define the ORIENTED spatial integral

    B_r(u)=integral_(X_0(r))^(X_1(r)) f(S_r,x,u)dx.

It has |B_r(u)|<=l up to tau, regardless of the sign of X_1-X_0.
The ordinary chain rule, the equation at the receiving u, and the
absolutely continuous positions give, at almost every elapsed time,

    dB_r(u)/dr
       =(u-V_1)f(S_r,X_1,u)-(u-V_0)f(S_r,X_0,u)
        -integral_(X_0)^(X_1)(L_K f+h_solution)(S_r,x,u)dx. (TCF2.1)

This is a pathwise identity. There is no Itô jump correction, no omitted
original jump, and no extra added-generator term. Velocity jumps alter
the endpoint speeds for subsequent times but do not jump B.

Multiply by a(r)xi_r H(u), integrate u and elapsed time up to tau,
and then average over the actual controlled law. Define the signed
collision-tube flux

    F_l=E integral_G^tau a(r)xi_r
           integral_(X_0(r))^(X_1(r)) integral H(u)
                         L_K f(S_r,x,u)du dx dr.     (TCF2.2)

The boundary receiving-label action differs from F_l by at most

    l[||a||_infinity+TV(a)+q||a||_L1
                               +eta||a||_L1].       (TCF2.3)

The endpoint at G vanishes because a(G)=0; the stopped terminal endpoint
costs l||a||_infinity. The differentiated survival contributes at most
q l||a||_L1. All bounds are pathwise before averaging. A terminal
velocity-exit jump leaves the positions unchanged and is included in
the stopped record. No independence of E_G, survival, controls or future
events has been used.

## TCF3. Near-extremal actual energy makes this flux positive

Let

    g_0(r)=f(S_r,X_0,V_0),    g_1(r)=1-f(S_r,X_1,V_1),

and suppose the actual law has the available bounds

    E sup_(G<=r<=tau) g_i(r)<=b_i,
    E_i=E integral_G^tau Gamma_(K_i)(f)(S_r,X_i,V_i)dr.

These are precisely the kinds of actual-law bounds delivered by SRE,
GRC and the first-coordinate-only maintenance protocol. The stable lower
bound on the fixed bounded source/receiving ranges gives

    H(u)<=C K(S_r,X_i,V_i,u).

Consequently Cauchy--Schwarz pays the boundary receiving replacements.
Since u-V_i is positive and uniformly bounded before tau,

    E integral_G^tau a xi integral H(u)
        [(u-V_1)f(S,X_1,u)-(u-V_0)f(S,X_0,u)]du dr

      >= c E integral_G^tau a xi dr
         -C||a||_L1(b_0+b_1)
         -C||a||_infinity sqrt(H_*(E_0+E_1)).        (TCF3.1)

For the source values, expand f_0=g_0 and f_1=1-g_1, and use
integral H(u)(u-V_1)du>=c. For each receiving replacement, its squared
H-average is bounded by C Gamma_(K_i)(f); time/path Cauchy--Schwarz
gives the displayed square-root error.

If a maintained-proximity event of probability at least p>0 has no stop
through G+H_*, then, without conditioning independence,

    E integral_G^tau a xi dr>=p exp(-q H_*)||a||_L1. (TCF3.2)

Combining TCF2--3 shows that F_l has a fixed positive lower bound along
any family with l->0, b_i->0, E_i->0, bounded eta, fixed gate and fixed
positive p. This conclusion keeps the physical clock, actual positions,
receiving velocity, stopping rule and observation survival. It does
not identify the two positions or claim their record laws are close
in total variation.

## TCF4. Only arbitrarily small receiving increments remain in this flux

Split the actual receiving generator into increments |w|>=epsilon
and |w|<epsilon, for 0<epsilon<1. The former has the elementary bound

    |L_K^(|w|>=epsilon) f(S,x,u)|<=C Lambda epsilon^(-sigma)

because 0<=f<=1. Hence its oriented tube flux obeys

    |F_l^(|w|>=epsilon)|
        <=C l epsilon^(-sigma)||a||_L1.             (TCF4.1)

Choose epsilon=l^theta for any fixed 0<theta<1/sigma. This long-increment
contribution tends to zero. Therefore the positive lower bound in TCF3
would have to be carried by the SIGNED small-increment tube flux

    E integral_G^tau a xi
      integral_(X_0)^(X_1) integral H(u)
         L_K^(|w|<l^theta) f(S_r,x,u)du dx dr.       (TCF4.2)

A uniform upper bound tending to zero for TCF4.2 on these SAME actual
near-extremal maintained laws would close this particular contradiction.
No such bound is supplied here. Neither the small volume of the tube
nor smooth receiving averaging alone is sufficient for a generic
snapshot estimate; RET5 shows why rough source dependence in K can
produce large signed receiving averages.

The useful sharpening is that finite or growing control rates contribute
no direct term to TCF2, and all receiving increments above l^theta are
already harmless. The unresolved term is a source-specific collision
flux in a shrinking spatial tube and at shrinking receiving increments.
It is narrower than an unqualified translation theorem for all reset
records, but it still requires a substantive estimate.

## Verification scope

The author reconstructed the pathwise differentiation signs for backward
physical time, the survival derivative, stopping endpoint, source-value
gap expansion and Cauchy--Schwarz replacement. The result is conditional
on the stated actual process/energy/proximity inputs; their construction
and independent reviews are separate. This is not a full-target proof.
