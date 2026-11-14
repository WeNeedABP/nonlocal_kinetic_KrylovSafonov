# The terminal-ground reaction is dominated by a genuine finite source face

Date: 2026-11-14 UTC. Author: /root/covariance_gate.
Abbreviation: **TGS**, version 1.
Status: positive source realization and whole-reward conditional fidelity;
independent audit requested. The inverse-age source trace remains open.

For IRA's original subexponential terminal ground, its positive dilation
reaction is bounded by the receiving loss of TWO FIXED genuine finite
channels. Their kernels do not depend on the reference age, observation
floor, or artificial horizon. These sources may be continued by the same
actual natural law. Their descendants have a linear native sharp-decoder
fidelity on the fixed reward strip. No instantaneous posterior loss is
bounded by that later fidelity in this note.

## 1. Fixed channels dominate the positive reaction kernel

Keep the native Student ground g=epsilon_0 r, the actual product receiver
eta=r g/a_*, and IRA's terminal ground

    k(w)=exp(-<w>^beta),              0<beta<1.

Multiplicative structural normalizations are harmless. In particular

    |grad k(w)|<=C g(w),       |grad k(w)|<=C eta(w).       (TGS1)

Let K_a(y)=int_a^infinity p_b(y)db/b. RKP1 gives, uniformly in a>0,

    K_a(y)<=C |y|^(-d),              y!=0.               (TGS2)

Define an original-even additive channel, in Lebesgue mark density,

    b_0(y)dy=c_0 |y|^(1-d)1_(|y|<=1)dy.                  (TGS3)

Choose c_0>0 structurally small. Since b_0(y)/|y|^(-d-sigma)
=c_0 |y|^(1+sigma)1_(|y|<=1), it fits in a fixed reserved fraction
of the original lower row. It has finite total rate. Its natural
receiving kernel is

    J_0(v,dw)=b_0(w-v)g(w)/g(v)dw.                       (TGS4)

Its natural rate is bounded uniformly in v, since all marks have
size at most one and the native ground has bounded translation ratios.

Use also a structural positive multiple J_1 of the WHOLE original-even
product channel from PSM1, after its natural transform. Its product half
has density c_1 a_* eta(w)dw, independent of v, and its reflected half
is retained. The whole natural rate is uniformly bounded. Both channels
can be reserved simultaneously by decreasing c_0,c_1 once.

For every nonnegative Borel test Phi(w), all v and a>0,

    g(v) int K_a(w-v)[-(w-v).grad k(w)]_+ Phi(w)dw
       <= C g(v) int [J_0(v,dw)+J_1(v,dw)]Phi(w).        (TGS5)

Proof: on |w-v|<=1, TGS1--2 bound the left density by

    C g(v)|w-v|^(1-d)g(w)
       <=C b_0(w-v)g(w),

using boundedness of g. This is C g(v)J_0. On |w-v|>1,
|w-v|^(1-d)<=1 for every d>=1. TGS1--2 bound the left density by
C g(v)eta(w), paid by the product half of g(v)J_1. The companion
adds a nonnegative quantity. This proves TGS5 pointwise; no moment
or regularity of the original parent law is used.

The construction is deliberately different from declaring the signed
reaction itself to be an even generator. The two comparison channels
ARE genuine original-even subchannels; their nonnegative source losses
dominate the reaction by a structural constant.

## 2. The exact SAME-posterior source comparison

For IRA/RKP use the original common-time population M_t, t=T-tau,
a=A tau, z=log(tau_*/tau), and its OWN posterior u(T,tau,f). Set

    Phi_(T,tau,x,i)(w)
       =E_Z h(x+tau w+epsilon Z)
            |i-u(T,tau,x+tau w+epsilon Z)|^2.

This is nonnegative, bounded and uses the same output and posterior
as the complete current. The signed reaction is

    -D_k/tau
       =-(tau z)^(-1) int M_t(dx,dv,di)g(v)
                    int K_(A tau)(w-v)(w-v).grad k(w)
                                      Phi_(T,tau,x,i)(w)dw.

Let the positive receiving source B_t^* be

    B_t^*(dx,dw,di)
       =int M_t(dx,dv,di)g(v)[J_0(v,dw)+J_1(v,dw)].       (TGS6)

Then TGS5 gives the structural estimate

    -D_k/tau <= C/(tau z) B_t^*(Phi_(T,tau)).             (TGS7)

The same estimate holds with the positive part of the integrand on
the left, so no cancellation is needed for this domination. All
reference ages, all original receivers, and every large physical mark
remain in the preceding exact IRA current. TGS7 is uniform in A>=1,
epsilon, and the native stage.

The natural law and its endpoint-weighted original law differ by NLA7's
bounded Feynman--Kac factor on the fixed horizon. Therefore B_t^* is a
bounded positive weighting of the actual marked J_0+J_1 receiving source
of the corresponding natural first-source population. One can retain the
original latent birth and its bounded path weight in an enlarged source
space. Subsequent descendants below always use the SAME full natural
continuation. There is no free-flight substitution or altered coefficient.

## 3. Bit supermartingales through the entire reward strip

This section makes explicit a consequence of NCG that does not require
the current physical time to precede the reward support. Write

    A(t)=int_t^H a(s)ds,
    h_0(t,z)=F^+(t,z),       h_1(t,z)=A(t)-F^-(t,z),

where F^+,F^- are NCG's SAME-reward upper and lower envelopes and
0<=F^-<=U<=F^+<=A. Their classical approximants satisfy

    D_q h_(i,n)=-a(t)|theta_tilde_j(t,x)-i|-J_(i,n),
    J_(i,n)>=0,                                             (TGS8)

with the already retained vanishing convex-penalty errors if that
approximation is used. For i=1 this follows from F^-=A-C, so h_1=C
is precisely the upper envelope for the complementary reward. Both
h_i are nonnegative supermartingales on the WHOLE horizon, not only
on the prereward buffer. Moreover 0<=Psi<=h_i.

Dynkin at the classical cutoff, bounded conditional convergence, and
the same full-work limiting passage as NCG give from every state

    E_Q,(s,z) int_s^H a(t)|theta_tilde_j(t,X_t)-i|dt
       <= h_i(s,z).                                      (TGS9)

At each fixed native stage the smooth reward approximates the original
theta_j in supremum norm by its chosen vanishing error. Thus TGS9 also
holds with theta_j plus that explicitly removed error. This is the
original sharp spatial decoder, not a modulus transferred to F^+,F^-
or U. The pointwise curvature potential remains

    E_Q,(s,z) int_s^H K(t,Z_t)dt<=C Psi(s,z),
    K=A_gF^++A_gF^-.                                     (TGS10)

The original first-source starting expectation of h_I is O(d_j), by
the two complementary native Bellman estimates. Consequently the
unchanged natural first-source occupation pays h_I and K linearly
on every bounded part of this horizon. Bounded NLA conversion factors
give the same statement for g-weighted original occupations.

## 4. Receiving and descendant sharp-decoder fidelity

Both J_0 and J_1 have bounded natural rate and bounded original-even
coefficient. For h_i>=0 their receiving identity is simply

    int J_m(v,dw)h_i(t,x,w)
       =ell_m(v)h_i(t,x,v)+L_(J_m)h_i(t,x,v)
       <=C[h_i(t,x,v)+K(t,x,v)],             m=0,1.      (TGS11)

The last step uses original increment evenness and the full centered
curvature: |L_(J_m)h_i|<=C A_g h_i<=C K. It does not require a
classical equation for the limiting envelopes. All channel integrals
are finite; the identity follows by paired integration and the native
curvature limit.

After integration on the original source population,

    int B_s^*(h_I(s,.))ds<=C d_j.                        (TGS12)

Choose any fixed birth strip and form the UNNORMALIZED accumulated
actual descendant population

    C_t^*=int_(s<=t) B_s^* P^Q_(s,t)ds,                  (TGS13)

where the strip restriction is included in B_s^*. Its mass is finite,
and neither the new birth time nor the original label is changed by
later physical marks. Tonelli and TGS9 give

    int a(t) C_t^*(|theta_j(t,X)-I|)dt
       <=int B_s^* h_I(s,.)ds+e_j
       <=C d_j+e_j.                                     (TGS14)

The same argument with TGS10 pays the descendant integral of K.
Here e_j is the already chosen smooth-reward error times a structural
mass/horizon factor, removed in the native order. No inverse recent
age appears in TGS14 because C_t^* is unnormalized accumulation.
If instead an actual age density is bounded by C/h, the displayed
right side incurs the explicit factor C/h.

TGS13 is independent of T,tau,epsilon, and the reference lower age.
On a fixed compact subinterval where a(t)>=c_a>0, TGS14 therefore
also gives an ordinary unweighted time integral of the ORIGINAL
sharp-decoder loss for this one common descendant population.

## 5. The exact obligation not supplied by this source realization

TGS7 tests B_t^* at its INSTANTANEOUS receiving face with

    h(x+tau w+epsilon Z)|I-u(T,tau,x+tau w+epsilon Z)|^2.

TGS14 controls the fixed reward decoder at GENUINE LATER descendants.
The posterior u is not that decoder, and TGS9 does not bound an
arbitrary fixed-output posterior loss. In particular neither

    B_t^*(Phi_(T,tau))<=C d_j

nor an order-h instantaneous trace from a future-potential estimate
has been proved. The factor 1/(tau z) in TGS7 remains a critical
source trace in the signed-prefix risk ledger. Adding a second cohort
to the posterior would require a new common-posterior identity and
all of its coefficient/time/source faces; one cannot combine losses
of separately fitted posteriors.

This note does concretize the remaining reaction as two fixed actual
channels and supplies their whole-reward chronology. It does not
prove RKP13 or a solution/refutation of the target.

## Exact dependencies

- RKP v1, d2e192bdf1acc218c770f314434f07260a7b53a8.
- IRA v1, 7efbe8391d8029c7603886bca2c22c2c7f0bf4b5.
- NCG v1, 6ab5fe9211e61239379e37d3895fc1ce0b2e60d1.
- PSM v1, a587239eee669bbd9123bab553df0b750a4c59f7.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.

All new kernel comparisons and the explicit extension through the
reward strip are proved above. Constants may depend on the fixed
terminal k and the reserved channel sizes, never on a fine floor.
