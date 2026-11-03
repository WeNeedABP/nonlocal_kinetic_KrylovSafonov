# Independent audit of the moving reflection-center graph theorem

Date: 3 November 2026. Reviewer: `/root/counterexample`.
Source: `root_reflection_center_graph_holder.md`, Git blob
`4b5f45c53dc285682db67f77564f5cf8dce5174d`.
Verdict: **NO_GAP_FOUND** in RCG1--7, at its stated proper-class scope.

I read the entire initial frozen note at
`031350ed066369aa33c3c50ea16f3c48cdcd1724`, independently reconstructed
the proof, and then read the successor's sole changed paragraph. That
paragraph explicitly distinguishes the normalized kernel amplitude from
the full row density in the linear mark transform. The corrected
notation matches the proof and ellipticity bounds used throughout.
The source does not claim the unrestricted target or existence of a
reflection center for arbitrary solutions.

## Exact chain rule and the terms that cancel

With w=v-b(t,x), G(t,x,w)=f(t,x,b+w), A=D_xb and
a=b_t+A b, direct differentiation gives

    Tf=G_t+(b+w).D_xG-(a+A w).D_wG.

The central reflection identity makes G_t and D_xG even and D_wG
odd. At -w the last term is +(a-Aw).D_wG. Therefore the arithmetic
mean of the two actual material derivatives is exactly

    (partial_t+b.D_x)G-(A w).D_wG.

In particular the linear velocity drift has the negative sign shown
in the source. Every term containing b_t cancels, but the A w term
does not. No bound on b_t or derivative of A has been used. The
orthogonal mark reflection sends the full increment-even Pucci class
to itself, and the centrally even auxiliary profile has the same
extremal interval at the two actual sources. Averaging their two
inequalities is consequently legitimate even though their original
coefficient rows may be completely different.

## Source representatives and all localization margins

The map (t,x,w) -> (t,x,b(t,x)+w) is a C1 local change of variables
with unit velocity Jacobian, so original essential-source null sets
remain null after centering. At |w|<3/4, a mark |j|<1/16 stays
inside B_(13/16), where the auxiliary cutoff is one. Adding |b|<=1/8
still leaves these receivers strictly in the original physical source
velocity ball. The actual discarded tail is bounded by C Lambda M.
Thus continuity is used only for local classical derivatives and
inner extremals before evaluating at the reflected sources. Restoring
the bounded auxiliary tail adds another C Lambda M. No continuity
of the true full exterior is required.

The cutoff supported in the relative ball B_(7/8) has its support
inside the original physical velocity region after translation by b.
The centered profile is centrally even there by the original identity,
and the radial cutoff makes its global zero extension centrally even.
There is no hidden assumption that the original kernel has source
reflection symmetry.

## Center characteristic and noncommuting matrix transform

The spatial characteristic x_s'=b(s,x_s), x_t=x, moves by at most
H_0/8. For x in B_(3/4) it stays well inside B_1. Its construction
uses the stated spatial Lipschitz bound and bounded center; temporal
speed is irrelevant. Along it let A_s=D_xb(s,x_s). The matrix equation

    P_s'=-A_s P_s, P_t=Id

has invertible solutions. Gronwall applied to P and its inverse gives
both norms at most exp(L H_0)<=51/50. No time-order commutation
identity for A_s has been used. At cutoff-constant sources,

    d_s G(s,x_s,P_s y)
       =(partial_t+b.D_x)G-(A_s P_s y).D_wG,

which removes precisely the retained drift, with the correct sign.
The characteristic is fixed before forming this ordinary parabolic
function of (s,y); differentiating a global x-dependent matrix field
is unnecessary.

For a full row density K, the transformed density is
K(...,P_s z)|det P_s|. Equivalently, if K=a nu with normalized
amplitude lambda<=a<=Lambda, it is
a(...,P_s z)|det P_s||P_s z|^(-d-sigma). The determinant and singular
value bounds give the claimed conservative ellipticity interval

    lambda E_*^(-(2d+sigma)), Lambda E_*^(2d+sigma).

The linear mark transform preserves increment evenness. Enlarging its
actual transformed row subclass to that full stable interval preserves
the two extremal sandwich inequalities in the required directions.

The strict numerical radius checks are

    E_* (47/64)=2397/3200 <3/4,
    23/32 <47/64,
    9/16+1/8=11/16 <23/32.

Thus the fixed ordinary source cylinder and its output ball cover every
required final physical velocity, with positive margins independent of
L. The time interval starts after 3/16 even when t=1/4. Its budget
H_0/2 fits strictly inside the available strip.

## Ordinary parabolic input and return to the original equation

VRH2--4 apply to the resulting fixed classical U, with the transformed
stable constants. The common-reset correction preserves its full even
marginal rows; the nonsymmetric residual pieces are not used as if they
were even. Ambient overshoots and the finite time-budget face are paid.
The small-mark cutoff is sent to zero for this fixed test and fixed
positive gap cutoff before the gap cutoff is removed. Potentially
large b_t contributions occur only in individual test derivatives that
multiply a vanishing cutoff error. They do not enter the final constants.

At the final time P_t=Id, so relative velocity differences equal the
physical differences v-v'. The resulting velocity Holder premise is
uniform for t>=1/4, x in B_(3/4), v,v' in B_(9/16).

VM25 or VSI then apply to the original physical equation with target
velocity ball B_(1/2). The fixed 1/16 velocity margin is sufficient.
For example take each well-center displacement and optimizing radius
below 1/64, and use 1/32 rather than 1/16 as the fixed radius at which
boundedness excludes distant optimizers. All compared velocities then
remain in B_(9/16); the original full tail is still paid in the original
source region. The position and time buffers in VSI remain available.

This last step is essential for the temporal scope: the final estimate
uses the actual kinetic equation, and does not compose an ordinary
time modulus with the fast-changing center b. Hence no b_t bound is
silently reintroduced. The chosen beta depends only on the fixed
transformed ellipticity, not on L.

## Independently proved quantitative refinement

The source states only C_L. Its proof supports the sharper bound

    C_struct (1+L)^(beta/sigma)(M+H)                 (RCG-A1)

with the same structural beta. This quantitative refinement was checked
separately; it is not needed for the frozen source's correctness.

Let R=47/64, R'=23/32, m=R-R'=1/64, and choose

    r=min(m/8,H_0^(1/sigma)).                       (RCG-A2)

For any pair y,y' in B_(R') with |y-y'|<=r, their midpoint has a
source ball of radius 4r inside B_R. Rescale that ball by r and the
available backward time strip by r^sigma. The original stable order
and transformed ellipticity constants are unchanged. The rescaled
forcing bound is r^sigma H_*. The ordinary parabolic proof on fixed
balls with a fixed positive time budget gives

    |U(t,y)-U(t,y')|
       <=C(M+r^sigma H_*) r^(-beta)|y-y'|^beta.     (RCG-A3)

There is at least one full rescaled time unit available because
r^sigma<=H_0. One may use the same fixed budget 1/16 as VRH, so
no endpoint time issue arises. Pairs with |y-y'|>r are paid by 2M
and satisfy the same bound. All local balls have the stated uniform
source margin, including when one or both final points lie near the
boundary of B_(R').

Now H_0 is comparable to (1+L)^(-1), with fixed constants. Since
beta<sigma and r<=1,

    (M+r^sigma H_*)r^(-beta)
       <=C[(1+L)^(beta/sigma)M+H].                  (RCG-A4)

The C Lambda M part of H_* is absorbed by the first term; its power
r^(sigma-beta) is bounded. Interpolation is linear in its velocity
seminorm premise, so (RCG-A4) proves (RCG-A1) for the final Euclidean
estimate. There is no new dependence on b_t, a modulus of D_xb, or
the particular f. This scaling also implies the weaker linear-in-L
bound suggested by the unscaled time-face ledger.

The full target remains open. This audit verifies the stated reflection
graph proper class and the explicit quantitative refinement above.

## Successor-version receipt

I subsequently read the changed RCG1, RCG5 and RCG6 in source blob
`b8c41cd05eab40f9d0088b3f62fd8ec48707d37d`. They incorporate the
normalized-amplitude clarification and quantitative bound (RCG-A1).
The source uses r=min(m/8,(H_0/2)^(1/sigma)), which leaves an even
larger backward-time margin than (RCG-A2). Its midpoint ball is a
ball in the ordinary velocity variable y; the one use of the word
"spatial" in that sentence refers to the ordinary parabolic spatial
variable, not to the original kinetic x coordinate. All rescaling
and forcing powers agree with the independently reconstructed argument.
The verdict **NO_GAP_FOUND** also applies to this successor, including
its explicit C(1+L)^(beta/sigma)(M+H) conclusion.
