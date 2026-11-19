# A native alpha diagonal for powered observers: compatible and incompatible costs

Date: 2026-11-19 UTC. Author: /root/receiving.
Identifier: **APD32**, version 1.
Status: exact parameter ledger, not a signed-current estimate.
The actual native history inequality is still required.

## 1. A compatible additive-cost choice

Use HAT32 with fixed d,sigma,m,b,H and a fixed amplification kappa>1.
Its amplitude is a(h)=b h^epsilon. The shape constants in HTK32
depend on d,sigma,m and derivative order, not on epsilon, after the
stated deterministic scaling.

For native alpha decreasing to zero, put

    A=log(1/alpha),
    C=A^theta,                 0<theta<1,
    h_f=exp(-C/alpha),
    epsilon=c alpha A/C,       0<c<1,
    L=kappa^(1/epsilon).                              (APD1)

For all sufficiently small alpha, epsilon<=m, so this remains in
HAT32's positively paid class. Choose b once small enough that
b H^epsilon<lambda/2 on the declared physical age interval. Then

    h_f^alpha=exp(-C) ->0,
    a(h_f)=b alpha^c,
    alpha/a(h_f)=b^(-1)alpha^(1-c) ->0,
    alpha/epsilon=C/(c A) ->0,
    alpha log L=(log kappa) C/(c A) ->0.              (APD2)

Thus native terms of the ADDITIVE forms
alpha/a(h_f), alpha/epsilon, and alpha log L can all vanish while
the alpha-power fine scale vanishes. This does not prove that a
needed native estimate has only those forms.

For every fixed integer N,

    alpha log(L^N h_f)=-C+N alpha log L ->-infinity.   (APD3)

The bounded number of horizon dilations appearing in a fixed telescope
therefore still lies at a vanishing alpha-power scale. Constants that
grow exponentially with L, or a number of dilations depending on alpha,
are not covered by (APD3).

## 2. The true kinetic fine width

HAT's velocity scale is
rho_f=(b h_f^(1+epsilon))^(1/sigma), and its spatial scale is h_f rho_f.
For the kinetic phase gauge
d_k(x,v)=|v|+|x|^(1/(1+sigma)), the spatial contribution has scale

    (h_f rho_f)^(1/(1+sigma))
       =b^(1/[sigma(1+sigma)])
          h_f^[1/sigma+epsilon/(sigma(1+sigma))].     (APD4)

It generally dominates the velocity contribution at small h_f.
One should not replace the complete kinetic width by rho_f alone.

The fixed normalized stable-cone law has every positive moment below
sigma. For sufficiently small alpha, the alpha moment of its kinetic
gauge is therefore bounded by a constant times the two corresponding
scale powers. Equations (APD1)--(APD4) show

    E[d_k(observation at h_f)^alpha] ->0.             (APD5)

This is an independent-observer statement. Applying it to a native
field still needs its exact same-time modulus, original source tails,
and declared classical limiting order.

The inverse natural-scale HTK score factors remain much larger.
For example rho_f^(-1) contains exp(C/(sigma alpha)).
They are not paid merely by (APD2).

## 3. A multiplicative cost that cannot work at such a fine face

Suppose instead an estimate requires the PRODUCT cost
alpha/[epsilon a(h_f)]. More generally write
a(h)=a(H)(h/H)^epsilon and C=alpha log(H/h_f)>0.
With x=epsilon C/alpha,

    alpha/[epsilon a(h_f)]
       =[C/a(H)] exp(x)/x
       >=e C/a(H).                                  (APD6)

The inequality is the elementary minimum of exp(x)/x at x=1.
If the native fine requirement forces C to infinity and physical
payment bounds a(H)<=lambda, this product diverges for EVERY choice
of epsilon>0. It is not fixed by choosing epsilon as a function of alpha.

Similarly, for every nondecreasing amplitude with a(H)<=lambda,

    alpha int_(h_f)^H dh/[h a(h)]
       >=[alpha/a(H)]log(H/h_f)
       =C/a(H) >=C/lambda.                            (APD7)

Consequently an unweighted O(alpha) source integrated over the full
logarithmic age interval, or an inverse-amplitude weighted version,
is not made small by this diagonal. A true finite-difference telescope
must be retained if it is what avoids that integral.

## 4. An age weight has a real signed current

For the power amplitude, weighting a native O(alpha) source by a(h)
would give

    alpha int_(h_f)^H a(h) dh/h
       =alpha[a(H)-a(h_f)]/epsilon ->0                (APD8)

under (APD1). But if R(t,h) is the binary posterior risk from NBC32,
the exact differentiated functional obeys

    (partial_t-partial_h)[a(h)R(t,h)]
       =a(h)(partial_t-partial_h)R(t,h)-a'(h)R(t,h).   (APD9)

The last term has unfavorable sign in a lower bound for the risk
current. Its integrated magnitude can be of order
a(H)-a(h_f), since 0<=R<=1/4 for a binary label. It is not multiplied
by native alpha. A coarse mixed risk can therefore incur an order-one
weight debit even though the weighted fine face tends to zero.

Thus neither (APD8) nor the automatically small factor a(h_f) at a
fine face supplies a free contradiction. The current -a'R must be
paid, canceled by an exact identity, or retained as a boundary debit.

## 5. Exact use in the continuation

CPO32's fixed-ratio classification remains correct for every fixed
member of (APD1). The ratio L is allowed to diverge only after that
member's entire physical-time/observer experiment is fixed. This is
a permitted parameter order, not a counterexample to CPO32.

The present ledger separates two possibilities. If an actual native
estimate has only the additive costs in (APD2), the powered-observer
scale loss is compatible with a vanishing native fine error. If it
contains (APD6), (APD7), an unpaid natural score power, or the
uncanceled weight current (APD9), that conclusion does not follow.
No such actual history estimate is established here.
