# Scalar semiconcavity, selector Dini cost and the moving-curvature interface

Date: 19 November 2026 UTC. Author: `/root/native_law`, following a
specific root question. Identifier: **SCP32**, version 1.
Status: exact auxiliary representation and a narrowly scoped obstruction
to one proposed payment. No dynamic native occupation bound is proved.

## 1. The fixed-center input is already in the archive

The relevant signed-power theorem is SVP29,
`research/2026-11-18-morning-continuation/notes/geometry_signed_power_front_occupation_and_fourier.md`,
blob `b35d12be5656e76e42f7d41be8fc8c506e73f5a1`, independently reviewed
at `b8992c5eafc9f018ff33183d7cbe5c349c8a7b70`. Both complete files
were read. In particular, for `1<=sigma<2`, a fixed contrast tuple
admits `0<p<1`, `beta=sigma-p<1`, with

    beta>sigma-1,
    L_q |v-a|^p >= c |v-a|^(-beta),
    E int_0^tau |V_t-a|^(-beta)dt <= C.                 (SCP1)

The full actual even row may be predictable. The last constant is uniform
in the fixed center a and initial velocity; no initial moment is needed.
For sigma>1 the theorem also permits bounded adapted acceleration,
while at sigma=1 its power can depend on that acceleration bound.
Its proof uses the positive outer increment contribution of |v-a|^p,
the small negative contribution as p approaches one, and actual full-row
Dynkin with the initial power canceled before taking expectations.

The earlier moving BV graph theorem MBV, blob
`580333ed6f1a22f449ba2eda5a6db6ab2b3bc7f7`, audit
`3875ccd97bd081ff3fc7e9491accb5371399b326`, was also read completely.
It keeps separate time and space derivative envelopes for a separable
graph `a(t)+b(x)`. It does not allow an arbitrary graph derived from a
native envelope. SCM29, blob `fee7c3164f54f34205fd6585f3301e5f35364dc3`,
audit `6c1f8fc73bfe2578ce5f477863c3c5d38325b015`, permits general
adapted finite-variation fronts but gives the lower exponent sigma-1
at the velocity-occupation step. These distinctions matter below.

## 2. Exact scalar curvature representation

Take d=1 and the nonnegative compatible union envelope U of FSR32,
blob `e902634da45d332d37d2bb5cf6a71edfc9b4d89a`. At fixed (t,x), its
velocity semiconcavity gives the nonnegative Radon measure

    mu_(t,x)=D_v^2[A_Q v^2-U(t,x,v)],
    A_Q=b+S^2/(2delta).

For every r>0, the convex second-difference identity is

    b_r(t,x,v)
       :=delta_r^2[A_Q v^2-U(t,x,v)]
        =int (r-|v-a|)_+ mu_(t,x)(da),
    delta_r^2 U=2 A_Q r^2-b_r.                         (SCP2)

This holds at every v for the continuous convex representative: it
follows first by integrating the second derivative twice for a smooth
convex function and then by positive mollification and local weak
convergence of its curvature measure.

For `ell in (1,2)` define

    J_ell(u)=int_(|u|)^1 (r-|u|)r^(-1-ell)dr, |u|<1,
             0,                                      |u|>=1.

Tonelli in (SCP2) gives

    int_0^1 b_r r^(-1-ell)dr
             =int J_ell(v-a)mu_(t,x)(da).              (SCP3)

For 0<|u|<1, explicitly,

    J_ell(u)=|u|^(1-ell)/[ell(ell-1)]
                         -1/(ell-1)+|u|/ell.           (SCP4)

At ell=1 the corresponding function is
`J_1(u)=log(1/|u|)-1+|u|`. Infinite values at u=0 are retained.
Thus the original full curvature budget pays the J_sigma potential
(up to the finite quadratic part) when sigma>1. It does not by itself
pay the more singular J_kappa potential with kappa>sigma.

## 3. The selector's critical Dini cost fits a stronger curvature potential

For `1<=sigma<kappa<2`, use the same selector

    q_U=m-(Lambda/2) a_r/sqrt(a_r^2+epsilon^2 r^(2kappa)),
    a_r=delta_r^2U,                         0<r<=1.

The critical inner square-Dini quantity from EAD/GDC is, up to the
two scalar directions,

    D_U(t,x,v)=int_0^1 |q_U(t,x,v,r)-m|^2 dr/r.

Using (SCP2), the inequality
`min(1,(z1+z2)^2)<=2min(1,z1^2)+2min(1,z2^2)`, and
`min(1,z^2)<=z` for z>=0, one obtains

    D_U <= C int_0^1 min(1,(2A_Q r^(2-kappa)/epsilon)^2)dr/r
                 +(C/epsilon)int J_kappa(v-a)mu_(t,x)(da)
        <= C[1+log_+(2A_Q/epsilon)]/(2-kappa)
                 +(C/epsilon)int J_kappa(v-a)mu_(t,x)(da). (SCP5)

The elementary cap integral in the last line is the same one evaluated
exactly in GDC32. Large marks contribute only a structural finite amount
to the full weighted coefficient square integral; they have not been
deleted from the actual generator.

Suppose, as an EXTRA premise, that on the actual bounded velocity region
the measures in (SCP5) are dominated by one deterministic finite measure
mu_* supported in a fixed larger interval, independent of (t,x). Choose

    sigma<kappa<min(2,1+beta),

where beta is furnished by (SCP1). Then
`J_kappa(u)<=C(1+|u|^(-beta))`. Tonelli and (SCP1) give

    E int_0^tau int J_kappa(V_t-a)mu_*(da)dt
                            <= C mu_*(R).              (SCP6)

This proves a finite actual square-Dini budget in that stated curvature-
domination class, including orders at least one. The extra deterministic
dominating measure has NOT been established for native U. A bound only
on `sup_(t,x) mu_(t,x)(a compact interval)` cannot replace it: that would
move the center of the singular potential with the current phase.

## 4. The exact dynamic commutator

The following identity identifies what a direct potential test would
have to pay. Work first with smooth U and `K in C_c^infinity(R)`. Define

    Phi_K(t,x,v)=int K(v-a)mu_(t,x)(da)
        =2A_Q int K - int K''(v-a)U(t,x,a)da.

Here A_Q is the fixed upper semiconcavity constant. Set
`T_a U=partial_t U+a partial_x U`. Differentiation at the actual
base velocity v gives the exact identity

    T_v Phi_K
      =-int K''(v-a)(T_a U)(t,x,a)da
       -int (v-a)K''(v-a)partial_x U(t,x,a)da.          (SCP7)

All integrations are local because K is compactly supported. One can
equivalently verify (SCP7) by two velocity integrations by parts. No
coefficient commutation is asserted.

For a localized and mollified power K approximately equal to |r|^p,
the formal homogeneous identity

    r (|r|^p)''=(p-1)(|r|^p)'

turns the second term into `(1-p)P_p'*U_x`, plus the explicit
localization and mollification remainders. Its near-zero kernel is
locally integrable since p>0. On a fixed low-height neighborhood,
the square-root metric Lipschitz bound controls U_x there, so this
part has a direct finite metric-dependent bound. The FIRST term has
the singular second derivative of the power. It is a fractional
velocity derivative of the material derivative, not its point value.

The native source reserve controls an actual occupation of |TU| (via
the original contact material derivative and the barrier), but supplies
no stated bound on the first integral in (SCP7). Taking an absolute
value and inserting a local sup norm costs
`||K''||_1`, which diverges as the mollification is removed for p<1.
Keeping its sign may be useful, but no favorable sign follows just
from the semiconcavity of U. Thus (SCP7) is a precise remaining material
interface, rather than a proof of (SCP6) for the moving native measure.

## 5. Expected front variation alone cannot replace bounded acceleration

Here is a separate, elementary calibration of the proposed payment.
It concerns an adapted front; it is NOT a deterministic native envelope
or a target counterexample.

Fix `1<sigma<2`, a scalar symmetric sigma-stable process Z started at
zero, and any `sigma-1<beta<1`. Let r decrease to zero and put
`h=r^sigma`. Let E_r be an independent event of probability
`p_r=r^(sigma-1)`, known at time zero. On E_r set

    a_t=Z_(kh),  kh<=t<(k+1)h,  k=0,1,...;

off E_r set a_t=0. The front is adapted and càdlàg, with finitely many
jumps on [0,1]. Stable scaling and the finite first moment give

    E Var_[0,1] a
       <=p_r floor(1/h) E|Z_h|
       <=C p_r h^(-1+1/sigma)<=C.                    (SCP8)

The symmetric stable density is bounded, so for beta<1 its negative
beta moment at time one is finite and positive. Scaling gives
`E|Z_u|^(-beta)=c_beta u^(-beta/sigma)`. On every complete grid
interval, the actual difference `Z_t-a_t` on E_r is the fresh stable
increment of age t-kh. Hence, for small r,

    E int_0^1 |Z_t-a_t|^(-beta)dt
       >=p_r floor(1/h) int_0^h c_beta u^(-beta/sigma)du
       >=c r^(sigma-1-beta) -> infinity.              (SCP9)

The isolated reset times do not affect the dt integral. The inactive
cohort has the usual finite fixed-center potential. Thus a uniform
expected total-variation bound on a moving center is insufficient to
pay the stronger exponent beta>sigma-1, even for one fixed additive
stable row. This is consistent with SVP's bounded-acceleration premise
and SCM's different finite-variation scope. It does not exclude a
special native signed cancellation involving complementary fields,
original receiver curvature and (SCP7).

## 6. Remaining executable action

The source-sensitive action is to retain the signed first term of
(SCP7), substitute the actual contact/source identity before taking
absolute values, and test whether the full physical mark current or
original paired curvature cancels its fractional material derivative.
A generic fixed-center potential bound or an expected front-variation
budget does not complete that step.
