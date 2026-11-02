# An actual Student entropy bound at a prescribed spatial resolution

Date: 2026-11-02. Author: `/root/stable_diagnostic/audit_entropy`.
Status: complete auxiliary same-law estimate; independent audit requested.
It needs stable UPPER control, not lower activity. It does not bound
the zero-spatial-blur entropy or resolve the target.

## ASR1. One actual physical pair, with no observation clock

Use the existing bounded-moment actual DBP/GMS law and its finite A
source, whole population mu and exponentially discounted recent n_h.
Keep the same accepted births and their original physical futures.
Assume the actual even history rows obey the global stable upper bound

    K_u(w)<=Lambda |w|^(-d-sigma),  0<sigma<2.

The old and recent conditional rows may differ. The actual physical
balances, cap and initial condition are

    T mu=c_mu+S_all,  T n_h=c_n+(S_tr-n_h)/h,
    h n_h<=mu,  n_h(0)=0.

The accepted marks have |w|<=R0 and their incoming base rate is bounded
by a_* times the whole population. For the usual A channel one may
take a_*=lambda_A/2. Put L=mass(S_tr)>0 on [0,T]. Then

    M_u=mass(mu_u)<=2,
    N_u=mass(n_h(u))<=a_*,  int_0^T N_u du<=L.

Observe through the full-phase degree-three Student density in
D=2d dimensions, with A=diag(S^2 I_d,R^2 I_d), S,R>0. Denote the
observed pair by m,n, put r=n/m, ell=log(1+r), and write

    F_(S,R)(u)=int m psi(r),  psi(r)=(1+r)log(1+r)-r.

No auxiliary Gaussian or actual clock label is used in this entropy.
At fixed positive S,R the inherited moment reduction and the kernel's
bounded scores justify its ordinary physical entropy balance. The
kernel has uniform v scores/Hessians at scale R, independent of S.

## ASR2. A one-sided collision bound at the stable scale

For the Student observation kernel k_A and every physical velocity
translation, its relative v Hessian is bounded by C_d/R^2 and

    k_A(z+(0,w))/k_A(z)<=(1+|w|/R)^(D+3).

For |w|<=R the symmetric kernel difference is bounded in absolute
value by C_d |w|^2 k_A(z)/R^2. For |w|>R its negative part is at
most 2k_A(z). Symmetrizing each actual even history row and using
the stable upper bound therefore gives, pointwise,

    c_m>=-C_(d,sigma,Lambda) R^(-sigma) m.           (ASR1)

This is only a LOWER bound; no false stable-tail upper domination
of c_m by m is used.

The same common kernel bounds imply

    |D_v^2 ell|<=C_d/R^2,
    |ell(z+(0,w))-ell(z)|<=C_d log(1+|w|/R).

Split a genuine backward row at |w|=R. The local Hessian estimate
and the integrable logarithmic tail give

    |L_history O^*ell|<=C_(d,sigma,Lambda) R^(-sigma),

where O is this common observation. Testing against the recent
population costs at most C R^(-sigma)N_u. Since ell-r<=0, ASR1
and 0<=r-ell<=r give the old contribution with the correct sign.
Thus the actual collision entropy satisfies

    C_psi=int ell c_n+(ell-r)c_m
                           <=C R^(-sigma)N_u.       (ASR2)

The proof does not identify the two conditional rows. At fixed S,R
the bounded-q/moment setting already gives the absolute integrability
needed for the entropy identity, by RCC; ASR2 sharpens its UPPER
bound. It is not an assertion that the absolute collision contribution
has this scale for every untruncated full-tail law.

## ASR3. The receiving source costs a logarithm of its moderation factor

Uniform vertical shift moderation, applied before the actual history
mixture, gives the spacetime measure bound

    S_tr,obs(u)<=kappa_R m(u),
    kappa_R=max(1,a_*) (1+R0/R)^(D+3).               (ASR3)

This bound is independent of S. Apply Jensen directly under the
ENTIRE spacetime source probability S_tr,obs/L. Its average of r is
bounded by

    (1/L)int_0^T int S_tr,obs r
          <=(kappa_R/L)int_0^T N_u du<=kappa_R.     (ASR4)

Since ell=log(1+r), the exact integrated source estimate is therefore

    int_0^T int S_tr,obs ell<=L log(1+kappa_R).      (ASR5)

The zero-source case is identically zero. This argument avoids any
normalization cost depending on a possibly small total source mass.

Thus a polynomial pointwise moderation constant enters the entropy
budget only logarithmically. The whole old receiving source has
coefficient ell-r<=0 and is discarded FAVORABLY in the upper estimate;
no bound for that negative contribution is required here.

## ASR4. The physical Student current pays the coarse scale

RCA's exact full-phase Student identity, at this SAME physical pair,
is

    P_A=-partial_(J_kin A+A J_kin^T)F,
    |P_A|<=C_d N_u R/S.                            (ASR6)

There is no future Gaussian correction because no such observation
has been added. This is the entire relative physical velocity
transport current. The covariance tangent is held at fixed actual
prior when evaluating ASR6; the subsequent physical time balance
retains the original evolving priors.

The death term is -int n ell/h=-(F+G)/h, where
G=int m[r-log(1+r)]>=0. Combining ASR2--6 with the exact receiving-
source convention gives

    d_u F+F/h<=P_A+C R^(-sigma)N_u
                              +(1/h)int S_tr,obs ell.

The initial right trace is zero: N_u<=a_*u/h near zero and the fixed-h
cap bounds entropy by N_u log(1+1/h). The final trace is nonnegative.
Integrating time, with spatial cutoffs removed at fixed S,R, proves

    int_0^T F_(S,R)(u)du
       <=L log(1+kappa_R)
             +C_d h L R/S+C h L R^(-sigma).         (ASR7)

In particular spatial resolution S=hR has a uniform fixed-R entropy
budget as h tends to zero, without any lower-activity hypothesis.
This is an actual estimate for the same retained source and physical
law, not an auxiliary replacement of the numerator.

## ASR5. A logarithmic refinement below the coarse spatial scale

For S<hR use RCA's additive covariance edge between
A_S=diag(S^2 I,R^2 I) and A_(hR). It gives at every physical time

    |F_(S,R)-F_(hR,R)|<=C_d N_u log(hR/S).

No monotonicity in a spatial Student parameter is asserted. This is
the ABSOLUTE covariance comparison, and both sides use the same
physical prior. Apply ASR7 at hR and integrate the comparison. For
S>=hR, apply ASR7 directly. The result for every S,R>0 is

    int_0^T F_(S,R)(u)du
       <=L log(1+kappa_R)
          +C_d L[1+log_+(hR/S)]+C h L R^(-sigma).  (ASR8)

At fixed R and bounded h, this has the requested form
C_R L+C_d L log_+(hR/S), with no hidden small-source normalization.
If
R_h=h^(1/sigma) and S_h=hR_h, the collision and current terms are
bounded, while the receiving-source term still has order log(1/h),
exactly the joint-scale birth obligation exhibited by JBO.

The logarithm in ASR8 diverges as S tends to zero at fixed h. Therefore
this estimate does not pay the fixed-h fine criterion FSC, nor does
it assert entropy divergence at the coarse scale hR. TBT's same-source
finite-activity example shows why exact carrier escape alone cannot
make that replacement. Lower activity must enter a further estimate
if it is to improve this unresolved fine-resolution step.

## ASR6. A pointwise-time coarse-resolution corollary

The bounded source rate also gives a pointwise version, with rate
a_* in place of integrated source mass L. At each physical time,
Jensen under S_tr,obs(u)/L_u gives

    B_u:=int S_tr,obs(u)log(1+r_u)
                 <=L_u log(1+kappa_R N_u/L_u).

The zero-source value is zero. Since L_u,N_u<=a_* and the function
x log(1+c/x) increases in x>=0, this is at most
a_*log(1+kappa_R). Solve the differential inequality from ASR4,
using F(0)=0, to obtain

    F_(S,R)(t)
       <=a_*[log(1+kappa_R)+C h(R/S+R^(-sigma))]    (ASR9)

for almost every t, or for the corresponding absolutely continuous
entropy representative at fixed S,R. Applying the absolute covariance
edge when S<hR gives

    F_(S,R)(t)
       <=a_*[log(1+kappa_R)
                +C(1+hR^(-sigma)+log_+(hR/S))].    (ASR10)

This is an actual fixed-time observed-entropy estimate at positive
resolution. It does not claim a raw fixed-terminal density or a
uniform limit as S tends to zero. The integrated bound ASR8 remains
sharper when the actual total source mass L is small.
