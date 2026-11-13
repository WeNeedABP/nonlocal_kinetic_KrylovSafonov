# Independent audit of NHR v2

Date: 2026-11-13 UTC.
Reviewer: /root/native_communication.
Exact source: 21e461444962fbfcc2d1b0607bf0f8980812ccfa,
notes/native_bellman_reproducer_work_and_residual_quadratic_form.md.
Scope: Sections 1--6, including the new full receiving transfer in 5a.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

The source does not claim a sign for the residual quadratic form or a
solution of the exact target. This audit confirms that limitation.

## Sources checked

I read the exact NHR v2 text and reconstructed the calculations against:
- NGB v2 2c07b3240b5265ba83bfe59e03f373e114d57ef8,
  particularly NGB5, NGB15, NGB20--21 and the pre-reward near-bit input;
- BTR v1 701e3a868a5ce6d18a5b363f59aeb35094ea7d26,
  its exact D operator and complete physical inequality BTR11;
- BTR-U v2 49bf86b86b85dc08703200a2a3753f6cdb52e1de,
  the fixed-test polynomial-growth/noise-averaged bound;
- SPC v1 1e1b06e24fc87de902e1325ee228a517ba72051d,
  the actual frozen H_v definition, zero mass and Gevrey tail;
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4,
  the bounded potential, complete large rate and product-start density.

The physical/horizon integration in the near-bit uses is the
PRE-REWARD strip of the JBP/BTR-U experiment. NGB's full work estimate
holds on a longer horizon, but |F-I| itself is not asserted small after
the future reward has been consumed.

## 1. Constant cancellation and legality of the limiting generator

The quantity D_g F in NHR1 is
g(v)^(-1)[delta_w^2(gF)-F(v)delta_w^2g]. It annihilates constants.
For the original increment-even q_s,
\[
 L_{Q_S}^{sm}F
  ={1\over2}\int_{|w|\le1}q_s(w)D_gF(w)\nu(dw).
\]
NGB20's absolute paired work makes this convergent at the actual
occupation-a.e. parents. The definition therefore does not require
an unproved classical PDE or second derivative of the continuous
Bellman limit.

For the other product ground G, the difference of receiving ratios
is O(|w|) on |w|<=1. The exact canonical drift is retained by symmetric
PV. The difference integral is absolutely convergent because
\[
 \int_{|w|\le1}|w||Delta F|\nu
 \le C(\Gamma_S F)^{1/2}
       \left(\int_{|w|\le1}|w|^2\nu\right)^{1/2}.
\]
Thus NHR5--6 are valid with no row derivative or field derivative
constant. No ground potential is omitted.

## 2. Complete reproducer term

The actual SPC H_v has zero integral and the stated uniform Gevrey
envelope. Student Peetre comparison and the lower original ellipticity
give Q_S(v,w)>=c< w >^(-d-sigma) for all w. Hence the reciprocal-kernel
integral in NHR7 is finite both at zero and at infinity, uniformly in
the frozen parent and auxiliary samples.

Weighted Cauchy--Schwarz proves NHR8 directly against the FULL old
natural energy. All large receivers occur in this integral. Combining
with the preceding small-generator estimate gives NHR9.

The domination G<=C g_S and the two-sided bounded potential in the
exact original-to-natural product-start density have the direction
needed in NHR10. Cauchy--Schwarz is taken on the actual finite weighted
observation/time/horizon measure. Its total mass is structurally bounded.
The resulting C(d_j+sqrt(d_j)) does not depend on the predictor dictionary.

## 3. Fixed-dictionary residual identity

The equation D Phi=D F-D(F-Phi) holds with the same frozen parent row.
The source's limiting definition of D F and ordinary smooth definition
of D Phi make the difference well defined occupation-a.e.

Since |F-Phi|<=1, the D F contribution is paid absolutely by NHR10.
BTR-U's fixed-model estimate pays (I-F)D Phi with C_D d_j on the
same original weighted population. This proves NHR11 exactly in
the stated native order.

No derivative of F is inserted into the differentiated risk.
The native error bounds are absolute and uniform over a fixed finite
dictionary, so a time-active measurable selector introduces no
switching-variation issue in NHR11 itself. This does not license a
different signed weak-transport estimate under such a selector.

## 4. Small and full large receiving transfers

For the small square,
|Delta Phi|^2>=|Delta e|^2/2-|Delta F|^2,
and Qhat<=C Q_S on |w|<=1. Endpoint weighting then uses the old
native full energy. The coefficient -1/4 in NHR13 is correct.

For the large receiving form, I checked the exact denominator
cancellation before taking any estimate:
\[
 G(v)Qhat(v,w)=q_s(v,w)G(v+w)
 \le C g_S(v)Q_S(v,w).
\]
No uniform outgoing large rate for Qhat is required.

Binary affinity gives
|I-F(v+w)|-|I-F(v)|=(1-2I)(F(v+w)-F(v)).
On the symmetric set |w|>1, original evenness of q_s gives
\[
 \int Q_S Delta F\,\nu
 ={1\over2}\int q_s D_gF\,\nu.
\]
The bounded COMPLETE old large rate and NGB20 therefore bound
the nonnegative receiver-error integral by
C|I-F(v)|+C A_gF(v). Its actual time integral is O(d_j).

The squared-loss difference is at most 2|I-F_receiver|. This proves
NHR16 with LINEAR error, independent of dictionary derivatives.
The field in the new residual is the actual F(t,x,v+w), not F at
the sender. No receiver Gamma trace is assumed or needed.

The complete large receiving integrals are finite after the original
endpoint cancellation: q_s G(v+w) is bounded, the original large
Levy mass is finite, and the parent population has finite mass.
Thus there is no hidden tail deletion.

## 5. The resulting scope is accurate

Combining BTR11 with the checked replacements gives NHR17. Its left
side still uses the original immutable I-target test. The two
negative forms are now the true small residual square and the
complete F-receiver squared residual. The risk comparison costs
only the existing ordinary native fidelity.

The remaining -2<E e D e> is not sign controlled in the actual
nonstationary occupation measure. Neither posterior orthogonality
nor a constant-coefficient Fourier sign creates an adjoint symmetry
for this measure. The source explicitly retains that gap.

I found no material correction needed. This audit does NOT establish
the remaining signed quadratic estimate, a spatial communication
theorem, the LCP intermediate-age fine trace, or the target regularity.
