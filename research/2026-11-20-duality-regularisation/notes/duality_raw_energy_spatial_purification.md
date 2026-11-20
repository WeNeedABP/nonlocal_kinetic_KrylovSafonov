# Full receiving energy yields an original spatial classifier

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **RSP34**.
Status: exact source-relative velocity averaging and an unobserved
spatial quadratic-overlap upper bound. It supplies no spatial
communication lower bound and no generic phase-density estimate.

Complete sources read: RPR34
**8b5104804d244ab94f9702aa14a9b06238b33dad**, GOT34
**083ad87e3b54e5e919023d5fbe7c5ce364a01a7a**, GST34
**fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**, and TNF34
**250428fa0a10d842a2b064b57104de5465d05612**. The original upper-row
velocity-tail estimate is TNF's, not a moment assumption on a new law.

## 1. Receiving averaging on the same physical source

At a fixed time let mu be any finite positive phase measure and let
f(x,v) be a bounded Borel function defined at the true receiving
points. Assume the original kernel satisfies

    K(x,v,w)>=lambda |w|^(-d-sigma).

Fix V>0 and let gamma_V be normalized Lebesgue measure on the
velocity ball B_V. Define the ordinary receiving average

    b_V(x)=int_(B_V) f(x,v')gamma_V(dv').          (S1)

For |v|,|v'|<=V the original lower bound gives

    K(x,v,v'-v)dv'>=c_(d,sigma)lambda V^(-sigma)
                                               gamma_V(dv'). (S2)

The diagonal v'=v is harmless; the singular kernel is positive.
Jensen and S2 prove

    int_(|v|<=V)|f(x,v)-b_V(x)|^2 mu(dx,dv)
       <=C lambda^(-1)V^sigma
           int_(|v|<=V)mu(dx,dv)int K(x,v,w)
                                      |delta_w f|^2dw.      (S3)

The right side may retain only receivers with |v+w|<=V. Including
all original receivers only increases it. No density or lower bound
for mu is needed for S3: it is an estimate from the same physical
source to an ordinary Lebesgue receiving average. This is not a
Poincare inequality for an arbitrary posterior probability.

## 2. Original spatial overlap from the actual raw posterior

Now take the actual conservative pair of RPR, mu_1=r mu and
mu_0=(1-r)mu. Let rho_i be their ORIGINAL spatial marginals and
let rho_i^V be the spatial marginals after the true source-velocity
restriction |v|<=V. All quadratic overlap expressions below are
defined relative to their sum measures, so they need no spatial
Lebesgue density. Put

    Q=int r(1-r)dmu,
    E=int mu(dx,dv)int K(x,v,w)|delta_w r|^2dw,
    M_x=int [d rho_1/d(rho_0+rho_1)]
                [1-d rho_1/d(rho_0+rho_1)]d(rho_0+rho_1).
                                                            (S4)

Disintegrate the restricted source mu^V over x. Write P_x for its
conditional velocity probability and s_x=int r(x,v)P_x(dv). The
elementary total-variance identity is

    s_x(1-s_x)=int r(1-r)dP_x+Var_(P_x)(r).        (S5)

The independent comparison velocity V'~gamma_V gives

    Var_(P_x)(r)
       <=E_(P_x tensor gamma_V)[r(x,V)-r(x,V')]^2.

Applying S2, then integrating S5 against the true restricted spatial
mass, yields

    M_x^V<=Q+C lambda^(-1)V^sigma E.              (S6)

The quadratic risk M(a0,a1)=a0a1/(a0+a1) has first variations in
[0,1], so restoring the removed positive populations changes its
integral by at most their total removed mass. Consequently

    M_x<=Q+C lambda^(-1)V^sigma E
                                      +mu(|v|>V).          (S7)

This is an upper bound for the ORIGINAL spatial overlap, not the
overlap after adding spatial noise. In particular it does not use
reverse data processing.

## 3. A concrete velocity-independent decoder

For f=r in S1, let chi_V(x)=1_{b_V(x)>=1/2}. Conditional expectation
of the immutable label at its original phase is r. Therefore

    E[(I-b_V(X))^2;|V_actual|<=V]
       =int_(|v|<=V)[r(1-r)+(r-b_V)^2]dmu
       <=Q+C lambda^(-1)V^sigma E.               (S8)

Whenever chi_V(X) differs from I the squared error in S8 is at
least 1/4. Adding the source-velocity complement gives

    P(chi_V(X)!=I)
       <=4Q+C lambda^(-1)V^sigma E+mu(|v|>V).     (S9)

Thus this explicit receiving-average classifier is genuinely a
function of the original position only. It is not a pointwise
regularity assertion about that function of x. The optimal original
spatial Bayes classifier also has error at most 2M_x, as usual from
min(a0,a1)<=2a0a1/(a0+a1).

## 4. Native time integration and a quantitative rate

Let the actual anchor velocities lie in one fixed structural ball.
For V above twice that radius plus one, the original upper-row
maximal estimate gives, uniformly over the constructed finite laws,

    P(|V_t|>V)<=C t V^(-sigma),
    int_0^T1 P(|V_t|>V)dt<=C T1^2 V^(-sigma).    (S10)

This uses the split into marks larger than V and the variance of
the original compensated smaller jumps; it retains every mark and
does not require the full velocity second moment to be finite.

Let Q_int=int_0^T1 Q(t)dt and let D_raw be RPR's full original
posterior energy on that interval. Integrating S7 gives

    int_0^T1 M_x(t)dt
       <=Q_int+C V^sigma D_raw+C T1^2 V^(-sigma). (S11)

The same estimate, up to fixed constants, bounds the time-integrated
classification error of chi_V(t,x). Optimize over V above its fixed
structural lower threshold. For small D_raw this gives

    int_0^T1 M_x(t)dt
       <=Q_int+C T1 sqrt(D_raw),                 (S12)

with a harmless extra C D_raw if one wants a bound valid for all
nonnegative D_raw with that fixed lower threshold. If D_raw=0,
let V increase to infinity directly in S11.

On GOT, or on the first half of GST's resource horizon, RPR proves
Q_int=O(alpha) and D_raw=O(alpha), after the original j-first passage
and true exits. Therefore

    int_0^T1 M_x(t)dt=O(sqrt(alpha)).             (S13)

The analogous statement with GST's source allowance keeps its actual
O(alpha+d_alpha) resource inside the square root. No W square-work
is needed. This strengthens the direct source-relative spatial
purification input while preserving the exact original populations.

The missing step is a quantitative spatial communication lower bound
or a matched physical-time compactness argument for these very laws.
An arbitrary spatial blur can increase overlap. S12 cannot be used
to bound such a blurred overlap from above without an additional
proved comparison. It also gives no deterministic-terminal density,
and it does not settle the sign of the surviving full current or
finite-tail adjoint action.
