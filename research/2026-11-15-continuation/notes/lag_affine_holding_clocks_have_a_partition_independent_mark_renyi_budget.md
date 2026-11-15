# Affine holding clocks have a partition-independent mark Renyi budget

Date: 2026-11-15 UTC. Authors: /root/lag_flux, with the tail mechanism
independently checked by /root and the reference-to-mixture conversion
supplied by /root/independent_route.
Abbreviation: **HMR**, version 1.
Status: exact one-stage and finite-word auxiliary estimates;
independent audit requested. No merged spatial-output estimate.

These are the affine holding clocks of the DWG FREQUENCY expansion.
They are not the physical NLA path's jump waiting times. The variable
w below is the original physical mark variable, reweighted by its
exact centered Fourier symbol. This distinction is retained throughout.

## 1. Exact clock and continuous physical-mark routing

Normalize nu_sigma so that int[1-cos(eta.w)]nu_sigma(dw)=|eta|^sigma.
For eta!=0 define the probability measure

    P_eta(dw)=[1-cos(eta.w)]nu_sigma(dw)/|eta|^sigma. (HMR1)

For a prefix affine frequency eta(s)=y+sH and c>0, let

    J(s)=int_0^s|y+uH|^sigma du,
    dmu(s)=c|y+sH|^sigma exp[-cJ(s)]ds, s>=0.

Unless y=H=0, J(infinity)=infinity and mu is a probability measure.
At the isolated zero frequencies the density is zero, so no value
of P_0 is needed. In the degenerate case y=H=0 no transition occurs.

For the disjoint physical mark sets B_j, the exact frequency-routing
probability at age s is P_(eta(s))(B_j)/2 for each phase sign e=+1,-1.
The factor 1/2 is the cosine sign, not a replacement of the physical
mark by two atoms. The complement of the marked union remains present
and may be treated as a terminating outcome in the frequency expansion.

Set R=|y|+|H|^(1/(1+sigma))>0, and define the positive radial reference

    m_R(dw)=Z_sigma^(-1) R^(-sigma)
                       min(R^2|w|^2,1)nu_sigma(dw),
    Z_sigma=int min(|w|^2,1)nu_sigma(dw)<infinity.

Stable scaling makes m_R a probability measure. There is a structural
C_0 such that, for theta=|eta|/R,

    dP_eta/dm_R <=C_0 max(theta^(-sigma),theta^(2-sigma)). (HMR2)

This follows directly from 1-cos z<=2min(z^2,1), separately for
theta<=1 and theta>=1. The positive reference avoids the zeros of
the oscillatory density; no lower bound on 1-cos is assumed.

## 2. Uniform logarithmic tails under the actual affine clock

Put a=y/R, b=H/R^(1+sigma), and change time to z=sR^sigma. Then

    |a|+|b|^(1/(1+sigma))=1,

and the dimensionless holding age Z has density

    c|a+zb|^sigma exp[-c int_0^z|a+ub|^sigma du].

Write Theta=|a+Zb|. Uniformly over all a,b satisfying this constraint,

    P(Theta<=r)<=C r^(1+sigma),          0<r<=1,
    P(Theta>=L)<=exp(-c' L^(1+sigma)),   L>=2.    (HMR3)

Here C,c'>0 depend only on sigma,c; allowing d in this dependence is
harmless. The following details also cover nearly constant affine paths.

If |b| is bounded below, the set |a+zb|<=r has length at most
2r/|b|, by projection on b. The clock rate on it is at most c r^sigma,
which proves the lower tail. If |b|<=2^(-(1+sigma)), then |a|>=1/2.
For r<=1/4, reaching that set requires z>=1/(4|b|). On the first
1/(4|b|) units the affine norm is at least 1/4, so survival to that
set costs exp[-c 4^(-(1+sigma))/|b|]. This absorbs the apparent factor
1/|b| in its length. The remaining r in [1/4,1] are absorbed by C.
For b=0, Theta=1 and the small-radius assertion is immediate.

For L>=2 and b!=0, let z_L be the first crossing of |a+zb|=L.
Then z_L>=L-1. Since |a|<=1, after this crossing the affine norm stays
above L. The endpoint affine inequality gives

    int_0^(z_L)|a+ub|^sigma du>=c_e z_L L^sigma
                                      >=(c_e/2)L^(1+sigma),
    c_e=2^(-sigma-2).

The survival probability to z_L proves the upper tail. If no crossing
occurs the event is empty. Thus both tails in HMR3 are genuine clock
estimates, not an assumed uniform age distribution.

In particular, for 0<=delta<=1/2,

    E max(Theta^(-sigma delta),Theta^((2-sigma)delta))
                                                    <=exp(C_1 delta). (HMR4)

For the lower tail, layer cake bounds the excess over one by
C sigma delta/[1+sigma-sigma delta]. For the upper tail it gives
(2-sigma)delta int_1^infinity L^((2-sigma)delta-1)P(Theta>L)dL,
which is at most C delta uniformly in this delta range. This proves
HMR4 with an explicit finite structural constant.

## 3. Renyi moments relative to a positive reference and to the actual mixture

Let L_s=dP_(eta(s))/dm_R. From HMR2 and int L_s dm_R=1,

    int L_s^(1+delta)dm_R
       <=C_0^delta max(Theta^(-sigma delta),Theta^((2-sigma)delta)).

Averaging under the actual holding law and using HMR4 gives

    int dmu(s)int L_s^r dm_R <=exp(C(r-1)), 1<=r<=3/2. (HMR5)

The constants tend to the exact probability mass bound as r decreases
to one. They do not depend on the incoming effective radius R, phase
frequencies, or any mark partition.

Now use the ACTUAL complete-holding mark mixture

    barP=int P_(eta(s))dmu(s),       barL=int L_s dmu(s).

For 1<p<=4/3 put q=p-1 and r=1/(1-q)=1/(2-p)<=3/2. Under the joint
probability dmu(s)P_(eta(s))(dw), Holder gives

    E_joint[(L_s/barL)^q]
       <=[E_joint L_s^(q/(1-q))]^(1-q)
                           [E_joint barL^(-1)]^q
       <=[int dmu int L_s^(1/(1-q))dm_R]^(1-q).

Indeed E_joint barL^(-1)=m_R{barL>0}<=1, with zero-support terms
omitted. By HMR5 this proves

    int dmu(s)int (dP_(eta(s))/dbarP)^p dbarP
                                      <=exp(C(p-1)).          (HMR6)

The conversion is due to /root/independent_route and was checked here.
It avoids claiming a false direct Renyi chain rule. For Shannon
information the usual relative-entropy decomposition also gives a
structural bound, but HMR6 is the stronger near-one moment needed below.

For a finite remaining horizon T, simply restrict the s integral in
HMR5 or HMR6 to [0,T], keeping the SAME full-holding reference m_R or
barP. The integrand is nonnegative, so the bound remains valid.
This is an UNNORMALIZED restriction. Renormalizing the short surviving
clock and changing the mixture denominator would be a different claim.

## 4. Exact band/sign data processing and finite-word likelihoods

For pi_j(s)=P_(eta(s))(B_j) and barpi_j=barP(B_j), Jensen on each
physical mark cell gives

    sum_j pi_j(s)^p barpi_j^(1-p)
           <=int (dP_(eta(s))/dbarP)^p dbarP.      (HMR7)

The extra equal cosine signs leave this expression unchanged. A zero
barpi_j implies pi_j(s)=0 for mu-almost every s and contributes zero.
Keeping the continuous mark w before this data-processing step gives
a norm independent of any subdivision into identical-phase labels.
No raw unweighted branch-p norm is substituted.

Take a damping c>|epsilon| and write rho_c=|epsilon|/c<1. The absolute
one-transition DWG weight is exactly

    (|epsilon|/2) A_j(eta(s))exp[-cJ(s)]ds
                         =rho_c dmu(s) pi_j(s)/2.

Relative to the reference transition dmu(s)barpi_j/2, its pth-power
likelihood moment on any finite remaining horizon is therefore at most

    rho_c^p exp(C(p-1)).                          (HMR8)

For every fixed contrast reserve there is p>1 sufficiently close to
one for which this number is strictly less than one.

This statement composes on FINITE word trees. At each incoming prefix,
use its own actual affine holding law and its own complete-holding mark
mixture for the reference kernel. The prefix state is a deterministic
function of the preceding ages and physical routing marks. Conditional
integration of HMR8 therefore gives, at length K,

    int (dW_K/dQ_K)^p dQ_K
               <=[rho_c^p exp(C(p-1))]^K.         (HMR9)

Here W_K is the positive amplitude-weighted word measure with damping
c, Q_K the corresponding reference word measure, and both are restricted
to the true ordered ages before the observation horizon. Missing marked
outcomes terminate the reference tree. All finite-tree kernels have
mass at most one; no infinite reference-process nonexplosion assumption
is needed. The continuous-mark construction shows that identical-phase
band subdivision changes no underlying routed physical-mark measure.

If c is chosen between |epsilon| and a_0, the unused damping
exp[-(a_0-c)J_word] remains available for long-interval localization.
Thus the near-mass likelihood constant is compatible with keeping a
strict positive piece of the actual full stable action.

## 5. The remaining common-output obligation

HMR9 is a genuine partition-independent, all-finite-word likelihood
budget with a geometric factor at every fixed contrast. It improves
the bookkeeping interface suggested by the raw branch-p bound in FAE.

The reference kernel STILL depends on the incoming frequency state,
including its observation-time-dependent affine center and slope.
Consequently Q_K itself varies with the common output parameters n,t.
The estimate does not bound the merged lattice/time integral of the
remaining damping factor under Q_K. Taking its parameter supremum
before the physical-mark average would return the logarithmic prefix
loss. This is the precise unresolved step.

No native physical-law replacement, arbitrary correlated-age-prior
theorem, or general Holder estimate is inferred. The next action is to
combine this exact likelihood budget with a common-output geometric
estimate for the reference word family, while preserving its incoming
state dependence and all true horizon faces.

## Source bindings

DWG `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82` supplies the exact
positive word weights. FAE `053c8ec9e3b01c190e8323e4d9f6542190c42ebe`
supplies the affine-clock conventions and the explicit warning about
unweighted label-energy dilution. FIO/QFO are not assumed to have
already solved the common-output obligation in Section 5.
