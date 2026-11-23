# Independent scoped audit: ECR35 and DCP35

Date: 20 November 2026. Reviewer: `/root/duality_alternative`.

```text
CANDIDATE_VERSION:
  ECR35 v1 bf574d2c4b36cb15c9bfaa34fcdc01ae270c2a77
  DCP35 v1 248f97964eb5856caccf80f8ab8910b34be63282
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-worker reconstruction of both complete local files. The review
  checked the displayed arguments directly, rather than importing historical
  PASS labels. The original target was read but no target proof was supplied.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked attained contacts, local phase/velocity/time regularity, exact a.e.
  kinetic transport, full receiver collision comparison, deficit curvature,
  reference-law stopped propagation, Bihari algebra and contact displacement.
  Not checked: a quantitative contact normal image, contact-law density,
  communication/overlap lower bound, native limiting passage, or target Holder
  conclusion; the candidates explicitly leave these open.
VERDICT:
  NO_GAP_FOUND in the deterministic envelope inequalities and propagation
  estimate, with the completed-measurability convention below made explicit
  for merely Borel exterior data. This is written scrutiny, not formal proof
  verification or a claim that the unrestricted theorem is resolved.
```

## 1. Attainment and contacts

I checked the supporting-plane argument without assuming global continuity
of f. Since `ell<=Gamma<=q-f` and `q-ell` is a nonnegative coercive quadratic,
every sequence with `(q-f)-ell` tending to zero is confined to the displayed
fixed ellipsoid. The legal-contact margin places it in the compact region
where f is continuous. Thus the infimum zero is attained. Every active point
satisfies the same ellipsoid bound, regardless of its eventual barycentric
weight.

The separation argument proving `z in conv(A_p)` is valid. On a neighborhood
of the compact minimizing set the chosen affine perturbation lowers ell.
Away from that neighborhood the gap has a positive lower bound on each
sufficiently large compact: otherwise a minimizing sequence would return to
the smooth minimizing neighborhood. At infinity, the quadratic controls the
affine perturbation. This supplies the contradiction at z without needing
global lower semicontinuity of the initial Borel datum.

The finite-dimensional contact reduction uses only affine dependence.
For every second support slope p', equality of its averaged contact gaps
forces equality at each positive-weight contact; differentiability of f
there forces p'=p. Local convex subgradient bounds and time continuity then
give the asserted continuity of the unique phase gradient. No C2_x bound
has been introduced.

## 2. Fragile transport and full-tail steps reconstructed

The common-translation competitor has exactly the same quadratic variance.
It gives `delta_h^2 U >= sum theta_i delta_h^2 f_i`; convexity of Gamma gives
the upper cap `delta_h^2 U<=h^T Q h`. Thus only the original local C2_v bounds
are needed for C1,1_v. Full phase C1,1 requires the separately stated extra
full phase Hessian hypothesis.

At a point where U_t exists, freeze one active representation. Since its
competitor is below U at nearby times and agrees at the time of contact,
the two one-sided difference quotients give exactly

    U_t=sum theta_i f_t(z_i) - (1/2)sum theta_i y_i^T Q' y_i.

The transported quadratic identity gives
`-(1/2)y^T Q'y=(By).Qy`. The contact gradient identity independently gives

    sum theta_i (Bz_i).grad f(z_i)
        =(Bz).grad U(z)+sum theta_i (By_i).Qy_i.

These two expressions have matching signs and prove E14. No time derivative
of the contact selection is required.

For the collision step, let `W=U-f`. At a contact W=0, and the supporting
quadratic above U touches f with the same velocity gradient. This gives
`0<=W(z_i+(0,w))<=C|w|^2` near zero; boundedness gives an integrable full tail.
Hence `L_k f(z_i)=L_k U(z_i)-int W(receiver)k nu` is an ordinary absolutely
convergent identity, with the factor 1/2 removed by increment evenness.

Convexity at the shifted barycenter gives
`delta_w^2 Gamma(z)<=sum theta_i delta_w^2 Gamma(z_i)`. The quadratic has the
same velocity second difference at every contact, so the inequality reverses
for U. Splitting EACH original row as lambda+(k_i-lambda), then bounding only
the positive part of the residual, proves E18 with its factor 1/2. There is
no need for source-receiver symmetry and no substitution of receiving rows.

## 3. Deficit curvature, stopping and Bihari

At a contact with deficit h_i, the two independent upper bounds are
`S|w|^2` and `2h_i`. Integrating their minimum at
`R=sqrt(2h_i/S)` yields exactly

    |S^(d-1)| 2^(1-sigma/2)
       [1/(2-sigma)+1/sigma] S^(sigma/2) h_i^(1-sigma/2).

The exact barycentric deficit identity has a POSITIVE quadratic variance.
Consequently concavity of the deficit power gives its stated bound by the
sender deficit. This verifies D6 including the favorable receiving-gap term.

For the backwards-calendar reference the generator is `-Y+L_lambda`.
Consequently D6 has the correct Dynkin sign:

    m(r)+J(r)<=d0+A r+int_0^r B(u) E[1_live H^(1-a)]du.

Since H at the actual stopped endpoint is nonnegative, the live Jensen bound
is at most `m(u)^(1-a)`. For a fixed final r set `d=d0+A r`, and define
`n(s)=d+int_0^s B(u)m(u)^(1-a)du`. Then m<=n and `(n^a)'<=a B`.
The resulting bound on n(r) controls m(r)+J(r) together. The zero-initial-data
case is obtained by increasing d by epsilon; it does not imply uniqueness
at zero for this sublinear inequality.

The cutoff correction in DCP is needed and correctly restores actual jump
exit values. A cutoff equal to one on a neighborhood of the live closure
has no terminal correction at continuous exits. All nonzero terminal
corrections require a velocity jump of a fixed positive minimum size, so
their compensator has finite mass. This is precisely the original generator
tail omitted by the cutoff. The smooth reference density at every positive
age legitimizes the locally L1 weak-time-derivative limit; uniform stagewise
bounds pay the initial vanishing age strip.

The anisotropic quadratic calculation and all powers in D15--17 are correct.
The displacement bound concerns the explicit source-to-contact coupling;
it is not a second moment bound on the stable reference itself. The conversion
of contact deficit to F for an exponential field retains its real factor
1/(alpha c_*), and therefore retains q T^(2/sigma)/alpha after propagation.

## 4. Exterior measurability clarification

For arbitrary jointly Borel exterior f, it is safer not to assert without
proof that its global time-dependent convex envelope is jointly Borel. The
finite convex-combination formula expresses U as a supremum of a Borel payoff
over a standard Borel parameter space; it is upper semianalytic, hence
universally measurable. On the live/contact neighborhood the candidates'
own argument gives ordinary continuity and local derivative regularity.

The only use of the uncontrolled exterior in DCP's Dynkin extension is the
separated jump-exit correction. Its expected jump measure and compensator
are equal finite Borel measures. Equality extends to their completions, so
it remains valid for the bounded universally measurable correction. The same
completed integral convention can be used for the nonnegative full receiving
gap. A Borel representative relative to the finitely many declared source,
receiving and terminal measures is an equivalent formulation. It must not
be presented as a global pointwise Borel regularity theorem for the envelope.

This is a technical convention/clarification for the exact broad exterior
scope. It does not alter the deterministic inequalities, their signs, or the
price of the contact/source resources. The author was informed so that this
convention can be incorporated in a versioned addendum. The hashes at the
top identify only the versions actually reviewed here.

## 5. Surviving target obligation

The new inequality produces reference-paid contact deficits, squared
displacements and integrated receiving gaps. It does not show that the
contact pushforward spreads Lebesgue mass, nor that two complementary contact
populations have a nonzero common part. Natural-scale Wasserstein control
alone is insufficient for either assertion. An application must still keep
legal contacts in the original equation domain, the same physical reference,
all exits, native order of limits and quantitative scale constants.
