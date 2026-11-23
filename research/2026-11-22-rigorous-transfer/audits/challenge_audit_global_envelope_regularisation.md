# Independent audit: global envelope regularisation and deficit price

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.

**CANDIDATE_VERSION:** `notes/contact_global_envelope_regularisation_and_deficit_price.md`,
Git blob `86d7544f6b58d309a59758f5b2362eb2d3951423`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** separate-agent mathematical reconstruction
of the complete supplied note. The reviewer also read the exact ACH34 and JPE34
sources cited there. This is a written review, not formal verification. The
elementary envelope proof and full-tail estimate were reconstructed directly,
without treating older audit verdicts as proof.

**SCOPE_CHECKED_AND_NOT_CHECKED:** Sections 1--4, including formulas (1)--(11),
in the declared fixed classical-stage, globally bounded extension, positive
quadratic, and legal genuine-contact setting. The exponential chain sign in
Section 5 was checked against ACH34. No uniform classical-stage derivative
estimate, target Hölder theorem, original-law communication, contact-volume
estimate, or unproved comparison boundary condition is certified.

**VERDICT:** `NO_GAP_FOUND` in the main auxiliary theorem (1)--(11). Section 5
needs the directional clarification below before its scalar comparison is used.

## 1. Attainment and geometry

For a minimizing sequence of probability measures with fixed barycenter, the
quadratic lower bound on `g=q-f` bounds the second moments. This implies tightness
and uniform integrability of first moments; therefore the barycenter survives
weak convergence. Lower semicontinuity of the integral of the bounded-below
coercive function gives attainment. Jensen shows that this barycentric infimum
is the greatest convex minorant.

A supporting plane `ell` exists at every point of the finite convex envelope.
The minimizing measure has zero integral against nonnegative `g-ell`, so its
support lies in the compact contact set. Caratheodory gives at most `2d+1`
contacts. Since `ell<=Gamma<=q`, completion of the square has nonnegative
constant term. Both the sender and each contact are within Q-distance
`sqrt(2M)` of the same center. The individual bound in (3) is thus valid and
does not lose a factor depending on the barycentric weight.

## 2. Most fragile step: a.e. transport identity

For any attained representation at `(t,z)`, common translation by `+h` and
`-h` produces admissible competitors. Its contact points remain in a compact
set determined by the sender compact, Q, and M. Hence convexity and the local
classical Hessian bound give `0<=delta_h^2 Gamma<=C|h|^2` with a locally uniform
constant. This proves spatial C1,1 regularity of Gamma and U.

Freezing contacts in time gives upper and lower difference estimates after
interchanging the two times, hence joint local Lipschitz regularity. At a point
where the time derivative exists, the differentiable frozen-competitor curve
touches the envelope from above as a function of time. Its derivative therefore
equals the envelope derivative. This works for EVERY active representation at
that point; no differentiability of the chosen vertices is needed.

At all contacts, differentiability of g and its supporting-plane minimum give
the same full phase gradient p. Linearity of b yields
`b(z).p=sum theta_i b(y_i).p`. Together with `Yq=0`, this proves (4).
Rademacher supplies a joint full-measure set. No coefficient derivative enters.

## 3. Full receiving tails and contrast price

The contact gap W is nonnegative, locally C1,1, and has zero value and gradient
at each contact. Therefore its receiving integral is finite near zero; global
boundedness gives finiteness at infinity. Evenness permits the exact identity
`L_k f=L_k U-int W(receiver) k nu`.

Convexity at both shifted barycenters gives
`sum theta_i delta_w^2 U(y_i)<=delta_w^2 U(z)` for every mark. The constant
lambda contribution can therefore be moved to the sender. The remaining row
is nonnegative and at most Lambda-lambda, so only positive second differences
need to be bounded. At a contact they satisfy

    (delta_w^2 U)_+ <= min(q_v |w|^2, 2 e_i).

Splitting the FULL radial integral at `(2e_i/q_v)^(1/2)` gives exactly the
constant displayed in the source. Both the inner and outer pieces have scale
`q_v^(sigma/2) e_i^(1-sigma/2)`. The contact identity (10), followed by Jensen
for the concave power, proves (8). This also checks the zero-deficit and
zero-contrast cases. There is no missing far-tail term.

Formula (11) then follows with favorable signs for both the original chain
remainder and the receiving gap. An a.e. inequality becomes a distributional
inequality under the stated locally bounded source premise. A Borel active
representation can be chosen from the compact, closed finite-contact
multifunction locally; retaining its favorable terms requires precisely this
selection, as the source already says.

## 4. Directional clarification for Section 5

Writing `delta=M-U`, the consequence of (11) after discarding favorable terms is

    (-Y+L_lambda) delta <= C q^(sigma/2) delta^(1-sigma/2)+C alpha.

Equivalently, `(Y-L_lambda)delta` has the opposite inequality. Thus the scalar
upper comparison in Section 5 must use the time parameter of the reversed
operator `-Y+L_lambda`, with its actual initial/stopping boundary conditions.
It is not an upper comparison forward in Y. In ACH's explicitly reversed
variables this reversed operator is the original chronological constant-row
comparison operator, so the intended use is consistent after naming it.

This clarification was sent to the author and root before any downstream use.
It does not change (1)--(11). The ODE scale `delta~q t^(2/sigma)` for alpha=0
is algebraically correct in that upper-comparison orientation. It does not,
by itself, establish an actual path or semigroup comparison.

## 5. Source and hypothesis checks

The ACH exponential identity gives
`(Y_rev-L_k)G=(alpha/2)G A_original-B_G`; its upper-source and nonnegative
chain-remainder signs agree with (1). The supplied note correctly distinguishes
a pointwise original source evaluation from an essential bound on a singular
contact law. Its bounded-source Pucci-only specialization may discard B_G;
retaining B_G needs the actual contact equation. Global extension, legality,
positive Q and fixed classical-stage derivative bounds remain real premises.

**Remaining obligation:** connect the two envelope fields and genuine contacts
to a quantitative same-time original-law interaction, retaining all source and
boundary payments. This review does not supply that connection.

## 6. Revision check

The author preserved the first reviewed version at
`versions/contact_global_envelope_86d7544.md` and issued current source blob
`6f43b8bd441121bb327946470e9a6a07cb2aa831`. The reviewer reread its changed
Section 5: it now explicitly states both differential orientations, the
backward physical-time constant-row process with drift `-b`, and the meaning
of the scalar time variable. The clarification above is resolved in this
version. **Final scoped verdict: `NO_GAP_FOUND`** for the complete auxiliary
note, with all limits of scope retained.
