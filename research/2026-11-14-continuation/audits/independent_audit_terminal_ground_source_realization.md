# Independent audit of the terminal-ground finite-source realization

Date: 2026-11-14 UTC. Auditor: /root/independent_route.
Verdict: **PASS at the stated auxiliary scope**.

Exact source audited in full:

- `../notes/terminal_ground_reaction_is_a_genuine_finite_source_face.md`,
  TGS v1, Git blob `68af9ef1ce1eaaeb3cc2671706463ecf7b1463e5`.

I reconstructed the kernel domination, original/natural channel
conversion, whole-reward bit equations, receiving payment, and the
actual descendant Tonelli argument. No correction is required.

## 1. The two comparison channels are genuine and finite

The near-mark density |y|^(1-d)1_(|y|<=1) has finite Lebesgue
integral in every d>=1. Dividing it by the stable Levy density gives
|y|^(1+sigma), so a fixed sufficiently small multiple lies inside a
reserved original-even lower channel. Its natural rate is uniformly
bounded because g(v+y)/g(v) is uniformly bounded for |y|<=1.

The second comparison channel is the WHOLE original-even product
channel. Its natural product half has constant rate and receiver
eta; its reflected half is positive and is retained. Both channels
can be reserved simultaneously by decreasing their fixed amplitudes.
TGS does not declare the signed ground reaction to be an even row.

## 2. Pointwise reaction domination has the right ground factors

The full stable-age kernel satisfies K_a(y)<=C|y|^(-d), uniformly
in a>0. The subexponential terminal ground has
|grad k|<=C g and |grad k|<=C eta.

For |w-v|<=1, the original-weighted reaction density is at most

    C g(v)|w-v|^(1-d)g(w),

which is bounded by C g(v)J_0(v,dw), using only the boundedness of
g(v). For |w-v|>1, |w-v|^(1-d)<=1, so the same density is at most
C g(v)eta(w), paid by the actual product half of g(v)J_1. The
normalizing a_* and reserved amplitude are fixed structural constants.

This verifies TGS5 for every nonnegative Borel test. The receiver
point, the latent parent velocity, and all large marks are unchanged.
Substitution of the EXACT IRA posterior test therefore proves TGS7
with the same posterior and the precise factor 1/(tau z). No refit
of a posterior occurs in this inequality.

## 3. Whole-reward bit supermartingales are correctly chosen

Let A(t)=int_t^H a, F^+ be the upper same-reward envelope, and
F^- the lower envelope. The bit majorants are

    h_0=F^+,
    h_1=A-F^-=C,

where C is the UPPER envelope for the complementary reward. Thus

    D_q h_i=-a(t)|theta_tilde_j-i|-J_i,
    J_i>=0,

at the classical approximation, with the stated vanishing convex
penalty errors if used. The time derivative of A is essential for
i=1 and has the correct sign. Using 1-F^- throughout the reward
strip would give a different statement; TGS does not do that.

The nonnegative supermartingale and conditional Dynkin arguments
give TGS9 from every actual phase through the entire horizon. The
same full-work limit gives TGS10. Since 0<=F^-<=F^+<=A,
Psi<=h_i for both i, as used in the source estimates.

I rechecked NLA5's smooth-decoder passage: at fixed j, theta_j is
globally uniformly continuous because W_j has bounded global first
time and spatial derivatives and eta retains its entire probability
tail. The chosen positive mollification therefore approximates in
supremum norm. TGS's return to the ORIGINAL theta_j costs only the
explicit already removed smoothing error, not a transferred modulus
for F^+, F^-, or U.

## 4. Literal receiving and actual descendants are distinct and paid

For either finite comparison channel,

    J_m h_i=ell_m h_i+L_(J_m)h_i
          <=C(h_i+K),

with K=A_gF^++A_gF^-. Original increment evenness supplies the
paired centered action. Since A_g(A-F^-)=A_gF^-, the complementary
bit uses the same K. The finite channel integral itself is absolutely
defined; no unproved receiving curvature trace is needed.

The original source expectation of h_I is native-small, and its
supermartingale property pays the ordinary occupation of h_I. The
same source gap pays K. The bounded Feynman--Kac factor in NLA7
converts the original endpoint-g weighting to the actual natural
population, retaining its original latent birth if desired. This
verifies TGS12, including the genuine whole channel.

For C_t^*=int_(s<=t)B_s^*P^Q_(s,t)ds, Tonelli and the EVERY-STATE
conditional reward estimate give

    int a(t)C_t^*|theta_j(t,X)-I|dt
       <=int B_s^*h_I(s)ds+e_j.

This is an unnormalized actual descendant measure with a finite
birth rate; there is no inverse-age factor. Introducing a normalized
age kernel bounded by C/h would introduce exactly C/h, as TGS says.
The comparison channels are fixed, so this common descendant family
is independent of artificial horizon, reference age, and Gaussian
floor. A substrip with a>=c_a>0 permits the stated unweighted time
consequence.

## 5. Scope retained by the audit

The passed result turns the positive terminal-ground reaction into
a literal finite receiving-source loss. It also pays the original
sharp decoder at genuine later descendants of those sources.

It does NOT pay the instantaneous receiving loss of the IRA
posterior, eliminate 1/(tau z), transfer a future potential to an
instantaneous work field, or justify fitting separate posteriors
and combining their losses. It supplies neither an instantaneous
source T H_u trace nor a sign for the parent/receiver commutator.
These are the same explicit limits stated in TGS Section 5.

Dependencies checked at their relevant exact interfaces:

- RKP v1, `d2e192bdf1acc218c770f314434f07260a7b53a8`.
- IRA v1, `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`.
- NCG v1, `6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`.
- PSM v1, `a587239eee669bbd9123bab553df0b750a4c59f7`.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`,
  especially its exact prefix density and fixed-j reward smoothing.

