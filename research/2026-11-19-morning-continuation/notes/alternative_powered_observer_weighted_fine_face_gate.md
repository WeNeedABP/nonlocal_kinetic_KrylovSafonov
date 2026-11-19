# The alpha diagonal and its inverse-weighted fine-face gate

Date: 2026-11-19 UTC. Author: `/root/alternative`.
Identifier: **WFG32**, version 1.
Status: exact parameter and product-rule companion to CPO32; not a native
signed-current inequality or a target obstruction. Independent audit requested.

## 1. Exact inputs and normalization

The receiving agent's APD32, `receiving_powered_observer_native_parameter_ledger.md`,
blob `fe8cf2d85e8acaa931b141b9eaeef4f750bddfe9`, already proves the additive
schedule, product obstruction and weighted-risk identity used below. This
note records the further inverse-weighted geometric-face obstruction and
states the hypotheses common to those tests in one normalization.

Use HAT32, blob `f2d483239ee24e3190f64f56c58f0141c39221b7`, at a fixed coarse
age H>0, with

    a(h)=a_H (h/H)^epsilon,    0<h<=H,    0<a_H<=a_*<lambda,
    0<epsilon<=m,             h_f=H exp(-C/alpha).       (WFG1)

Here alpha decreases to zero, and epsilon, a_H and h_f may depend on alpha.
The constants H,m,a_* and kappa>1 do not. A native geometric face of the
form `(h_f/H)^(c_0 alpha)`, for fixed c_0>0, tends to zero exactly when
C tends to infinity. Write

    R=epsilon/alpha,    A=log(1/alpha),
    a_f=a(h_f)=a_H exp(-R C),    L=kappa^(1/epsilon).    (WFG2)

The physical payment condition in (WFG1) is retained throughout. CPO32,
`alternative_positive_transport_order_classification.md`, blob
`b9ad9bbab59ea8975b871e7d8005a2a24c18ca71`, applies separately to each fixed
experiment. Letting its horizon ratio L depend on alpha does not contradict
its fixed-ratio classification.

## 2. Additive native costs really are compatible

Fix 0<theta<1 and 0<c<1, keep a_H fixed, and choose

    C=A^theta,    epsilon=c alpha A/C,    R=c A/C.      (WFG3)

For sufficiently small alpha, epsilon<=m. Direct substitution gives

    (h_f/H)^(c_0 alpha)=exp(-c_0 C) ->0,
    a_f=a_H alpha^c,
    alpha/a_f=a_H^(-1)alpha^(1-c) ->0,
    alpha/epsilon=1/R=C/(c A) ->0,
    alpha log L=(log kappa)/R ->0.                     (WFG4)

Any fixed number N of horizon dilations still has a fine geometric face:
`alpha log(L^N h_f/H)=-C+N(log kappa)/R` tends to minus infinity.
Thus an estimate whose only losses are the ADDITIVE terms in (WFG4) is
not ruled out by observer narrowing. APD32 also verifies the complete
kinetic-gauge moment, including its spatial part; no velocity-only fine
width is substituted here. Powers of the inverse HTK32 natural scale
are not among the costs in (WFG4).

## 3. Product and full logarithmic integration do not have that property

For every epsilon>0, put x=epsilon C/alpha. Then exactly

    alpha/(epsilon a_f)=(C/a_H) exp(x)/x
                         >= e C/a_H >= e C/a_*.      (WFG5)

The inequality uses the minimum of exp(x)/x at x=1. Therefore this
PRODUCT diverges whenever the geometric fine requirement C->infinity
holds, independently of how epsilon is chosen. It is not merely a
failure of the particular schedule (WFG3).

Similarly, monotonicity of a yields

    alpha int_(h_f)^H dh/[h a(h)]
        >= (alpha/a_H)log(H/h_f)=C/a_H >= C/a_*.       (WFG6)

For the power family the exact value is
`alpha (exp(x)-1)/(epsilon a_H)`. Even the unweighted source integral
`alpha int dh/h=C` diverges. A finite-difference telescope cannot be
replaced by any of these full positive logarithmic integrals without
an additional resource.

## 4. An unprefactored inverse-weighted geometric fine face

Assume now the full additive regime

    C->infinity,    alpha/epsilon->0,    alpha/a_f->0. (WFG7)

The second condition says R->infinity. The third and a_H<=a_* imply

    R C <= A+O(1),

for all sufficiently small alpha. In particular C=o(A), R=o(A), and
log R=o(A). For every fixed c_0>0,

    (h_f/H)^(c_0 alpha)/a_f
       =a_H^(-1) exp[(R-c_0)C] ->infinity,            (WFG8)

and also

    (h_f/H)^(c_0 alpha)/epsilon
       =exp[A-log R-c_0 C] ->infinity.               (WFG9)

Thus the geometric fine face itself can vanish while division of that
same face by a_f OR epsilon necessarily destroys its vanishing in the
regime (WFG7). Division by their product is worse. This test concerns
an UNPREFACTORED face with only the specified geometric decay. A face
carrying an additional small native factor, or a strictly stronger
decoder estimate, is a different expression and is not excluded.

## 5. Weighting the risk introduces its own current

For the true posterior risk R_0(t,h) from NBC32,
`native_brier_current_and_source_absorption.md`, blob
`7715d914075df2823ed03ce922c273fa4f9610ba`, write D=partial_t-partial_h.
The differentiation here concerns a deterministic age weight, not a
new phase law or a time-dependent coefficient feature. Exactly,

    D[a(h)R_0(t,h)]=a(h)D R_0(t,h)-a'(h)R_0(t,h).   (WFG10)

Equivalently along h=T-t the ordinary derivative has that same second
term. If the unweighted risk identity has positive dissipation, signed
covariance current and native source on its right, all of them are
multiplied by a(h), and the extra term in (WFG10) remains. For a binary
label, 0<=R_0<=1/4, so its absolute integrated size is bounded by
`[a(H)-a(h_f)]/4`; it is generally of that order, without an alpha
factor. A lower bound for D[a R_0] therefore has a genuine negative
debit. It cannot be discarded because the weighted fine face vanishes.

The attractive weighted source cost

    alpha int_(h_f)^H a(h)dh/h
       =alpha[a_H-a_f]/epsilon

does tend to zero under (WFG3). Formula (WFG10) is the exact extra
obligation that accompanies this gain. It may be paid or canceled by
another justified identity; no such payment is supplied here.

## 6. Consequence for the next native-current test

The powered observer remains a viable candidate only if the complete
actual-history rectangle has favorable boundary rates and retains a
finite-difference or signed mechanism that avoids the losses in
(WFG5)--(WFG6), the specific faces (WFG8)--(WFG9), and any unpaid
weight current (WFG10). The additive diagonal (WFG3) is available if
those sharper obligations are met. None of these algebraic gates is
a counterexample to the unrestricted regularity target.
