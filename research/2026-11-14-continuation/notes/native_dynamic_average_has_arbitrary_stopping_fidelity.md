# Native dynamic averages of the regularized field have arbitrary-stopping fidelity

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **DAF**, version 1.
Status: proved conditional comparison and maximal estimate, independent
audit requested. The dynamically averaged field is DIFFERENT from the
instantaneous velocity regularization. Its velocity score is not asserted.

## 1. Definition on the unchanged natural evolution

Use exactly NGB's natural baseline transition P_(t,s), limiting envelope
F, and NLA's harmonic field U for the SAME future reward. Work before
T_1, so 0<=U<=F<=1. Let W=F-U. PSM3 gives pointwise from every state

    E_(t,z) int_t^H A_gF(s,Z_s)ds <=(2/kappa)W(t,z).    (DAF1)

For the Student regularization F_l=P_l(gF)/P_lg, 0<l<=L, VSC gives

    |F_l-F|<=C_L l^sigma A_gF.                       (DAF2)

Fix delta>0 and t+delta<=T_1. Define the NATIVE dynamic average

    G_(delta,l)(t,z)
       =(1/delta) E_(t,z) int_t^(t+delta)
                          F_l(s,Z_s)ds.              (DAF3)

This uses the full actual original natural evolution, not free
transport or a constant-reference future. It remains between zero and
one. A fixed native index supplies the usual continuous versions; all
inequalities below are also valid for the directly defined expectations.

## 2. Pointwise comparison with the same native envelope

Before T_1, F(t,Z_t) is a bounded supermartingale and U(t,Z_t) is a
bounded martingale. Consequently, for 0<=s<=delta,

    0<=F(t,z)-E_(t,z)F(t+s,Z_(t+s))<=W(t,z).          (DAF4)

The upper inequality uses F>=U and harmonicity of U. On the other hand,
DAF1--2 give

    (1/delta) E_(t,z) int_t^(t+delta)|F_l-F|(s,Z_s)ds
                <=C_L(l^sigma/delta)W(t,z).           (DAF5)

Combining DAF4--5 proves the two-sided comparison

    -[1+C_L l^sigma/delta]W
          <=G_(delta,l)-F
          <=C_L(l^sigma/delta)W.                     (DAF6)

In particular, when l^sigma<=C_*delta,

    |G_(delta,l)-F|<=C_(L,C_*)W.                     (DAF7)

This is pointwise in the starting phase, not merely an integrated
native estimate. It spends a FUTURE work potential, which is why it
does not require a stopping trace of A_gF.

For the exact stable regularization F_a^st=P_a^st(gF)/P_a^stg, SVS's
|F_a^st-F|<=C_A a A_gF gives precisely the same result with a/delta
in place of l^sigma/delta.

## 3. Arbitrary-stopping and pathwise threshold consequences

The process W(t,Z_t)=F(t,Z_t)-U(t,Z_t) is a bounded nonnegative
supermartingale before T_1. Define h_0=F and h_1=1-U, as in PSM.
For i=0,1 we have

    |F-i|<=h_i,       W<=h_i.

Thus DAF7 gives

    |G_(delta,l)(t,z)-i|<=C_(L,C_*)h_i(t,z).           (DAF8)

The same pointwise comparison applies at every original stopping time
tau with tau+delta<=T_1. It also immediately gives the pathwise maximum
estimate on every interval [S,T_*] with T_*+delta<=T_1:

    P{sup_(S<=t<=T_*) |G_(delta,l)(t,Z_t)-I|>eta_0}
       <=C_(L,C_*) eta_0^(-1) E h_I(S,Z_S)
       <=C_(L,C_*) d_j/eta_0.                         (DAF9)

Here the first inequality is the elementary maximal inequality for
the nonnegative supermartingale h_I; I is fixed by the original source
and remains measurable thereafter. The source estimate is exactly
NGB/NLA's original near-bit estimate. No event clock is needed in DAF9.
For every p>1, layer cake also gives

    E[sup_(S<=t<=T_*)|G_(delta,l)(t,Z_t)-I|]^p
                            <=C_(L,C_*,p)d_j.         (DAF10)

If a family of parameters obeys l<=L, l^sigma<=C_*delta, and
t+delta<=T_1, the SAME pointwise bound DAF8 holds for its supremum.
Parameters can therefore be selected after observing the current
physical phase without changing the estimate. A zero or null event
convention can be used for an empty parameter family.

## 4. Exact limitation: the two desired properties belong to different fields

VSR proves uniform velocity derivatives for F_l, for example

    |D_v F_l|<=C l^(-1)min(F_l,1-F_l).

DAF9 proves arbitrary-time threshold fidelity for G_(delta,l). The
native transition P_(t,s) in DAF3 depends on the full phase-dependent
original row. Differentiating it in its starting velocity would also
differentiate its law; the original row has no native-uniform phase
modulus. The VSR score bound therefore cannot be copied onto G.

Nor may DAF3 be replaced by a free-ballistic or constant-stable future
without a further actual-law comparison. The entire proof of DAF5
uses the same-law conditional work identity DAF1.

Thus this note supplies a genuine field with arbitrary-stopping
near-bit fidelity which remains pointwise close to the native envelope.
It does not yet supply a field having BOTH that property and VSR's
uniform velocity regularity. Establishing that compatibility, or using
the dynamic average without it, is a precise remaining task. No target
resolution or spatial-crossing contradiction is asserted.

## Exact dependencies

- NGB v2, `2c07b3240b5265ba83bfe59e03f373e114d57ef8`.
- NLA v2, `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`.
- PSM v1, `a587239eee669bbd9123bab553df0b750a4c59f7`, independently audited
  in `31606f7f31f264d0c4a9ae688c4ad6510fe1f702`.
- VSC v1, `0e8dbfa7bfd2da5b545a44c4989a5ad0b2361f6d`.
- VSR v1, `287c446373a1c18052956a1c3f581ec515f55706`, only for the stated
  contrast with the instantaneous field's velocity score.
- SVS v1, `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`, only for the exact
  stable-age variant.
