# RAH32: raw-hinge absolute curvature and the live endpoint test

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Status: auxiliary same-law source refinement and scoped pointwise
calibrations; independent audit requested. No integrated current closure
or native PDE counterexample is claimed.

RHI28's expanded raw hinges also have a strict reserve on the full
absolute paired curvature of the HINGE itself. This is the raw-hinge
counterpart of the earlier bounded-hinge result SAC28. It still does
not bound an odd first-difference cross term at one sender. The final
section strengthens that diagnostic for polynomial causal kernels:
even the full physical power jump term minus the vertical birth term
has no global pointwise lower bound by a fixed multiple of its local
loss density. Integration and actual future/native history remain
separate possibilities.

## 1. Exact inherited actual law and provenance

Use RHI28, `research/2026-11-17-evening-continuation/notes/receiving_raw_expanded_hinge_native_drift_and_true_exits.md`,
blob `7b8cb6108da54d0dbe763823c233e2c02f381f58`, and its complete
independent audit `d8097c88e0ec4f3275ecc2d448f3566360e0f30e`.
The source and audit were read in full. Keep its ACTUAL CPB folded
law, exact original W_j, original row k in [lambda,Lambda], and
actual folded row q in [ell,u], where

    ell=lambda/2,  u=Lambda+lambda/2,
    |T W_j+L_k W_j|<=h_j,
    e_j=h_j+O(alpha^2)>=h_j.

The error is the inherited nonnegative one in RHI. The full true
exit and all original receivers are unchanged. In particular RHI6
is not an inequality for every arbitrary row in the displayed interval.

The precursor SAC28,
`research/2026-11-17-evening-continuation/notes/material_bounded_hinge_strict_absolute_curvature_drift.md`,
blob `0a22dbb8a01d3f61706da22733dc219b4af7ee5f`, with audit
`539e560a1b1e04893140762c71634ad041a85843`, already proves strict
absolute-curvature drift for BOUNDED barrier-corrected hinges. It also
explicitly records the odd tanh calibration. We extend its source
principle to RHI's expanded RAW hinges; the odd obstruction is not
claimed as a new idea.

Write

    l_a(W)=(a-W)_+ +(W-a-(1-delta))_+,
    a in [-eta,delta+eta],  delta+eta<1/4,
    A_f=int |delta_w^2 f|nu(dw).

Assume precisely RHI5, which leaves the tail inequality

    (T+L_q)l_a(W_j)
       >=(lambda/4)A_W+(lambda/8)int R_fold,w nu(dw)-e_j.
                                                               (RAH1)

Here R_fold,w>=0 is its original paired concave-fold remainder.

## 2. A simultaneous reserve for the raw hinge's own curvature

At a differentiable tail sender, s=l_a'(W) is either -1 or 1. The
full convex paired remainder of l_a is

    R_l,w=delta_w^2 l_a(W)-s delta_w^2 W>=0.

Thus

    A_(l_a)<=A_W+int R_l,w nu(dw).                  (RAH2)

The exact convex jump formula and the original equation give the
independent lower bound

    (T+L_q)l_a(W)
       =s(T+L_q)W+(1/2)int q R_l,w nu(dw)
       >=-D A_W-e_j+(lambda/4)int R_l,w nu(dw),
    D=(Lambda+u)/2.                                 (RAH3)

Indeed |TW|<=h_j+(Lambda/2)A_W and |L_qW|<=(u/2)A_W. Every mark
in (RAH3) is an original receiver; no first-difference integral was
estimated absolutely near zero.

Mix (RAH1) with weight 1-zeta and (RAH3) with weight zeta, where

    zeta=lambda/[8(D+lambda/4)],
    c_h=zeta lambda/4.

Then the coefficient of A_W is lambda/8, the coefficient of R_l is
c_h, and that of R_fold is at least lambda/16. Since c_h<=lambda/16,
(RAH2) yields at a tail sender

    (T+L_q)l_a(W)
       >=c_h A_(l_a)+(lambda/16)A_W
                    +(lambda/16)int R_fold,w nu(dw)-e_j.
                                                               (RAH4)

At a strict central sender l_a=0, all its receiving values are
nonnegative and its material derivative is zero. Therefore

    (T+L_q)l_a=(1/2)int q delta_w^2 l_a nu(dw)
                       >=(lambda/4)A_(l_a).         (RAH5)

At a kink use RHI's declared compact convex mollification, which is an
average of shifted decisions in a slightly larger admissible interval,
and then remove that smoothing at fixed classical stage and fixed
alpha. Nonnegative convex/Tanaka terms are retained. This establishes
the uniform actual-law source inequality

    (T+L_q)l_a(W_j)>=c_h A_(l_a)-e_j.                (RAH6)

In normalized units A=l_a/delta,

    (T+L_q)A>=c_h A_A-e_j/delta.                    (RAH7)

The constant c_h is structural and independent of a,delta,eta,alpha,j
within the stated RHI scope. Equation (RAH4) retains additional original
tail reserves. A new row q' with |q'-q|<=2c_h preserves the lower
inequality (T+L_q')A>=-e_j/delta algebraically, but its actual law must
still be constructed; no occupation measure is transferred by that fact.

If a stopped original-law experiment additionally has the already
proved near-bit first moment

    E|W_T-I|+E|W_0-I|<=E_native,

then the 1-Lipschitz property of l_a and optional sampling give

    c_h E int_0^T A_(l_a)dt<=E_native+E int_0^T e_j dt.
                                                               (RAH8)

For live populations with actual removals, the corresponding true
receiving secants remain those of RHI; (RAH8) is not a license to
discard them or to substitute an unrelated stopped field.

## 3. Full-mark odd calibration at one sender

Let d=1, fix r>0 and A0>0, and set

    A_r(v)=A0[1+tanh(v/r)].

At v=0, delta_w^2 A_r=0 for EVERY w. Thus A_(A_r)(0)=0, although
its odd first differences are nonzero. Let K be a fixed smooth bounded
positive velocity kernel with K'(y)>0 at one output y and sufficient
decay for the following integrals. For a constant even row q>0,

    Gamma_q(A_r,K_y)(0)
       =q A0 int_0^infinity tanh(w/r)
              [K(y-w)-K(y+w)]w^(-1-sigma)dw,
    K_y(v)=K(y-v).                                   (RAH9)

For sigma in (1,2), Taylor expansion near w=0 gives

    Gamma_q(A_r,K_y)(0)
       =-2q A0 K'(y)c_sigma r^(1-sigma)+O(1),
    c_sigma=int_0^infinity tanh(u)u^(-sigma)du in (0,infinity).
                                                               (RAH10)

The remainder is uniformly integrable because it is O(w^3) before
multiplication by w^(-1-sigma). The tail beyond a fixed small radius
is O(1). At sigma=1 the corresponding asymptotic is

    Gamma_q(A_r,K_y)(0)=-2q A0 K'(y)log(1/r)+O(1).    (RAH11)

For sigma<1 this limiting integral is finite, so no divergence at those
orders is claimed. Equations (RAH10)--(RAH11) exclude a uniform
same-sender lower bound for this cross term using only K A_A and a
fixed multiple of K A. They do not refute an occupation or receiving
estimate that uses other times or other original senders.

This calibration can be placed EXACTLY in a raw lower hinge. Take
a=delta/2, A0=1/4, and W_r(v)=a-delta A_r(v). Then
0<W_r<delta/2<1/2, l_a(W_r)/delta=A_r, and at v=0

    A_W=0,  R_fold,w=0,  A_(l_a)=0 for all paired marks.

With zero time derivative the even original equation holds at this
one sender. The profile is NOT asserted to solve the original equation
throughout a future phase strip; it is a pointwise/full-mark calibration.

## 4. The exact growing-power endpoint component

For a positive observation kernel K_y(z), a nonnegative live loss A(z),
an exponent Q>1, a physical even row q, and an endpoint birth row b,
the relevant pointwise jump/material component is

    J_Q=K_y T(A^Q)+L_q(A^Q K_y)-A^Q L_b K_y.         (RAH12)

It is essential that the first generator here is the FULL physical q.
It cannot simply be replaced by q-b: the extra live terms
K_y L_b(A^Q)+Gamma_b(A^Q,K_y) would remain.

For x>=0, r>0, exact minimization gives

    r x^Q-Q A^(Q-1)x+(Q-1)A^Q
         >=(Q-1)A^Q[1-r^(-1/(Q-1))].               (RAH13)

Thus, whenever the full integrals exist (or first on each symmetric
finite annulus),

    J_Q>=Q A^(Q-1)K_y(T+L_q)A
       -(Q-1)A^Q K_y
          [L_q(K_y^(-1/(Q-1)))/K_y^(-1/(Q-1))]
       -A^Q L_bK_y.                                 (RAH14)

RAH7 supplies a favorable c_h Q A^(Q-1)K_y A_A in the first term.
The endpoint term in the last line remains. This formula does not
delete convex power remainders and does not assume their integrated
interaction with the native fields has a particular sign.

## 5. A full pointwise power test for the polynomial causal kernel

Use the exact phase density K(x,v) of PEB32,
`native_polynomial_causal_endpoint_ratio_obstruction.md`, blob
`e1b7ff24eaedcc924cf856b889cb708346d59495`. Write n=2+sigma+a_tail>2.
Its direct density proof gives, for every fixed derivative order,

    |D^ell K(z)|<=C_ell(1+|z|)^(-n),
    L_bK(0,R)>=c R^(-(n-1))-C R^(-n).               (RAH15)

Fix Q>1 and r>0, and now use the DECREASING odd profile

    A(v)=A0[1-tanh(v/r)],
    K_R(v)=K(0,R-v).

Again A_A(0)=0 and every even L_q A(0)=0. For any fixed bounded even
physical q, its full power product satisfies

                       |L_q(A^Q K_R)(0)|<=C_(Q,r) R^(-n)
                                      for all large R.         (RAH16)

To verify it, on |w|<=1 the product's second derivative is bounded
by C_(Q,r)R^(-n), using (RAH15) and the fixed smooth loss. On the
outer marks w<=R/2, all output velocities R-w are at least R/2
unless w lies in a bounded small-mark interval already treated;
the kernel is O(R^(-n)), and the stable outer rate is finite.
On w>R/2 the loss satisfies A(w)^Q<=C_Q exp(-Q R/r), so boundedness
of K makes its whole incoming contribution exponentially small.
The outgoing outer term is also O(R^(-n)). This proves (RAH16)
with every original mark retained.

At a stationary sender with T A(0)=0, equations (RAH12), (RAH15)
and (RAH16) imply

    J_Q(0;(0,R))<=-c A0^Q R^(-(n-1))+C_(Q,r)R^(-n).
                                                               (RAH17)

Since K(0,R)>0 and K(0,R)<=C R^(-n), the ratio
J_Q/[A0^Q K(0,R)] tends to minus infinity at least linearly along
large R. Thus even for FIXED Q and a smooth bounded loss, the full
pointwise component (RAH12) cannot be bounded below by
-C A^Q K-c' A^(Q-1)K A_A with global finite constants. Its native
same-sender curvature reserve vanishes exactly in this example.

The same raw-hinge embedding as Section 3, with the sign of tanh
reversed, keeps every original receiving raw value below 1/2 and all
paired original/fold curvatures zero at the sender. Again this is not
a complete original PDE solution on a future strip or a sharp native
two-anchor example.

## 6. What this leaves open

RAH6--7 are usable positive source information for the actual RHI law.
RAH9--11 and RAH17 show why a pointwise absolute-curvature charge is
insufficient for the live cross/endpoint problem. They do not determine
the signed integral after optimizing the output decision, retaining
the auxiliary own-amplitude reserve, and integrating over physical
time and the actual population.

Indeed for a FIXED decision and a single sender, integration over all
outputs makes int L_bK=0; the corresponding integrated physical power
term is L_q(A^Q), which is nonnegative at the symmetric calibration
sender. Negative far-output components can be compensated elsewhere.
Any proposed closure must therefore retain that integrated decision
and native history structure, rather than use the excluded global
pointwise endpoint bound.
