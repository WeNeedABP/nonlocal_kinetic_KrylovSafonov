# Strict bounded-hinge curvature reserves in the actual short-step calibration

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **SHC28**, version 1.
Status: exact strengthening of NAC/NDS on their stated shrinking interval.
Independent audit requested. No fixed-macroscopic-strip counterexample.

## 1. Exact inputs and one unchanged law

Use the SAME fixed full Cauchy-baseline-plus-one-annulus law, fixed
compact original priors, and fixed positive product CAUCHY observer
from NAC28 v2. Write its upper and lower row bounds as Lambda_* and
lambda_*>0. Its bounded native Doob field F_h(t,x,v) lies in [0,1],
and (T+L_q)F_h=0 on 0<=t<=h. NDS28 v2 proves, globally,

    A_F:=int |delta_w^2 F_h|nu(dw)<=C_F(h-t),
    |T F_h|<=C_T(h-t).                              (SHC1)

The constants are fixed independently of h. NAC's original-bit
fidelity is O(h^2) throughout that interval, and its actual observed
original-color Shannon entropy falls by at least c h.

The row, priors, observer and original bit are not changed here.
The deterministic field and interval still depend on h.

## 2. An inside timed shift gives a strict favorable reserve

Fix 0<delta<1/2 independently of h. Choose C0>=lambda_* C_F/2
and put

    B_h(t)=C0(h-t)^2/2.

It is nonnegative, has initial size O(h^2), and
(T+L_q)B_h=-C0(h-t). To avoid corner ambiguity take a smooth convex
function psi_zeta with

    psi_zeta(r)=0 for r<=0,
    0<=psi_zeta(r)<=r_+,
    0<=psi_zeta'(r)<=1,
    |psi_zeta(r)-r_+|<=C zeta.

Such a function is obtained by integrating a smooth increasing
transition from 0 to 1 across [0,zeta]. Fix zeta=h^3, or any
positive zeta=o(h^2), for each declared h. Define

    a0=psi_zeta(delta-F_h-B_h),
    a1=psi_zeta(F_h-1-B_h+delta).                    (SHC2)

Then 0<=a_i<=delta and a0 a1=0 globally. The two raw arguments
sum to 2delta-1-2B_h<0, so disjointness includes every receiving
state. No box exit or hidden feature stop is introduced.

For either raw argument r_i and one paired mark write

    R_i(w)=delta_w^2 a_i
                   -psi_zeta'(r_i) delta_w^2 r_i>=0.

The exact full jump chain rule gives

    (T+L_q)a_i
      =psi_zeta'(r_i) C0(h-t)+(1/2)int q R_i nu.     (SHC3)

Also

    A_(a_i):=int |delta_w^2 a_i|nu
                  <=psi_zeta'(r_i) A_F+int R_i nu.  (SHC4)

Combining SHC1, SHC3 and SHC4 yields the global STRICT comparison

    (T+L_q)a_i >=(lambda_*/2) A_(a_i).               (SHC5)

At inactive senders psi'=0, all paired curvature is the nonnegative
convex remainder and the same bound holds. At active and transition
senders the deterministic shift pays the original paired curvature.
All stable marks, including jumps across both endpoint supports,
are retained in R_i. The coefficient in SHC5 is independent of h;
no bound on psi_zeta'' uniform in h is needed for this exact identity.

Furthermore

    |T a_i|<=C(h-t),                                (SHC6)

because the raw material derivatives are +/-T F_h+C0(h-t) and
0<=psi'<=1.

## 3. Actual amplified fidelity and all reserve budgets

Normalize u_i=a_i/delta. At every actual time,

    0<=u_i<=1,       u0 u1=0,       u0+u1<=1.

Conditional on I=i, the elementary hinge bound gives

    E[1-u_i(t)]
       <=delta^(-1) E[ |F_h(t,Z_t)-I|+B_h(t)+C zeta]
       <=C_delta h^2.                              (SHC7)

The submartingale property in SHC3 also propagates the corresponding
initial bound directly. Let J=1-u0^2-u1^2. The exact square chain rule
and nonnegative feature drift give

    E J(t)+E int_0^t [Gamma(u0)+Gamma(u1)]ds
                                      <=E J(0)<=C_delta h^2. (SHC8)

Optional sampling of each u_i, including under its original-bit
conditional law, gives expected increasing drift at most its initial
correct deficit. Summing the correct-color statements and using
SHC5 therefore gives

    E int_0^h A_(u_I)(t,Z_t)dt<=C_delta h^2.          (SHC9)

A corresponding bound for BOTH features under the full mixture
also follows: for the wrong feature, its initial value is O(h^2)
by disjointness and SHC7, and its terminal mean is O(h^2) by the
same bound. Thus its expected increasing drift is O(h^2) as well.
Consequently SHC9 holds with A_(u0)+A_(u1). SHC6 similarly bounds
the sum of absolute material transport integrals by C_delta h^2.

This package includes bounded disjoint features, true same-law
submartingale drift, the exact nonnegative square reservoir, small
native bracket, small absolute transport/paired curvature, and a
strict favorable drift controlling the latter. It still lives only
on the shrinking interval [0,h].

## 4. The actual weighted entropy still loses order h

Let P_i(t,y) be NAC's full ORIGINAL-color observed densities, with
prior masses 1/2. On the same full original mixture set

    Q_i(t,y)=E[u_i(t)^2 K_obs(y-Z_t)].

These are genuine live-feature densities, not reset bits or normalized
survivors. Since 0<=u_i<=1, disjointness and SHC7 imply

    sum_i ||Q_i(t)-P_i(t)||_(L1)<=C_delta h^2.        (SHC10)

Indeed on I=i, 1-u_i^2<=2(1-u_i), while on the opposite original
color u_i^2<=u_i<=1-u_(1-i). Positive convolution preserves the
resulting total-variation bound.

For nonnegative two-color arrays of total mass at most one, the
homogeneous Shannon functional

    H(U)=int [(U0+U1)log(U0+U1)-sum_i Ui log Ui]

has the following uniform modulus for L1 perturbation e in (0,1/2):

    |H(U)-H(V)|<=C e[1+log(1/e)].                    (SHC11)

One proof takes the coordinatewise common submeasure. The removed
masses have total at most e; the conditional binary entropy chain
rule pays at most the binary entropy of the common/remainder flag,
plus e log 2. The same argument permits subprobability mass by
adding a common cemetery atom. This bound is independent of output
dimension and of lower density floors.

By SHC10--11, the original-versus-feature entropy error at either
endpoint is O_delta(h^2 log(1/h))=o(h). NAC's exact full physical
entropy debit therefore yields, for all sufficiently small h,

    H(Q(0))-H(Q(h))>=c h/2.                         (SHC12)

The observer here remains NAC's fixed product Cauchy observer; no
Gaussian source theorem is being imported.

## 5. Exact implication and remaining room

SHC12 excludes a uniform SHORT-STEP estimate that would pay this
observed entropy debit linearly by the O(h^2) budgets in SHC7--9,
even if the proposed input includes the strict reserve SHC5. It
also excludes such a payment by the beta power for beta>1/2.

It does not exclude a square-root payment, an estimate using a
fixed-length future buffer, a scale-dependent Gaussian clock,
or a complete signed current with further original-PDE geometry.
The timed shift is small precisely because the interval length is
h. Rescaling it to a fixed interval also rescales the initial phase
separation and the observer; those fixed compact/coarse hypotheses
cannot be kept for free. Thus SHC is not a counterexample to the
original interior regularity target.

Sources: NAC28 v2 1b1a1746a39813d08532aafa169729289bdc69bb;
NDS28 v2 aa000806bb00d8f7be73fe735afcc5955486c05d, independently
audited at 43f5af925161faeeca8264db80dbe14408c1ff30.
The inside timed shift and full strict curvature comparison above
are derived here on the unchanged actual NAC law.

Fixed deadline: 2026-11-18 04:39:15 UTC.
