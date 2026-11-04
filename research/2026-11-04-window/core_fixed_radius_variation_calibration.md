# Actual positive fixed-core work can be large for uniformly tiny classical profiles

Date: 2026-11-04. Author: /root/core_response.
Status: complete auxiliary proof; independent audit requested.
Abbreviation: FVC. This is NOT a counterexample to the target.

## Statement and scope

Fix d=1, 0<sigma<2, 0<lambda<=Lambda, T>0 and r>0.
Write nu(dw)=|w|^(-1-sigma)dw, let L be its even generator,
and put l=lambda/2, u=Lambda+l. Choose one fixed a in [lambda,Lambda].
For every integer N>=1 and every 0<epsilon<=1/3 there is a bounded
globally smooth, spatially independent classical profile W_(epsilon,N)
on [0,T] x R_x x R_v such that

    partial_t W+a L W=0,               epsilon<=W<=3epsilon.

Start with I=0, X_0=0, and V_0 uniform on one interval of length 2pi.
Construct exactly the FCS finite-core sign law Q^r:

    a^r(t,v,w)=l                                   if |w|<=r,
    a^r(t,v,w)=l                                   if |w|>r and delta_w^2 W>=0,
    a^r(t,v,w)=u                                   if |w|>r and delta_w^2 W<0.

Its potential proposal rate is M_r=(u-l)nu(|w|>r). Define its ACTUAL
positive core work

    K_(epsilon,N,r)=E_(Q^r) integral_0^T (R_r(t,V_t))_+dt,
    R_r=(1/2) integral_(|w|<=r) (l-a)delta_w^2 W nu(dw).

There are positive constants c_r,C_r depending only on the displayed
fixed data, not epsilon or N, such that

    K_(epsilon,N,r) >= c_r epsilon sqrt(N)-C_r epsilon.       (FVC1)

In contrast, the original additive a-law makes W(t,V_t) a true bounded
martingale, with zero classical source, wrong-color mean at most
3epsilon, zero overshoot outside [0,1], and total original jump energy
at most 9epsilon^2. Thus none of these original budgets alone implies
a vanishing positive core response on Q^r.

For epsilon_j->0 and N_j>=epsilon_j^(-4), the work in (FVC1) tends
to infinity while those budgets vanish. Every individual example has
a finite trigonometric expansion and is genuinely classical.

Missing target premises are essential: this is a ONE-color family,
has no normalized opposite anchor, and does not have the full ancient
sharp-profile package. Its terminal-scale oscillations can be arbitrarily
fine. This construction does not refute the proposed estimate for the
specific LFR/TCO family and does not refute the target Holder theorem.

## 1. A bounded trigonometric polynomial with many sizeable bands

All torus norms below use normalized Haar measure dv/(2pi).
Set theta=N^(-1/2), c=cos(theta), s=sin(theta).
Choose positive integers n_1,...,n_N with n_j=n_1 B^(j-1), where the
integer B will be chosen sufficiently large below. Let

    F_j(v)=product_(k=1)^j [c+i s cos(n_k v)],       F_0=1,
    g_N(v)=Im F_N(v).

Every factor has modulus at most one, so |g_N|<=1. Telescoping the
recursion gives the exact decomposition

    g_N=sum_(j=1)^N b_j,
    b_j=c^(N-j)s cos(n_j v) Re F_(j-1)(v).          (FVC2)

The degree D_(j-1)=sum_(k<j)n_k is at most n_j/(B-1).
For B>=5, b_j has frequencies only in the two bands
| |m|-n_j |<=D_(j-1), with no zero frequency.

Superlacunarity n_k>sum_(h<k)n_h implies that no nonempty signed sum
of distinct n_k is zero. Therefore the constant Fourier coefficient of
Re F_(j-1) is exactly c^(j-1). Also the degree of (Re F_(j-1))^2 is
less than 2n_j. Orthogonality then gives

    ||b_j||_2^2
      =(1/2)c^(2(N-j))s^2 ||Re F_(j-1)||_2^2
      >=(1/2)s^2 c^(2N-2).

Since ||b_j||_infinity<=s,

    ||b_j||_1 >= (1/2)s c^(2N-2) >= c_0/sqrt(N),    (FVC3)

where one can take c_0=e^(-2)/4. Indeed sin(theta)>=theta/2 and
cos(theta)>=1-theta^2/2>=exp(-theta^2) for 0<=theta<=1. For the
last inequality, z -> 1-z/2-exp(-z) is concave on [0,1] and is
nonnegative at both endpoints, hence throughout the interval.

The Fourier l1 norm of each band is at most

    ||hat b_j||_l1 <= s(c+s)^(j-1)c^(N-j) <= exp(sqrt(N))=:A_N.

This deliberately crude bound will be enough because B is free.

## 2. The stable semigroup detects one band on each disjoint time slab

There is a finite positive kappa_sigma such that

    L exp(imv)=-kappa_sigma |m|^sigma exp(imv).

Let P_tau=exp(a tau L), and put b=a kappa_sigma.
Choose n_1 so that 2/(b n_1^sigma)<=T/2, and set

    J_j=[1/(b n_j^sigma), 2/(b n_j^sigma)].

Choose B^sigma>2 so these intervals are disjoint.
For tau in J_j and frequencies in the jth band, write m=n_j x in
absolute value and q=b tau n_j^sigma in [1,2]. On x in [3/4,5/4],

    d/dx [x^sigma exp(-q x^sigma)]
       =sigma x^(sigma-1) exp(-q x^sigma)(1-q x^sigma).

Its absolute value is <=12 for 0<sigma<2. Hence

    || L P_tau b_j
        +kappa_sigma n_j^sigma exp(-b tau n_j^sigma)b_j ||_infinity
      <=12 kappa_sigma n_j^sigma A_N/(B-1).          (FVC4)

Every earlier band has frequencies <=2n_(j-1), so

    || L P_tau sum_(k<j)b_k ||_infinity
       <=kappa_sigma n_j^sigma N A_N (2/B)^sigma.   (FVC5)

Every later band has frequencies >=n_(j+1)/2. If (B/2)^sigma>=1,
the function y exp(-y) is decreasing for y>=1 and therefore

    || L P_tau sum_(k>j)b_k ||_infinity
      <=kappa_sigma n_j^sigma N A_N
          (B/2)^sigma exp[-(B/2)^sigma].             (FVC6)

Choose the integer B>=5 sufficiently large that

    12 A_N/(B-1)
    +N A_N (2/B)^sigma
    +N A_N (B/2)^sigma exp[-(B/2)^sigma]
                  <= e^(-2)c_0/(2sqrt(N)).          (FVC7)

Such a B exists for each finite N and sigma. This is an explicit finite
choice; it does not depend on epsilon or the later stochastic law.
Equations (FVC3)-(FVC7) give, throughout J_j,

    || L P_tau g_N ||_1
       >=kappa_sigma n_j^sigma e^(-2)c_0/(2sqrt(N)).

Integrate over J_j, whose length is 1/(a kappa_sigma n_j^sigma),
and sum the disjoint slabs:

    integral_0^(T/2) || L P_tau g_N ||_1 d tau
                        >= c_* sqrt(N)/a,
    c_*=e^(-2)c_0/2>0.                              (FVC8)

No numerical or asymptotic coverage claim is used here. These are
finite Fourier calculations for each N.

## 3. Removing the fixed coarse tail does not remove this variation

Let L_(<=r) and L_(>r) be the paired even generators on the indicated
mark sets. P_tau is positivity preserving and an L-infinity contraction.
For |g_N|<=1,

    ||L_(>r)P_tau g_N||_infinity<=2q_r,
    q_r=nu(|w|>r)=2r^(-sigma)/sigma.

Thus (FVC8) implies

    integral_0^(T/2)||L_(<=r)P_tau g_N||_1 d tau
                   >=c_*sqrt(N)/a-q_r T.            (FVC9)

Each trigonometric polynomial has mean-zero generator. Consequently
the positive and negative parts of L_(<=r)P_tau g_N have equal
integrals, each exactly half its L1 norm. This identity uses no
pointwise sign approximation.

## 4. Actual finite-core occupation and positive response

Define

    W_(epsilon,N)(t,x,v)
           =epsilon[2+P_(T-t)g_N(v)].

It is smooth, bounded in [epsilon,3epsilon], independent of x, and
satisfies partial_t W+a L W=0 exactly. Since a>l, its core response is

    R_r(t,v)=-(a-l)epsilon L_(<=r)P_(T-t)g_N(v).

The literal FCS construction is the additive l-stable process plus
independent potential proposals of rate M_r. The subevent of NO
potential proposal on [0,t] has probability exp(-M_r t). On this
event the actual velocity equals V_0 plus the additive baseline.
For every periodic nonnegative Borel q,

    E_(Q^r) q(V_t)
       >=exp(-M_r t) integral_Torus q(v)dv/(2pi).    (FVC10)

The right side is exact because V_0 is uniform modulo 2pi and
independent of the baseline. The event concerns potential proposals,
not merely accepted jumps; it does not bias the baseline.

Apply (FVC10) to q=(R_r(t,.))_+, integrate t in [T/2,T], use mean
zero and (FVC9), and obtain

    K_(epsilon,N,r)
      >= exp(-M_r T)(a-l)epsilon/2
                       [c_*sqrt(N)/a-q_r T].

This is (FVC1). All quantities are on the newly constructed actual
Q^r law, so this is not a transfer of an old-law curvature budget.

Under the original additive a-law, Ito's formula makes W(t,V_t) a
bounded martingale. Its bracket is its actual square-jump compensator,
and boundedness gives the stated energy bound. No source correction
or clipping term is present.

## 5. Two strengthened scope tests

**The linear rate is not recovered by the same-time alpha modulus alone.**
For each N let D_N=max(1,||g_N prime||_infinity), and choose

    alpha_N=epsilon_N
      <=min(1/10,1/N,[1+log D_N]^(-2)).

The semigroup contracts the sup norm of the derivative, so uniformly
in t,

    |W(t,v)-W(t,w)|
      <=epsilon_N min(2,D_N|v-w|)
      <=epsilon_N 2^(1-alpha_N) D_N^alpha_N |v-w|^alpha_N
      <=|v-w|^alpha_N.

The last inequality follows from alpha_N log D_N<=1 and
2epsilon_N e<=1. Independence of x gives the complete same-time
kinetic modulus with constant one. Yet (FVC1) implies
K_(epsilon_N,N,r)/alpha_N >=c_r sqrt(N)-C_r ->infinity.
This defeats a generic LINEAR alpha bound even after adding that
modulus. It does not defeat a merely vanishing bound, and the two
normalized opposite anchors are still absent.

**Uniform classical approximation does not control this functional.**
Set epsilon_n=1/(3n), N_n=n^4 and W_n=W_(epsilon_n,N_n).
Then ||W_n||_infinity<=1/n, W_n->0 uniformly on the ENTIRE strip,
and every W_n satisfies the same exact homogeneous additive equation.
Nevertheless K_(epsilon_n,N_n,r)>=c_r n/3-C_r/(3n)->infinity.
Thus a uniform prelimit error and a vanishing classical residual do
not by themselves imply upper semicontinuity of the positive core
work. This is directly relevant to the logical use of LFR1: its
approximation and residual clauses alone do not pay the debt.
It does not show that every possible realization of the zero profile
has large work (the zero realization has zero work), and it does not
exclude choosing better realizations of the true normalized profiles.

## Consequences for the continuation

FVC tests a proposed shortcut, not the normalized research family.
A fixed-core payment theorem needs a genuinely additional input beyond
small original wrong-color mean, small original martingale energy,
zero source, globally tiny range, and the literal finite-core construction.
The old EBN calibration showed that excess activity need not be small;
FVC strengthens this to the adverse POSITIVE CORE WORK itself.

The proof uses a terminal interval with arbitrarily many smoothing
scales. A fixed positive future buffer for a single additive original
row suppresses this construction: standard Fourier multipliers bound
the interior generator by C(buffer)||terminal profile||_infinity.
The general kinetic, rough-row analogue is not proved here. The exact
LFR/TCO ancient normalized premises may exclude FVC and remain the
appropriate load-bearing target.

## References inspected

- ../2026-11-03-evening/defect_finite_core_sign_control_source_gate.md:
  definition and literal construction of Q^r, exact positive core defect.
- ../2026-11-03-evening/counter_extremal_baseline_negative_curvature.md:
  prior one-color activity calibration and its exact scope.
- ../../sharp_profile_relaxed_martingale_realization_20261027a.md:
  the stronger ancient two-anchor input missing from this calibration.
