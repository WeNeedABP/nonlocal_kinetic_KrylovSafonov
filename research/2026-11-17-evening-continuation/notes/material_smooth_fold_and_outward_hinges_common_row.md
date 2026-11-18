# A smooth-fold row that also preserves the outward hinge estimates

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **SFR28**, version 1.
Status: exact additional common-row construction. It does not settle the
Gaussian current or the authoritative Holder problem.

## 1. Put the fold slope inside the selector

Fix a smooth concave function h:R->R which equals r for r<=1/3
and 1-r for r>=2/3. It can be obtained by convolving min(r,1-r)
with a sufficiently narrow symmetric smooth probability mollifier.
Choose its width below 1/12. Then

    h'=chi in [-1,1],
    h(r)>=c0>0 on [1/3,2/3],
    h(r)>=c min(r,1-r) on [0,1],
    h(r)=-dist(r,[0,1]) outside [0,1].                 (SFR1)

Here c,c0 are fixed positive numbers. The concavity and exact affine
tails are important.

Use the same recovered classical field and comparison row as OHR:

    T W_j+L_(k*) W_j=g_j, |g_j|<=h_j,
    lambda<=k*<=Lambda.

Let D=delta_w^2 W_j, r(w)=min(|w|^2,1),
m=(Lambda+lambda)/2, and psi(a)=a/sqrt(1+a^2).
Declare the NEW common row

    q=m-(Lambda/2)psi(chi(W_j)D/[epsilon_sel(t)r(w)]),
    epsilon_sel(t)=alpha^2/(1+t)^2.                   (SFR2)

The slope is INSIDE psi. This differs from OHR's interpolation
chi(W_j)psi(D/[epsilon_sel r]) in the transition region, but it is
identical to OHR on W_j<=1/3 and W_j>=2/3 because psi is odd.

The row is continuous in the fixed-j base variables, increment-even,
and has the same actual bounds

    lambda/2<=q<=Lambda+lambda/2.                     (SFR3)

It is fixed once from the common field, independently of the initial
bit, observation, decision, or prospective horizon. The same common
fixed-j Hunt realization and upper-row moment estimates apply.

## 2. The exact global fold inequality

Set a=epsilon_sel r(w). Using

    z psi(z/a)>=|z|-a

with z=chi(W_j)D gives

    chi(W_j)(q-k*)D
      <=-(lambda/2)|chi(W_j)| |D|+(Lambda/2)a.        (SFR4)

Indeed the midpoint comparison contributes at most
((Lambda-lambda)/2)|chi D| and the odd selector contributes at most
-(Lambda/2)(|chi D|-a). This is the point where placing chi
inside the odd selector avoids an uncontrolled transition error.

Let the complete paired concavity remainder be

    R_h,w=chi(W_j) delta_w^2 W_j-delta_w^2 h(W_j)>=0.

The exact chain rule is

    b h(W_j)
      =chi(W_j)g_j
         +(1/2)int chi(W_j)(q-k*)D nu
         -(1/2)int q R_h,w nu.

Consequently, with e_j=h_j+C epsilon_sel,

    b h(W_j)
       <=-(lambda/4)|chi(W_j)| A_W
          -(lambda/4)int R_h,w nu+e_j.              (SFR5)

All marks and raw receiving values are retained. No unweighted
A_W control is claimed where chi vanishes. This is a smooth fold,
so no fold-corner convention is needed in this identity.

On either endpoint tail, chi=+1 or -1. The raw outward estimates
are therefore exactly OHR3--7. In particular all BSH bounded shifted
hinges and their strict active-tail raw-curvature reserve remain
valid on this new common row.

## 3. Positive global folded height and full flip accounting

Take BSH's deterministic barrier B_j, with its kinetic cutoff and
decreasing time correction chosen using the common upper row bound,
so that

    B_j>=dist(W_j,[0,1])+alpha everywhere,
    b B_j<=-e_j before the true kinetic-box exit,
    E sup_(t<=H) B_j(t,Z_t)<=C_H alpha+o_j(1).

Then

    Z_j=h(W_j)+B_j>=alpha,
    b Z_j<=-(lambda/4)|chi(W_j)|A_W
                -(lambda/4)int R_h,w nu.             (SFR6)

The initial compact near-bit prior gives E Z_j(0)<=C_H alpha+o_j(1).
The same estimate holds after weighting by either initial bit event.
Thus Z_j, stopped with its TRUE receiving value, is a nonnegative
supermartingale and its full concavity-remainder budget is O(alpha).

For completeness, this recovers a global clipped-bit fidelity estimate
on the new law, with a direct proof rather than a change of measure.
Consider the low initial bit. Its initial event W_j(0)>=1/3 has
probability O(alpha), by initial near-bit fidelity.

Before the first exit from W_j<1/3, a crossing into [1/3,2/3]
has Z_j>=c0 and is paid by the maximal inequality for the nonnegative
supermartingale. This includes a continuous crossing. A jump from
W_j<1/3 directly to W_j'>2/3 has one-sided concavity remainder

    h(W_j)+h'(W_j)(W_j'-W_j)-h(W_j')
       =2W_j'-1>=1/3.                               (SFR7)

Its expected count is therefore O(alpha), by the actual compensator
of the full nonnegative remainders in SFR6. No first-passage receiver
is moved to the center or to the boundary. Large raw overshoots make
SFR7 larger, not smaller.

The probability of ever leaving the low side before the true box stop
is consequently O(alpha)+o_j(1). The high initial bit is the reflected
argument. On the good low-side paths, clip(W_j)=W_j,+ and h(W_j)=W_j,
so its expectation is bounded by E Z_j+E dist(W_j,[0,1]).
The latter is at most E B_j. On the exceptional paths the clipped
error is at most one. Therefore

    sup_(t<=H) E|clip(W_j(t wedge tau,Z_(t wedge tau)))-I|
                           <=C_H alpha+o_j(1).       (SFR8)

True kinetic-box exits can be added to the exceptional event with
probability o_j(1), using their actual upper-row maximal estimate.
They are not silently omitted from a stopped identity.

The conditional argument uses only that the original bit is measurable
at time zero. It does not require conditional prior densities or a
positive lower bound on each bit probability in the weighted form.

## 4. Simultaneous bounded hinge reservoir

Define BSH's same bounded coordinates

    a0=(delta-W_j-B_j)+,
    a1=(W_j-1-B_j+delta)+,       0<delta<1/3.

Because SFR2 is identical to OHR on their active tails,

    0<=a_i<=delta, a0 a1=0, b a_i>=0,
    J=delta^2-a0^2-a1^2>=0,
    bJ<=-Gamma_q(a0)-Gamma_q(a1).                     (SFR9)

The true kinetic-box receiving values of both coordinates are zero.
Their initial and later normalized bit error is O(alpha/delta), and
EJ(0)<=C alpha delta. Thus SFR supplies BOTH the global smooth-fold
supermartingale/flip ledger and BSH's bounded endpoint reservoir on
one explicitly declared common row.

This is not an additional copy of either budget. If a later current
spends the same A_W, concavity remainder, or quadratic bracket, that
spending must be recorded once in its actual ledger.

## 5. Remaining limitation

SFR8 is a global O(alpha) clipped-bit statement; its threshold
probability at a shrinking endpoint margin delta remains
O(alpha/delta). It does not create an exponential tail for that
margin or upgrade an open-ball reachability estimate to Borel
communication. The joint signed Gaussian current is still unproved.

The point of SFR is a compatible row choice: the global fold control
and the exact bounded outward hinges need not live on different
actual laws. This can be used when a future-strip argument needs both.

Sources checked at their use points:
OHR28 v2 c2f42ef9e90a6543b4bff4cf436664d85c125702;
BSH28 v1 7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3;
DFB28 v2 9c1127952e835436345db351fdbb8f8df5760c76.
The new slope-inside-selector inequality and the common-law
smooth-fold/flip argument are derived above.

Fixed authorized window:
2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
