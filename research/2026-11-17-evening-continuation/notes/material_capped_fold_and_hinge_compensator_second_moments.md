# Small second moments of capped-fold and raw-hinge compensators

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **CHM28**, version 1.
Status: complete proposed native moment lemmas and fixed-decision
resolvent consequences; independent audit requested. No current closure.

The capped fold improves the increasing native compensator's second
moment from O(alpha) to O(alpha g+alpha^2). Each fixed expanded raw
hinge has the same improvement for its positive-birth compensator.
The true box receiver is included throughout. These facts do not make
a moving decision an Ito field and do not remove the padded derivative
factor in the optimized current.

## 1. Exact native law, barrier and stopping convention

Use the CPB common folded law on [0,H], stopped only at its true box
exit tau_j. The actual raw process is

    W_t=W_j(t wedge tau_j,Z_(t wedge tau_j)).

The original bit I is unchanged. All predictable pre-alive indicators
include the triggering jump: 1_(t<=tau_j). The ordinary dt version may
be written 1_(t<tau_j).

Let H_j=min(W_j,1-W_j), and let Bbar_j be DFB28 v2's deterministic
timed barrier. Its full receiving value satisfies

    H_j+Bbar_j>=alpha,
    (T+L_q)Bbar_j<=0 before tau_j,
    E sup_(t<=H) Bbar_j(t wedge tau_j,Z_(t wedge tau_j))^2
                                  <=C_H alpha^2+o_j(1). (CHM1)

The last estimate follows from DFB's ancient-barrier second moment,
the deterministic O_H(alpha) time term, and the true-cutoff bound
M_j^2 P(sup|Z|>=R_j)<=C M_j^2 R_j^(-beta)=o_j(1).
The range exponent obeys 2alpha<beta. No true overshoot is clipped.

Set e_j(t)=h_j+eta_alpha(t)>=0, where eta_alpha=O_H(alpha^2), and
E_j(t)=int_0^(t wedge tau_j)e_j(s)ds. The classical residual h_j and
all other j errors tend to zero at FIXED alpha and other parameters.

The inherited raw martingale, its drift variation and maximal overshoot
also imply the near-bit estimate at EVERY bounded stopping time theta
before the fixed terminal cap:

    E|W_theta-I|<=C_H alpha+o_j(1).                    (CHM2)

Indeed write the raw signed own error as its initial value plus a
martingale and a drift of expected variation O(alpha). Its negative
part is bounded by the maximal raw overshoot O_*. Taking expectations
and using |Y|<=Y+2Y^- proves CHM2. This optional-stopping formulation,
rather than merely a deterministic-time bound, justifies all localizations
below.

## 2. Capped fold: a positive supermartingale with a small ceiling

Choose 0<g<1/2 and define along the true stopped path

    Z_t=min(H_j(t wedge tau_j,Z_(t wedge tau_j)),g)
                               +Bbar_j(t wedge tau_j,Z_(t wedge tau_j)).

BLC28 gives

    alpha<=Z_t<=g+Bbar_(j,t),
    E Z_theta<=C_H alpha+o_j(1)                        (CHM3)

for every bounded stopping time theta, and a local decomposition

    Z_t=Z_0+M_t^Z-A_t+E_j(t),                         (CHM4)

where A is increasing. Its native domination includes

    dA_t>=(lambda/4)1_(t<=tau_j)1_(H_j<g)
                    [A_W+int R_w nu]dt,               (CHM5)

as well as the nonnegative concave-cap remainder and the favorable
barrier drift. At the cap itself use the exact concave/Tanaka convention.
For a strict pre-cap sender h<g, the additional one-sided cap remainder
on a receiving h' is (h'-g)_+; it is not discarded.

Since Z>=0, expectation of CHM4 at bounded localizations gives

    E A_H<=E Z_0+E E_j(H)<=C_H alpha+o_j(1).            (CHM6)

Now apply integration by parts to A Z. In the continuous compensator
version supplied by the native jump/Tanaka formula,

    (1/2)E A_H^2
       <=E int_0^H Z_t dA_t+E int_0^H A_t dE_j(t)
       <=g E A_H+E[A_H Bbar_*]+E[A_H E_j(H)].          (CHM7)

The terminal term E[A_H Z_H] is nonnegative and was discarded in the
favorable direction. If one first works with a predictable increasing
compensator with jumps, its additional squared-jump term has the same
favorable sign after the predictable martingale products are averaged.
Thus continuity is not an extra limiting assumption.

Cauchy--Schwarz absorbs E[A_H Bbar_*] into a fixed fraction of E A_H^2
plus C E Bbar_*^2. The total deterministic upper bound on E_j(H) is
O_H(alpha^2)+H h_j. Combining with CHM1 and CHM6 yields

    E A_H^2<=C_H(alpha g+alpha^2)+o_j(1).              (CHM8)

All estimates are first proved at bounded localizations. Their uniform
first and second moments permit the true stopped limit; one does not
assume an L2 martingale or compensator before establishing these bounds.

For the endpoint curvature clock

    K_end=int_0^(H wedge tau_j)1_(H_j<g)
                              [A_W+int R_w nu]dt

the same first and second moment bounds follow from CHM5. In particular,
when g is a fixed multiple of delta~alpha log L, L=log(1/alpha),

    E K_end^2<=C_H alpha^2 log L+o_j(1).               (CHM9)

This is an endpoint-supported estimate. It does not assert that the
raw W drift in the middle region has this improved second moment.

The positive cap itself has

    sup_theta E Z_theta^2<=C_H(alpha g+alpha^2)+o_j(1), (CHM10)

since Z<=g+Bbar implies Z^2<=2g Z+Bbar^2 after absorbing Bbar Z.

## 3. Every fixed raw hinge has a small positive-birth compensator

Use RHI28's decisions a in [-eta,delta+eta], d_*=delta+eta<1/4,
and l_a(w)=(a-w)_++(w-a-1+delta)_+. Assume RHI's structural smallness
condition, so the SAME fold row gives b l_a>=-e_j uniformly in a.

For a FIXED a, the true stopped hinge therefore has

    l_a(W_t)=l_a(W_0)+M_t^a+C_t^a-E_j(t),              (CHM11)

with C^a increasing. Uniformly in a,

    0<=l_a(W_t)<=d_*+O_*,
    |l_a(W_t)-l_a(I)|<=|W_t-I|.                       (CHM12)

Because l_a(I) is immutable, CHM2 and the expectation of CHM11 give

    E C_H^a<=C_H alpha+o_j(1).                        (CHM13)

This uses the difference from the correct original-bit loss. Replacing
it by the absolute initial loss O(d_*) would lose the required gain.

For the increasing compensator in CHM11, integration by parts has the
opposite orientation from CHM7 but the same useful bound:

    (1/2)E(C_H^a)^2
       <=E[C_H^a l_a(W_H)]+E[C_H^a E_j(H)]
       <=d_* E C_H^a+E[C_H^a O_*]+E[C_H^a E_j(H)].     (CHM14)

Here the omitted term int l_a(W_t)dC_t^a is nonnegative. The actual
maximal raw overshoot has E O_*^2<=C_H alpha^2+o_j(1). Absorbing its
product proves

    sup_a E(C_H^a)^2<=C_H(alpha d_*+alpha^2)+o_j(1).   (CHM15)

The same bound applies to the total variation of the full finite
variation term C^a-E_j. No time-dependent decision is being inserted
in CHM11.

There is also the uniform centered label moment

    sup_(a,theta) E|l_a(W_theta)-l_a(I)|^2
                         <=C_H(alpha d_*+alpha^2)+o_j(1). (CHM16)

To see it, split W into clip(W) and its raw overshoot. On [0,1] the
loss range is [0,d_*] and it is 1-Lipschitz, so the squared difference
from the bit loss is at most d_*|clip(W)-I|. The raw correction is
bounded by O_*. Apply CHM2 and the second overshoot moment.

## 4. A stronger fixed-hinge future-buffer response

Apply POR28's exact identity to Y_t=l_a(W_t), subtracting the immutable
initial variable l_a(I) in its endpoint count pairing. For a fixed
structural future buffer h and c=ell nu(A_r)h>=1, ordinary
Cauchy--Schwarz, CHM15--16 and the maximal count bound give

    |S_r(score;l_a)|
       <=C_H sqrt(alpha d_*+alpha^2)/sqrt(c)+o_j(1).  (CHM17)

The number of length-h blocks is fixed here, so the L2 maximal count
cost is C_H sqrt(c). The future drift is the ACTUAL hinge compensator
C^a-E_j from CHM11, not a pointwise curvature density assumed to be L2.
No Bennett log(1/alpha) is needed. All genuine subsequent jumps remain.

Choose the score to be the sign of the odd difference of this FIXED
hinge at the source, with the predictable pre-alive indicator. Then

    int_0^T E 1_(s<tau_j) int
       |l_a(W(s,X_s,V_s+w))-l_a(W(s,X_s,V_s-w))|pi_r(dw)ds
          <=C_H sqrt(alpha d_*+alpha^2)r^(sigma/2)+o_j(1). (CHM18)

The corresponding true-source score estimate holds for the positive
cap Z using CHM8 and CHM10, with alpha d_* replaced by alpha g.
The stopped error term is retained in variation. No zero-mean assertion
is made for its random pre-alive coefficient.

UHB28's exact two-extreme-loss identity bounds every intermediate
decision's absolute first difference by the sum of the two fixed
extreme differences. Applying that identity to W(v+w),W(v-w) transfers
CHM18 uniformly to an output-selected decision without differentiating
the optimizer and without summing a decision grid.

## 5. Exact remaining current scope

The new bounds concern the actual native compensator and actual
time-integrated hinge differences. They do not by themselves remove
the factor beta=p rho^(1-p)(B+epsilon rho)^(p-1) in the sublinear
optimized risk. Using only beta<=p epsilon^(p-1) still gives an
insufficient source normalization at the proposed fine face. A signed
current, a once-retained native reserve, or an explicit clock-compatible
correction is still needed. No receiver is reset or replaced to obtain
any estimate above.

Sources read and used: CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`; DFB28 v2
`9c1127952e835436345db351fdbb8f8df5760c76`; BLC28 v1
`719feb83e363a7c1cfd8ea3d7a8793c931f2bb98`; RHI28 v1
`7b8cb6108da54d0dbe763823c233e2c02f381f58`; UHB28 v1
`052809bb28b70a95f4f37f0e74ced2d013d557e7`; POR28 v2
`3cf41c2f31e6ffb9922e5cbbe6b4eb8c113cf2b2`.

The capped-fold proposal is root's. The small-ceiling product estimates
and fixed-hinge compensator extension are reconstructed here. The
authorized deadline remains 2026-11-18 04:39:15 UTC.
