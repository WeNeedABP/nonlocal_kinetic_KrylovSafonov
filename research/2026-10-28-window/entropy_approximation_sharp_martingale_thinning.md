# Uniform sign thinning of the exact sharp martingale family

Date: 28 October 2026. Author: `/root/entropy_approximation`.
Status: complete actual-failure-family bridge, author checked; independent
review requested. This removes CDT's source-transfer premise for the MRP
family by using its unclipped martingale first. It does not pay the inward
channel's macroscopic mixed current.

## SMT1. Statement

Use the exact hypotheses and construction of
`sharp_profile_relaxed_martingale_realization_20261027a.md` (MRP1--MRP7).
Thus u_alpha is the sharp ancient continuous profile, M_t=u_alpha(-t,Z_t)
is an actual square-integrable martingale in a filtration retaining the
binary initial I, and the stable characteristics have fixed bounds
lambda,Lambda. Its initial tagged defect is at most D alpha and its
initial beta moment is fixed. The deterministic range estimate is

    dist(u_alpha(t,z),[0,1])
       <=C_T alpha[1+log(2+|z|)](2+|z|)^alpha.          (SMT1.1)

Fix lambda_0 in (0,lambda). For each alpha choose ANY finite even
predictable removal channel J_alpha, supported on an annulus bounded
away from zero, with

    0<=J_alpha<=K_alpha-lambda_0 nu,
    J_alpha>0 only where
       (1-2I)delta_w^2 u_alpha(-t,X_(t-),V_(t-))>=0.    (SMT1.2)

Its finite rate may grow arbitrarily as alpha decreases. The equivalent
finite-channel law Q_alpha is constructed as in CDT2. It has the same
tagged initial law and stable bounds lambda_0,Lambda. For the SAME sharp
clipped field b_alpha=clip_[0,1]u_alpha, under Q_alpha,

    sup_(t<=T) E_Qalpha |b_alpha(t,Z_t)-I|<=C alpha,
    E_Qalpha TV(B_alpha^Q;[0,T])<=C alpha,
    E_Qalpha integral_0^T Gamma_(K_alpha-J_alpha)b_alpha dt<=C alpha.
                                                               (SMT1.3)

The constants depend on the original MRP structural, initial-moment,
and time parameters and lambda_0, but NOT on the removal rate or annulus.
The predictable source B_alpha^Q is continuous. The full original-kernel
energy under Q_alpha also has this bound, with factor Lambda/lambda_0.
Consequently the exact sharp NBM/SFC hypotheses survive even an
alpha-dependent sequence of increasingly fast finite sign thinnings.

## SMT2. Unclipped supermartingale and the actual drift budget

Finite equivalence changes the martingale field M only by the finite
channel drift -L_Ju dt. This follows from the same likelihood product
rule as CDT2, now applied to the actual martingale M. Its possible
continuous martingale part has zero covariation with the purely
discontinuous finite-channel likelihood. Localize and use the MRP
growth/moment bounds to pass to the true integrable identity.

Set Y=I+(1-2I)M. Under Q_alpha,

    dY=dN-dA,
    dA=(1-2I)L_Ju dt>=0.                              (SMT2.1)

The sign follows from even pairing in SMT1.2. For each fixed alpha and
finite annulus the drift has finite moments by its finite rate and the
profile growth bound. Thus expectation identities are justified first
by localization and then by integrability.

The changed law retains the same stable upper bound and initial moment.
MRP3's elementary stable maximal-moment proof therefore applies with
constants independent of J. Combining those moments with the pointwise
estimate SMT1.1 gives, uniformly in t,alpha,J,

    E_Q dist(Y_t,[0,1])<=C alpha,
    E_Q dist(Y_t,[0,1])^2<=C alpha^2.                  (SMT2.2)

Reflection Y=1-M when I=1 preserves distance to [0,1]. The spare beta
moment pays the logarithm exactly as in MRP5; no original-occupation
bound is being transferred through a possibly large likelihood.

Taking expectations in SMT2.1, and using E|Y_0|<=D alpha, yields

    E_Q A_T=E Y_0-E_QY_T
                <=D alpha+E_QY_T^-<=C alpha.          (SMT2.3)

This is the rate-independent source budget missing from a direct
transfer of the already clipped MRP source.

## SMT3. Clip after thinning and pay both Tanaka compensators

Write U=clip_[0,1]Y=|b_alpha-I|. Apply the semimartingale Tanaka formulas
to Y^- and (Y-1)^+. With nonnegative predictable convexity compensators
C^- and C^+,

    Y^- =Y_0^- +martingale+int 1_(Y_-<=0)dA+C^-,
    (Y-1)^+=(Y_0-1)^+ +martingale-int 1_(Y_->1)dA+C^+.

Endpoint derivative conventions have been written explicitly; other
consistent Tanaka conventions give the same variation bounds. Expectations
and SMT2.2--SMT2.3 imply

    E_Q C^-_T<=E_QY_T^-<=C alpha,
    E_Q C^+_T<=E_Q(Y_T-1)^++E_QA_T<=C alpha.           (SMT3.1)

Since U=Y+Y^--(Y-1)^+, its finite-variation source is

    B^U=-int 1_(0<Y_-<=1)dA+C^--C^+.

Consequently E_Q TV(B^U)<=E_Q(A_T+C^-_T+C^+_T)<=C alpha.
Multiplication by 1-2I gives the identical total-variation bound for
the source B_alpha^Q of b_alpha. Compensated jump corrections are
continuous because the jump compensator has a dt density; continuous
martingale local times and A are continuous as well. Thus the source
has exactly the continuous-BV convention required in MRP7/SFC.

Furthermore U<=Y+dist(Y,[0,1]), so

    E_Q U_t<=E Y_0+E_Q dist(Y_t,[0,1])<=C alpha.

For completeness the bounded clipped field supplies its own energy
bound without multiplying an unbounded Y by dA. Applying Ito to
U(1-U), retaining its full martingale bracket, gives

    E_Q [N^U]_T
       =E U_0(1-U_0)-E_QU_T(1-U_T)
                         +E_Q int(1-2U_-)dB^U
       <=E U_0+E_Q TV(B^U)<=C alpha.                   (SMT3.2)

The square-jump compensator is the full actual Gamma_(K-J)b integral,
and is bounded by this bracket even if U has a continuous martingale
part. Stable comparability also gives Gamma_K b<=
(Lambda/lambda_0)Gamma_(K-J)b. This proves SMT1.3.

## SMT4. Exact remaining obligation

The clipped field is unchanged and keeps its exact global sharp modulus.
The same initial tag, stable characteristics and normalized moments are
retained. Thus the actual microscopic mixed-current and information
compactness arguments may be applied with structural constants after
these sign changes, rather than with exp(qT)-inflated constants.

The control only sets a baseline on outward paired increments of the
UNCLIPPED profile. Inward second differences can persist through
vanishing profile perturbations; ICP supplies a frozen diagnostic for
the analogous clipped sign. No convergence of their coefficient pattern,
no vanishing macroscopic current, and no Borel spatial-label rigidity
is concluded. The next task remains to use actual kinetic propagation
or a compensated selected-jump identity on this strengthened family.
