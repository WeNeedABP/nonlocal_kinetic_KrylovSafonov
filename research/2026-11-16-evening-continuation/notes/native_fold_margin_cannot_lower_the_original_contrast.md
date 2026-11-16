# Fold-margin accounting does not lower the original contrast

Date: 2026-11-16 UTC. Author: /root/native_information.
Identifier: **FMC26**, version 1.
Status: exact algebraic and source-scope reconciliation; audit requested.
This identifies the endpoint obstruction to one proposed contrast
continuation. It is not an obstruction to every continuation method,
an enlargement theorem for the native control ball, or a target result.

## 1. The original row and the folded row have different intervals

RRP starts from the original classical equation

    T W+L_(k*) W=g,      lambda<=k*<=Lambda,     |g|<=h_j,

with k* original-even. Write H=min(W,1-W), let s be its branch sign,
and put D=delta_w^2 H and R_w=s delta_w^2 W-D>=0. The original
fold identity at a sender contains

    (q-k*)D-k*R_w.                                     (FMC1)

To make this uniformly negative in |D| for EVERY admissible k*,
the selector must reserve an interval outside the original one.
For an ideal sign selector with reserve a in (0,lambda), set

    q_a=lambda-a       when D>0,
    q_a=Lambda+a       when D<0.

Then exactly

    (q_a-k*)D-k*R_w <=-a|D|-lambda R_w.                (FMC2)

At D=0 its assigned row is immaterial. A smooth sign selector
adds its usual positive, integrable sign-smoothing error. That
error does not supply extra negative reserve.

Suppose a subsequent row perturbation b is controlled only by
|b|<=r. Its adverse contribution is at most r|D|, so FMC2 becomes

    (q_a+b-k*)D-k*R_w
        <=-(a-r)|D|-lambda R_w.                      (FMC3)

Thus the full absolute-curvature payment from this comparison
retains strict coercivity only for r<a. If approximating q_a by a
smooth baseline has error e on the good sender set, the corresponding
condition is e+r<a. Neither error is a new reserve.

## 2. Even the optimal inward change leaves a larger contrast

The folded interval is [lambda-a,Lambda+a]. If all available
perturbations have pointwise size at most r, then the most favorable
uniform endpoint interval obtainable by moving BOTH extremes inward is

    [lambda-a+r, Lambda+a-r].                          (FMC4)

This is a best guaranteed interval in the amplitude-only calculation:
at a lower endpoint no allowed perturbation can raise the coefficient
by more than r, and at an upper endpoint none can lower it by more
than r. Interior clipping realizes these endpoint improvements. A
particular row with a smaller actual range can do better, but the
original class supplies no such smaller range.

For r<a, the lower endpoint is below lambda and the upper endpoint
is above Lambda. More explicitly, writing kappa=Lambda/lambda,

    (Lambda+a-r)/(lambda-a+r) - Lambda/lambda
       = (lambda+Lambda)(a-r)
          /[lambda(lambda-a+r)] >0.                   (FMC5)

At r=a the ratio equals the original contrast and the |D| slack
in FMC3 is zero. To get a strictly lower ratio by this inward move
requires r>a, precisely where the folded comparison has lost that
coercivity. The still nonnegative fold-crossing term lambda R_w
does not restore a coefficient of |D|: R_w can vanish while D is
nonzero, when the sender and both receivers lie on one fold branch.

The same point holds for an asymmetric reserve a_minus,a_plus>0.
Uniform full-curvature slack requires r<min(a_minus,a_plus), which
leaves the best lower endpoint below lambda and upper endpoint above
Lambda. The inability to improve contrast is therefore not an
artifact of the symmetric convenient selector.

## 3. The exact saved constants

RRP/CPB uses

    m=(Lambda+lambda)/2,
    q=m-(Lambda/2) psi(D/[epsilon(t)r0(w)]).

Its interval is [lambda/2,Lambda+lambda/2], so its reserve is
a=lambda/2. RRP's allowed total perturbation is r=lambda/4.
Even moving the two endpoints inward by this entire amount leaves

    [3lambda/4, Lambda+lambda/4],
    contrast (4kappa+1)/3 > kappa.                    (FMC6)

The residual raw-curvature coefficient is lambda/4 before the
one-half in the paired generator, exactly as in RRP5.

GSM constructs q_s in the SAME expanded interval, with
|q_s-q|<=lambda/8 at good senders. NGB then allows an additional
control |b|<=lambda/8 around q_s. Its total selector deviation is
at most lambda/4, preserving RRP's preceding slack. If one reasons
only from the interval of q_s and its NGB control amplitude, the
best inward endpoint interval is

    [5lambda/8, Lambda+3lambda/8],
    contrast (8kappa+3)/5 > kappa.                    (FMC7)

One can redesign approximation margins, use an inward clipping of
q_s, or choose a homogeneous convex mixture instead. FMC3--5 show
why none of those amplitude-only choices, while retaining strictly
positive folded full-curvature slack, gives a smaller tuple than
the original [lambda,Lambda]. The numerical fractions are not the
essential issue.

In particular, starting from a hypothetical failure at original
contrast kappa and transferring its decoder to an admissible nearby
folded law does NOT put that decoder on a class with contrast below
kappa. A known theorem below kappa cannot be invoked by this step.
Repeatedly changing the center consumes the same finite radius;
it is not a proof that a fresh radius has appeared.

## 4. The source-law scope is valid inside the original ball

There is a separate question whether the native source and reward
survive an allowed changed row. At the saved NGB scope they do.

The first-source product cohort and its immutable bit are chosen
before the controls act. Every finite-annulus, tag-blind predictable
even b with |b|<=lambda/8 has an actual full q_s+b law constructed
by GSM. The receiving argument is rerun on THAT law, with its own
true box and gray exits. It does not transfer the old occupation or
the old compensator. NGB3 gives the same spatial decoder's integrated
error, and NGB4 gives the same common future reward's near-bit error,
uniformly over this class. Its full natural transform uses the same
initial product tilt and retains the canonical transformed drift.

CRF additionally proves the corresponding fixed-compact deterministic
restart estimate for these SAME controls, using the initial clipped
profile error. Thus failure of source universality INSIDE the already
authorized control ball is not the endpoint accounting obstruction
identified above. Conversely, CRF does not enlarge that ball, and a
new row outside it cannot be assigned NGB's small reward error.

Control cutoffs and approximation are still removed in their saved
order. No statement here transfers a Borel decoder through an arbitrary
weak law limit, drops full physical marks, or changes the true source.

## 5. Provenance and the remaining possible route

The important prior warning is NPR, which already treats nonlinear
radius renewal as an open spatial occupation-capacity comparison.
For the same initial source and future spatial reward e, its sufficient
power renewal is V_R(e)<=C V_r(e)^theta, R>r. Such a genuinely new
integrated comparison could overcome this arithmetic barrier; FMC26
neither proves nor refutes it. NPR also already excludes deriving a
fresh radius merely by a local concave transform of the old gap.

FMC26 supplies the explicit original-versus-folded contrast endpoints
needed to assess the proposed openness argument. It does not claim a
new broad no-go theorem or a new version of NPR's obstruction.

Exact sources read completely:

- RRP v2, research/2026-11-10-transport/notes/pointwise_folded_comparison_uniform_row_perturbations.md,
  blob af4902ae2fb3a7182a5275638cf8fa503bb8298c.
- GSM v2, research/2026-11-13-continuation/notes/gray_band_exit_and_all_mark_smooth_baseline.md,
  blob 56bc611c05c4d75045a0b37a1f0ff2e354fced1a.
- NGB v2, research/2026-11-13-continuation/notes/natural_bellman_envelope_and_linear_recent_fidelity.md,
  blob 2c07b3240b5265ba83bfe59e03f373e114d57ef8.
- CRF v1, research/2026-11-15-continuation/notes/compact_restart_controlled_fidelity_for_the_same_native_bellman_fields.md,
  blob 1ae38a19bba830441d0bf71021ecfc601dab4c3b.
- NPR v1, research/2026-11-14-continuation/notes/nonlinear_control_radius_renewal_and_spatial_capacity.md,
  blob 84b245884b664fa526b8b8aeb2058770025486d3.

The next action for a contrast-continuation route is a new integrated
native spatial-capacity or fixed-future reward comparison with a
strictly larger effective radius, retaining the same source chronology.
An inward interpolation that only spends the old fold reserve does
not provide it.
