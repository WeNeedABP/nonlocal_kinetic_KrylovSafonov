# The pointwise folded comparison survives a structural open set of even rows

Date: 2026-11-10 UTC. Author: /root/repository_recovery.
Abbreviation: **RRP**.
Status: auxiliary pointwise/native-law lemma; independent audit requested.
Version 2 corrects only the closing backtick of the SOT source citation.
Version 1 `7978aef8a32b6a7c415db34ab3af4cb37647951b` is preserved at
`../versions/pointwise_folded_comparison_uniform_row_perturbations_v1.md`.

This isolates a consequence of the original pointwise Pucci comparison
which is stronger than transferring an already-integrated budget.
It does not identify the actual law with an additive reference law.

## 1. Exact classical input

Use CPB, source
`../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`, and its matching
independent audit `790be0c49ec3f659b2bcf76c9f001b2d94eb2b86`.

On the interior before the ORIGINAL true exit, the classical W obeys
\[
 TW+L_{k^*}W=g,\qquad |g|\le h_j,\qquad
 \lambda\le k^*(t,z,w)\le\Lambda ,
 \tag{RRP1}
\]
at every point, with k* increment-even. Put
\[
 H=\min(W,1-W),\quad s=1\ \hbox{below and at }W=1/2,\
 s=-1\ \hbox{above},\quad
 D_H=\delta_w^2H,\quad R_w=s\delta_w^2W-D_H\ge0.
\]
Then \(|\delta_w^2W|\le|D_H|+R_w\).

Let q be CPB's exact smoothed folded selector, with
\(\lambda/2\le q\le\Lambda+\lambda/2\).
Its pointwise finite-annulus algebra is
\[
 (q-k^*)D_H-k^*R_w
 \le-{\lambda\over2}|D_H|-\lambda R_w
                  +{\Lambda\over2}\epsilon(t)r(w),
 \quad r(w)=\min(|w|^2,1).
 \tag{RRP2}
\]
The following argument uses this inequality before any integration
against a process law.

## 2. Uniform perturbation and coercivity

Let b be increment-even and satisfy
\[
 |b(t,z,w)|\le\lambda/4,\qquad \widetilde q=q+b.
 \tag{RRP3}
\]
Thus
\[
 \lambda/4\le\widetilde q\le\Lambda+3\lambda/4 .
 \tag{RRP4}
\]
Adding \(bD_H\) to RRP2 gives
\[
 (\widetilde q-k^*)D_H-k^*R_w
 \le-{\lambda\over4}|D_H|-\lambda R_w
                      +{\Lambda\over2}\epsilon(t)r(w).
 \tag{RRP5}
\]
After the factor one half in the paired generator,
\[
 (T+L_{\widetilde q})H
 \le h_j+\eta(t)
       -{\lambda\over8}\int|D_H|\,d\nu
       -{\lambda\over2}\int R_w\,d\nu,
 \quad
 \eta(t)={\Lambda\over4}\epsilon(t)\int r\,d\nu .
 \tag{RRP6}
\]
As in CPB, this is interpreted through the localized concave
Tanaka formula at the fold cusp. Finite annuli are used first;
the nonnegative losses permit the annulus limit. In particular
one obtains the raw-curvature lower bound
\[
 d\widetilde K_t\ge{\lambda\over8}
      1_{\{t<\widetilde\tau_j\}}
          {\cal A}_W(t,\widetilde Z_t)\,dt ,
 \quad {\cal A}_W=\int|\delta_w^2W|\,d\nu .
 \tag{RRP7}
\]

Here \(\widetilde Z\) is an ACTUAL process with row
\(\widetilde q\), and \(\widetilde\tau_j\) is its own first exit
from the same original CPB box, including its actual overshoot.
The process is not obtained by evaluating the old q-occupation
at a new receiver. No Radon--Nikodym density between the two
path laws is asserted or used.

## 3. Realization scope and native estimates

For the following important subclass no new existence hypothesis
is required: b is bounded, even, and continuous in (t,z) at every
nonzero w. The same dominated-convergence argument as CPB gives
a continuous bounded smooth-test generator. Retain an additive
\(\lambda/4\)-stable baseline and interlace the remainder outside
an inner cutoff. CPB's tightness, exact-generator limit, conditioning
and common Hunt-selection argument applies with the new structural
row bounds RRP4.

The selected family is common to both initial tags. The row may
depend on W and on prescribed deterministic parameters, but not on
an unobserved tag. A larger Borel or predictable class can be used
only when an actual common realization and its stopped formulas
are separately supplied. RRP is not an existence theorem for every
path-dependent perturbation.

The CPB sharp range envelope and stable maximal moment estimates
are uniform under the structural upper bound in RRP4. Thus its
true-overshoot estimate, including the O(alpha^2) overshoot square,
holds on this new law. Taking expectations in RRP6--7 gives
\[
 \widetilde E\int_0^{T\wedge\widetilde\tau_j}
       {\cal A}_W(t,\widetilde Z_t)\,dt
             \le C_T\alpha+o_j(1).                        \tag{RRP8}
\]
The initial near-bit condition is the same prescribed one as CPB.
The original comparison RRP1 also gives POINTWISE
\[
 |TW|\le h_j+{\Lambda\over2}{\cal A}_W,\qquad
 |L_{\widetilde q}W|\le C_{\lambda,\Lambda}{\cal A}_W.
\]
Therefore both absolute terms have the same bound on the NEW law.

The stopped raw drift variation is controlled by the new folded
clock. CPB's product identity for \(\widetilde K^2\), its sharp
overshoot square, and the two convex clipping compensators can
then be repeated verbatim. For the actual stopped clipped field
\(\widetilde F=f(t\wedge\widetilde\tau_j,
                  \widetilde Z_{t\wedge\widetilde\tau_j})\),
\[
 \sup_{t\le T}\widetilde E|\widetilde F_t-I|
 +\widetilde E\,{\rm TV}(\widetilde B^F)
 +\widetilde E[\widetilde M^F]_T
 +\widetilde E\int_0^{T\wedge\widetilde\tau_j}{\cal A}_f
 \le C_T\alpha+o_j(1).
 \tag{RRP9}
\]
All constants are uniform over b in the stated structural class.
The inner cutoff is removed at fixed classical j; the classical
limit is taken at fixed alpha. The horizon retains CPB's strict
future buffer.

One may reserve a single sufficiently small genuine even Student
source simultaneously beneath ALL the rows RRP4. CWF's counted
fold/clipping argument then applies separately on each of these
actual laws, with uniform structural constants. Natural ground-state
transfer can likewise be carried out separately. This statement
recomputes each law's compensators; it does not transplant a
compensator or posterior from one law to another.

## 4. What this does and does not provide for the source test

A concrete admissible perturbation is
\[
 \widetilde q_\theta=(1-\theta)q+\theta q_{\rm ref}
\]
where \(q_{\rm ref}\) is a fixed even stable row and theta is small
enough that \(\theta\|q_{\rm ref}-q\|_\infty\le\lambda/4\).
Thus a whole interval of laws with a prescribed homogeneous
fraction has the same native conclusions directly from the
pointwise original equation. Their path laws may be mutually
singular; the proof does not require equivalence.

This is not removal of the rough part of q. In general the value
theta=1 is outside RRP3. In particular the FCD/CAC high reset rate
requires an original selected-channel multiplier growing like
\(R^{\sigma+2}\), which is not a structural RRP3 perturbation.
One cannot replace its existing clock likelihood by RRP8 without
checking a different pointwise inequality.

More generally, adding a finite jump operator J changes the fold
formula by its LITERAL \(JH\). Bounding only \((JH)_+\) is not enough
to preserve the immutable-bit estimate: a jump from W=0 to W=1
has \(\Delta H=0\) and \(|\Delta W|=1\).
The actual field-jump/drift budget for J must also be paid.
This elementary example explains why a high-rate reset filtered
only to decrease the folded height is not a native bit-preserving
source construction.

For SOT's actual/reference comparison, source
`striped_source_two_time_overlap_and_actual_adjoint_gate.md`,
blob `4233cfef2560b0f52c927dea7247ef1f55dede41`, RRP8 is still
a bound on the actual occupation of each newly specified law.
Its use on the backward reference extension \(U_{r,t}\theta\)
would require a new estimate: the curvature in RRP8 is that of W,
not that of the reference adjoint test. Neither a receiver
domination nor that adjoint estimate follows from RRP1--9.

## 5. A precise initial tangent check on the frozen diagnostics

If initially
\[
 W(0,x,v)=b(x)+c\alpha^2\phi(v)
\]
as in DNC/RFA, its full original velocity generator satisfies
\(|L_{k^*}W(0,x,v)|\le C\alpha^2\) uniformly in phase.
Thus every pointwise CPB extension necessarily has
\[
 \partial_tW(0,x,v)=-v\,b'(x)+O(\alpha^2+h_j).
 \tag{RRP10}
\]
This condition is imposed also at the transition points where the
chosen initial population has zero mass.

Here ATB denotes `adaptive_temporal_bridge_and_paid_large_velocity_transport.md`,
blob `623312c6bb0bf48c287845dcfa4021af76c008e1`, audit
`56b85f1e280d8fb689c63ed99c8d842b51709188`.
For example ATB deliberately flattens its rotation angle near
zero, so its central field equals b(x)+c alpha^2 phi(v) for a
nonzero initial time interval. At a central transition point
and fixed nonzero compact velocity, its |TW| is of order
\(1/\tau\), while its initial full velocity curvature is
O(alpha^2). It therefore fails the pointwise comparison on
that interval, even though its stated actual integrated work
bounds are valid. This agrees with ATB's explicit scope fence;
it is not a correction of ATB.

RRP10 alone has no uniform propagation interval without further
control of the classical derivatives. Its initial tangent must
not be promoted to an extension-independent cost on a fixed
future horizon. The full original pointwise equation is now
used in RRP's uniform family statement, but the authoritative
target and SOT's actual receiver bridge remain unresolved.
