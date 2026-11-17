# A nonlinear coefficient-split potential and its exact Fisher leakage

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **LCP28**, version 1.
Status: exact auxiliary Gaussian concavity and heat-current calibration;
independent audit requested. The remaining contrast gate is explicit.

## 1. Same-prior positive coefficient splitting

Let P_i be the two positive Gaussian-observed color densities, and
N_i the observation of a FIXED latent coefficient A on the same color
prior, with |A|<=M_0. At the fixed physical time and physical mark
under consideration put A_i=N_i/P_i. No physical time or base-state
derivative of the measurable coefficient is assumed.

For 0<p<=1/2, write

    a=1-2p, P=P_0+P_1, R=P^a P_0^p P_1^p.

Choose M_*>M_0, rho=M_0/M_*<1, and define

    Q_(i,+)=P_i+N_i/M_*, Q_(i,-)=P_i-N_i/M_*,
    F=P^a product_(i=0,1; sign=+,-) Q_(i,sign)^(p/2)
      =R product_i[1-(A_i/M_*)^2]^(p/2).               (LCP1)

Every Q is a positive linear observed array built from the original
same prior. The weights a,p/2,p/2,p/2,p/2 sum to one, so their
geometric mean is jointly concave. This proves joint concavity of F
in the complete variables (P_0,P_1,N_0,N_1) on the original convex
coefficient domain. It is not merely concavity in the numerators.

The pointwise correction Delta=R-F obeys

    0<=Delta<=[1-(1-rho^2)^p]R
               <=-p log(1-rho^2)R.                    (LCP2)

In particular Delta<=2p rho^2 R if rho^2<=1/2. A small correction
is real, but its size alone does not establish an absorption.

## 2. Exact Gaussian heat-current decomposition

Use any fixed constant observation direction, or a fixed family D of
such directions with Euclidean score norm. Write

    g_*=D log P, g_i=D log P_i,
    c_i=A_i/M_*,
    b_i=c_i D c_i/(1-c_i^2),
    e_i=|D c_i|^2/(1-c_i^2)^2.

The two split scores in color i are

    D log Q_(i,+)=g_i+D c_i/(1+c_i),
    D log Q_(i,-)=g_i-D c_i/(1-c_i).

Their equal-weight mean is g_i-b_i and their within-pair variance is
e_i. Let Var_alpha denote the weighted variance of three vectors with
weights (a,p,p). The exact common Gaussian heat currents are

    V_R=integral R Var_alpha(g_*,g_0,g_1),
    V_F=integral F[Var_alpha(g_*,g_0-b_0,g_1-b_1)
                                      +p(e_0+e_1)].     (LCP3)

These identities follow either by differentiating the positive
geometric means and integrating by parts, or directly from the
conditional variance decomposition of their five scores. The same
Gaussian parameter differentiates every original array; the
coefficient itself is held fixed at this auxiliary differentiation.

For 0<eta<1, the elementary quadratic inequality for centered vectors
gives

    Var_alpha(g_*,g_0-b_0,g_1-b_1)
      >=(1-eta)Var_alpha(g_*,g_0,g_1)
          -(eta^(-1)-1)p(|b_0|^2+|b_1|^2).

Since |b_i|^2=c_i^2 e_i<=rho^2 e_i, if rho^2<=eta/2 then

    V_F>=integral F[(1-eta)Var_alpha(g_*,g_0,g_1)
                                             +(p/2)(e_0+e_1)].

For eta<=1/2, LCP2 and the lower ratio F/R>=(1-rho^2)^p imply
the convenient quantitative form

    V_F-V_R>=-2eta V_R
        +[p/(4M_*^2)]integral R(|D A_0|^2+|D A_1|^2). (LCP4)

Thus a coefficient-gradient reserve is indeed present in the auxiliary
current of a correction of size O(p)R.

## 3. The normalization does not remove the contrast leakage

Suppose a physical error to be paid has the form

    c_A p integral R(|D A_0|^2+|D A_1|^2),

with its actual structural coefficient c_A. Multiplying LCP4 by
K=4c_A M_*^2 pays this term, but also consumes

    8c_A eta M_*^2 V_R.                                (LCP5)

The small-correction condition rho^2<=eta/2 requires
eta M_*^2>=2M_0^2. Taking the least convenient eta gives a Fisher
loss of order c_A M_0^2, independent of how large M_* is chosen.
At the same time the multiplied potential satisfies

    K integral Delta <=8c_A p M_0^2 integral R.         (LCP6)

Consequently increasing M_* does not give a free arbitrarily small
Fisher loss. The potential has an O(p) boundary size, but its actual
gradient payment retains a contrast-dependent coercivity gate.
One still needs enough positive physical Fisher, a genuine small-leg
comparison, or another exact current alignment to absorb LCP5.

This is consistent with RQC28. Its sharp statement concerns a linear
quadratic correction with separate color denominators. Differences of
normalized corrections, including the nonlinear split here, can be
small even when the full concave functional is of order R. What
matters for a proof is the leakage after its gradient reserve has
been multiplied by the coefficient needed in the physical equation.

## 4. Scope and next use point

LCP1--6 are an exact same-prior auxiliary result. They do not authorize
a physical derivative of a merely measurable coefficient, replace an
original mark, or convert a parameter divergence into a common scalar
flow. For a nonlocal coefficient family, its actual mark indexing and
all auxiliary parameter faces remain compulsory. A finite-rank
approximation would also have to retain its original-law signed
residual and its true coefficient-size budget.

The useful next test is to insert LCP4 into one fully specified signed
physical/Gaussian parameter ledger and retain LCP5 with its actual
constant. The present note does not assert that this gate closes.

The positive splitting and score calculation were derived here.
Root pointed out the need to track the normalization-independent
Fisher leakage before treating a small potential as an absorption.
Relevant current sources are GFC28, DFG28 and RQC28 in this window.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
