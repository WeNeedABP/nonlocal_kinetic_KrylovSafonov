# Independent audit of the common folded exponential ledger

Date: 2026-11-18 UTC. Auditor: `/root/native_current`.
Target: **CFR31 v1**, `../notes/root_common_fold_bounded_exponential_current.md`,
frozen blob `f90baeb3bc9fbc4d07eb387a0014198c73a03b51`.
Verdict: **NO_GAP_FOUND in the stated auxiliary construction and conditional
reduction.** This verdict does not establish CFR17 or the unrestricted
Hölder target.

## Sources read and scope reconstructed

Read CFR31 completely and reconstructed its use of CPB v2
`9c264371414cff9e6206dfe9c9abb6c36147c00d`, DFB28 v2
`9c1127952e835436345db351fdbb8f8df5760c76`, and the complete NBL31 v1
`44420c59906d769e7c42df891bcd838bf6ba6009`. The earlier complete reads of
AHB, NEX31 v2, NWB31 and the compatible Gramian FKG30 were also used.
This is a new common-law construction and not a restoration of the
invalid sender-only generator shortcut in NEX31 v1.

## 1. Actual row and full folded drift

At a smooth fold sender write `E=delta^2 H=s delta^2 W-R`, with
`R>=0`. The selected actual row is based on `E`, as in CPB. The
original comparison equation gives the native integrand

    (q-k*)E/2-k*R/2.

The selector bounds its first term above by
`-lambda |E|/4+O(alpha^2 r0)`, while the second is at most
`-lambda R/2`. Since `|delta^2 W|<=|E|+R`, the combined bound is
`-lambda (|delta^2 W|+R)/4+O(alpha^2 r0)`. This recovers CFR2 with all
receivers and the stated paired normalization. The same row is used
for both original tags. At the fold corner use the inherited one-sided
subgradient/Tanaka convention and retain its favorable measure.

## 2. Barrier and the exponential at actual receivers

The amplified DFB barrier is nonnegative and has nonpositive complete
drift under every allowed upper-bounded row in the live box. In the
approximation box, its domination of twice the overshoot gives
`H+B>=B_alpha/2+alpha`. Outside that box the actual cutoff covers the
global classical bound. Therefore the exponential is in `(0,1]`
globally. At any true box receiver `max(|x|,|v|)>=R_j`, the kinetic
power in `Q^alpha` tends to infinity at fixed alpha, including at a
continuous spatial exit. The uniform receiving exponential tends to
zero. This justifies the linear finite-removal Brier payment without
a reference density or a lower population bound.

The exact exponential remainder is `h Phi(h'/h)`, and the multiplied
large-mark expression is `h'-h+k h Delta F`. The labels are bounded;
the remaining field increment grows at most as `|w|^(2alpha)` at each
classical stage, so every large mark is legal. At a nonsmooth fold
corner it is specifically the **exponential chain remainder** that is
quadratic in a small mark: `Phi(exp(-k Delta F))=O(|w|^2)`. The full
folded generator is interpreted in its inherited Tanaka sense and
need not have a finite pointwise quadratic second-difference bound at
the corner. CFR's later finite-annulus/Tanaka qualification supplies
that required interpretation; no classical C2 assertion for `F` was
used in this audit.

Integrating the submartingale inequality for bounded `h` on each
original color gives CFR7, including the actual box debit. The resulting
budget is unweighted in physical time. Its `O(theta)` refinement is
only asserted for small theta, as required.

## 3. Current and fine face

The exact identity

    R_G h'-h+k h Delta F = h log R_G+h Phi(R_G h'/h)

uses the same field at all actual receivers. Pairing the logarithmic
kernel term and using `sum_i Q_i Pi=Q` gives the adverse clock in
CFR11; the pure shape derivative is retained separately. Bounded
labels and `Q_i<=1` justify direct absolute output integration. The
receiver removal is linear in its one genuine exit measure and thus
includes diffuse exit-time distributions.

For `0<g<1`, the event `Y_i>=g` implies
`|clip(W)-i|>=g`, even for raw values outside `[0,1]`. CPB's actual
common-law fidelity therefore bounds its source mass by `C alpha/g`.
This deletion is performed only at one static fine face. Along that
deletion interval the Brier derivative is at most one, so the error
is the removed label mass, with no square-root loss. On the remaining
good sources `H=Y_i`; this equality is used only to bound the static
opposite-source product, where it is legitimate. The NEX sharp pair
estimate then gives the other fine-face term.

The parameter conditions are consistent: first choose fixed
`theta>2 sigma gamma`, then `0<eta<1`, and finally positive `K`
satisfying CFR16. Both fine terms, the original relative source,
and the genuine box face have the claimed ordered limits. No gray
receiving measure is needed, because no gray stop was introduced.

## Remaining obligation

CFR17 is an actual common-law, common-field, output/horizon-weighted
signed reserve-minus-dilation estimate. The current, face, or unweighted
label budget alone gives no sign to that integral. Any use of the
JFR shared-receiver gain must retain the actual common receiver and
must not spend its logarithmic cancellation twice. A proposed closure
still requires an independent derivation of that signed estimate.
