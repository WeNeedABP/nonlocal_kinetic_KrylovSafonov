# Original-prefix entropy comparison from the matched union value

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **OPE34**.
Status: a finite, time-averaged source-matched entropy comparison.
It avoids differentiating the moving posterior tests or assuming
FEC's separate global contact majorant. Its explicit same-test
global value-gap premise must hold on the declared objective
horizon. It is not a physical entropy-production lower bound.

Complete inputs: UJT34
**ac5e9ed1f65ff7e9b55c7dbab424bbd80202a639**; CTR34
**4342c8cd243cf1c2dd6b3fac1056c0e0a9a1689c** and audit
**2426fbd6c4d3697cfece469bbbe62f7139a891ac**; TDM34
**43afa6091f14aae41fa36271ed6ea1facb5b59d5**; SHS34
**0ddfcfc7eb8586835fb960a6539e83c024688fa4** and audit
**7127ef9a4f6d0d28a9aefb94cba5fbded7d1943c**; FEC34
**95763b4ee3fc4e036cdf444bd51c67600a77b120**; SCV34
**d1428e7924750c3e4a340ed02be04f51b50b05ec**.

## 1. Fix the actual data and the exact additional premise

Use SHS's calibrated feasible actual family on [0,T], with
omega=1, allowance d=d_alpha, and the actual tests f_i=K_t^*T_i.
Assume its SAME-test global union Lagrangian deficit is at most
Delta, exactly UJT U1. This is a substantive premise: the older
buffered UCO Taylor proof alone did not assert it at the full
resource endpoint. No endpoint extension is inferred here.

Let tau<=C alpha be that multiplier, psi_i,j its SAME-data union
gauge, and a_i,alpha(t) the phase-flat fixed-alpha limit in CTR.
Write

    H(t)=sum_i int F_i,j(t,z)mu_i,j(t,dz),
    g_i=f_i+tau chi A_i-tau F_i,     chi=T-t.

The exact actual resources are

    int_0^T H(t)dt<=C+d,
    int_0^T int P(t,z)sum_i mu_i,j(t,dz)dt<=C,           (P1)

and the complete frozen own-height exit debt is bounded by SHS.
The original fields satisfy |A_i|<=A_hat+o_j. Fix a nonnegative
smooth time weight eta supported strictly inside (0,T), and
take h>0 small enough that t+h remains in a fixed interior
time interval for t in its support.

From the actual sender mu_i,j(t), evolve the bounded original
finite-annulus reference kbar_j for a duration s<=h, stopping
at its OWN true source-box exit. Let nu_i,j^(t,s) be its live
law. The reference satisfies ell<=kbar_j<=Lambda and its full
F-source discrepancy from k_j tends uniformly to zero at the
fixed classical stage, as in NSW. Its calendar time is t+s.

## 2. Endpoint traces and prefix exits have an O(tau) price

The reference's bounded row and the fixed coercive P imply

    int dt E_(mu_j(t)) sup_(0<=s<=h)
                [1+|X_s|^beta_P+|V_s|^beta_P]<=C,       (P2)

where the time integral is on a fixed interior interval. This
is an INTEGRATED sender-time bound from P1, not a pointwise
moment assumption. Take 2alpha<beta_P<min(1,sigma).

TDM's surviving O(tau) phase-modulus floor is independent of
the chosen starting compact: it comes only from the bounded
original A difference. Its other compact-dependent terms vanish
in the fixed-alpha, fixed-displacement, j-first order. Thus CTR
first gives its O(tau) trace on any fixed compact.

To remove that compact, use the exact value bounds

    -tau chi F_i,j<=psi_i,j<=C,
    alpha H_i,j(z)<=C(1+|z|)^(2alpha).                (P3)

For any carrier with mass<=1 and the integrated P moment in
P1 or P2, its far-phase |psi| contribution is at most

    C R^(-beta_P)+C(tau/alpha)R^(2alpha-beta_P)+C tau. (P4)

The last term bounds tau times its entire P moment; no uniform
integrability of P itself is asserted. After j-first and then
R-to-infinity, CTR therefore gives

    int dt int |psi_i,j(t,z)-a_i,alpha(t)|rho_i,j(t,dz)
                                              <=C tau+o_j(1) (P5)

in limsup for the actual carrier and for every original-prefix
endpoint carrier at the relevant shifted time. All limits below
use this stated fixed-alpha subsequence; P5 is not a uniform
finite-j pointwise error.

The same moment calculation pays the prefix's literal true exit.
Its H part has expectation, after multiplication by tau chi,
at most C(tau/alpha)R_j^(2alpha-beta_P), which vanishes at fixed
alpha. Its P part costs at most C tau by P2. Hence the integrated
prefix dual exit price is

    tau int dt E_(mu_j(t))[chi(exit)F_i,j(exit);exit<=t+h]
                                               <=C tau+o_j(1). (P6)

The actual and prefix lost masses tend to zero on these interior
time intervals by coercivity and P1--2. Their bounded a_i,alpha
mass corrections therefore vanish. Every receiving overshoot
is retained in P4--6.

## 3. Subtract two exact finite backward comparisons

First use the finite comparison values psi_i,N of UJT, so that
there is no union martingale assumption. Along the actual row,
their nonnegative Bellman slack has total expectation <=Delta.
Along the original reference they satisfy the dynamic inequality.
Subtracting the two formulas from the SAME sender at time t gives

    int_0^h sum_i <nu_i^(t,s)-mu_i(t+s),g_i(t+s)>ds
      <=sum_i <mu_i(t+h)-nu_i^(t,h),psi_i,N(t+h)>
        +S_N(t,h)
        +tau PrefixExit(t,h)-tau ActualExit(t,h).       (P7)

Exit quantities here are the literal chi(exit)F(exit). Both are
nonnegative. The actual term is favorable. Moreover

    int eta(t) S_N(t,h)dt<=h ||eta||_infinity Delta.     (P8)

Send N to infinity only in the comparison values. Their common
growth and the unchanged actual/reference carriers justify this
passage at the finite classical stage; alternatively use the
monotone values and the displayed integrable negative bound.
Now apply P5--6 and discard only the favorable actual exit term.

## 4. The full height difference cancels after smooth time averaging

The actual future tests are used solely as admissible concave
upper bounds for the reference-prefix entropy. Thus

    M_(t+s)(nu^(t,s))<=sum_i <nu_i^(t,s),f_i(t+s)>,
    M_(t+s)(mu(t+s))=sum_i <mu_i(t+s),f_i(t+s)>.

Expand g in P7. The bounded ORIGINAL A difference costs at most
C tau h after integration in t. Original-reference stopped
Dynkin and nonnegativity of its exit height give

    sum_i <nu_i^(t,s),F_i(t+s)><=H(t)+C s+o_j(s).

Therefore the remaining height term is bounded above by

    tau int eta(t)int_0^h [H(t)-H(t+s)]dsdt+C tau h^2.

Extend eta by zero. Changing the integration variable in the
second H term gives the exact expression

    int H(r)int_0^h [eta(r)-eta(r-s)]dsdr.

Its absolute value is at most
(h^2/2)||eta'||_infinity int H <=C_eta h^2(d+1).
No time regularity of H, f, the actual source row, or a_alpha
has been assumed.

Combining P5--8 and dividing by h yields, after the declared
fixed-alpha classical/box limits,

    int eta(t)(1/h)int_0^h
       [M_(t+s)(nu^(t,s))-M_(t+s)(mu(t+s))]dsdt
      <=C_eta[tau/h+tau h(d+1)+tau+Delta].             (P9)

This is a one-sided finite original-prefix entropy comparison.
The SAME future observation functional is used on both pairs.
There is no derivative of a moving posterior and no unproved
global majorant f<=tau F+b inserted into the proof.

## 5. A mesoscopic scale below the calibrated common level

Suppose d=alpha^(-kappa), tau<=C alpha, and Delta is chosen
o(alpha^2 d^2). Taking

    h=d^(-1/2)=alpha^(kappa/2)

in P9 gives the error

    C alpha sqrt(d)+Delta
                        =O(alpha^(1-kappa/2))+Delta.    (P10)

For kappa>2/3 this is o(alpha^2 d^2), because
1-kappa/2>2-2kappa. The scale remains positive at each fixed
alpha, before the box and finite-comparison limits; it is
then sent to zero with alpha. The whole trace/prefix limit
order above is necessary for this choice.

P9--10 provide an exact source-matched conversion at the scale
of the common dual level. They do not say that the left side
is positive or bounded below. Establishing a quantitative
physical entropy/communication gain for this ORIGINAL prefix,
or another original kinetic contact inequality that contradicts
P9, remains the substantive target-closing obligation. No
generic phase density or receiving-carrier substitution has
been used to manufacture that missing lower bound.
