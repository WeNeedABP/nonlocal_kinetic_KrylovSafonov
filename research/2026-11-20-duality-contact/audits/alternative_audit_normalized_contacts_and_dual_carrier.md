# Independent scoped audit: normalized contacts and the canonical normal carrier

20 November 2026. Reviewer: `/root/duality_alternative`.

```text
CANDIDATE_VERSION:
  NIC35 f319504f4284835c39aec2e03eff58e77d2e327a
  envelope_normalized_individual_contact_localization.md
  DKN35 b85bd1f8afb0a48791968bac0898bf0c48431a60
  envelope_dual_kinetic_identity_and_normal_receiver_budget.md
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-worker read and reconstruction of both complete local files.
  RCH35 95081ce2870df75dfa007ca4adc87be926b4dd1c was also read in full;
  ECR35/DCP35 v2 were previously independently reconstructed by this reviewer.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked normalized convex localization, contact height/gradient bounds,
  dual attainment and unique a.e. contacts, the exact dual kinetic sign,
  full-tail source/receiver budgets, temporal BV, and strong finite-Lq local
  compactness of canonical normal gradients. The statements are conditional
  on their explicitly retained original source and entrance hypotheses.
  Not checked or claimed: a source-free native normalization, a kinetic
  continuity equation for the contact pushforward, spatial contact overlap,
  or the unrestricted target theorem.
VERDICT:
  NO_GAP_FOUND in the stated auxiliary conclusions, including the strong
  local finite-Lq compactness of the PARTICULAR canonical normal map.
```

## 1. Normalized convexity and individual contacts

RCH's pointwise bound gives phi=(Gamma+1)/alpha=c qbar+H/alpha uniformly
bounded on the enlarged sender compact and nonnegative globally. Convexity
therefore bounds every support slope on the smaller compact by C_phi/delta.
For a support ell=a+p.z the intercept bound |a|<=C_phi+P R_K follows.

Every genuine contact satisfies ell(z_i)=c qbar(z_i)+psi(z_i), with psi>=0.
The inequality (c q_*/2)|z_i|^2<=A+P|z_i| then gives N8 by its positive
quadratic root. It applies to every contact, including arbitrarily small
barycentric weights. The argument does not shrink the initial region needed
to make the earlier RCH contacts legal; it only localizes the subsequent
contacts after RCH is available.

At a contact, psi=J_alpha(F)<=C_J. If alpha C_J<=1/2, the exact inverse
exponential and -log(1-u)<=2u give F<=4C_J. Differentiating the original
smooth contact obstacle gives

    p=c Qbar z_i+(f_alpha(z_i)/2) grad F_alpha(z_i).

The implied lower bound f_alpha>=1/2 proves N11 with its displayed factor 4.
No derivative of the original field away from contacts is bounded.

## 2. The canonical contact and exact dual drift

The Legendre transform of the continuous coercive original auxiliary obstacle
equals that of its finite convex minorant. For bounded normals p, the lower
quadratic obstacle and the lower bound Phi>=-phi(t,0) confine all maximizers
to one structural phase compact. Attainment follows from continuity. The
stated initial legality requirement must contain this compact; the source
inequality is not extended to artificial majorant contacts.

Every maximizer is a subgradient of convex Phi. Hence at a p-differentiability
point there is exactly one maximizer and it equals grad_p Phi. Equality in
Fenchel's inequality forces phi=ghat there; legal equality ghat=cqbar+psi
then identifies a genuine original contact. Fixed-competitor differentiation
gives Phi_t=-g_t at joint differentiability points without differentiating
the contact map.

Writing p=c Qbar z+grad psi and Qbar'+B^T Qbar+Qbar B=0 gives directly

    Phi_t-(B^T p).grad_p Phi
      =-c qbar_t-psi_t-p.Bz
      =-psi_t-(Bz).grad psi=-Y psi.

Thus the minus transpose drift, and the sign used in K12, are correct.
Trace B=0 supplies the divergence-free integration by parts in normal space.
Stagewise time Lipschitz regularity and ordinary convex differentiability
justify the a.e. formulation on the Lebesgue normal carrier.

## 3. Full original source and receiving tails

At a contact, semiconvexity of K=phi-cqbar bounds its negative second
difference by c w^T Qbar_vv w. Global nonnegativity of K supplies the other
bound 2K(contact). Integrating their minimum on the FULL stable measure
gives K9 with a structural finite constant. The same argument bounds the
negative second difference of the original psi: the supporting affine
function lies below c qbar+psi globally and psi(contact) is structural.

At the contact W=psi-K=0. The original velocity smoothness and supporting
quadratic give W(receiver)=O(|w|^2) locally, while at each fixed alpha both
psi and K are bounded on the full receiving range. Thus R_W is absolutely
integrable at the finite stage. Evenness removes the half factor in the
paired W increments, giving exactly

    L_k psi=P_K-N_K+R_W.

Combining this identity with Y psi-L_k psi>=-A0+B_alpha/alpha and the dual
identity gives

    Ydual Phi+P_K+R_W+B_alpha/alpha<=A0+N_K.

All positive terms belong to this new canonical normal carrier. Its budget
is obtained by integrating its OWN inequality against eta and retaining
the Phi Ydual eta term. No RCH reference occupation has been reassigned.
In particular the actual normalized A0 is present and need not vanish.

Since delta^2 psi=delta^2 K+W_++W_- at the contact, its positive part is at
most (delta^2 K)_++W_++W_-. This proves K14 with exactly R_W after integration.
For K15, first bound the positive part below using the kernel floor on the
bounded w-ball, and only then discard the positive-part operation inside
the ordinary Lebesgue integral. Its paired integral equals
2[int_(B_r(v)) psi-|B_r|psi(contact)], and positivity permits restriction
to B_R. This order avoids the invalid lower-kernel bound on a signed
integrand. The original height conclusion K16 requires, and explicitly
retains, the separate original exponential floor on its fixed receivers.

## 4. Temporal BV and strong compactness of the contact map

Dropping the positive budget terms gives Ydual Phi<=C0. The normal compact
and structural gradient bound convert this to Phi_t<=C_t a.e. Uniform upper
and lower bounds for Phi on the entire time patch then control BOTH signs
of its time derivative: for each a.e. fixed p, Phi(t,p)-C_t t is monotone
nonincreasing. Its variation is bounded by the endpoint range. Integrating
over the normal compact yields K18. This does not require a lower bound
for Phi_t and does not discard physical time faces.

Local spatial Lipschitz bounds and this integrated temporal variation imply
L1 compactness by translations on strictly interior patches. Choose an L1
convergent subsequence and then a further subsequence converging in L1 on
normal slices for a.e. time. Equi-Lipschitz bounds upgrade slice convergence
to uniform convergence on smaller normal compacts. The limiting slice is
convex. At each differentiability point of that limit, convex difference
quotients squeeze every component of the approximating gradients. They
therefore converge at a.e. (t,p). Their uniform compact-range bound gives
strong local Lq convergence for every finite q by dominated convergence.

This proof applies to the canonical gradient map, not to arbitrary choices
of barycentric representations. It also does not imply that its pushforward
has a density: gradients of convex functions can map open normal regions
to atoms. Nor does bounded variation of Phi in time furnish a prescribed
kinetic equation for grad Phi or its spatial pushforward. Differentiating
the dual source identity would require additional controlled derivatives.

## 5. Scope of the normalized source and later limits

The bounds depend on the RCH entrance allowance, its original A0, the normal
patch, c and the declared geometry. In particular c->0 does not automatically
keep the contact radius or height bounds uniform. The source-free refinement
mentioned in NIC is only a separately posed hypothetical case. The actual
native source is expressly retained in both notes.

Strong canonical-map compactness and the same-carrier receiver-height
budget are therefore supported new auxiliary inputs. A contact overlap or
hypoelliptic gradient-continuity statement remains an additional obligation,
as the candidates state. This audit does not promote either to the target
Holder theorem.
