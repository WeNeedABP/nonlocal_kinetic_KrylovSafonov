# Actual source pressure pays the centered affine tag component

Date: 2026-11-02. Author: /root/signed_current.
Status: exact posterior estimate, whole-source extension of WSC, and
an actual age-weighted consequence; independent audit requested.
The signed tag secant and the nonlinear base entropy current remain
separate obligations.

## SCP1. Positive tags require only their positive weighted pressure

Use the posterior and old chart of CTI. Let T>=0 be any integrable
actual tag for which the displayed pressure moments are finite; no
deterministic cap is imposed. Put

 c=E V,  a=E T,  s2=Var V,
 sigma=rho s2/D,
 dlambda_T=((T+T')/2) dlambda,
 sigma_T=lambda_T(total).

The exact posterior expansion is

 sigma_T=(rho/(2D))[E(T(V-c)^2)+a s2]
                         >=(1/2) a sigma.          (SCP1)

For the affine tag interpolant centered at c,

 I_T(c)=[T(v'-c)-T'(v-c)]/(v'-v),

independence of the two posterior copies and Cauchy--Schwarz give

 integral |I_T(c)| dlambda
 <=(rho/D) E[T |V'-c| |V-V'|]
 <=(rho/D) sqrt(E[T(V-V')^2] E[T(V'-c)^2])
 =sqrt(2 sigma_T a sigma)
 <=2 sigma_T.                                      (SCP2)

Here E[T(V'-c)^2]=a s2, whereas
E[T(V-V')^2]=E[T(V-c)^2]+a s2. These are expectations under
the SAME posterior product, with the true tag attached to its own
velocity. No independence of T and V is asserted.

If A is a symmetric measurable pair set, the same proof gives

 integral_A |I_T(c)| dlambda
       <=sqrt(2 lambda_T(A) a sigma)
       <=2 sqrt(lambda_T(A) sigma_T).              (SCP3)

After integration over a chart region K,

 integral_K |I_T(c)| dlambda <=2 lambda_T(K),

 integral_(K x A_y) |I_T(c)| dlambda
       <=2 sqrt(lambda_T(K x A_y) lambda_T(K)).      (SCP4)

Thus the whole centered affine component is paid by POSITIVE tagged
pressure. An inverse velocity gap has not been estimated separately.
For signed T, apply the same argument to |T| in the numerator bound.

## SCP2. Fixed-age passage for the uncapped actual count label

For a fixed age h, take ASP's actual additive label

               B_h(t)=sum_(actual A births tau<=t)
                           h^(-1) exp(-(t-tau)/h).

HLS gives the positive actual tagged crossing-pressure measure with
weight (B_h+B'_h)/2 and its physical-observation approximation. The
fixed-h estimate sup B_h<=N_A(T)/h and Poisson moments pay all label
tails in that approximation.

One may first use T_L=min(B_h,L) only in the pressure-identification
argument. This does not assert a false source equation for a future
or nonadapted truncation. CTI applies to each bounded T_L. By linearity
of I in its two tag values, SCP2 applied to B_h-T_L bounds the remaining
L1 interpolation error by twice the corresponding positive pressure
tail. HLS's moment argument sends that tail to zero, both before and
after the observation limit.

Consequently a subsequential mean-mark limit c as in CTI exists for
the uncapped age label as well, and

   integral_K |I_(B_h)(c)| dlambda
                          <=2 Lambda_(B_h)(K).      (SCP5)

The projection of Lambda_(B_h) is the ACTUAL positive age-weighted
pressure, not a synthetic independent-age measure. The extra mean
mark c is still the limit of the specified physical observations.

## SCP3. Removing WSC's bounded incoming-velocity restriction

WSC1--4 initially retain sources with |V_(tau-)|<=B_0. The same proof
allows all births of a genuine bounded-mark category of intensity
at most Gamma, provided the additional ordinary moments below are
paid. This extension does not change the source or its future law.

Keep WSC's spatial concentration exponent beta and choose 0<eta<beta.
Assume its weighted partner Frostman bound

 nu_t(dy)=E[(1+|V_t|)^3 delta_(X_t)(dy)],
 nu_t([x-r,x+r])<=L r^eta,                          (SCP6)

which follows from WSC's explicit moment 3 beta/(beta-eta). For the
p-th conditional-clock moment also assume

       sup_(t in I) E(1+|V_t|)^(p(1+eta))<infinity. (SCP7)

These hold for every finite p in the bounded-initial-velocity,
bounded-jump/bracket auxiliary scope already used here.

Write v_0=V_(tau-), A_0=1+|v_0|. The true source mark is bounded,
so it only enlarges fixed constants below. On WSC's future-increment
bin k, a crossing with a partner of pre-source velocity v requires

 |X_tau-X'_tau|<=C h(A_0+|v|+2^k).                 (SCP8)

The conditional weighted-clock moment bound now carries
(A_0+|v|), rather than just (1+|v|). Dyadically splitting 1+|v|
and using SCP6 gives, uniformly in x,

 integral (A_0+|v|) 1_(|x-y|<=C h(A_0+|v|+2^k))
                                         f_t(dy,dv)
 <=C L h^eta A_0 (A_0^eta+2^(k eta))
 <=C L h^eta A_0^(1+eta) 2^(k eta).              (SCP9)

For clarity, on the dyadic range 1+|v| comparable to 2^j, the
(1+|v|)-weighted measure is at most C 2^(-2j) nu_t; the interval
radius is at most C h(A_0+2^j+2^k). The series in j converges because
eta<1. Also A_0+|v|<=A_0(1+|v|).

With p independent actual partners, WSC's conditional Holder bound
therefore yields a bin contribution bounded by

 C_(p,N) (L h^eta)^p A_0^(p(1+eta))
                                  2^(-k(N-p eta)).

The future-increment tail remains uniform in v_0: its bounded-jump
martingale estimate concerns increments, not the initial velocity.
Compensate the actual source intensity only after this reduction to
pre-source variables, use SCP7, and sum k with N>p eta. Thus for the
same full-path conditional weighted clock K(tau,h),

 E sum_(all source tau in I) K(tau,h)^p
                          <=C_(p,eta) Gamma |I| h^(p eta). (SCP10)

The constant now includes SCP7. This is a whole-source extension of
WSC3, with a transparent polynomial moment payment, not an assertion
uniform over arbitrary heavy-tailed initial laws.

## SCP4. Exact exponential- and logarithmic-age payments

Let Xi be the positive measure of an actual source and a later weighted
pair meeting, with the actual post-source continuation. For source
ages at most a on the fixed buffered horizon, SCP10 at p=1 gives

                       F(a):=Xi(age<=a)<=C a^eta.   (SCP11)

There is no atom at age zero. With k_h(a)=h^(-1)exp(-a/h), Stieltjes
integration by parts, including the upper face H, gives

 integral_0^H k_h(a)dF(a)
  =h^(-1)e^(-H/h)F(H)+h^(-2) integral_0^H e^(-a/h)F(a)da
  <=C h^(eta-1).                                  (SCP12)

The interchange of the two particles contributes only the fixed
normalization factor in WCP's symmetric pressure. Hence the actual
positive age-weighted pressure and SCP5 imply

 integral_K |I_(B_h)(c)| dlambda
                              <=C h^(eta-1)=o(1/h). (SCP13)

The label here records the births in the retained buffered source
interval and the later crossings in the stated horizon. Contributions
of earlier births on a time region separated from them have the
explicit exponentially small kernel bound, with their finite weighted
count-pressure moment. This endpoint qualification must be retained
when using the full ASP label on a new observation strip.

For WSC's actual logarithmic-age kernel

 k_[h](a)=[exp(-a)-exp(-a/h)]/[a log(1/h)],

its already checked Stieltjes bound, or the same calculation using
-k_[h]'(a)<=C/[log(1/h)(a+h)^2], gives instead

 integral_K |I_(B_[h])(c)| dlambda
                      <=C h^(eta-1)/log(1/h)=o(1/h). (SCP14)

Both estimates retain actual source history and have no negative
power of a spatial observation scale.

## SCP5. What this pays and what it does not

This proves that the CENTERED affine-tag component can be paid at
the required subcritical age scale by the genuine source clock.
It is stronger than a cap-only estimate of that component.

It does not identify the scalar Student covariance-shear current
with I_(B_h)(c), nor does it bound the base entropy current
integral j_(B_h) partial_m log(1+r). The latter still contains the
uncentered signed tag secant and a rough receiving derivative.
CTI13 additionally retains the ordinary/pressure posterior-mean
defect and the center-shift term. An exact decomposition of the
desired current must keep those terms before SCP13 can be used.

## Supporting sources

- CTI, `current_centered_tag_interpolant_compactness.md`,
  `aed157edbad581c9531919db1f99688b84bb714a`.
- WSC, `root_weighted_source_clock_power.md`, especially WSC2--6.
- HLS, `root_history_label_weighted_stochastic_identity.md`,
  `80427cca7c72992bf9a4c53b0cf7472b46b5ef75`.
- ASP, `current_additive_source_poisson_score.md`, and WCP/PWM.

Next action: derive an exact current decomposition into this paid
centered component and the remaining center/posterior derivative
terms, rather than substituting the positive pressure for the signed
base entropy current.
