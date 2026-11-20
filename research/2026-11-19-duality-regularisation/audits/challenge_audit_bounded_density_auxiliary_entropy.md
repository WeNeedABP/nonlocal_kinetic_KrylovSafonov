# Independent audit of bounded density localization and auxiliary entropy

Date: 2026-11-19. Auditor: `/root/regularisation_challenge`.

Frozen candidate read completely:
`../notes/duality_bounded_density_localization_and_auxiliary_entropy.md`,
blob `2a6ee3a3b7b6122b53bd7e9b89723665b355f978`.
The weighted original collision theorem was independently audited in
`challenge_audit_density_weighted_adaptive_deficit.md`, blob
`effe4c64a1e547537b6a49a33dab396a96b3efe3`; its raw-position moving
focus consequence was audited at
`f309740cca195f6ebc0b654ce0bf31365443d348`.

Verdict: **NO_GAP_FOUND** in B1--B21 and their stated separation of
physical and auxiliary roles. The physical original-row collision of
the bounded outer entropy is explicitly NOT paid by this verdict.

## 1. Positive weights and their Gaussian comparison

The tangent inequality for the convex primitive W_0 gives B3 after
integration, because a translation or probability convolution preserves
Lebesgue measure and Jensen lowers the primitive integral. No output
set has been frozen. Since `0<=W_0(r)<=r w(r)`, finiteness of R_w
already controls that primitive. The same argument with G as the
primitive of the increasing G' gives B4, using
`rho G'(rho)<= (1+K)rho w(rho)`.

The exact derivative of `w(rho)(F_delta rho-e)` is B2. Its extra
term is a positive Gaussian convolution, and its source integral is
at most K D_w. These are precisely the two facts needed to replace
the density exponent p in the weighted collision proof by 1+K.

In particular the weighted Bregman identity, source-integrated Gaussian
q-likelihood, and widened Hermite bounds all use B3 in exactly the
places where the power proof used Holder/Lp contraction. The Gaussian
widening LOWER comparison is pointwise and still yields
`2^(-d/2)R_w`. The adverse paired parts are controlled before applying
the original variable row. The affine lower collision bound B5
therefore follows with constants independent of the threshold.

The reference derivative is S_x^*G'(rho), so the absolute paired
Gaussian proof with B4 gives B6. The original finite-min endpoint
chain rule and single moving focus remain applicable. At every fixed
scale the positive masses and kernel bounds supply the same local
test continuity and full-mark domination. This verifies B7 in its
conservative scope.

## 2. The bounded cutoff and actual source tests

Direct differentiation of `w=(r/(r+kappa))^alpha` gives

    G''=alpha(alpha+1)kappa^2 r^(alpha-1)/(r+kappa)^(alpha+2),
    (r w')^2/(G''G)=alpha/(alpha+1).

The latter is strictly less than one half exactly when alpha<1.
The bounds G<=r, G'<=1+alpha and the elasticity bound are correct.
All are uniform in kappa>0.

The common-source scalar test bound applies on each conditional
velocity fiber with its SAME numerator and Bessel denominator.
Multiplying it by w<=1 and rho w'<=alpha yields B11, with no inverse
spatial density power. B20 also differentiates both the density and
the conditional quotient; it has the displayed plus sign on
`u_y/F_delta-b`. Its bound B21 follows from these same scalar and
weight bounds. At `m epsilon^2=1` the logarithmic factor is bounded
by a structural constant, provided this matching choice is fixed
during the physical-time derivative.

Actual signed sources still pair with these tests, and normalized
ratios still have their reference-source derivative. Uniform boundedness
does not erase those terms or make future-selected conditioning legal.

## 3. The exact mixed heat form

For each FIXED constant direction, spatial Gaussian heat acts on rho,
f and g by the same Delta_y. The scalar perspective has defect
`Q=q(q-1)W int f^q g^(1-q)|grad log(f/g)|^2>=0`.
Applying the product rule to `F_delta G(rho)-w(rho)e`, and integrating
by parts, gives

    D_w' = int wQ-int G''ell|grad rho|^2
                              -2int rho w' grad rho.grad ell,

including the mixed term in B13.

For `b=e/(F_delta rho)`, its auxiliary equation is

    b_s=Delta b+2 grad log rho.grad b-Q/(F_delta rho).

Substitution into `H=int G(rho)(1+b)^2` gives exactly B15. In
particular the cross coefficient is `4rho w'(1+b)`, not 4G' or 4w.
The matrix of its quadratic form has entries
`(1+b)^2`, `2(1+b)sqrt(tau_alpha)`, and 2. Its determinant is
`2(1-2tau_alpha)(1+b)^2`, its trace is at most six, and its minimum
eigenvalue is at least
`(1-alpha)/(3(1+alpha))`. This reconstructs B16--B17 with the stated
constant and proves coercivity of BOTH gradients.

The outer derivative in e is nonnegative. Thus the Q term has the
favorable negative sign. Integrating the local heat identity with
spatial cutoffs incurs only the Delta H density error, at most
`CM/R^2` because 0<=H_density<=4rho. Sending R to infinity retains
all nonnegative costs and gives B18. No moment or finite ordinary
Shannon entropy is assumed.

## 4. Adaptive directions and the diffusion interface sign

For a finite set of constant directions, each e_j is subcaloric:
`(partial_s-Delta)e_j=-Q_j<=0`. The maximum e_N is also subcaloric.
Its interface contribution to Delta e_N is nonnegative; consequently
`Q_N=Delta e_N-partial_s e_N` is a nonnegative measure with the
active scalar defects retained. This is the correct sign for an
upper envelope. A convex smooth maximum gives the same sign before
passing to the locally Lipschitz maximum.

The outer function of (rho,e) is convex on 0<=e<=F_delta rho by the
already checked Hessian and is increasing in e. Its distributional
chain rule therefore has the same negative quadratic form and a
nonpositive contribution from Q_N. At a positive auxiliary time,
the Gaussian-observed fields have the local bounds needed for this
chain rule. One may also first truncate/regularize the prior and
use the nonnegative defect budget to pass to the limit.

Countably dense constant directions give the pointwise adaptive
supremum, because the conditional scalar perspective is continuous
in direction. On every compact positive-time/output set, rho is
strictly positive and G(rho) is bounded below for the fixed kappa.
Thus B17 supplies local Sobolev compactness of b_N. Its monotone
pointwise limit identifies b_star, and lower semicontinuity gives
B19. Entropy endpoints pass by domination with 4rho. No arbitrary
Borel direction field was commuted through the heat operator, and
no derivative of a selected normal was taken.

## 5. Remaining physical obligation

The bound is an increasing spatial-heat budget, with fixed velocity
regularization and fixed normalization parameters. It does not control
the original physical generator of B20 merely because its auxiliary
Hessian is coercive. The actual jump shifts the forecast Gaussian and
changes the conditional perspective; its physical current and every
source must still be computed on the same law. The candidate keeps
this distinction explicit, and the audit makes no stronger claim.
