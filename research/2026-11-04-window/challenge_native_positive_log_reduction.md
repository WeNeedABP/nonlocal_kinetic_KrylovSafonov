# Globally positive native deficits for direct logarithmic contacts

Date: 2026-11-04. Author: `/root/core_challenge`.
Status: auxiliary native reduction; independent audit requested.
Abbreviation: NPL. The original target remains unresolved.

This removes two bookkeeping problems from a possible direct contact-set
argument: positivity on ALL velocity receivers, and amplification of a
small absolute source when a logarithm is taken. It does not close the
spatial meeting or contact-set argument in LVR/CLO/QLE.

## NPL1. A fixed polynomial barrier pays the sharp range

Fix a finite forward-convention strip [0,H], retaining an additional fixed
native future buffer. Choose

    0<beta<min(1,sigma),       0<alpha<=beta/2,
    Phi(x,v)=(1+|x|^2+|v|^2)^(beta/2).

On this fixed strip the two-anchor range estimate underlying AHB3 gives

    dist(U_alpha(t,x,v),[0,1])
       <=C_H alpha log(2+|(x,v)|)(2+|(x,v)|)^alpha
       <=C_(H,beta) alpha Phi(x,v).                         (NPL1)

The final inequality is uniform for alpha<=beta/2. This uses the precise
pointwise range envelope, not an occupation estimate under another law.

For every original increment-even row k in [lambda,Lambda],

    |T Phi|+|L_k Phi|<=C_(d,sigma,Lambda,beta) Phi.           (NPL2)

Indeed |v.grad_x Phi|<=C Phi. On |w|<=1 the second velocity derivatives
bound the centered difference by C Phi |w|^2; on |w|>1 use
Phi(x,v+w)<=C Phi(x,v)(1+|w|)^beta and beta<sigma. Both mark integrals
are finite. No derivative of k appears.

## NPL2. The same positivity holds for the native classical sequence

Use W_n,k_n,g_n and L_n from NCI, with

    T W_n+L_(k_n) W_n=g_n

on the valid expanding source cylinder. At each fixed alpha, make the
diagonal slower if needed so epsilon_n<=alpha and ||g_n||infinity<=alpha.
Choose one M>C_(H,beta)+2, independent of alpha and n, and put

    u_(n,0)=W_n+M alpha Phi,
    u_(n,1)=1-W_n+M alpha Phi.                              (NPL3)

For all sufficiently large n at this fixed alpha,

    u_(n,i)>=alpha Phi>0
                  on the ENTIRE receiving phase strip.   (NPL4)

On the Euclidean phase ball |z|<=L_n, where the spatial cutoff is one and
W_n is alpha-close to U_alpha, this follows from NPL1 and the choice of M.
Outside that ball use NCI's ORIGINAL global polynomial envelope
|W_n|<=C_H(1+|z|)^alpha. For |z|>=L_n,
the inequality

    (M-1)alpha Phi(z)>=C_H(1+|z|)^alpha

holds eventually, since beta>alpha and L_n tends to infinity. Increasing
the slow diagonal achieves this for all such z. The constant M is not
increased with n. The spatial cutoff of NCI causes no new source on the
valid cylinder and only makes the exterior bound easier.

Both fields therefore retain their literal original receivers, plus one
explicit integrable barrier. Native exterior Borel values need not be
smoothed. At every valid classical source, NPL2 gives

    |(T+L_(k_n))u_(n,i)|<=C alpha Phi<=C u_(n,i).            (NPL5)

The constant C is independent of alpha and n. The source-to-value ratio
is paid before the logarithm is taken; there is no unestimated 1/alpha
factor from the native source.

## NPL3. Remove the source by one fixed time factor

Choose C_0 at least the constant in NPL5 and define

    w_(n,i)(t,z)=exp(-C_0 t)u_(n,i)(t,z).

Then on every valid source cylinder

    (T+L_(k_n))w_(n,i)<=0,                                (NPL6)
    w_(n,0)+w_(n,1)
       =exp(-C_0 t)(1+2M alpha Phi)>=exp(-C_0 H).          (NPL7)

These are two positive fields for the SAME original row, with a common
positive complementary sum. After reversing time and position back to
the original forward PDE convention, NPL6 is the ordinary inequality
`(partial_s+v.grad_y-L_k)w>=0` for a positive supersolution.

Thus the forward logarithmic contact inequalities of LVR/CLO apply with
the source in the favorable direction. Equivalently, in the present
forward-actual-time convention, F_(n,i)=-log w_(n,i) obeys

    T F_(n,i)>=int [exp(F_(n,i)(v)-F_(n,i)(v+w))-1]
                                                   k_n nu(dw). (NPL8)

The paired-even interpretation and the actual classical source regularity
are retained. NPL8 is a one-sided inequality, not a new equality or row.

At the two sharp native anchors, and at any selected fixed receiving
velocities whose ZEP/DSC deficit is O(alpha), the corresponding w_(n,i)
is at most C alpha once n is sufficiently large. Hence its logarithm is
at least log(1/alpha)-C. The constants for a selected fixed receiver set
are retained; no uniformity over growing velocity sets is asserted.

## NPL4. High paired contacts are compact without a spatial boundary

The global lower bound in NPL4 gives

    F_(n,i)(t,z)<=log(1/alpha)+C_0 H-log Phi(z).              (NPL9)

Let P(t,z_0,z_1) be a fixed continuous contact penalty bounded below by
-K. Suppose a candidate paired contact has score

    F_(n,0)(t,z_0)+F_(n,1)(t,z_1)-P(t,z_0,z_1)
                                      >=2log(1/alpha)-D.   (NPL10)

Then

    Phi(z_0)Phi(z_1)<=exp(D+2C_0 H+K).                     (NPL11)

Thus both phase points lie in a compact set depending on D,K,H,beta,
but NOT on alpha or n. In particular a global maximum with that lower
score is attained inside the classical native region for all sufficiently
large n. Borel exterior values cannot hide a maximizing sequence at
infinity: NPL9 excludes it before local continuity is used.

This permits direct global paired contacts with bounded-below penalties,
instead of inserting an unaccounted artificial spatial outflow face.
The compact radius can grow exponentially with the penalty-height debit
D. It must not be treated as uniform when D itself is sent to infinity.

## NPL5. A tested radial contact calculation and its remaining loss

For Y=x_0-x_1, R=|Y|>0, e=Y/R and w=v_0-v_1, consider prescribed
separating centers c_0=a e, c_1=-a e and the quadratic velocity penalty

    P_v=B(|v_0-a e|^2+|v_1+a e|^2).

Its exact transport derivative, with velocities held fixed, is

    (v_0.grad_(x_0)+v_1.grad_(x_1))P_v
                       =-(2Ba/R)|w-(w.e)e|^2.              (NPL12)

The first-order relocation error cancels because D_Y e annihilates e.
In dimension one this derivative is zero separately on Y>0 and Y<0;
the center choice still jumps at the meeting face Y=0. In higher
dimensions the inverse-separation factor in NPL12 remains.

Multiplying P_v by R removes that inverse factor:

    T_pair(R P_v)=(w.e)P_v-2Ba|w-(w.e)e|^2.                 (NPL13)

But its velocity coercivity is then B R, which degenerates at the very
meeting face one needs to control. Neither identity supplies the missing
uniform placement or comparison estimate. The compactness from NPL11 is
also insufficient to replace the projected separation by a fixed number
after parameters or contact penalties have changed.

The executable next step is a contact-set or scale-selection argument
that pays NPL12, or a different continuous meeting penalty that preserves
velocity coercivity without creating an unbounded spatial normal term.
The one-sided positive native family NPL3--8 is now available for that
test with its source, tail, and contact-compactness interfaces explicit.
