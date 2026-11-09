# A folded common-field control pays raw drift and branch changes

Date: 2026-11-09 UTC. Author: `/root/cohort_decoder`.
Abbreviation: FCT.
Status: **proved auxiliary actual-law construction; independent audit
requested.** The correction to the original row is a function of the
current common field, rather than the immutable tag. The original relaxed
row can still depend on history and on the initial tag. No common Markov
semigroup or communication estimate is asserted.

Frozen inputs: MRP `24bf43568433987c8b6f000bae1ca60d227d8b25`;
TSC `1e1aabb824239c92006303a1ae982093520012d7`;
AHB `1f03dfed40ed048469ae409ca9921d6bc36be82c`;
FPC `8dcb6f7d2ef624616b507502bda9ad713c949e3e`;
TSF `df02722e5b0d204c4f8293b20a1d6e918068852d`.

## 1. Finite-annulus control by a concave tent

Use MRP's ORIGINAL actual law P, its ancient continuous raw field U,
and the prescribed initial pair (Z_0,I). In the reflected convention,
X'=V and U(t,Z_t) is a true square-integrable P-martingale. Set

    d(u)=min(u,1-u)=1/2-|u-1/2|,
    s(u)=+1 for u<=1/2, and s(u)=-1 for u>1/2.             (FCT1)

The value +1 at the cusp is a supergradient of d and ensures s^2=1.
Let c=lambda/2 and E_n={1/n<=|w|<=n}. Change the original predictable
even multiplier k to

    k_n^F(t,w)=k_t(w)-c s(U(t,Z_(t-)))
                        sign(delta_w^2 U(t,Z_(t-)))1_(E_n)(w).
                                                               (FCT2)

This is TSC's legitimate finite-annulus likelihood construction, with
its sign now chosen from the current field. It retains
lambda/2<=k_n^F<=Lambda+lambda/2, evenness, zero symmetric-truncation
velocity drift, the exact initial tagged law, and the true post-jump
states. Its likelihood constants may depend on n and are not used in
any native estimate.

The likelihood product rule for the actual raw martingale gives

    U_t=U_0+N_t^n-int_0^t s(U_(r-))dA_r^n,
    A_t^n=(c/2)int_0^t int_(E_n)|delta_w^2 U(r,Z_r)|nu(dw)dr.
                                                               (FCT3)

The possible continuous martingale part of U has zero covariation
with the purely discontinuous likelihood. No differentiability of U
or pointwise convergence of a selected kernel is needed.

Concave Tanaka gives, with H_t=d(U_t),

    H_t=H_0+N_t^{H,n}-A_t^n-C_t^n,       C^n increasing.
                                                               (FCT4)

Here C^n includes the continuous local-time contribution and the
predictable compensator of the nonnegative jump remainder

    J_d(a,b)=d(a)+s(a)(b-a)-d(b)>=0.                       (FCT5)

Thus the cusp term has a favorable sign and is retained.

There is a particularly useful pair of additional supermartingales:

    S_+(U)=d(U)+U=2min(U,1/2),
    S_-(U)=d(U)-U=min(0,1-2U).                            (FCT6)

Their decreasing predictable clocks are, respectively,

    dK_+^n=(1+s(U_-))dA^n+dC^n,
    dK_-^n=(1-s(U_-))dA^n+dC^n.                          (FCT7)

Both coefficients are nonnegative. These identities are in the
filtration retaining I, even though the correction FCT2 does not use I.

## 2. Native estimates before the limit

Write O_* = sup_(t<=T) dist(U_t,[0,1]) and

    D=D_alpha(T)=alpha[1+log(2+T)](2+T)^(alpha/sigma).

AHB's range estimate uses only the fixed stable upper bound, so
||O_*||_2<=C D holds directly under every law FCT2, uniformly in n.
Moreover d(U_0)<=|U_0-I|, while H>=-O_* and H<=1/2. If
K^n=A^n+C^n, optional sampling in FCT4 gives

    E K_T^n <= E H_0+E O_* <= C D.                        (FCT8)

In particular a negative initial folded value causes no difficulty;
only the upper estimate on its expectation is used. At bounded
localizations, integration by parts in K^n H gives

    E(K_T^n)^2/2
       =E int_0^T H_t dK_t^n-E[K_T^n H_T]
       <=(1/2)E K_T^n+E[K_T^n O_*].                      (FCT9)

All these compensators are continuous: the jump compensator has a dt
density, and local time is continuous. The quadratic inequality and
Fatou imply E(K_T^n)^2<=C(D+D^2). The raw drift in FCT3 has variation
A^n<=K^n. These estimates do not contain an annulus jump rate.

## 3. A closed limiting formulation with raw BV domination

Take n to infinity at fixed alpha, retaining the initial tag, complete
phase path and relaxed control as in MRP4/TSC3. The native moment
envelopes supply the same uniform integrability used there. The
functions H,S_+,S_- are continuous with the allowed raw growth.
Consequently their class-D supermartingale inequalities pass to the
limit, including against tests of the past initial tag and control.

For every fixed finite annulus E_m, H+C_m is also a supermartingale,
where

    C_m(t)=(c/2)int_0^t int_(E_m)|delta_w^2 U(r,Z_r)|nu(dw)dr.

Indeed this was true for all n>=m. Fixed-annulus continuity, compact
localization and the spare phase moment justify its passage exactly
as in TSC3. Monotone convergence pays the full curvature clock.

Let the canonical Doob--Meyer decompositions of S_+ and S_- have
increasing continuous predictable clocks K_+ and K_-. Define

    K=(K_++K_-)/2,             B=(K_--K_+)/2.

Their difference and sum give on this ONE limiting actual law

    U_t=U_0+M_t+B_t,
    H_t=H_0+M_t^H-K_t,
    |dB|<=dK,
    dK >= (c/2)int |delta_w^2 U(t,Z_t)|nu(dw)dt.          (FCT10)

The variation domination is pathwise, since it is the difference of
two increasing measures divided by two. No convergence of the cusp
sign, of A^n, or of the individual finite-annulus drift densities is
asserted. Extra limiting decreasing drift is allowed. There are no
predictable phase jumps, and continuity of U makes the displayed
predictable clocks continuous, by the same argument as TSC3.

The range estimate, FCT8--9 and the identities in FCT10 give

    E K_T + E TV(B;[0,T]) <= C D,
    E K_T^2 <= C(D+D^2),
    E int_0^T int |delta_w^2 U|nu(dw)dt <= C D.           (FCT11)

The true square-integrable raw martingale is M=U-U_0-B. In particular
this construction has paid raw BV even though the limiting raw drift
need not have a fixed sign for either immutable tag.

As in AHB5, diagonal compactness on successive finite horizons yields
one law on [0,infinity), with all these bounds on its actual finite
restrictions. No consistency of the finite-annulus approximations is
assumed before this diagonal construction.

## 4. Both initial colors persist; the full clipped energy is paid

Let F=clip_[0,1]U. For either initially measurable tag, the elementary
comparison with the unbounded affine deficit gives

    E|F_t-I| <= E|U_0-I|+E TV(B;[0,t])+E O_* <= C D.
                                                               (FCT12)

This is also valid after conditioning on I and multiplying back by
its initial mass. Initial tag masses themselves are exactly preserved.
The argument does not infer persistence merely from H being near zero:
that would permit a switch from one end of [0,1] to the other. The
raw drift domination in FCT10 is the additional ingredient.

Tanaka at 0 and 1 gives convexity compensators C^- and C^+ with
E C^-_T+E C^+_T<=2E O_*+2E TV(B). Thus

    F_t=F_0+M_t^F+B_t^F,
    E TV(B^F;[0,T]) <= C D,
    E[M^F]_T <= C D.                                    (FCT13)

For the last estimate apply the square identity to F-I, using
(F-I)^2<=|F-I| and |F-I|<=1. The full bracket includes any continuous
martingale part. It pays the actual full clipped jump energy under
the limiting row. Similarly FCT11 and the L2 range bound give

    E[M]_T <= C(D+D^2),
    E int_0^T int |Delta_w U|^2 k_t^F(w)nu(dw)dt
                                              <=C(D+D^2). (FCT14)

For example, the terminal second moment of U-I is bounded by the
clipped error, the overshoot and its square; the correction B has
second moment bounded by K_T^2. This verifies square integrability
before using the martingale isometry.

## 5. The cusp pays actual buffered branch changes

Apply concave Tanaka again to the limiting raw decomposition. If
C^d is its full nonnegative concavity compensator, uniqueness gives

    dC^d=dK+s(U_-)dB,          0<=dC^d<=2dK.             (FCT15)

This factor two is retained; one need not identify C^d with a limit
of C^n. In particular

    E sum_(s<=T) J_d(U_(s-),U_s) <= E C_T^d <= C D.       (FCT16)

For a jump crossing from the lower side of the cusp to the upper,
J_d=2(U_s-1/2); in the reverse direction J_d=2(1/2-U_s).
Fix 0<eta<1/2. Every actual jump from U_(s-)<=eta to
U_s>=1-eta, or conversely, costs at least 1-2eta. Hence

    E[number of those buffered crossing jumps up to T]
                                  <= C D/(1-2eta).      (FCT17)

Continuous crossings are not omitted: their local-time contribution
is in C^d and their full martingale energy is in FCT13. More generally
let N_eta count successive completed alternating passages of F
between [0,eta] and [1-eta,1], starting after its first visit to either
set. For any finite collection of the corresponding disjoint stopping
intervals, each completed F increment has size at least 1-2eta.
Either its B^F increment has variation at least (1-2eta)/2, or its
M^F increment has absolute value at least that amount. Summing, using
the martingale square identity on the disjoint stopping intervals,
and then monotone convergence gives

    E N_eta <= C D/(1-2eta)^2.                           (FCT18)

Thus this is an actual pathwise branch-change budget, including
continuous motion and arbitrary intervening small jumps. It is not
a count of large velocity jumps that remain in the same branch.

## 6. True source POST budgets and common-field censoring

Because the limiting row still has its fixed stable lower bound,
choose the fixed common even finite source gamma_H=kappa_H p_H as
in TSF. Conditional on an actual POST history at time s, the same
supermartingale argument on [s,t] yields

    E[K_t-K_s | F_s] <= d(U_s)+E[future range overshoot | F_s].
                                                               (FCT19)

The right side is nonnegative by the identity. For tag I,
d(U_s)<=I+(1-2I)U_s. Combining FCT19 with |dB|<=dK gives
the conditional future own-deficit, curvature and clipped estimates
with the usual corrected own POST height and range envelope. Thus
the first-source even pairing and the age-integrated second-source
arguments of TSF apply to this SAME law. Initial and later source
faces, actual exits and overshoots are retained. No deterministic-age
receiving curvature estimate is asserted.

There is also a tag-independent counterpart of FPC. On a finite outer
region |w|>rho delete only the even background density

    h_rho=(K_t^F-gamma_H)1_(|w|>rho)
                         1_(delta_w^2 d(U)(t,Z_(t-))>0). (FCT20)

Here K_t^F denotes the full Lebesgue jump density. Finite-channel
censoring is legitimate, preserves gamma_H, and yields

    H=H_0+martingale-K^rho,
    K^rho=K+int L_(h_rho)H dt >=K,
    U=U_0+martingale+B^rho,
    dB^rho=dB-L_(h_rho)U dt.                             (FCT21)

Since |L_(h_rho)U| <= C int |delta_w^2 U|nu,

    |dB^rho| <= C dK^rho.                               (FCT22)

Consequently the direct range/supermartingale proofs above retain
all native expectation bounds uniformly in rho. The lower stable
floor is lost on the removed outer directions, exactly as in FPC;
only the common finite source remains there. The potentially
exponential survival-density bound is not used to transfer budgets.

Every retained outer background pair now satisfies

    d(U(t,z+w))+d(U(t,z-w))<=2d(U(t,z)).                 (FCT23)

This preserves proximity to the UNION of the two raw branches.
FCT12--18, reapplied using FCT21--22, additionally pay switches of the
immutable initial branch. Thus low folded receiving height is not
silently identified with low own receiving height.

The remaining obstruction is spatial. Even a jump with zero change
of U can change velocity and every subsequent position. Neither
FCT18 nor FCT23 pays the oblique terminal forecast in TSF/RLE. The
base relaxed row may also still depend on history and on I; replacing
it by a common Markov future would require a separate valid theorem.
The positive result here is the common-field correction, its closed
two-supermartingale limit, pathwise raw-BV domination, and the genuine
branch-change budget on one actual law.
