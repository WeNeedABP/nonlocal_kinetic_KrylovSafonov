# Independent audit of native Student velocity regularization

Date: 2026-11-14 UTC. Author: /root/independent_route.
Abbreviation: **AVR**, version 1.
Verdict: the stated VSC and VSR auxiliary estimates pass the checks below.
They retain their explicit original-occupation and velocity-only scope.
No transport derivative, receiving-curvature trace, changed-law estimate,
or target closure follows from this audit.

## 1. Exact audited objects and inherited input

The complete local files read and independently reconstructed were:

- `notes/native_velocity_smoothing_current_paid_at_original_senders.md`,
  VSC v1, Git blob `0e8dbfa7bfd2da5b545a44c4989a5ad0b2361f6d`.
- `notes/student_velocity_regularization_preserves_native_curvature.md`,
  VSR v1, Git blob `287c446373a1c18052956a1c3f581ec515f55706`.

Their native input is NGB v2,
`research/2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md`,
blob `2c07b3240b5265ba83bfe59e03f373e114d57ef8`, especially NGB1--4 and
NGB20. The full NGB source was read earlier in this continuation;
these sections and its prohibition on asserting a classical equation
for the limiting envelope were reread for this audit. NLA v2,
blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, supplies the exact bounded
Student potential conversion on the same original first-source law.

Write sigma in (0,2), nu(dy)=|y|^(-d-sigma)dy, and
g(v)=epsilon_0 c< v >^(-d-sigma), with the fixed native normalization.
All constants below may depend on this fixed ground and on a prescribed
finite upper smoothing scale L, but not on l in (0,L] or on the native
classical index. The dimension is the actual dimension after any
already-authorized dimension lift; no mismatched Student tail is used.

## 2. Frozen signed row and complete smoothing kernel

Let b be any measurable even mark function with |b|<=1, frozen at the
sender throughout the convolution. Put

    H_l(y)=(1/2) int b(w) delta_w^2 r_l(y) nu(dw),
    r_l(y)=c l^sigma(l^2+|y|^2)^(-(d+sigma)/2).

The proof of VSC3 uses only |b|, not b>=0. For |y|<=2l, the mark split
at l gives C l^(-d-sigma). For |y|>2l, the split at |y|/2 gives

    C l^sigma |y|^(-d-2sigma) + C |y|^(-d-sigma)
       <= C |y|^(-d-sigma).

In the second term the full incoming integral is bounded using
|w|^(-d-sigma)<=C|y|^(-d-sigma) on that outer mark region and
int r_l(y+w)dw=1. No receiving tail is dropped. Thus

    |H_l(y)|<=C(l+|y|)^(-d-sigma)<=C nu(y),  y!=0.

H_l is even. The bound
||delta_w^2 r_l||_1<=min(C_l|w|^2,4) justifies the original mark
Fubini integral, removes the symmetric cutoff, and proves int H_l=0.
In particular H_l is integrable for each fixed l, though its L1 norm
is of order at most l^(-sigma), not uniformly bounded as l decreases.

For A_gF(v)=int|D_gF(v,y)|nu(dy)<infinity, direct pairing of y and -y
then gives exactly

    [L_b P_l(gF)-F L_b P_l g]/g
          =(1/2) int H_l(y) D_gF(v,y)dy.

The right side is absolutely convergent and bounded by C A_gF(v).
The equality keeps the ORIGINAL value F(v) in its centering. It does
not replace b by its row at v+y. This verifies the signed-row extension
used in VSR, including its factor 1/2.

## 3. Ground and the curvature identity

The complete Student convolution satisfies c_L g<=g_l=P_lg<=C_L g.
For the upper comparison split |y|<=|v|/2 and its complement; in the
complement use r_l(y)<=C_L< v >^(-d-sigma) and int g<infinity.
For the lower comparison restrict |y| to a fixed bounded ball of
uniformly positive r_l mass for 0<l<=L, and use the bounded relative
translation ratio of g there.

Every fixed relative derivative of g_l is uniformly bounded by
differentiating g inside the positive convolution. Consequently the
paired small-mark part of L_b g_l/g_l is bounded, and the comparison
with g pays the full large receiving integral uniformly in v and l.
One can also verify this bound by commuting the frozen L_b with P_l:
the known bound |L_b g(z)|<=C g(z), uniform over every such even b,
implies |L_b P_lg(v)|<=C P_lg(v). Either argument retains the frozen
row and all marks.

With F_l=P_l(gF)/g_l, the identity requiring audit is

    L_b^(g_l) F_l
      =(g/g_l) C_l^b F +(F-F_l)(L_b g_l/g_l).

It follows simply by expanding L_b(g_l F_l)-F_l L_b g_l. There is
no coefficient derivative or hidden source-to-receiver swap.
Moreover r_l<=C l^sigma nu gives

    |F-F_l|<=C l^sigma(g/g_l) A_gF.

Together these prove |L_b^(g_l)F_l|<=C_L A_gF for all frozen signed
even |b|<=1. The exact duality is

    A_(g_l)F_l=2 sup_(even |b|<=1) L_b^(g_l)F_l,

because D_(g_l)F_l(v,w) is even in w; the maximizing b is its sign.
Thus VSR3 has the stated uniform-in-l constant. This is curvature
centered with g_l. An uncomputed replacement of g_l by g is not licensed.

All these generators are finite at each l>0: the smoothed function
has bounded velocity derivatives, the ground has bounded relative
derivatives, the paired increment is O(|w|^2) near zero, and the full
natural receiving rate is uniformly bounded outside the unit ball.

## 4. The strong derivative-to-binary-error estimate

Let N_l=P_l(gF). Positivity and |D^k r_l|<=C_k l^(-k)r_l imply

    |D^k N_l|<=C_k l^(-k)N_l,
    |D^k g_l|<=C_k l^(-k)g_l.

Repeated quotient differentiation proves
|D^k F_l|<=C_k l^(-k)F_l. The same calculation for the positive
numerator P_l(g(1-F)) proves the bound with 1-F_l. Hence

    |D^k F_l|<=C_k l^(-k)min(F_l,1-F_l)
              <=C_k l^(-k)|F_l-i|,  i in {0,1}.

This uses only 0<=F<=1 and the positive velocity convolution, and
requires no derivative of F, x, time, or the original row. It is
valid for every fixed derivative multiindex. The constants are not
claimed uniform as k grows or l tends to zero.

The binary loss identity also has the correct sign and normalization:

    P_l[g|F-i|]
      =P_lg |F-i|+(1-2i)[P_l(gF)-F P_lg].

Thus the receiving absolute loss is controlled linearly by the native
sender loss and centered curvature. There is no square-root loss.

## 5. Native integration and exact remaining interface

NGB20 pays A_gF on the same full natural law after the prescribed
annular-envelope limit. The native value estimate and NLA's bounded
potential conversion give the corresponding g-weighted estimate on
the original first-source population, with the original birth and
immutable bit retained. Integrating the pointwise identities above
therefore proves VSC13 and VSR9--11 exactly as stated. A latent birth
in that fixed common-time population does not change the identities.

These estimates are not assertions about receiver values of A_gF.
In particular, A_(g_l)F_l(v)<=C_L A_gF(v) does not state
P_l[g A_gF](v)<=C g(v)A_gF(v). The latter would require a different
proof. Nor does velocity convolution commute with kinetic transport:
at a classical stage it introduces the receiving velocity mismatch
against the spatial gradient. NGB's limiting F has no asserted
classical transport equation in the first place.

Consequently the new uniform velocity smoothness is a legitimate
same-field input to a future Palm or transport argument. It does not
by itself identify a zero-age receiving transport trace, transfer
instantaneous receiving work to ordinary occupation, or justify a
constant-reference kinetic continuation. Those interfaces remain open.

