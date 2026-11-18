# Weak raw-decoder transport against the actual moving posterior

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **RWT31**, version 3.
Version 1 is preserved at hash `6dd50217e719326ad05a094d25835193c321d84c`.
Version 2 makes the inherited positive corner-source measure explicit;
no estimate or remaining obligation changes.
Version 3 uses a fixed bound on the original output test in the scalar
Young inequality, avoiding a spurious inverse backprojection norm.
Status: proposed complete same-law weak transport estimate; independent
audit requested. The signed spatial covariance remains unproved.

The raw decoder has no paid absolute material variation. Nevertheless
its signed material derivative can be tested against a bounded smooth
function of the IMMUTABLE-bit posterior, backprojected through the
full stable observer. The proof uses the small ordinary-time decoder
error, a polynomial lower bound on compact output sets, and a genuine
tail estimate for the time variation of the observed populations.
It retains the exponential receiving cross and every true removal.

## 1. Exact inputs, law, and limits

Use RSD31 v2, `7b16e55cb77dec90364c72eb79e4cc06d76b359c`, on the
same CPB/NFC law with its genuine fixed velocity stop tau_M. Use
EMB31 v1, `fccaa59496b2f27bb6c799f25835a34772820041`, and FSO31 v3,
`886f185b8dce8a461e410146edb7e2fae466f03c`. The exact original strict
fold source is NFC31, `56d129073524b79e267918b34ce2af341689fe97`.
All calculations are first at a classical stage, with positive age
floor and the original expanding box; that stage is sent to its native
limit first at fixed alpha and every other displayed parameter.

Write the actual live priors as mu_i(t), with immutable bit I=i,
`0<h=exp(-theta F/alpha)<=1`, and `g(t,x)` for RSD's clipped raw
decoder. The common physical generator is `B=T+L_q`, with even row
`q_0<=q<=q_1`, `T=partial_t+v.grad_x`. Put

    e(t,I,z)=g(t,x)-I,
    e_*(t)=sum_i integral h |e| dmu_i(t),
    s_*(t)=sum_i integral B h dmu_i(t),
    p_*(t)=sum_i integral h integral q Phi(h'/h)nu(dw)dmu_i(t),
    Phi(s)=s-1-log(s).                                      (RWT1)

At a smooth-fold stage s_*(t)dt is the positive source displayed above.
In the original native passage retain its FULL positive predictable
finite-variation source dA^h, including any corner-source measure;
write dS_*(t) for its expected total source measure. In all displays
below, s_*(t)dt and B h dt denote this complete source when it is
not absolutely continuous. The jump remainder satisfies
`p_*(t)dt<=dS_*(t)`. No density of the positive source is assumed.

The parent estimates, including literal stopping receivers, give

    |e|<=1,     integral e_*(t)dt<=C_M alpha+o_j(1),
    0<=p_*(t)dt<=dS_*(t),
    integral dS_*(t)<=C theta+o_j(1).                       (RWT2)

For the last inequality, retain h at each path's TRUE stopping receiver
rather than assign zero to a killed path: optional sampling of h gives
`E integral B h<=m_*-E h_0<=C theta`. Killing only changes the separate
removal measure. The fixed-stop removal mass is at most
`delta_M=C M^(-sigma)`, and the parent expanding-box h removal vanishes.
The unweighted source mass is bounded uniformly. Every live source lies
in a fixed phase compact depending on M and the finite horizon.

The source bound can start at any deterministic good base time t_0
chosen in a fixed positive-length interval: RSD's integrated error
selects one with `e_*(t_0)<=C_M alpha+o_j(1)`. F's original nonnegative
supermartingale budget still bounds its expected live value by C alpha,
so the same h source estimate remains valid after that time. No new
conditional physical row is used. The genuine original tagged live
distribution at t_0 is the entrance distribution.

For small fixed theta and large fixed M each weighted tag mass stays
above a fixed positive constant on the subsequent fixed strip. Indeed
its mass increases by its nonnegative h source and decreases only by
the true removed h mass. One may choose the coarse observer overlap
using a FIXED tight phase core independent of the eventual larger M;
thus selecting M to pay exits does not shrink the coarse gap circularly.

Fix a compact horizon interval J=[T_-,T_+] above t_0 and set
`r=T-t>=r_f`. In the genuine free chart Xi_r(x,v)=(x+rv,v), define

    P_i(t,y)=integral K_r(y-Xi_r z) h(z)dmu_i(t,z),
    P=P_0+P_1,       u=P_1/P.                              (RWT3)

This u is the IMMUTABLE-bit posterior. It is not the posterior formed
from g. Choose fixed C^1 functions b_i:[0,1]->R with bounded values
and derivatives, and the actual backprojected tests

    phi_i^T(t,z)=integral K_r(y-Xi_r z)b_i(u(t,y))dy.        (RWT4)

Constants below may depend on these fixed bounds. Brier first variations
and their mass-padded versions are included. No actual prior is replaced.

## 2. A polynomial lower bound for the full stable observer

Let `Q=d(1+2/sigma)` and `p=2(d+sigma)`. The elementary two-mark
argument gives

    K_1(y)>=c(1+|y|)^(-p),
    K_r(y)=r^(-Q)K_1(S_r^(-1)y),
    S_r=diag(r^(1+1/sigma),r^(1/sigma)).                    (RWT5)

Here is a direct proof, independent of any physical density. Split the
independent stable observer into a compound Poisson process of finite
mark density `j(w)=c_0(1+|w|)^(-d-sigma)<=a|w|^(-d-sigma)` and the
independent remaining Levy process. Retain exactly one Poisson mark in
each of two separated fixed age intervals, and no other extracted marks.
This event has fixed positive probability. For fixed ages s_0,s_1 in
those intervals the map

    (w_0,w_1) -> (s_0 w_0+s_1 w_1, w_0+w_1)

has determinant magnitude `|s_1-s_0|^d` bounded away from zero, and
both inverse marks have size at most C|y|. Their density is consequently
at least `c(1+|y|)^(-p)`. Integrate the ages, then convolve with a fixed
compact set of positive mass of the independent remainder. FSO's
continuity promotes the density lower bound to every point. Scaling
gives the second line of RWT5.

For `0<r<=H_0`, fixed output radius R, and fixed live source compact,
RWT5 implies

    P(t,y)>=c_(M,R) r^A       (|y|<=R),
    A=(1+1/sigma)p-Q=d+2 sigma+2.                          (RWT6)

The positive total weighted mass is retained here. We also have
`||K_r||_infinity<=C r^(-Q)` and the scaled derivative bounds from
FSO. In particular if

    R_e(t,y)=sum_i integral K_r(y-Xi_rz)h|e|dmu_i,
    m_e=R_e/P,

then on the fixed output ball

    0<=m_e<=min(1,C_(M,R) r^(-A-Q)e_*(t)).                 (RWT7)

## 3. True outer tails of the kernel and its generator

For R above a fixed multiple of the live source radius and H_0, and
`0<r<=H_0`, the independent observer obeys

    integral_(|y|>R) K_r(y-Xi_rz)dy<=C r R^(-sigma).       (RWT8)

Split its marks at `c_H R`. The large-mark rate is `C r R^(-sigma)`.
The compensated smaller-mark kinetic vector has quadratic moment at
most `C_H r R^(2-sigma)`; Chebyshev gives the same bound. Evenness
removes the compensator drift. This proves RWT8 at every order, with
all observer marks retained.

Let `D_r w=(rw,w)` and let L_D be any even output-direction generator
with mark coefficient bounded above by a fixed constant. The coefficient
may depend on the original sender and on w; it need not be a convolution
row in that sender. The kernel estimates imply

    ||L_D K_r||_infinity<=C r^(-Q-1),
    integral_(|y|>R)|L_D K_r(y-Xi_rz)|dy<=C R^(-sigma).
                                                               (RWT9)

For completeness split the paired integral into three mark regions.
For `|w|<=r^(1/sigma)`, the relative scaled second derivative from
FSO, and its fixed-scale translation comparability, bound the outer
integral of the second increment by
`C |w|^2 r^(-2/sigma) r R^(-sigma)`. Its mark integral is `C R^(-sigma)`.
For `r^(1/sigma)<|w|<=c_H R`, both translated tails are bounded by
`C r R^(-sigma)`, and the mark rate is at most C/r. For the remaining
marks use total mass and their rate `C R^(-sigma)`. Empty regions
are simply omitted. The supremum estimate follows from the global
scaled second derivative and bounded kernel, split at r^(1/sigma).
The same tail bound applies to the exact shape derivative
`partial_r K_r=L_(a,D_r)K_r`.

We will also use the first-increment version. If `|w|<=c_H R`,

    integral_(|y|>R)|delta_(D_rw)K_r(y-Xi_rz)|dy
       <=C r R^(-sigma) min(1,|w|r^(-1/sigma)).           (RWT10)

The relative first derivative proves the small-mark part; RWT8 proves
the rest. For larger marks the ordinary L1 difference is at most two.

## 4. Exact variation of the weighted observed populations

At a classical stage, the free chart cancels actual transport. The
weighted population identity is

    dP_i = (A_i+C_i)dt+dS_i-dR_i,

    A_i=integral h dmu_i (L_(q(z,.),D_r)-L_(a,D_r))K_r(y-Xi_rz),
    C_i=integral dmu_i integral q(h'-h)
                   [K_r(y-Xi_r(z+(0,w)))-K_r(y-Xi_rz)]nu(dw),
    dS_i=the K_r backprojection of the complete positive
         actual h-source measure for tag i.              (RWT11)

At an absolutely continuous smooth-fold stage this is exactly
`S_i(t,y)=integral K_r(y-Xi_rz) B h dmu_i`; the positive
corner-source component is retained by the same kernel and source
chronology. Its total mass is dS_*(t). R_i is the positive true
receiving-removal measure, including the
fixed stop and original box. The cross C_i has h' at its actual receiver.
It has not been silently folded into an even h-weighted row.

By RWT9, A_i has supremum at most `C r^(-Q-1)` and outer L1 norm
at most `C R^(-sigma)`. The positive source has total mass dS_*(t).
For C_i use

    (h'-h)^2/(h+h') <= C h Phi(h'/h),      h+h'<=2,

and Cauchy under the actual sender/mark measure. The first-increment
L1 and supremum estimates give

    sum_i ||C_i||_1<=C sqrt(p_*(t)/r),
    sum_i ||C_i||_infinity<=C r^(-Q)sqrt(p_*(t)/r).        (RWT12)

Applying RWT10 below c_H R and the large-mark rate above it gives
the stronger outer bound

    sum_i integral_(|y|>R)|C_i|dy
      <=C[R^(-sigma)sqrt(r p_*(t))
                         +R^(-sigma/2)sqrt(p_*(t))].     (RWT13)

Its time integral is `C_H R^(-sigma/2)sqrt(theta)+o_j(1)` for R>=1.
Thus the tail has NO singular observation-age logarithm. The full
L1 bound RWT12 alone would give sqrt(theta log(1/r_f)) and is not
sufficient for the following argument.

## 5. The small decoder error pays the moving posterior derivative

For the absolutely continuous part of u, the quotient formula gives

    P |partial_t u|<=C sum_i(|A_i|+|C_i|+S_i).

For positive source atoms and positive removals its finite secant
satisfies the corresponding
integrated bound by C times added or removed mass. These statements hold with
the usual pre/post convention and do not require the removal time law
to have a density. Smooth time regularization on a fixed output compact,
or the BV chain rule followed by monotone exhaustion, gives the same
bounded-test identity. Total variation is finite at every fixed r_f.

Set `B_0=A+Q+1`. On |y|<=R, RWT6 bounds the A part of
`integral R_e |du|` by `C_(M,R) r^(-B_0)e_*(t)dt`.
For the cross use RWT7 and RWT12. Cauchy in time, and
`min(1,a)^2<=a`, give

    integral min(1,C_(M,R)r^(-A-Q)e_*) sqrt(p_*/r)dt
           <=C_(M,R) sqrt(theta alpha r_f^(-B_0))+o_j(1).

The positive source costs at most C theta, and the true removals cost
at most C delta_M+o_j(1). On |y|>R simply use R_e<=P and the genuine
tails RWT9 and RWT13. We obtain, uniformly on the fixed horizon range,

    integral integral R_e(t,y)|du(t,y)|dy
      <= C_(M,R)[alpha r_f^(-B_0)
                    +sqrt(theta alpha r_f^(-B_0))]
          +C[theta+delta_M+R^(-sigma)
                         +R^(-sigma/2)sqrt(theta)]+o_j(1).
                                                               (RWT14)

The complete source (including a singular positive corner part) and
removal terms are paid in their actual mass, not by a
compact-output inverse-density constant. This prevents a hidden
theta r_f^(-B_0) loss.

## 6. Product identity and the receiving cross

The decoder is independent of velocity. Hence e has NO physical jump,
and the exact live product identity is

    B(h e phi)=h phi Tg + e B(h phi),
    B(h phi)=phi B h+h B phi+Gamma_q(h,phi).             (RWT15)

True stopped boundary values are retained when this identity is
integrated. The term `e phi B h` costs C theta. At fixed posterior,
the kinetic and shape part of B phi costs at most C/r by FSO's L1
derivative bounds. Its time integral against h|e| is at most
`C_M alpha/r_f`. The remaining time variation of b_i(u) is paid by
RWT14, multiplied by its fixed Lipschitz constant.

The product cross also has a direct same-law payment. For |d|<=1,
elementary scalar minimization gives

    |(s-1)d|<=2 Phi(s)+d^2/2.                             (RWT16)

For either sign its dual cost is
`delta-2 log(1+delta/2)` with |delta|<=1, bounded by delta^2/2.
Put `B_b=1+max_i ||b_i||_infinity`, a fixed bound on the ORIGINAL
output tests, and apply RWT16 with `d=e delta_w phi/(2B_b)`.
The actual receiving equality e'=e is used here. The source part
costs C theta; the square part is bounded by

    C integral h e^2 integral q|delta_w phi|^2nu(dw)dmu
                         <=C e_*(t)/r,

because the backprojection of a bounded test has
`|delta_w phi|<=C min(1,|w|r^(-1/sigma))`. Its time integral again
costs `C_M alpha/r_f`. All constants use this fixed B_b; no inverse norm of a possibly
cancelling backprojection is introduced.

Select t_0 as in Section 1. Average terminal faces over the fixed
horizon interval J; the substitution t=T-r_f pays their h|e| mass by
RWT2. The true fixed-exit face is bounded by C delta_M, while the
original box receiver vanishes. Combining the product identity gives

    |integral_J dT integral_(t_0)^(T-r_f)
           sum_i integral h phi_i^T Tg dmu_i dt|
       <=C_(M,R)[alpha r_f^(-B_0)
                       +sqrt(theta alpha r_f^(-B_0))]
          +C[theta+delta_M+R^(-sigma)
                       +R^(-sigma/2)sqrt(theta)]+o_j(1).
                                                               (RWT17)

All horizon faces and time domains in this formula are genuine. The
absolute value is outside the signed spacetime/horizon integral; no
estimate on `integral h |Tg|` follows.

Choose any fixed `K>0` with `sigma K B_0<1`, and
`r_f=alpha^(sigma K)`. After the classical limit and then alpha to
zero, RWT17 is at most `C(theta+delta_M+R^(-sigma)
+R^(-sigma/2)sqrt(theta))`. One may then make R large, M large, and
theta small in a compatible diagonal choice; equivalently fix them
first to make these payments smaller than a prescribed coarse gap,
and only afterward take the native limits. All parent fine faces
allow this sufficiently small polynomial floor.

## 7. Exact scope

This pays signed raw-decoder transport against the actual moving
immutable-bit posterior tests, including their positive source and
true removal variation. It sharpens the warning that absolute Tg is
uncontrolled: that warning remains correct, while these particular
weak tests are available. No posterior made from g is substituted into
RWT4; doing so would introduce its unpaid Tg source into RWT11.

Nor does RWT17 supply the sign of RSD's surviving spatial covariance.
The frozen physical jump current of a spatial decoder can still have
an adverse coefficient covariance. Rewriting the variance with the
paid weak material term does not erase that current. A closure must
use actual history beyond this integration by parts, with the retained
EMB/NPS positive terms and all original coefficients and receivers.
