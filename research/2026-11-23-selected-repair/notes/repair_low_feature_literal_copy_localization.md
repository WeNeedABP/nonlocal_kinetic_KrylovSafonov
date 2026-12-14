# Low-feature localization of the literal whole covariance copy

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **LCP37**.
Status: proved exact Fisher-path decomposition and full capped-copy
error bound. The remaining high-feature Fisher copy has not been
paid by a physical reserve.

## 1. Sources and the same-prior object

Use LFC37, `repair_low_feature_complete_colored_current.md`, exact
`7254636af6f7e1bd2ce2bec8d16a02e6d3ea8b66`; IFL37, exact
`e627cd588e8adbd65ec8c1671442d770280ae0ad`; and IPS37, exact
`c103119baed43cb1f5f2a570e81fc4090db1ed8b`. Their full IPF,
Gaussian, source and actual-law dependencies are recorded there.

Fix one actual time, its actual finite source measure mu of mass M,
and its actual cap fields u_i in [0,1]. During a covariance copy
these fields and the physical law are held fixed. Let b(z) be either
the weighted base u_0^r+u_1^r or the unweighted base 1; only
0<=b<=1 and a positive base mass are used below.

For a positive covariance Gamma, a fixed jump map L, and s>=0 put

    Gamma_s=Gamma+2sLL^T, K_s=K_(Gamma_s),
    P_s=K_s(b mu), P_(0,s)=K_s mu, a_(i,s)=K_s(u_i^k mu),
    a_(i,e,s)=a_(i,s)+e P_s,
    R_(i,e,s)=P_s^(1-p)a_(i,e,s)^p,
    N_e(s)=sum_i int R_(i,e,s)-2e^p int b dmu.               (C1)

Here 0<p<=1/2, kp>=1 and e>=0. For e=0 the last subtraction is
zero and slots of zero mass are omitted. For e>0 this is the exact
intrinsic-floor objective. The same prior occurs in every slot and
at every s. There is no independent receiving law or new classifier.

## 2. The exact optimized copy as a positive Fisher path

At output y, let Q_b be the posterior of b mu under K_s, and Q_ie
the posterior of (u_i^k+e b)mu. Let

    xi_s=Gamma_s^(-1/2)(y-z),
    m_b=E_(Q_b) xi_s,       m_ie=E_(Q_ie) xi_s.

The exact Gaussian heat derivative of the geometric perspective is

    dN_e(s)/ds=p(1-p)sum_i int R_(i,e,s)
          |L^T Gamma_s^(-1/2)(m_ie-m_b)|^2dy.               (C2)

The factor 2 in Gamma_s makes the coefficient in C2 p(1-p),
without an extra one-half. The linear subtraction in C1 has zero
copy. Formula C2 differentiates the OPTIMIZED value, so its finite
integral already includes the whole receiving-decision adaptation.
It is not the possibly divergent positive part of an old Euler test.

Gaussian score identities and integration by parts prove C2 first
for positive bounded slots with finite phase support. Approximation
then gives the same identity for finite actual measures: the own-noise
estimates in Section 3 bound its integrand by C kappa_s^2 M at each
positive covariance. These bounds also justify the finite covariance
path limit. No source phase first moment is required.

Fix 0<theta<=1 and split, inside the ACTUAL posterior,

    v_(i,low)=a_(i,e,s)^(-1)
        K_s[1_(u_i<=theta)u_i^k(xi_s-m_b)mu],
    v_(i,high)=a_(i,e,s)^(-1)
        K_s[1_(u_i>theta)u_i^k(xi_s-m_b)mu].                (C3)

The floor contribution cancels exactly against m_b, so

    m_ie-m_b=v_(i,low)+v_(i,high).                          (C4)

The source cutoff in C3 is held fixed during this covariance path.
No derivative of a calendar-time cutoff is introduced.

## 3. Low-vector cost under its literal Euler weight

Cauchy under Q_ie gives

    |v_(i,low)|^2
      <=a_(i,e,s)^(-1)
                   K_s[1_(u_i<=theta)u_i^k|xi_s-m_b|^2mu]. (C5)

The missing source-mass factor in this estimate is at most one.
For 0<lambda<1/2, the same-prior Holder proof in LFC gives

    int P_s^(1-p)a_(i,e,s)^(p-1)
           K_s[1_(u_i<=theta)u_i^k exp(lambda p|xi_s|^2)mu]
                                <=C_lambda theta^(kp) M. (C6)

Indeed u_i^k<=theta^(kp)u_i^(k(1-p)) on the low set. Holder
produces a_(i,s)^(1-p)B_lambda^p; the factor
a_(i,e,s)^(p-1) is no larger than a_(i,s)^(p-1), so that slot
cancels. Integration uses P_s<=P_(0,s) and the exact Gaussian
integral of B_lambda. Thus the own-noise square in C5 costs at
most C theta^(kp)M/p.

For the base-noise term, Holder without the exponential gives

    P_s^(1-p)a_(i,e,s)^(p-1)
                    K_s[1_(u_i<=theta)u_i^k mu]
                     <=theta^(kp) P_s^(1-p)P_(0,s)^p.      (C7)

The base posterior has the following separate, correctly weighted
Gaussian moment:

    int P_s^(1-p)P_(0,s)^p
                exp(lambda(1-p)|m_b|^2)dy<=C_lambda M.     (C8)

To prove it, Jensen first replaces m_b by its own posterior noise.
Since 0<=b<=1, conditional Holder bounds

    E_(Q_b) exp(lambda(1-p)|xi_s|^2)
                         <=P_s^(-(1-p))B_lambda^(1-p).

Multiplication by the LITERAL weight in C8 cancels P_s. A final
Holder inequality and Gaussian integration prove C8. Consequently
the base-noise square in C5 costs at most C theta^(kp)M/(1-p).

Combining C5--C8 gives

    p(1-p)sum_i int R_(i,e,s)
        |L^T Gamma_s^(-1/2)v_(i,low)|^2dy
                          <=C theta^(kp) kappa_s^2 M,
    kappa_s=||Gamma_s^(-1/2)L||.                           (C9)

All constants are independent of p,e,k,theta, the source rarity,
and the actual posterior. The dependence on the fixed Gaussian
dimension is harmless. Taking theta=1 also proves the full Fisher
integrability used in C2. The same proof applies to the high vector
without its small theta factor, so all following copies are finite.

## 4. Exact high-copy interface and every capped variance mark

For epsilon>0 define the positive high-vector Fisher quantity

    H_high(s)=p(1-p)sum_i int R_(i,e,s)
          |L^T Gamma_s^(-1/2)v_(i,high)|^2dy.               (C10)

Young's inequality, C2 and C9 imply

    dN_e(s)/ds<=(1+epsilon)H_high(s)
                +C(1+epsilon^(-1))theta^(kp)kappa_s^2 M.   (C11)

Let the literal variance cap at the current absolute boundary time
be B>0, fixed before selecting the physical law. The WHOLE copy is

    Copy_e=c_obs int_0^infinity
           [N_e(a wedge B)-N_e(0)]nu_beta(da),
    nu_beta(da)=beta/Gamma(1-beta) a^(-1-beta)da,
    beta=sigma/2.                                         (C12)

Define Copy_high by replacing the bracket in C12 with
int_0^(a wedge B) H_high(s)ds. Every actual capped mark is still
present, including the tail of marks above the cap. By C11,

    Copy_e<=(1+epsilon)Copy_high
       +C(1+epsilon^(-1))c_obs theta^(kp)kappa_0^sigma M.    (C13)

For completeness, the rank-update formula gives exactly

    kappa_s^2=kappa_0^2/(1+2s kappa_0^2).

Therefore int_0^a kappa_s^2ds=(1/2)log(1+2a kappa_0^2),
whose integral against nu_beta is C_beta kappa_0^(2beta).
The capped integral is bounded by this full integral; the cap
tail has been included before taking the bound. This proves C13
without a small-mark approximation or a frozen-Euler subtraction.

## 5. Scaled-cap average and what remains

For the IPS observer c_obs=c_*p^beta and Gamma_p=p Gamma_*,
including an allowed deterministic covariance floor, its inverse
clock gives

    E Copy_e<=(1+epsilon) E Copy_high
              +[C(1+epsilon^(-1))theta^(kp)M]/tau.          (C14)

Together with LFC, both the low-feature complete colored physical
debit and the low-vector part of the ACTUAL whole copy are now
exponentially suppressed as kp increases, for fixed theta<1.
The physical scalar source and any baseline calendar cost remain
exactly those recorded in LFC and the declared objective's ledger.

Copy_high is a precise positive remainder on the same actual prior
at every receiving covariance Gamma_s. It is NOT the covariance
copy of a newly fitted high-only functional, and it is not evaluated
only at Gamma_0. A physical reserve has not yet been proved to pay
(1+epsilon)Copy_high. The live base current, if present, and the
high-feature physical receiving expression must still be allocated.
Thus C14 is a complete low-feature copy interface, not a completed
shared-receiver/copy theorem or a regularity result.
