# FNC35 — Feature normals select a genuine contact law with velocity-regular moments

20 November 2026. Author: `/root/envelope`.
**Written auxiliary construction; independent review requested.**
The unrestricted target remains open.

Inputs: PND35 `ebbf244de082db52f75b9aa725eef4035eb4cd9f`
and its audit `807de855ce5d42420544a536c091c5ca1796c69f`;
SRD35 `bb6255911310755104b0321499c154c5bac368fb`.
The purpose is to replace an arbitrary active barycentric selection by a
generic, canonical probability measure supported on GENUINE original
contacts of a small, explicitly source-paid perturbation. It does not
declare that probability measure to be a kinetic path law.

## 1. Small smooth features preserve the original source ledger

Use the PND setup at fixed curvature c and on fixed legal source/normal/
physical-velocity compacts. Let psi_m(x,v), m>=1, be a countable family of
smooth compactly supported phase functions whose restrictions separate
probability measures on every compact phase set. Such a family can be
obtained from rational smooth local approximations on a compact exhaustion.

Choose positive coefficients a_m so that

    sum_m a_m [
       ||psi_m||_infinity+||grad psi_m||_infinity
       +||D_v^2 psi_m||_infinity+||v dot grad_x psi_m||_infinity
    ]<=1.                                                 (FNC1)

For eta=(eta_m) in [-1,1]^N, or in the countable product [-1,1]^N_infinity,
put

    F_eta(z)=sum_m a_m eta_m psi_m(z),
    R_eta=R+delta F_eta,       0<delta<=1.                 (FNC2)

The infinite sum converges with the displayed derivatives. In particular
|F_eta|<=1 and, for every ORIGINAL row k in the target class,

    |(Y-L_k)F_eta|<=C_(d,sigma,Lambda).                    (FNC3)

The small-mark estimate uses ||D_v² F_eta|| and evenness of the original
row; the large marks use its bounded height. The transport bound is in
FNC1. No derivative of the original kernel occurs.

Consequently the perturbed ORIGINAL field satisfies

    |Y R_eta-L_k R_eta|<=epsilon+C delta.                 (FNC4)

Its receivers are literally R(t,x,v')+delta F_eta(x,v'), with the same
original row and the complete exterior. The original R has not been
replaced by a new receiving field without accounting for the difference.

Choose ONE SRD exterior minorant Rhat, independent of eta, equal to R
on a neighborhood of the union of all contact compacts for |eta_m|<=1.
Use Rhat_eta=Rhat+delta F_eta. The bounded perturbation and the uniform
coercivity/local-upper-bound argument fix that union before the cutoff
is selected. Separate unrelated eta-dependent minorants would not justify
the joint feature convexity used below. Since the perturbation is bounded
by delta, its convex envelope satisfies

    Gamma_0-delta<=Gamma_eta<=Gamma_0+delta,
    Gamma_eta=conv(c qbar+Rhat_eta).                       (FNC5)

The lower tail, local upper bounds, support normals, and complete contact
localization are therefore uniform in eta. Fix the legal source region
before selecting the classical stage. Original unperturbed R values at
all resulting contacts are bounded above by the perturbed contact bound
plus delta.

## 2. A partial dual with joint feature convexity

Define

    G(t,p,eta,v)=sup_x[p dot x-Gamma_eta(t,x,v)].           (FNC6)

Equivalently, on its uniform compact contact range K,

    G=sup_(mu in P(K), integral v' dmu=v) [
             p dot integral x' dmu
                 -integral(c qbar+R+delta F_eta)(t,z')dmu ]. (FNC7)

The supremum is attained. This is PND's active representation with the
spatial mean already optimized. The only linear constraints on mu are
total mass one and its d-dimensional mean velocity.

For fixed (t,v), G is JOINTLY convex in (p,eta): every fixed feasible measure
in FNC7 supplies an affine function of all those parameters. For fixed
(t,p,eta), it is concave in physical v, since the partial minimization of
the jointly convex Gamma_eta is convex. Its local phase/feature slope bounds
are uniform in the classical/native index on the declared scope.

At points where the feature derivative exists, ANY optimal measure has

    partial_(eta_m)G
                   =-delta a_m integral psi_m(z')dmu(z'). (FNC8)

Hold the optimizing measure fixed and compare the objective at both signs
of a feature increment. The two derivative inequalities prove equality,
exactly as in PND's fixed-representation time argument.

The same original barycentric source identity remains

    G_t-v dot p=-integral Y R_eta(t,z')dmu(z').            (FNC9)

It holds on the ordinary dt dp dv carrier, with feature parameters included
as additional Lebesgue variables. The old original rows are used at each
genuine contact z'. FNC4 and the uniformly bounded negative curvature give
PND's actual positive curvature/receiver budget, now with the explicitly
paid additional source C delta.

For the original unperturbed R, define

    K_corrected=Gamma_eta-c qbar-delta F_eta.

Then K_corrected<=R globally, and the perturbed receiver gap is exactly

    R_eta-(Gamma_eta-c qbar)=R-K_corrected>=0.             (FNC10)

The velocity curvature of the corrected envelope differs from that of the
perturbed one by delta D_v² F_eta. Its full stable absolute contribution is
bounded by C delta. Thus both the source and the full receiving correction
are accounted for. No original receiver resource is assigned to an
unrelated field.

## 3. The actual contact moments have H1 regularity in physical velocity

Fix m. Apply PND's convex-concave saddle lemma with eta_m as its convex
coordinate and v_j as its concave coordinate. On a smaller product patch,

    partial_(v_j eta_m)G belongs to L2.                  (FNC11)

The local estimate depends on the declared parameter margins, delta and
a_m, and the structural slope bounds. It is independent of derivatives of
the original R beyond those needed for the finite-stage source calculus.

Combining FNC8 and FNC11 gives

    partial_(v_j) [integral psi_m dmu]
                                     belongs to L2_loc.  (FNC12)

For a finite feature family this is an estimate integrated in the ordinary
variables (t,p,eta,v). For a countable family, fix all other feature
coordinates, apply the two-coordinate saddle estimate, and integrate those
coordinates against their product probability measure. Fubini gives the same
local assertion for every m, simultaneously outside a countable union of
null parameter sets.

The regularity is for moments of the ACTUAL contact measure, not merely
its spatial barycenter. It is weaker than total-variation regularity of that
measure. The constants need not be uniform in m or as delta tends to zero.

There is also an index-order qualification: an integrated bound over feature
parameters does not by itself provide a uniform bound for every native
stage at one preselected parameter value. A native sequence must pass jointly
in the parameters (or pay a separate parameter-selection argument) before
making that stronger claim. FNC12 is the supported integrated estimate.

## 4. Generic feature parameters determine the whole active probability measure

Equip the countable product eta space with the product of normalized
Lebesgue measures on [-1,1]. For each fixed (t,p,v), the map eta_m -> G
is convex and delta a_m||psi_m||-Lipschitz. It is differentiable for almost
every value of that coordinate. Fubini over all remaining coordinates and
then the countable intersection over m imply:

For product-almost every eta, and Lebesgue-almost every (t,p,v), all the
derivatives in FNC8 exist simultaneously.

At such a parameter point, any two maximizing measures mu and mu' have

    integral psi_m dmu=integral psi_m dmu'  for every m.

The separating property therefore gives mu=mu'. Thus the entire optimal
genuine-contact probability measure is unique almost everywhere in the
combined physical-normal/feature carrier.

This unique measure is measurable: its countable moment vector consists
of measurable partial derivatives, and the continuous moment embedding of
P(K) into a countable product is injective with a measurable inverse on
its compact image. An arbitrary probability measure may be assigned on
the exceptional null set. No arbitrary time-dependent switching between
distinct optimal active kernels remains at almost every parameter point.

### The unique measure has at most d+1 atoms

This sharper support count follows from the mean-velocity constraints in
FNC7, rather than the 2d+1 general full-phase Caratheodory count.

Suppose an optimal unique mu had at least d+2 support points. Choose d+2
disjoint measurable sets A_l of positive mu mass. The vectors

    b_l=(mu(A_l), integral_(A_l) v' dmu) in R^(d+1)

are linearly dependent. Choose a nonzero coefficient vector h_l with
sum h_l b_l=0, and let dnu=(sum h_l 1_(A_l))dmu.
For sufficiently small epsilon_0>0, both mu+-epsilon_0 nu are nonnegative
probability measures with the same mean velocity. The objective is linear.
Optimality of mu for both signs forces its value on nu to be zero.
Both perturbed measures are therefore optimal, contradicting uniqueness.

Thus mu is supported on at most d+1 points. Their velocities are affinely
independent after zero weights are omitted; otherwise the same signed
weight perturbation gives the same contradiction.

This construction makes a precise distinction from CST35. CST permits
arbitrary switching among optimal representations of an UNPERTURBED
obstacle. Here a small, explicitly source-paid generic feature perturbation
selects one genuine contact law almost everywhere and its moment regularity
comes from the partial-dual saddle structure.

## 5. What this does and does not repair

FNC35 provides a canonical genuine-contact kernel with all continuous phase
moments determined almost everywhere and with the velocity regularity in
FNC12. Its original source and full receiver ledger stay on that same
kernel. This improves the description of filled faces: their barycentric
law, rather than just their center, can be selected and probed.

It still does not prove a kinetic continuity equation for mu, spatial
absolute continuity of its image, or overlap of two complementary kernels.
The constraint integral v' dmu=v is only a mean-velocity constraint.

For example, on -1<v<1 the family

    mu_v=((1+v)/2) delta_(x_1,1)
                       +((1-v)/2) delta_(x_0,-1)

has mean velocity v and smooth moments for every smooth phase feature, but
its spatial marginal is supported on two fixed points. This is a measure
diagnostic, not a native classical solution. It shows why smooth moment
dependence on the mean parameter cannot be replaced by a density assertion.

The next substantive step is an original-source time/current identity for
this genuine kernel, or a bound connecting its paid receiving loss to
its spatial conditional variance. Generic uniqueness and H1_v moments
alone do not establish either conclusion.
