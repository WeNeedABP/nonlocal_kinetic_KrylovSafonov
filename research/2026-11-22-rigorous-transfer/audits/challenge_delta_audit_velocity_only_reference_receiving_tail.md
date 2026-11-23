# Delta audit: bounded far exterior for velocity-only contact resets

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

**Current source:** `notes/contact_velocity_only_reference_resets.md`, exact
Git blob `dad8a999edbd182351d28f9c40f3757328e8672c`.
**Base full audit:** `challenge_audit_velocity_only_reference_resets.md`,
exact `c3a3665e0240002bfb49370b99d9088d23f3c5d3`, reviewing
`b80b8bbe2f291f21f2de8ffc341da42527d64193`.
The base source and the intermediate `5ba36a37360f9df0a49943235da63301fe74bfff`
are preserved under `versions/`.

**Verdict: NO_GAP_FOUND for the stated paid finite-receiver variant, with
its explicit receiving-box premise and order of choices.** The core
finite-hybrid construction and all ledger signs are unchanged. This delta
review does not extend the theorem to a source construction that lacks
the prescribed finite classical receiving region.

## 1. Contact attainment is included in the receiver budget

The intermediate revision correctly paid the far-curvature tail but did
not yet explicitly ensure global contact attainment for a merely Borel
far obstacle. The current revision repairs that issue.

For fixed `(r,x)`, write `h(u)=q|u|^2/2-G(u)`, `H=conv h`, and take a
supporting affine function `ell` of `H` at a live sender `v`. Let its slope
be `p`, its parabola centre be `c=p/q`, and write

\[
 h(u)-\ell(u)=\frac q2|u-c|^2-G(u)-b.
\]

The sandwich `q|u|^2/2-1<=H(u)<=q|u|^2/2` and the supporting inequality
give `b<=0` by evaluating at `u=c`, and
`b>=-1+(q/2)|v-c|^2` by evaluating the lower sandwich at the sender.
Consequently `|v-c|<=sqrt(2/q)`. If `h(u)-ell(u)<=epsilon`, then

\[
 |u-c|\leq\sqrt{2(1+\epsilon)/q},\qquad
 |u-v|\leq\sqrt{2/q}+\sqrt{2(1+\epsilon)/q}.
\]

Thus active contacts and their approximating sequences stay within
`2 sqrt(2/q0)+o(1)` of each live sender. The strict receiver margin
`R>2 sqrt(2/q0)+1` contains these compact sets. Continuity there gives
attainment even though the obstacle may be only Borel farther away.
The usual supporting-plane/finite-dimensional convex-hull representation
then gives an attained barycentric contact law; its compact minimisation
admits the Borel selection used in the base theorem. No far-exterior
continuity is silently restored.

## 2. The full-tail error has the stated size

For `P_G^R=(1/2)int_(|w|<=R)(delta_w^2G)_+ nu(dw)` and `0<=G<=1`,

\[
 0\leq P_G-P_G^R\leq C_{d,\sigma}R^{-\sigma}.
\]

Continuity on the finite receiving box and the local source Hessian bound
make `P_G^R` uniformly continuous. At an actual contact,
`P_G^R<=P_G<=Cq^beta(1-G)^gamma`, so the same finite-mesh argument applies
to its truncated curvature. The integrated and normalised error is
exactly bounded by

\[
 (\Lambda-\lambda)
 \frac{e_\Delta^R+CT R^{-\sigma}}{q_0}.
\]

This truncates only an error term in the comparison of rows. The native
equation, original birth, and original/reference jump energies retain
their full actual receivers.

The legal order is therefore: fix the native parameter and `q0`; choose
`R` above the contact-radius threshold and large enough to pay the
normalised tail; choose a classical stage containing that whole finite
source-plus-receiver region; finally choose the mesh for the actual
fixed-stage moduli. If the receiving region is unavailable, the tail price
must remain in the estimate. The reviewed version states this limitation.

## 3. Scope of the conclusion

The revision also removes an unsupported blanket assertion that generic
spatial total-variation stability is false. What is directly established
is the limitation of a simple bounded-Hessian reference-resolvent proof:
the short-age second-velocity-derivative scale is nonintegrable for
`sigma<2`, and path closeness alone cannot evaluate a changing bounded
field. This leaves time-integrated spatial stability for the particular
contact-reset class open. The narrower wording is appropriate.
