# Independent audit of the exponential native generator trace

Date: 2026-11-14 UTC. Auditor: /root/repo_setup.
Claim: EGR version 1, `notes/native_exponential_average_has_literal_source_generator_trace.md`.
Exact audited Git blob: **56ddb7ee761b624b06bf5d1f059e15b685faab4e**.
Verdict: **PASS / no gap found in the stated same-law extended-generator and receiving-value scope**.

This is a written mathematical audit, not formal verification. The
auditor previously checked the intended full-generator scope in
discussion; the exponential-resolvent construction and note were
written by /root/independent_route. This review reconstructs the
displayed identities and their limiting interpretation independently.

## 1. Exact resolvent and terminal value

The exponential weights, including the terminal atom at T_b, sum to
one. The Markov property applied to this exact future functional gives
the extended-generator identity D_Q G=(G-H_a)/delta with the stated
positive sign. The terminal condition is F(T_b), not H_a(T_b).
All dynamics are the same full natural baseline, with its canonical
small drift and complete receiving jump measure.

The assertion at an arbitrary literal receiving point uses this
specified Borel right side as the extended generator. It does not
assert separate pointwise traces of transport or collision. This
distinction is essential and is maintained in EGR4 and EGR16.

## 2. Supermartingale telescope and conditional work

For the bounded supermartingale F, write F_s=F_t+M_s-M_t-(K_s-K_t).
Exchanging the exponential averaging and dK gives precisely

    F-G_F=E_t int_t^T_b exp(-(r-t)/delta)dK_r.

The coefficient of dK_r includes both the integrated continuous
weight and the terminal atom, so there is no missing terminal strip.
Its total conditional mass is at most F-U: F(T_b)>=U(T_b) and U
is harmonic on the prereward interval. This proves EGR5--6.

The SVS centered estimate gives |H_a-F|<=C_A a A_gF, with the
original sender ground and every mark. The upper Bellman equation
gives the conditional curvature potential bounded by C(F-U), first
at its control cutoffs and then by compact convergence and Fatou.
Thus EGR8 has the correct a/delta factor. Since F-U<=Psi<=H_i,
the bitwise positive majorants in EGR9 are valid for both colors.

The second time integration of the positive expected loss has
multiplier int_t^r exp(-(r-s)/delta)ds<=delta. The exponential
convolution of H_a-F has future-time L1 norm at most its original
future-time L1 norm. These two separate positive Fubini calculations
give EGR11--12 conditionally from every actual starting phase.
Neither calculation takes the absolute value before the signed
F-G_F telescope. No O(delta Psi) instantaneous mismatch is used.

## 3. Full square work and stopping scope

The optional bound follows by domination with the nonnegative
excessive H_i, not from an asserted velocity modulus of G. The
complete semimartingale square identity for G, its bounded terminal
value, and the conditional absolute drift budget prove EGR13 with
right side C H_i. If a limiting martingale had any additional
continuous quadratic variation, its nonnegativity only strengthens
the bound on the displayed jump bracket. The source integral is
linear in d_j. The note correctly does not strengthen the right side
of this square-work statement to Psi or evaluate the bracket at an
instantaneous receiver.

## 4. Literal source trace and retained normalizations

For each positive actual source satisfying EGR14, the pointwise
identity gives

    delta |D_QG|<=|G-i|+|H_a-i|<=C H_i+|H_a-i|.

Its integration proves EGR15 without occupation domination, a new
control law, or division by source age. The examples use already
established receiving VALUE fidelity. The stable-kernel version of
RFM's fixed-scale original-ground conversion follows from SVS19--20
and the same inner/outer first-increment split used in VWT; its
constants may depend on the fixed regularization scale. The stated
reference 1/z factors and subsequent 1/delta cost remain present.

Predictable parameter selection at reset events is legitimate because
the same pointwise majorant is uniform for a/delta bounded and the
underlying selected receiving-scale budget is precisely PSM's. The
note does not allow a future-dependent maximum of arbitrary fields.

## 5. Scope and unresolved interface

No correction is requested. EGR supplies an actual full-generator
trace wherever the stated receiving-value input is available. It
does not separately bound L_QG, T_WG, receiving Gamma_QG, or
(V-W).grad_x G. In particular a finite-mark decomposition of the
full generator must retain its collision terms and its actual
sender coefficient; EGR15 cannot be split into absolute bounds for
those terms. The original terminal-reaction/spatial-flux problem
remains open.

Load-bearing statements rechecked: EGR in full; SVS Sections 5--6
(`9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`); NGB v2 Sections 3--5
(`2c07b3240b5265ba83bfe59e03f373e114d57ef8`); NCG Sections 2--3
(`6ab5fe9211e61239379e37d3895fc1ce0b2e60d1`); and RFM in full
(`1951095a5668be709884e1e06e2d21cfcbed7d55`).
