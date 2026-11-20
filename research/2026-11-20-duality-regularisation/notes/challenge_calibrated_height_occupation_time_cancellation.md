# Calibrated height occupation sharpens the original-prefix comparison

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **HAC34**.
Status: exact equality-stability refinement of the audited SHS/OPE
interface. It reduces the remaining time-averaging height error; it
does not provide the missing original-prefix entropy-gain lower bound.

Complete inputs read: SHM34
**b59e8052e8ea0154f106f08572b0ac8d742162dd**; SHS34
**0ddfcfc7eb8586835fb960a6539e83c024688fa4** and its independent audit
**7127ef9a4f6d0d28a9aefb94cba5fbded7d1943c**; OPE34
**4203c1cd4fdad49c601ca9c97866974e2b79ced2** and its independent audit
**5a4c69ca2d6962ea32a89126db918b45a5c55fa4**; UET34
**3f7eab01e1a0b6343ca928ed6cf3340c9c2e1bcb**.
The scalar stability/cancellation was independently checked by
`/root/kinetic_mollification` before writing this note.

## 1. Keep the actual full height and the pointwise pair deficit

Use the actual calibrated near-optimal family of SHS on [0,T], with
d comparable to alpha^(-kappa), 1/2<kappa<1. Let

    H_raw(t)=sum_i int H_i(t,z)mu_i(t,dz),
    H(t)=sum_i int F_i(t,z)mu_i(t,dz),    F_i=H_i+P,
    a_i=K_t mu_i, a=a_0+a_1, b=min(a_0,a_1),
    B(t)=int b(t,y)dy,   m(t)=int a(t,y)dy<=1,
    theta=alpha d/T,    s_alpha=2exp(-c0 alpha)-1.

All these are on the SAME actual physical/observation carrier. At each
sender time SHM's full posterior-pair estimate gives

    R(t):=alpha H_raw(t)+N(t)-s_alpha B(t)>=0,          (H1)

where N(t)>=0 is its complete original observation-noise error. Choose
the native fine observer and stage errors so that int N=o(alpha).
Every limiting statement below means fixed alpha first, followed by
the ordered classical/native-box limits used in SHS and OPE.

SHS gives

    int H_raw<=d+C,     int P dmu dt<=C,
    int B(t)dt=alpha d+O(alpha).                      (H2)

Consequently H1 has a small NONNEGATIVE total deficit:

    0<=int R(t)dt
       <=alpha(d+C)+o(alpha)-s_alpha[alpha d+O(alpha)]
       <=C alpha.                                   (H3)

Here |1-s_alpha| int B=O(alpha^2 d)=o(alpha). Rearranging H1
therefore yields

    int |alpha H_raw(t)-B(t)|dt<=C alpha,
    int |alpha H(t)-B(t)|dt<=C alpha.                 (H4)

The second estimate retains the full physical F; its extra P occupation
costs at most C alpha by SHS. No nonlinear feature replaces F.

## 2. The whole live height occupation is nearly constant in time

Put r(t,y)=min(pi(t,y),1-pi(t,y)). SHS proves

    int_0^T int a(t,y)|r(t,y)-theta|^2 dy dt<=C alpha.

Cauchy--Schwarz first in output and then in time gives

    int_0^T |B(t)-theta m(t)|dt<=C sqrt(alpha).        (H5)

The actual lost mass is also priced. At a true native-box exit,
P(exit)>=c R_j^beta_P. SHS's complete frozen P budget gives

    int_0^T [1-m_j(t)]dt
      =sum_i E[(T-exit_i);exit_i<T]
      <=C R_j^(-beta_P).                             (H6)

Thus this term vanishes j-first. Alternatively the exact SHS Cauchy
deficit bounds theta int(1-m) by C alpha/theta, which is at most
C sqrt(alpha) in the stated kappa>1/2 range. Neither argument assumes
an endpoint live-mass floor.

Combining H4--6 proves the stronger temporal calibration

    alpha int_0^T |H(t)-d/T|dt<=C sqrt(alpha).         (H7)

This is an L1-time statement on the actual full live height occupation.
It does not assert that the random height or its time-slice mean is
pointwise bounded. In particular it does not differentiate H.

## 3. The constant part cancels in the exact OPE time identity

Let eta>=0 be the fixed smooth interior time weight of OPE, and let
h>0 be small enough that its shifted support remains inside (0,T).
The exact height term before division by h is

    tau int H(r) int_0^h [eta(r)-eta(r-s)]ds dr.       (H8)

For every such s, the integral of eta(r)-eta(r-s) is zero. Hence
the constant d/T contributes EXACTLY zero to H8. Subtract it before
estimating, rather than using only int H<=d+C. Equation H7 gives

    |H8|<=C_eta tau h^2 alpha^(-1) sqrt(alpha).       (H9)

All other terms in OPE are unchanged: the actual/reference endpoint
trace and full prefix exit cost tau; the bounded original A difference
costs tau h; and the actual same-test slack costs h Delta. Therefore
its SAME-observation original-prefix comparison improves to

    int eta(t) (1/h) int_0^h
       [M_(t+s)(nu^(t,s))-M_(t+s)(mu(t+s))]dsdt
      <=C_eta[tau/h+(tau/alpha)h sqrt(alpha)+tau+Delta]. (H10)

The original source and every true prefix receiver in OPE remain in
force. Only the estimate of its exact smooth-time height difference
has changed. UET supplies the required actual full-endpoint same-test
gap when its parameters are chosen in the stated order.

## 4. Scales and the lower-bound gate

For tau<=C alpha, choose h=alpha^(1/4), still at fixed alpha before
the native limits. Then H10 has error

    O(alpha^(3/4))+Delta.                            (H11)

It is o(theta^2)=o(alpha^2 d^2) whenever kappa>5/8 and Delta is
chosen to the same accuracy. This improves the kappa>2/3 threshold
from estimating H only by its total occupation. No endpoint logarithm
or fine-observer derivative has been introduced.

More generally, if a future argument supplies a genuine lower gain
c theta h^m with fixed m>=1, choose h=alpha^gamma. It would dominate
the error in H10 provided

    0<gamma<kappa/(m+1),
    gamma<(kappa-1/2)/(m-1) when m>1,                (H12)

and Delta is smaller than that gain. For m=1 the second restriction
is simply kappa>1/2. Such a gamma exists for every finite m in the
present range. This parameter calculation is conditional: no such
original-prefix gain is proved here.

The unchanged target-closing obligation is a quantitative LOWER bound
for precisely H10's original bounded-row prefix entropy difference,
under its same future full-phase observation and actual separated
cohort structure. A spatial-only or time-erased observation is not
substituted. The calibrated common level remains real; H7--10 show
that its leading temporal height occupation need not be charged as
an arbitrary O(d) time variation.
