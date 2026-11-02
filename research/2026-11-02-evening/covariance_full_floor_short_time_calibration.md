# A full-stable-floor short-time calibration for the remaining response debt

Date: 2 November 2026. Author: `/root/covariance_tests`.
Status: complete auxiliary derivation; independent audit requested.
This uses ONE genuine smooth scalar stable kinetic row, with its full lower
floor, a common Markov law, and pure initial state labels. It refutes a uniform
SHORT-HORIZON linear information-loss payment of the frozen current. It does
not refute the target Holder estimate or a fixed-normalized-duration two-anchor
communication theorem.

Dependencies: the exact finite-annulus BCI current; FPR's true accepted/rejected
response; OVR4's actual-posterior rare-error bound. The construction and derivative
calculation below are given independently of any sharp-failure assumption.

## FFC1. One fixed fully elliptic kinetic law

Work in d=1 and choose a FIXED order 1<sigma<2. Let

    L0 phi(v)=PV int_R [phi(v+w)-phi(v)] |w|^(-1-sigma)dw.

Choose a smooth globally Lipschitz positive function k(x), with all derivatives
bounded, lambda<=k<=Lambda, and two positions +/-a, a>0, such that
k+=k(a) differs from k-=k(-a). Use the actual generator

    A phi(x,v)=v partial_x phi(x,v)+k(x)L0_v phi(x,v).  (FFC1.1)

Equivalently dX=Vdt and dV=k(X)^(1/sigma)dL, where L is a symmetric stable
process with generator L0. A global strong Markov solution exists directly:
solve the globally Lipschitz compensated small-jump equation by the usual L2
Picard construction, interlace the finitely many large marks, and use bounded
k plus the stable maximal bound to exclude explosion. The row is precisely
k(x)|w|^(-1-sigma), even and comparable with the FIXED constants lambda,Lambda.
No physical marks are deleted or replaced in the argument.

Let I be an initially measurable fair binary label. Set X0=+a if I=1 and
X0=-a if I=0. Independently choose V0 with one common smooth even compactly
supported probability density rho, supported in |v|<=R*. It may be supported
on a symmetric finite receiving annulus. Thus I is determined by the initial
phase, and both labels use the SAME coefficient field and dynamics.

One explicit parameter choice is sigma=3/2, lambda=1, Lambda=2,
k(x)=3/2+(1/2)tanh(4x), a=1/4, and any even smooth probability density
supported in 1/16<|v|<1/8. These choices stay fixed below; only the terminal
horizon T decreases to zero.

This row is even source-receiver symmetric in velocity. It lies within a
proper class where the target regularity is already available. Its role is
to test an overstrong current-payment claim, not to challenge that theorem.

## FFC2. Fixed positive observation and initial posteriors

Observe the actual phase through ONE fixed independent product Student noise:

    O_t=(X_t+Gx,V_t+Gv),
    density g(x,v)=gx(x)gv(v).

Take gx any smooth strictly positive even Student probability density. Take

    gv(v)=c_gamma (1+v^2)^(-(1+gamma)/2),   0<gamma<sigma.

All observation scales are fixed independently of T. Define

    pX(x)=[gx(x-a)+gx(x+a)]/2,
    b(x)=gx(x-a)/[gx(x-a)+gx(x+a)],
    f(v)=(rho*gv)(v),
    m(v)=[int u rho(u)gv(v-u)du]/f(v),
    a0(x)=b(x)k+ +(1-b(x))k-,
    c0(x)=b(x)(1-b(x))(k+-k-),
    A0(v)=L0 f(v)/f(v).                              (FFC2.1)

At time zero the observed density is p0(x,v)=pX(x)f(v), and its binary
posterior is beta0(x,v)=b(x), independent of velocity. The initial coefficient
covariance is c0(x). The function f is even, m is odd and bounded by R*,
and c0 is nonzero on a set of positive pX mass.

The ratio A0 is a bounded C2 function. Here is a direct tail check, to specify
the integrability behind the calculation. Convolution with compact rho gives
f(v) comparable with (1+|v|)^(-1-gamma) at large |v|, with the corresponding
jth derivative decay for j<=4. For L0 f^(j), j<=2, split at |w|=|v|/2.
The near part is bounded by C|v|^(-1-gamma-j-sigma), using the centered second
difference. The far part is bounded by C|v|^(-1-sigma) times the L1 norm of
f^(j), plus the outgoing tail. Division by f is bounded because gamma<sigma.
Quotient differentiation then gives A0 in C_b^2. On bounded v the conclusion
is immediate from positivity and smoothness. All differentiations of L0 use
integrable centered differences.

Consequently

    J=int f(v) A0(v)^2 dv >0.                         (FFC2.2)

It is finite by boundedness of A0, and strictly positive because a nonconstant
smooth probability density cannot have L0 f identically zero. For instance
int f L0 f is the strictly negative stable Dirichlet form of f.

## FFC3. Choose one FIXED finite receiving annulus

For A_n={1/n<=|w|<=n}, write L_(A_n) for the actual stable test operator
restricted to those marks. Symmetry and Fubini give

    int f L0 A0 = int (L0 f)A0 = J.

The small- and large-mark bounds for A0 in C_b^2 imply uniform convergence
L_(A_n) A0 -> L0 A0. Hence

    J_(A_n):=int f L_(A_n) A0 ->J>0.

Fix once an n0 with J_(A_n0)>=J/2 and put A=A_n0. For definiteness one can
take the least such integer. Its stable mass nu(A) is finite. This is ONLY a
fixed current-testing annulus; the actual process continues under the full
row in FFC1. No finite-proposal dynamics is substituted.

## FFC4. The exact first time derivative of the frozen current

Let p_t and q_t be the observed densities of the actual total and I-weighted
laws, and beta_t=q_t/p_t. Let

    ap_t(o)=E[k(X_t)g(o-Z_t)],
    dp_t(o)=E[I k(X_t)g(o-Z_t)],
    cp_t=dp_t-beta_t ap_t.

The full original latent coefficient is independent of w, but not of the
hidden physical position. The BCI testing current is exactly

    T_A(t)=int_A int [2 cp_t(o) delta_w beta_t(o)
                         -ap_t(o)(delta_w beta_t(o))^2]do nu(dw),
    delta_w beta(x,v)=beta(x,v+w)-beta(x,v).           (FFC4.1)

It vanishes at t=0 because beta0 has no velocity dependence. The actual weak
generator, convolved with the fixed observation, gives the L1 derivatives

    p'_0=-pX'(x) f(v)m(v)+pX(x)a0(x)L0 f(v),
    q'_0=-(pX b)'(x) f(v)m(v)+pX(x)b(x)k+ L0 f(v).

Thus the exact first posterior variation is

    beta'_0(x,v)=-b'(x)m(v)+c0(x)A0(v).             (FFC4.2)

The first term is genuine physical transport; it has not been discarded.

Here is a global justification sufficient for differentiating the integrated
current, rather than merely a formal local expansion. Since sigma>1, the stable
maximal estimate gives E sup_(s<=t)|V_s-V0|<=C t^(1/sigma). In the convolved
weak equation, the transport part has L1 norm at most E|V_s| ||gx'||1; the
collision part has uniformly bounded L1 norm because L0 gv is integrable.
Translations are continuous in L1, k is bounded continuous, and Z_s->Z0 with
the preceding first-moment control. The two displayed derivatives therefore
hold in L1. They also hold pointwise, uniformly on compact observation sets.
In particular, with e_t=beta_t-b(x),

    p_t e_t/t -> p0 beta'_0 in L1.                  (FFC4.3)

Product Student noise has a global relative-translation bound on the FIXED
finite annulus A. Thus p_t(o)/p_t(o+(0,w)) is bounded uniformly in t and w in A.
The coefficients cp_t/p_t and ap_t/p_t are bounded by structural constants
and converge pointwise to their initial values. Rewriting a shifted linear
term as

    int [cp_t(y-(0,w))/p_t(y)] [p_t(y)e_t(y)/t]dy

and using FFC4.3 proves its limit by bounded multipliers and strong L1
convergence. The quadratic term divided by t tends to zero: e_t->0 pointwise,
|e_t|<=1, and |p_t e_t|/t is uniformly integrable by FFC4.3. The same shift
moderation pays its translated copy. Finite nu(A) permits integration in w.
This proves, without a hidden relative-density approximation,

    T'_A(0)=2 int pX(x)c0(x) f(v)
                               L_A beta'_0(x,v) dx dv.  (FFC4.4)

Since f is even, m is odd and A is symmetric,
int f L_A m=0. The TRANSPORT contribution in FFC4.2 therefore cancels by
this explicit parity calculation. The surviving derivative is strictly
positive:

    T'_A(0)=2 [int pX c0^2 dx] J_A =: c_A>0.         (FFC4.5)

Every parameter in c_A and in A is fixed independently of T. Consequently

    T_A(t)=c_A t+o(t),
    int_0^T T_A(t)dt=(c_A/2)T^2+o(T^2).            (FFC4.6)

This is the signed original-law current, not only an absolute-value bound
or a positive local piece of a current with an unexamined tail.

## FFC5. Actual information loss is of smaller order

Let B_t=E[I|Z_t] be the ACTUAL unobserved state posterior. The initial label is
determined by Z0, so B0=I and the BEM information loss is

    L(T)=E[B_T(1-B_T)]=E|I-B_T|^2.

Classifying I by the sign of X_T gives a legal upper bound on this optimal
risk. For T R*<=a/2, a classification error requires

    T sup_(s<=T)|V_s-V0|>=a/2.

The uniform stable maximal bound is

    P(sup_(s<=T)|V_s-V0|>=R)<=C Lambda T R^(-sigma).

For completeness, split physical jumps at R/2. The probability of a larger
jump is at most C Lambda T R^(-sigma). The remaining compensated symmetric
martingale has bracket at most C Lambda T R^(2-sigma); its maximal square
estimate pays the same bound. No drift is added because the row is increment-even.
It follows that

    0<=L(T)<=C_(a,R*,sigma,Lambda) T^(1+sigma).       (FFC5.1)

Both true information energies are small. The reverse state-posterior energy
is exactly L(T), and the bounded forward terminal predictor
Q_t^T=E[B_T|F_t] is a genuine same-law martingale with terminal error L(T)
and total martingale bracket at most L(T). These are exactly the two-sided
finite-time budgets used in BEM/OVR, on a full stable row.

No global sharp ancient modulus or fixed-normalized-duration two-anchor
profile is supplied by this construction. The common initial velocity law and
two spatial positions alone are not that stronger package.

## FFC6. What is refuted, and the quantified remaining response

Combining FFC4.6 and FFC5.1 proves that no constant independent of short T can
bound this frozen testing current by C L(T), or by C L(T)log(e/L(T)), on all
such genuine full-floor laws. More generally an estimate C L(T)^theta fails
for every theta>2/(1+sigma). For theta=1, the ratio has at least the order
T^(1-sigma), which diverges because sigma>1.

Apply FPR to H=B_T and this fixed annulus. OVR4's pure-initial-label rare-error
bound pays its TRUE chronological accepted/rejected response by

    C L(T)[sqrt(T nu(A) log(e/L(T)))+log(e/L(T))]
                         =o(T^2).

Thus the integrated chronological continuation remainder from FPR3 has

    E int_0^T int_A k C_(B_T)^F nu(dw)dt
                        =-(c_A/2)T^2+o(T^2).          (FFC6.1)

Here F is the genuine frozen noisy BCI readout of the permanent label.
The remainder persists at an order strictly larger than the true profile/
posterior response budget, despite the full stable lower floor. It must be
paid by the real transport/observation faces and the untouched complementary
physical generator; it cannot simply be assigned the rare terminal-error bound.

The exact limitation is essential: T varies toward zero while the observation,
initial separation, row and annulus stay fixed. A bound whose constant is allowed
to deteriorate arbitrarily with T is not refuted. After kinetic rescaling to
unit time, this family has diverging normalized spatial separation and changing
observation geometry; it is NOT the fixed two-anchor sharp-failure family.
This calibration therefore rejects a tempting stronger intermediate claim,
not the requested Holder estimate or the remaining normalized communication goal.

