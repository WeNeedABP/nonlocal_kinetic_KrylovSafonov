# A deterministic kinetic Gaussian copy and its honest fractional reserve interface

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **DGR37**.
Status: proved Gaussian-kernel comparison and conditional copy payment;
independent audit requested. A pure decision reserve for the unregularized
joint hinge has NOT been proved, so no new target result is asserted.

## 1. Exact sources and a genuinely different observer

Read HCC37, `cdac4e0e23ff24d79836323b9d8d1a80bf60df68`, with audit
`652943deb2e74e2d1736b35bb0d978ae25e29c83`; HSL37,
`7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5`; ACD37,
`b5bca306e9c93890bfcfb041b2de0dd6b20ba282`, with audit
`9b67e847d16224451470bd4d8d4038308ffed0e1`; and CPC37,
`root_capped_copy_pointwise_score_clock.md`, exact
`8ca4704a3cc448a36695251a4299af281a84eb4e`.
The full SLO35 source and matching audit are recorded in HCC/HSL.

The root suggested a faster Gaussian observation age. This note fixes
the kinetic Gramian shape explicitly, so that its covariance derivative
acts ONLY in the true current velocity-jump direction. It is a new
deterministic observation rule, not a pathwise modification of RTO.
Any optimizing actual law must be constructed for this rule from the
start. On a fixed positive-age band, HSL's proof applies directly to
the resulting positive continuous Gaussian family; there is no random
observer average or Poisson time-change to pass.

## 2. The Gramian shape removes a spurious spatial derivative

Fix T, tau=T-t, r>0 and c>0. Use the fixed terminal free chart
z=(X_t+(T-t)V_t,V_t), whose current physical mark map is

    L_t w=(tau w,w).

Define

    Gamma_tau=c int_0^tau s^(2r-1)
                               (sI_d,I_d)^T(sI_d,I_d)ds
      =c [[tau^(2r+2)/(2r+2), tau^(2r+1)/(2r+1)],
           [tau^(2r+1)/(2r+1), tau^(2r)/(2r)]] tensor I_d. (G1)

Its determinant is positive for every tau>0. The exact derivative is

    partial_tau Gamma_tau=c tau^(2r-1)L_t L_t^T.        (G2)

Thus observer removal is a local Gaussian heat current in the SAME
direction as the current physical velocity generator. A generic
matrix scaled by diag(tau^(r+1),tau^r) need not have G2; differentiating
such a matrix could introduce unpaid spatial and mixed directions.

The directional inverse covariance is explicit:

    L_t^T Gamma_tau^(-1)L_t=kappa_tau^2 I_d,
    kappa_tau^2=(4r+2)/(c tau^(2r)).                    (G3)

For example, after removing the factors c and tau, the two-by-two
matrix has entries 1/(2r+2),1/(2r+1),1/(2r). Its determinant is
1/[(2r)(2r+2)(2r+1)^2], and the quadratic form of its inverse at
(1,1) is 4r+2. This proves G3 without an asymptotic comparison.

## 3. A pointwise Gaussian comparison with an arbitrary small coefficient

Let K be ANY centered positive Gaussian with
L^T Gamma^(-1)L=kappa^2 I_d. Write

    Delta_L K=sum_(j=1)^d D_(L e_j)^2 K,
    xi=kappa^(-1)L^T Gamma^(-1)e, rho=|xi|.

The Gaussian ratio gives

    Delta_L K/K=kappa^2(rho^2-d).                      (G4)

Use the full unit-row stable generator L_1 in the physical mark
space. Its positive Gaussian-variance representation, with matching
normalization, has the exact ratio

    L_1 K/K=c_(d,sigma) kappa^sigma I(rho),
    I(rho)=int_0^infinity
       [(1+u)^(-d/2)exp(rho^2 u/(2(1+u)))-1]
                                             u^(-1-sigma/2)du. (G5)

As verified in CPC, the integral of the negative part is uniformly
bounded in rho. Restricting its positive part to u in [1,2] gives

    I(rho)>=c_1 exp(rho^2/4)-C_1.                     (G6)

Also I is bounded on each bounded rho interval; this follows from
the bound C_R min(u,1) for the numerator in G5. Consequently, for
EVERY eta_0>0 there is a finite C_(eta_0,d,sigma) such that

    (1/2)(rho^2-d)
                         <=eta_0 c_(d,sigma) I(rho)+C_(eta_0,d,sigma).

Indeed G6 dominates the quadratic beyond a sufficiently large fixed
rho threshold, and a constant covers its compact complement. Multiplying
by kappa^2 K proves the full pointwise comparison

    (1/2)Delta_L K
       <=eta_0 kappa^(2-sigma)L_1 K+C_(eta_0,d,sigma)kappa^2 K. (G7)

All stable small and large marks in G5 remain. The freely chosen
small coefficient eta_0 is paid for by a larger finite remainder
constant; it does not change the observation or physical law.

## 4. The comparison on the actual old hinge experiment

Fix the actual prior and height fields at a positive age, and use
its unique old hinge decision theta(y). Let phi be HCC's nonnegative
hinge loss and F=int mu K phi. Define

    I_Gamma=(1/2)int mu(dz)int (Delta_L K)(y-z)phi(z,y)dy,
    P_theta=int mu(dz)int (L_1 K)(y-z)phi(z,y)dy.        (G8)

The Gaussian heat energy is nonnegative and has the exact form

    I_Gamma=int M(y)|D_L theta(y)|^2dy,
    M=int K[1_(p_0>0)+1_(p_1>0)]dmu.                  (G9)

To check G9, differentiate the old Euler equation weakly in each
output direction L e_j. It gives
int(D_L K)phi_theta dmu=-2M D_L theta. Integration by parts yields
G9. The decision is locally Lipschitz by positive-band strict
monotonicity; Gaussian own-noise bounds justify cutoffs exactly as
in ACD. No second derivative is assigned at a hinge threshold.

Similarly, the full P_theta in G8 equals HCC's nonnegative frozen-
SENDER-height decision Bregman current. Output translation and the
old Euler equation establish this first on finite annuli; the positive
Bregman limit agrees with the integrated Gaussian stable derivative.
Thus G7 can be multiplied by the actual nonnegative loss and integrated:

    0<=I_Gamma
       <=eta_0 kappa^(2-sigma)P_theta+C_(eta_0,d,sigma)kappa^2 F. (G10)

This is the claimed honest Fisher/fractional interface. The remainder
is risk scale. The inequality does not replace P_theta by the actual
joint height/decision Bregman floor, which is a different quantity.

## 5. The complete deterministic covariance derivative

By G2 and the old-decision envelope, the actual Gaussian-removal
term of this deterministic observer is exactly

    Copy_det=-c tau^(2r-1) I_(Gamma_tau).               (G11)

There is no separate finite-jump adaptation to add to G11. It is
already the derivative of the minimizing value. The complete physical
part remains HCC's S_q+B_q+W_q, now for the law constructed using
the deterministic rule G1.

Equations G3 and G10 prove

    -Copy_det
       <=eta_0 c^(sigma/2)(4r+2)^(1-sigma/2)
                           tau^(r sigma-1) P_theta
                    +C_(eta_0,d,sigma)(4r+2) F/tau.    (G12)

Every coefficient and age power is explicit. In particular the risk
remainder has the ordinary relative clock F/tau, not F log(1/F)/tau.

Suppose, as an ADDITIONAL UNPROVED premise for the chosen functional,
that a genuine completed physical estimate retains kappa_0 P_theta
with some fixed kappa_0>0, after its other terms are accounted for.
If r>=1/sigma and 0<tau<=T, choose eta_0 so that

    eta_0 c^(sigma/2)(4r+2)^(1-sigma/2)
                                      T^(r sigma-1)<=kappa_0/2.

Then G12 spends at most half that reserve throughout the entire
strip and leaves only C F/tau. The observation scale c can remain
fixed; it need not be sent to zero with H or with a regularization.
When r>1/sigma the reserve coefficient also tends to zero at the
fine face. The case r=1/sigma is allowed by the arbitrary eta_0
comparison itself.

## 6. Endpoint and actual-law bookkeeping

On any fixed positive-age band, G1 is a continuous positive Gaussian
family with finite upper and positive lower eigenvalue bounds. HSL's
bounded test, positive actual feature masses, output regularization,
raw value-gap passage and genuine-law identification therefore apply
to this NEW deterministic observer. Its actual prior is not imported
from an optimizer for RTO or another terminal objective.

At a fixed coarse age the Gaussian is positive, so the usual two-
cohort coarse gap is positive. HPE's height comparison supplies a
positive hinge entrance for sufficiently large structural L. Constants
can depend on r,c,T, which are fixed before the later native stages.

For a low-height opposite hinge pair, NCF gives a fixed kinetic
separation r_L=exp[-(2L+C_*)/b_*]. The deterministic Gaussian has
velocity width of order tau^r and spatial width of order tau^(r+1)
in the current physical chart as well; the shear changes only fixed
shape constants. One slot must therefore have an own Gaussian
deviation exceeding a fixed L-dependent threshold divided by tau^r.
HPE's exact pair marginals and Gaussian tails give, at sufficiently
small tau for fixed L,

    0<F(t)<=C_L exp[-c_L tau^(-2r)].                   (G13)

One can use separately the alternatives |Delta v|>=c r_L and
|Delta x|>=c r_L^(1+sigma); the spatial tail is faster. This is
derived directly for G1, not borrowed from the capped Poisson
observer's different fine exponent or covariance moments.

## 7. What has and has not been supplied

The deterministic kinetic Gramian gives an exact vertical Gaussian
copy, and G10 pays it by a SMALL multiple of the full passive stable
decision energy plus an honest risk clock. These statements remove
one possible copy-interface issue from a conditional faster-age route.

For the unregularized hinge, HCC H18 shows why joint convexity alone
does NOT supply the premise kappa_0 P_theta. Its joint Hessian has a
cancellation direction involving the height increment. The complete
source-dependent repair also remains, with its signed p c term.
Neither premise is supplied by G7 or by changing the observation age.

The optional epsilon theta^2 loss in HCC does have a scalar pure
decision reserve, but its positive loss and its signed, baseline-
subtracted functional differ. In that variant the remainder in G12
uses the positive loss value. It must not be relabeled as the signed
functional without retaining its baseline. No closure of that variant
or new Holder sector is inferred here.
