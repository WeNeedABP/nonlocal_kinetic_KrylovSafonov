# Scoped audit of PND35: physical-velocity carrier and saddle mean regularity

20 November 2026. Reviewer: `/root/duality_alternative`.
Reviewed `notes/envelope_physical_normal_carrier_and_saddle_regularization.md`,
blob ebbf244de082db52f75b9aa725eef4035eb4cd9f, against the exact ECR v2,
SRD and AFG versions named in that note.

**No gap found in P3–P28 within the stated fixed-curvature, legal-contact,
local-bound and tail scope.** This audit does not identify the selected
mean with a genuine original contact.

## 1. Local bounds and compact active representations

The comparison P3 has the correct factors. At each legal active
exponential contact,

    q+Rhat<=c qbar+F+C_b
          <=2[(c/2)qbar+psi_alpha]+C_b+alpha F^2/4.

Use the same weights in the raw convex-envelope competitor. The
individual F bound is needed to bound the square term uniformly and is
explicitly supplied by NIC. No PDE source is removed in this comparison.

The lower quadratic-minus-log coercivity and the local upper bound at
x=0 bound the maximizing spatial points of G on each compact (t,p,v)
patch. Partial infimum of the jointly convex Gamma is convex in v; hence
G is convex in p and concave in v. Its local amplitude bounds give slope
bounds in both sets of variables.

At a differentiability point the spatial maximizer is unique. The
subgradient of the partial infimum gives the full supporting normal
(p,-G_v), so its original active contacts are all localized by the same
bounded-normal coercivity. The localization is for individual positive
weights, not only their weighted second moment.

## 2. The a.e. physical carrier and original source identity

P9 is an exact representation: replace Gamma by its finite barycentric
representation and optimize its mean x while fixing only the mean v.
Its active compact tuple stays an admissible competitor when time
changes, since its velocity constraint is time-independent.

At a point of time differentiability, the two signed time increments
therefore give P10 for every active tuple. This avoids composing an
a.e. time derivative of Gamma with a singular selected graph. Local
compactness of the active tuples and the classical source neighborhood
supply finite-stage time Lipschitz regularity, so ordinary Rademacher
differentiability applies on dt dp dv.

At each genuine contact, grad_x(q+R)=p. Hence

    sum theta YR = sum theta(q_t+R_t)+p dot sum theta v_l,

because Yq=0. This verifies P12 and its sign. The original source
equation is used separately at each a_l, giving P14 with its own row.
No equation at the mean or differentiation of active weights is used.

The local contact upper bound and the global radial lower bound pay N_l
over the full mark range. P15 and time integration against compact eta
then give the positive curvature/receiver budget P16 on the declared
ordinary physical-velocity carrier. All tails in this step are original.

## 3. The bounded-mark envelope receiver budget

At the mean maximizer, G(v)=p x-Gamma(x,v). The two receiver losses thus
sum to delta^2 G+delta^2 Gamma. Concavity in v makes the first term
nonpositive. Convexity of Gamma at the commonly translated barycenters
gives

    delta^2 Gamma(mean)<=sum theta delta^2 Gamma(contact).

Substituting Gamma=K+q and keeping only the positive part of delta^2 K
proves P19. Integration over a symmetric bounded mark ball gives the
factor in P20: twice the integral of the one-sided W_G is bounded by
(2/lambda) sum theta P_l plus the finite quadratic cost.

The budget is for the spatial Legendre loss of the ENVELOPE. The original
receiver loss D_l still lives at the original legs. The note keeps these
two objects distinct and does not assign the latter to the mean.

## 4. Saddle mixed derivatives

For a smooth saddle function, with a=u_p, b=u_v and h=u_pv,

    h^2-u_pp u_vv = partial_v(a h)-partial_p(a u_vv).

Two integrations by parts yield precisely P22. Since u_pp>=0 and
u_vv<=0, its left side contains h^2 plus a nonnegative term.
Young's inequality absorbs the two first-cutoff terms; the mixed cutoff
term is bounded by the squared local slope bound. This proves P23.
Product convolution preserves both saddle signs and the local slope
bound, so weak L2 compactness identifies the distributional mixed
derivative of the unsmoothed function. No product of limiting singular
Hessian measures is required.

The conclusion is therefore H1 regularity in physical v of grad_p G on
dt dp dv. It does not exclude jumps in the normal variable independent
of v. AFG's |p-v| example has the wrong sign of v convexity for this
saddle conclusion and is not a counterexample.

## 5. Tail subtraction and remaining scope

Completing the spatial square gives G0 in P25. For the expressly declared
global sub-sigma minorant, testing its moving spatial center bounds Gbar
from below by a sub-sigma velocity function. Optimizing the radial
lower-tail bound against the spatial quadratic gives the corresponding
upper bound. This justifies the stated fixed-stage receiving tails of
Gbar under P26's extra hypothesis.

The second velocity increments of G0 and q cancel only their
R_v^(-2) components; the remaining term is exactly
c t^2 |w|^2/R_x^2. It must be restricted to bounded marks as in P28.
No untruncated divergent quadratic operator is used in P15–P24.

Thus the carrier conversion and saddle mean-map regularity are valid
auxiliary gains. Filled faces and the distributional derivative of the
original source in P27 remain actual obligations before native
communication could be concluded.
