# Endpoint heat contamination and the need for a fixed realization buffer

Date: 2026-11-04. Author: `/root/core_challenge`.
Status: written auxiliary proof; independent reconstruction requested.
Abbreviation: EHC.

This note distinguishes two different prelimit obligations. The displayed
uniform-approximation, small-source and bounded-range conditions in MRP2/LFR1,
if the extra time neighborhood is allowed to shrink with the approximation,
do **not** control the positive core response of every smooth realization.
Uniformly tiny backward heat perturbations can make that response arbitrarily
large on the actual finite-core sign laws. This is an approximation artifact,
not a counterexample to the Hölder target or a proof that no good realization
can be selected. A fixed additional future buffer eliminates this particular
artifact, and TVA permits that stronger choice on the ancient side.

The distinction was independently emphasized by `/root` while this proof was
being developed. The buffered calculation in EHC6 is included explicitly.

## EHC1. Exact statement of the unbuffered perturbation assertion

Write

    nu(dw)=|w|^(-d-sigma)dw,   0<sigma<2,
    L_0 f=(1/2) integral delta_w^2 f nu(dw),
    T=partial_t+v dot grad_x.

Let W be one globally bounded classical field on a neighborhood of `[0,T_0]`
and the required source cylinder, satisfying `T W+L_k W=g` there. Assume
`lambda<=k<=Lambda`, increment evenness, and that for some `rho>0` and one
constant `a_0 in [lambda,Lambda]`,

    k(t,x,v,w)=a_0       whenever |w|<=rho.              (EHC1)

This is the deterministic small-core property of TVA3.5, after the physical
normalization and time/reflection convention used by MRP/LFR. Put `l=lambda/2`
and fix `r>0`. The original raw core response is

    R_r[F]=(1/2) integral_(|w|<=r) (l-k) delta_w^2 F nu(dw).

Fix any compact initial tagged law, with a positive mass for at least one tag,
and a phase cylinder large enough to contain the successful additive paths
constructed in EHC4. For every `epsilon>0` and `A<infinity` there is a globally
bounded smooth velocity-only perturbation q such that

    ||q||_infinity<=epsilon,
    ||T q+L_k q||_infinity<=C epsilon rho^(-sigma)       (EHC2)

on a neighborhood of `[0,T_0]` and that cylinder, while the FCS sign law made
from `W+q` and the SAME original k satisfies

    E integral_0^(T_0 wedge exit) (e_I R_r[W+q])_+ dt>A. (EHC3)

Here `e_I=1-2I`, the sign law uses l on `|w|<=r` and the two FCS extremes
above r, the stopping time is its actual first source-cylinder exit, and
all receiving values are those of the globally defined perturbed field.
The time neighborhood in (EHC2) is positive but may depend on q. No fixed
future buffer with the same bound is asserted in EHC1--5.

Consequently, given a sequence of such base realizations W_n, one can choose
`epsilon_n=o(rho_n^sigma)` and epsilon_n smaller than every desired uniform
approximation tolerance, then choose q_n so that their actual fixed-r core
work diverges. Their uniform field error and added source still tend to zero.
The original limiting profile, its two anchors and its sharp modulus are
unchanged; the perturbations impose no such modulus on the smooth fields.

## EHC2. Bounded terminal polynomials with large integrated heat work

The one-dimensional construction is used in the first velocity coordinate.
Choose an odd integer B>=5 large enough that `B^sigma>4`. For integers
`m_j=B^(j+j_0)`, let

    S_N(theta)=sum_(j=1)^N cos(m_j theta),

on the unit-mass Haar circle. Orthogonality and the absence of non-pairing
four-term resonances give

    E S_N^2=N/2,
    E S_N^4=3N^2/4-3N/8<=3N^2/4.

For the second assertion, in a sum of four signed powers of B the largest
power cannot occur just once: it exceeds the sum of any three smaller
powers. Cancel an opposite pair of largest powers, then the other pair.
The only surviving cosine products are the usual squares and fourth powers.
Interpolation therefore yields

    E|S_N| >= (E S_N^2)^(3/2)/(E S_N^4)^(1/2)
            >=sqrt(N/6).                              (EHC4)

Put `G_N=S_N/sqrt(1+S_N^2)`. It is smooth and has absolute value at most one.
Since `x^2/sqrt(1+x^2)>=|x|-1`,

    sum_j E[G_N cos(m_j theta)]>=sqrt(N/6)-1.

Apply a Fejér convolution of sufficiently high finite degree. Positivity
and unit mass preserve the sup norm, while its Fourier coefficients converge
at the finitely many m_j. Thus there is a real trigonometric polynomial g_N
with `||g_N||_infinity<=1` and

    sum_(j=1)^N |hat g_N(m_j)|>=c sqrt(N)                (EHC5)

for all sufficiently large N. Here complex Fourier coefficients use Haar
normalization; taking their real parts gives the preceding cosine pairing.
This does not contradict a Sidon bound for a polynomial whose ENTIRE spectrum
is lacunary: g_N has additional frequencies. The construction deliberately
does not assume that its spectrum is only the selected m_j.

For the d-dimensional isotropic L_0 acting on a function of v_1 only,

    L_0 exp(i m v_1)=-kappa_(d,sigma)|m|^sigma exp(i m v_1),

where kappa_(d,sigma)>0 follows by scaling the defining cosine integral.
Let `P_s=exp(a_0 s L_0)` and put

    s_j=[a_0 kappa_(d,sigma) m_j^sigma]^(-1).

The intervals `[s_j,2s_j]` are pairwise disjoint. At each s in this interval,
the absolute value of the m_j Fourier coefficient is a lower bound for the
Haar L1 norm. Hence

    integral_(s_j)^(2s_j) ||L_0 P_s g_N||_(L1(Haar)) ds
       >= [(exp(-1)-exp(-2))/a_0] |hat g_N(m_j)|.

Summation and (EHC5) prove

    integral_(union_j [s_j,2s_j]) ||L_0 P_s g_N||_1 ds
                                                >=c sqrt(N). (EHC6)

Choose j_0 so that `2s_1<T_0/4`. All the time bands then fit in a fixed short
terminal part of the evaluation interval. No floating-point calculation or
unproved maximal-regularity theorem is used here.

## EHC3. The tiny classical perturbation and its exact source

Choose `0<delta_N<s_N/4` and set `T_N=T_0+delta_N`. On a neighborhood of the
whole evaluation interval use

    q(t,x,v)=(epsilon/2) P_(T_N-t) g_N(v_1).           (EHC7)

For t<=T_N the stable semigroup is a sup-norm contraction, and

    T q+a_0 L_0 q=0.

Because g_N is a FINITE trigonometric polynomial, this expression has a
classical finite-Fourier continuation to t>T_N. By continuity there is a
positive additional interval on which its sup norm is at most epsilon.
Multiply by a smooth time cutoff equal to one through a smaller interval
beyond T_N and supported in that additional interval. This supplies a global
smooth bounded extension without changing the equation near `[0,T_0]`.

At every original valid source the exact difference is

    T q+L_k q=(1/2) integral_(|w|>rho) (k-a_0) delta_w^2 q nu(dw).

The full receiving profile is bounded by epsilon. Thus (EHC2) follows by
integrating the finite tail. In particular there is no derivative-dependent
source cost and no differentiation of k.

Set `rho_*=min(r,rho)`. Splitting the same finite tails also gives, pointwise,

    R_r[q]=(l-a_0)L_0 q+E_q,
    |E_q|<=C epsilon rho_*^(-sigma).                  (EHC8)

Indeed k-a_0 vanishes below rho, and the difference between the full L_0 and
its r-core has a finite measure tail. Since `a_0-l>=lambda/2`, the leading
coefficient in (EHC8) is bounded away from zero uniformly in the base field.
The bands `T_N-t in [s_j,2s_j]` lie inside `[T_0/2,T_0]` by the choices above.

## EHC4. A lower velocity density on alive paths of EVERY new sign law

This step must use the law rebuilt from W+q. Its additive baseline is l,
and its independent potential proposal clock has fixed rate

    M_r=C_(d,sigma) Lambda r^(-sigma),

independently of q, its frequency complexity, or the accepted feedback.
Requiring no potential proposal through T_0 costs exactly `exp(-M_r T_0)`
and leaves the deterministic additive baseline, with its original initial law.

Here is a direct uniform component which also retains the true exit. Split
from that baseline a compound-Poisson channel with density

    J(w)=j_0 1_(|w|<A_0),
    0<j_0<l A_0^(-d-sigma)/2.

The remainder is an independent centered even upper-stable process. Its
velocity maximal beta moment, for fixed `0<beta<min(1,sigma)`, is uniformly
bounded on `[0,T_0]`. Choose B_0 so that its whole-path velocity supremum is
at most B_0 with probability at least 1/2. This choice is uniform over the
removed channel because its remainder always satisfies the same upper bound.
Choose A_0 larger than B_0, the compact initial velocity bound, and a fixed
box containing `[-pi,pi] x [-1,1]^(d-1)`, with a strict margin.

Require exactly one selected channel jump, with its time in
`[T_0/8,T_0/4]`, and no other selected-channel jump by T_0. Conditional on
the bounded remainder path and on any compact initial phase, its mark is
uniform in B_(A_0). For every `t in [T_0/2,T_0]`, the map

    mark w -> V_t=V_0+w+remainder_t

has Jacobian one. The inverse marks for the stated fixed velocity box lie
strictly in B_(A_0). Thus the restricted endpoint velocity law has a common
density lower bound c>0 on that box, uniformly over this entire time interval
and every initial tag.

On this event the ENTIRE velocity path is bounded by the initial bound plus
A_0+B_0. The entire spatial path is bounded by its initial bound plus T_0
times this velocity bound. Choose one phase radius L_* containing these
paths with a strict margin. If the original equation cylinder has radius
at least L_*, every path in this component is alive until T_0. This argument
does not subtract an exit probability after multiplying by the rare event.

Including the no-potential-proposal event proves a lower velocity density
`c_r>0` on alive actual paths of each sign law. It is uniform in W, q, and all
accepted feedbacks, but may depend on r, the horizon and the fixed initial
compact set. Only that fixed-r uniformity is needed here.

## EHC5. The positive core work really can be arbitrarily large

On the compact set containing the entire successful component and its r-core
receivers, classical regularity gives a finite bound

    C_W=sup |R_r[W]|<infinity.

It can depend arbitrarily on the base approximation. For either tag,

    (e_I R_r[W+q])_+
       >=(e_I(l-a_0)L_0 q)_+-C_W-C epsilon rho_*^(-sigma).

The periodic function L_0 q has mean zero on its velocity period. Thus the
integral of either of its signed positive parts over one period is one half
its absolute L1 integral. The alive component in EHC4, Fubini, and (EHC6)
therefore yield

    E integral_0^(T_0 wedge exit) (e_I R_r[W+q])_+ dt
       >=c_r epsilon sqrt(N)-C T_0 C_W
                              -C T_0 epsilon rho_*^(-sigma). (EHC9)

Positive tag mass is absorbed into c_r. Select N only after W, epsilon,
rho, r and the requested A have been fixed. The first term then exceeds
every finite subtraction, proving (EHC3).

Applying the construction separately to each base realization proves the
sequence assertion in EHC1. If its source allowance is required to be
`C L_n^(alpha-sigma)`, choose epsilon_n small enough that
`epsilon_n rho_n^(-sigma)=o(L_n^(alpha-sigma))`; this is possible before N is
chosen. Choose epsilon_n below its uniform approximation error and global
range slack as well. No limiting profile value, sharp contact, or original
kernel bound changes. The new feedback law is genuinely rebuilt after the
perturbation; EHC4 was uniform over precisely those new laws.

This establishes a limitation of arbitrary-realization uniformity. It does
not show that a selected sequence must have large core work, and it does
not manufacture a sharp profile if none exists.

## EHC6. A fixed additional future buffer removes this heat artifact

Let b>0 be FIXED and suppose instead that a heat perturbation has terminal
data g with `||g||_infinity<=epsilon` at `T_0+b`, so

    q(t,v)=P_(T_0+b-t)g(v_1),       0<=t<=T_0.

Its Fourier coefficients satisfy `|hat g(m)|<=epsilon`. Absolute summation
at ages at least b gives

    ||L_0 q(t)||_infinity
       <=epsilon kappa_(d,sigma)
           sum_(m in Z) |m|^sigma exp(-a_0 kappa_(d,sigma)b|m|^sigma)
       <=C_b epsilon.                                (EHC10)

This is uniform over every terminal frequency complexity. By (EHC8),

    ||R_r[q]||_infinity
       <=C_b epsilon+C epsilon min(r,rho)^(-sigma).    (EHC11)

Thus if epsilon_n rho_n^(-sigma) tends to zero, the perturbing core FIELD
vanishes uniformly on the evaluation interval. It cannot force (EHC9) to
grow. This says nothing by itself about the stability of the base field's
occupation under a sign-feedback change, and it is not a general core-work
estimate for variable original kernels.

TVA2 explicitly chooses a larger construction interval before approximation.
For MRP's ancient profile, the actual forward future `[T_0,T_0+b]` corresponds
to earlier ancient times, which are available. Therefore a good-representation
version of the fixed-r gate can demand this fixed buffer from the outset.
The true source, range and exit estimates must then be retained on that
larger interval; the closing test is performed strictly inside it.

The normalized target remains unresolved. The exact revised question is
whether one can SELECT buffered classical realizations whose positive core
response vanishes for one fixed r, after the approximation limit and before
alpha tends to zero. EHC rules out treating the narrower displayed MRP2/LFR1
approximation properties alone as a uniform response estimate for every
possible smooth realization.

## Inspected sources and review scope

- `../../two_sided_classical_viscosity_approximation_20261027a.md`, TVA2--3 and
  TVA5--6: fixed larger construction interval and deterministic small core.
- `../../sharp_profile_relaxed_martingale_realization_20261027a.md`, MRP2--3:
  smooth realizations, global bounds, true tails, actual exits and moments.
- `../2026-11-03-evening/defect_finite_core_sign_control_source_gate.md`,
  FCS2--4: exact rebuilt sign law and positive core-response definition.
- `../2026-11-03-evening/counter_localized_finite_core_receiver_bridge.md`,
  LFR1--3 and LFR5: prelimit localization and alive-prefix discipline.

The proof above is elementary Fourier analysis, a finite-proposal construction
and a stable maximal-moment bound reconstructed directly. It has not been
formally verified. It neither downgrades the valid LFR lower bound nor removes
the possibility of a carefully chosen buffered approximation sequence.
