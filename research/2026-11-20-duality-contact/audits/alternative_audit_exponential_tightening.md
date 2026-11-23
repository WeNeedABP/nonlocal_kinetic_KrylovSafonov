# Independent scoped audit: exponentially tightening quadratics

20 November 2026. Reviewer: `/root/duality_alternative`.

```text
CANDIDATE_VERSION:
  ETQ35 3f1dcccc41c7727c4933af970e62e24dfd01afa6
  envelope_exponential_tightening_and_logarithmic_deficit.md
REVIEW_MODE_AND_ACTUAL_PROVENANCE:
  Separate-worker reconstruction of the complete local candidate, using the
  directly reviewed ECR35 v2 and DCP35 v2 auxiliary statements. The reviewer
  recalculated the modified transport identity and stopped discount factors.
SCOPE_CHECKED_AND_NOT_CHECKED:
  Checked parameter convexity, exact contact loss/variance, time-varying-Q
  identity, the optimized Young price, discounted stopping, the logarithmic
  parameter choice and contact displacement. Not checked: applicability on
  an unspecified native expanding domain, source control on that domain,
  contact-law overlap, or the target Holder theorem.
VERDICT:
  NO_GAP_FOUND in the displayed conditional auxiliary estimates. Their
  domain and original-source requirements are substantive hypotheses, and
  the candidate correctly retains them.
```

## 1. Contact loss and parameter calculus

With one common obstacle for the whole positive parameter range, U_kappa
is a supremum of affine functions of kappa with nonpositive slopes. Hence
it is convex and nonincreasing; H_kappa=M-U_kappa is concave and nondecreasing.
Local uniform compactness of contacts on a closed positive parameter interval
gives local parameter Lipschitz bounds. At a parameter differentiability
point, any attained affine competitor touches U_kappa from below; its slope
must equal the derivative. This proves T2 for every active representation.
The identity H=ell+V itself does not require parameter differentiation.

The positive-curvature integrals are bounded at each contact by its OWN
deficit power. Jensen yields ell^(1-a), where ell is the weighted contact
deficit. Replacing ell by H would discard the useful variance information.
ETQ keeps the unreduced quantity consistently.

## 2. Modified kinetic identity and sign

For an arbitrary positive C1 Q, the same frozen-contact differentiation gives

    YU=sum theta_i Yf(z_i)
       -(1/2)sum theta_i y_i^T[Q'+B^TQ+QB]y_i.

Thus Q'+B^TQ+QB=-bQ gives PLUS bV in YU. Since H=M-U and
G_ref=-Y+L_lambda, the resulting inequality is

    G_ref H <= A-D+c ell^(1-a)+bV
             = A-D+bH+c ell^(1-a)-b ell.

This verifies the potentially fragile sign in T8. No partial_kappa H along
the reference path and no derivative of the active vertices is assumed.
The regularity and full-tail comparison previously proved for ECR still
apply: positive C1 Q suffices for those steps, while its transport identity
is replaced by exactly the displayed calculation.

For b>0 the maximum of c ell^(1-a)-b ell over ell>=0 is attained at
ell=[(1-a)c/b]^(1/a). Substitution yields

    a(1-a)^((1-a)/a)c^(1/a)b^(-(1-a)/a).

With c=C0(Lambda-lambda)(kappa S0)^a this is precisely a constant times
(Lambda-lambda)^(1/a) kappa S0 b^(-(1-a)/a). All exponents in T9--T10 are
correct, including the zero-contrast case.

## 3. Stopping and discount factors

Apply the previously justified stopped Dynkin formula to e^(-br)H(R_r)
up to r wedge tau. The drift is e^(-br)(G_ref H-bH). Since the live quadratic
parameter is kappa_r=kappa0 exp(br), its product with this discount is exactly
kappa0. The source integral is bounded above by A(1-exp(-br))/b. This gives
T11 with the actual stopped terminal parameter kappa_(r wedge tau).

Multiplying by exp(br), every terminal and receiving-gap weight on the left
is at least one. Dropping those extra nonnegative factors gives T12. An early
exit is still evaluated at kappa_tau. Since H increases in kappa, replacing
that exit value by H_(kappa_r) would go in the unlicensed direction. The
candidate expressly preserves the correct early-exit envelope.

The stopped discount does not create an omitted boundary term: the earlier
cutoff/jump-compensation argument applies to the time-dependent field, whose
stagewise local bounds remain finite. Actual jump exits retain the complete
original receiving values.

## 4. Logarithmic choice and limitations

If d0,A<=C alpha, b=(eta/T)log(1/alpha), and
kappa0=kappa1 alpha^eta, then exp(bT)=alpha^(-eta). The initial and source
terms become O(alpha^(1-eta))(1+1/b). The residual curvature term is

    C kappa1 [T/log(1/alpha)]^((2-sigma)/sigma) integral_0^T S0.

For bounded S0 this gives exactly T^(2/sigma) and the displayed logarithmic
decay. It vanishes at fixed kappa1 for every sigma<2. Permitting kappa1 to
grow slower than log(1/alpha)^((2-sigma)/sigma) also preserves vanishing.

At a live terminal point, the nonnegative identity H=ell+V supplies the
claimed same-carrier contact cost. It does not control a native field's
variation across that small displacement. A sequence of increasingly
oscillatory fields is not identified with its contact pushforward merely
by convergence of the coupling's squared distance.

The largest possible contact radius is at kappa0, and grows as
kappa0^(-1/2), with the Q0 anisotropy. Therefore a fixed bounded physical
source cylinder generally cannot support the alpha->0 construction at
fixed comparison geometry. Any native expanding-domain use must verify
that all those contacts remain inside the original equation domain, and
that the O(alpha) source bound holds there. The candidate states both
requirements and does not replace them with an initial-point estimate.
