# Moment-weighted common-logit variation above order one

Date: 2026-11-18 UTC. Author: /root.
Identifier: HLV31, version 1.
Status: complete auxiliary estimate; independent audit requested.
Scope: one position and one velocity dimension, 1<sigma<2.
This controls the REGULAR population-generator part of a common
log-score test. It does not prove the spatial-history sign or
silently remove a physical boundary term.

## 1. Inputs and statement

Use the full stable kinetic observer K_r with fixed amplitude a>0,
the exact age derivative partial_r K_r=a L_(D_r)K_r, and D_r w=(rw,w).
FSO31 v3, blob `886f185b8dce8a461e410146edb7e2fae466f03c`,
supplies its positive smooth density, global relative first/second
spatial derivatives, scaling and all moments below sigma.
EGM31 v1, blob `697bb5860f26a438aceb0eec0dac7e37b2a68fc8`,
proves in this scalar kinetic dimension

    K_1(y)<=C(1+|y|)^(-2-sigma).

Fix an observation floor r_*>0 and a finite upper age H_0.
Constants C_* may depend on these two numbers and on the structural
bounds. No claimed polynomial rate as r_* tends to zero is needed.

Let two positive priors mu_i have masses bounded above and a fixed
positive mass of each tag in one fixed phase compact. Suppose

    sum_i integral (1+|z|)^beta dmu_i(z)<=C_beta,
    (1+sigma)/2<beta<sigma,
    gamma=1+sigma-beta.                                  (HLV1)

Then 1<gamma<beta<sigma. Write zeta=Xi_r z for the actual free-chart
source and

    P_i(y)=integral K_r(y-zeta)dmu_i(z),
    A_i(y)=integral
          (L_(q(z,.),D_r)-L_(a,D_r))K_r(y-zeta)dmu_i(z),

where q is any original even sender row with fixed upper bound.
The regular population derivative in the original only-box equation
is A_i; actual removal measures are separate.

The estimate is

    |A_i(y)|/P_i(y)<=C_* (1+|y|)^gamma.                   (HLV2)

It is uniform for r_*<=r<=H_0. It also holds, with the SAME constants,
for every positive mixture of the two populations with coefficients
(delta,1-delta), 0<=delta<=1/4.

For any original error e_i(z), |e_i|<=1, define

    R_e(y)=sum_i integral K_r(y-Xi_r z)|e_i(z)|dmu_i(z),
    E_gamma=sum_i integral (1+|z|)^gamma|e_i(z)|dmu_i(z).

If the common noisy logit is

    b_delta=(1-2delta)log(P_delta,0/P_delta,1),

then its regular population variation satisfies

    integral R_e |partial_t b_delta|_regular dy
                                        <=C_* E_gamma,   (HLV3)

uniformly for 0<=delta<=1/4. At delta=0 this is the common TRUE
unnoised logit. The word regular excludes the actual removal measure
and, when delta varies, its explicit parameter derivative.

## 2. A linear relative absolute-generator bound

The false estimate |L_(D_r)K_r|<=C K_r/r is excluded by EGM31.
A linear-growth replacement is nevertheless available directly
from the exact scaling.

Let S_r=diag(r^(1+1/sigma),r^(1/sigma)) and Q=1+2/sigma. Then

    K_r(y)=r^(-Q)K_1(S_r^(-1)y).

Differentiating this exact identity and using the global relative
FIRST derivatives of K_1 yields

    |partial_r K_r(y)|
       <=C r^(-1)[1+|S_r^(-1)y|]K_r(y).                 (HLV4)

The relative second derivatives also imply

    integral [delta_(D_r w)^2 K_r(y)]^- nu(dw)
                                             <=C K_r(y)/r. (HLV5)

Indeed, for |w|<=r^(1/sigma), Taylor's integral formula and the
relative first derivative along the intervening segment bound the
absolute increment by C|w|^2 r^(-2/sigma)K_r(y).
Outside that mark ball, its negative part is at most 2K_r(y).
Both full stable integrals have the stated r^(-1) scale.

For positive and negative integrals P,N of a paired increment,
P+N<=|P-N|+2N. The signed full integral here is
2 a^(-1) partial_r K_r. Thus HLV4--5 prove

    integral |delta_(D_r w)^2 K_r(y)|nu(dw)
       <=C r^(-1)[1+|S_r^(-1)y|]K_r(y).                 (HLV6)

This controls arbitrary even bounded sender rows without a derivative
of q. On the fixed age interval it implies

    |(L_(q(z,.),D_r)-L_(a,D_r))K_r(y-zeta)|
                       <=C_* (1+|y-zeta|)K_r(y-zeta).   (HLV7)

EGM's linearly growing example is consistent with HLV6.
The incoming positive gain has not been discarded.

## 3. A posterior first-moment estimate from two kernel powers

At fixed positive age, EGM's upper bound and scaling give

    K_r(y-zeta)<=C_* (1+|y-zeta|)^(-2-sigma).             (HLV8)

The fixed positive tagged core and FSO/RWT's genuine two-mark lower
bound give, for EACH tag,

    P_i(y)>=c_* (1+|y|)^(-2-2sigma).                     (HLV9)

Let Y=1+|y|. The free-chart transformation and its inverse have
uniformly bounded norms over the fixed age interval, so the beta
moment in HLV1 also holds for zeta. Split its conditional first
moment at |zeta|=2Y.

On the inner part,

    integral_(|zeta|<=2Y)|zeta|K_r(y-zeta)dmu_i<=2Y P_i(y).

On the outer part |y-zeta|>=|zeta|/2, and HLV8 gives

    integral_(|zeta|>2Y)|zeta|K_r(y-zeta)dmu_i
       <=C_* integral_(|zeta|>2Y)|zeta|^(-1-sigma)dmu_i
       <=C_* Y^(-1-sigma-beta).

Divide by HLV9. The outer conditional first moment is at most
C_* Y^(1+sigma-beta)=C_* Y^gamma. Since gamma>1, the same bound
also absorbs the inner term. Consequently

    [integral |zeta|K_r(y-zeta)dmu_i]/P_i(y)
                                           <=C_* Y^gamma. (HLV10)

Convolving HLV7 and using |y-zeta|<=|y|+|zeta| now proves HLV2.
This argument explains the high-order threshold: it requires a
choice gamma<beta<sigma, equivalently beta>(1+sigma)/2, which is
possible exactly when sigma>1.

## 4. Common, rather than matching-only, score variation

For a frozen delta,

    P_delta,0=(1-delta)P_0+delta P_1,
    P_delta,1=delta P_0+(1-delta)P_1,
    A_delta,0=(1-delta)A_0+delta A_1,
    A_delta,1=delta A_0+(1-delta)A_1.

Each mixture has the same positive core mass and uniform beta
moment. Applying Sections 2--3 to it proves HLV2 uniformly in delta.
Therefore

    |partial_t b_delta|_regular
      <=(1-2delta)(|A_delta,0|/P_delta,0
                         +|A_delta,1|/P_delta,1)
      <=C_* (1+|y|)^gamma.                              (HLV11)

There is no matching-tag quotient cancellation in this estimate.
Both original tags may carry the same b_delta.

Because gamma<sigma, the observer has a finite gamma moment.
Backprojection and the elementary inequality for the gamma power
of a sum give

    integral (1+|y|)^gamma R_e(y)dy<=C_* E_gamma.          (HLV12)

Combining HLV11 and HLV12 proves HLV3.

If delta(r)=epsilon(r/H_0)^kappa is positive and adaptive, the
additional derivative at fixed original u is at most C kappa/r,
as in AGE/UAS. This is a separate explicit parameter term. It has
no inverse-epsilon loss under |r delta'|<=kappa delta. The regular
population estimate HLV3 remains uniform in epsilon.

## 5. Application to the actual raw spatial decoder error

On the original CPB law, put e_i=g(t,x)-i. The actual beta moments
are uniform, and RSD gives the compact error estimate used in OES.
Consequently, for every fixed analytical radius M,

    integral E_gamma(t)dt
       <=C_M alpha+C M^(gamma-beta)+o_j(1)
       =C_M alpha+C M^(-(2beta-1-sigma))+o_j(1).          (HLV13)

The source cutoff in this inequality is purely analytical. It
does not change the evolved prior or create a removal measure.

At each fixed positive age floor, HLV3 and HLV13 therefore make
the regular population-variation term of a COMMON unnoised
logit test small: first choose M, then alpha, and take the
original classical limit in the prescribed fixed-stage order.
A slow outer diagonal can subsequently decrease the age floor.
No output cutoff and no inverse-noise constant are needed for
this regular generator contribution.

This is a genuine strengthening of the generic RWT quotient
bound in the stated scalar, sigma>1 scope. It does not turn
the exact OES current into a signed nonnegative current.

## 6. Boundary and limit limitations

An actual removal contribution is not A_i dt. Its receiver measure
does not satisfy HLV7 merely by being small in total mass.
Thus HLV3 cannot be applied to it without a separate argument.

For positive noise at a fixed stage, OES pays that term before
taking j to infinity. HLV then gives a noise-uniform estimate
for the remaining REGULAR generator contribution. This does
not justify interchanging the zero-noise and classical limits,
nor assert the full literal common unnoised Tg bound with all
box receipts already included.

The exact original-law entropy sign OES17/OES18 is still open.
The useful new estimate is the explicit posterior moment bound
HLV2--3, with the complete native error payment HLV13. It
replaces a false constant relative-generator shortcut by a
valid moment-weighted bound where first moments are available.

