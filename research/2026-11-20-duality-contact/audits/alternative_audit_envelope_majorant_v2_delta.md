# Independent delta audit: explicit majorant envelope convention

20 November 2026. Reviewer: `/root/duality_alternative`.

```text
CANDIDATE_VERSION:
  ECR35 v2 932eab201fe6a245074b3dbfcb6f5496917ce173
  DCP35 v2 271ca78869e7893ef6941388e94f48e041c06dee
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-worker read of both complete amended local files, following the
  independent v1 reconstruction recorded in
  alternative_audit_envelope_comparison_and_deficit_propagation.md.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked the new continuous-majorant construction, preservation of legal
  original contacts and full original receiving values, global measurability,
  compact-fiber selection, and the effect on the already reviewed comparison
  and propagation arguments. No contact density, overlap, native limiting
  passage, or target Holder conclusion is checked or asserted.
VERDICT:
  NO_GAP_FOUND in the amended auxiliary statements. The concrete majorant
  construction resolves the exterior measurability qualification from v1.
```

## 1. The majorant is available on the stated legal-contact compact

Let K be the compact union of possible contact ellipsoids in E3 over a
compact sender patch. Choose a smooth cutoff equal to one on a neighborhood
of K and supported in the open original smooth source region. Then

    fhat=chi f+(1-chi)M

is globally continuous, is between f and M, and agrees with f with its stated
derivatives near K. Smoothness of original receiving values outside this
region is neither needed nor introduced. The construction can be made on a
slightly smaller declared region O containing K; it does not require the
cutoff to equal one on the entirety of a larger noncompact smooth region.

The support-plane localization uses only 0<=fhat<=M and Q>0. Consequently
EVERY active contact for the new envelope still lies in K, independently of
its barycentric weight. At every such point fhat=f. This prevents the global
change of obstacle from moving the source evaluation to an illegal region.

As an additional check, if U_old denotes the envelope constructed directly
from f, then U_new>=U_old globally. At a legal sender an attained
representation for U_new uses only contacts where fhat=f. That representation
is also an admissible competitor for U_old, so U_new<=U_old at that sender.
Thus the construction leaves the local envelope values unchanged, although
the amended proof does not need to assert any global equality.

## 2. The true receiving gap has the correct sign and identity

Globally U_new>=fhat>=f, so W=U_new-f is nonnegative. At every legal contact
W=0, the source derivatives of U_new and f agree, and the same quadratic
support bounds give W(receiver)=O(|w|^2) near zero. Boundedness pays the full
large-jump range. Therefore the exact contact identity remains

    L_k f(contact)=L_k U_new(contact)-integral W(receiver)k nu.

The PDE is still applied to f at its original source with its ORIGINAL full
receiving fiber. Replacing f by fhat in that integral would be incorrect; the
v2 text explicitly does not do so. Full-tail Jensen uses the new globally
defined U_new and is unchanged. All DCP curvature, Bihari and contact-cost
identities use only local contact equalities and therefore survive exactly.

## 3. Continuity and selection

On a compact time interval the quadratics are uniformly positive. Continuous
bounded fhat and this coercivity confine the contacts of every compact sender
patch to one compact parameter set. The finite convex-combination formula
and the two-direction fixed-competitor argument give joint continuity of U
there. Exhaustion gives global local continuity and hence Borel measurability.

Pad representations with zero weights to n+1 vertices. On a compact sender
patch, barycentric equality and equality of the continuous convex-envelope
value define a nonempty compact fiber with closed graph in the compact
parameter space. Its intersection with any fixed closed parameter box has
closed projection. A recursively refined deterministic closed-box choice,
with diameters decreasing to zero, therefore gives a Borel selection. The
limit belongs to the closed fiber. Countably many patches can be combined
by selecting the first patch containing the sender.

This supplies the measurability used by DCP's selected receiving gap and
ordinary jump compensation. The v1 completion convention is no longer
needed for the amended construction. Nothing in this argument supplies
Lebesgue absolute continuity of the resulting CONTACT pushforward.
