# Uniform exact Holder estimate for the affine forecast coefficient class

Date: 19 November 2026 UTC. Author: `/root/native_law`, using the
uniform chart selection supplied by `/root`.
Identifier: **AFC32**, version 1. Status: proved proper-class corollary;
independent audit requested for the present interfaces. The unrestricted
position-dependent target remains open.

This records a corollary of the repository's established NDF/XIH method.
Its new extra class allows arbitrary measurable dependence on one affine
forecast coordinate. The conclusion is uniform even when its focus lies
inside the original domain or at the target's final-time edge. No bound
on the distance from that focus is added to the statement.

## 1. Statement with the complete target conventions retained

Retain EXACTLY the authoritative target in `docs/research/TARGET.md`
and its original marked source in `launch_message.txt`, including

    d>=1, sigma=2s in (0,2), 0<lambda<=Lambda,
    D=[0,1] x B_1 x R^d,
    Q=(0,1] x B_1 x B_1,
    T f=L_K f+h,

the original bounded classical-solution convention, whole-velocity
exterior values, and Euclidean Holder norm on
(1/2,1) x B_(1/2) x B_(1/2).

Add the following proper-class hypothesis. For two REAL SCALARS b,c,
not both zero, there is one Borel function a(t,y,w), even in w and
between lambda and Lambda, such that, almost everywhere in the original
equation base and nonzero increment,

    K(t,x,v,v+w)=a(t, b x+(c-bt)v, w)|w|^(-d-sigma).   (AFC1)

The scalar multiplication acts in every coordinate in dimension d.
No continuity of a in t,y or w, no small contrast, and no source-receiver
symmetry are assumed. Values of a outside the relevant sender image
may be extended by the fixed stable baseline.

Then there are beta in (0,1) and C<infinity, depending ONLY on
d,s,lambda,Lambda, such that the exact target estimate holds:

    ||f||_(C^beta((1/2,1) x B_(1/2) x B_(1/2)))
       <= C[||f||_(L-infinity(D))+||h||_(L-infinity(Q))]. (AFC2)

The constants are UNIFORM over b,c as well as over a and f. The case
b=0 is the already established position-independent class. If b!=0,
the focus c/b may be anywhere, including inside (1/2,1) or equal to 1.
No numerical value of beta is produced by this qualitative proof.

## 2. Exact established inputs and scoped provenance

The complete source and matching independent audit were read for:

- XIH, `../../2026-10-28-continuation/position_independent_exact_holder.md`,
  `94d5aba1342b871016686e06c4137afea11b685e`, and its audit
  `c7f67091f5850bac927673bf26b7548d2c4cdea8`;
- NDF, `../../2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
  `0f184cb691962419934f90accfa723bed27e1a36`, independent audit
  `6c5efb72f3213cace9b093f862d74cadf1b161c6`, and root reconstruction
  `ef27d915b8f85a4ab7ed970af3ace66ca7beb472`.

XIH explicitly retains the audited STF/STE/DSC original sharp-failure
reduction, ROR/MRP actual classical-law passage, LSP finite-channel
classification, and all their quantitative hypotheses. Those established
inputs are used at the SAME scope here. The changes to their coefficient
class, finite-stage law and spatial Fourier steps are proved below.

The exact new chart and rescaling lemma is UFC32,
`root_uniform_affine_forecast_chart_selection.md`,
`0824c99fb2cdc2892cfbbfee2130ed18bfbd4368`, read completely.
FCF32 independently records the forward-time forecast conjugacy and
its actual-law scope, `84cefccbfd835d4aa7301ec3c83b4af1eb631d1d`,
with independent audit `60685c8901593f349f8cfa246e83d253ce6d35e4`.

For a scoped novelty check, the recovered tree's forecast/projective
paths and the maintained approach/state entries were searched. PGF,
`../../2026-10-30-window/cutoff_projective_borel_fourier_holder.md`,
`b42cc7aa112bac53e4c4a220dc4c9ce545d8522e`, uses an original position
coordinate as clock and a reciprocal-velocity transformation; its full
source was inspected. The forecast-density notes RDC29,
`340fa7574628d5136baa50d4b312de93eec29ebb`, and KHD29,
`438b86341b0cdbb156b4fd6179c2ce12fd6e5405`, concern projected
occupation and do not state AFC1--2. This is therefore described as a
newly recorded proper-class corollary in this window, not as a claim
of first-ever mathematical novelty or an exhaustive archive search.

## 3. Closure under the exact original blowups

Normalize |b|+|c|=1 by absorbing a nonzero common factor into the
arbitrary y argument of a. Under an original Galilean kinetic change

    t=t0+r^sigma t',
    x=x0+v0 r^sigma t'+r^(1+sigma)x',
    v=v0+r v',

put

    L=|c-bt0|+|b|r^sigma>0,
    b'=b r^sigma/L, c'=(c-bt0)/L.

Then the EXACT identity is

    b x+(c-bt)v
      =b x0+(c-bt0)v0
          +r L[b'x'+(c'-b't')v'],   |b'|+|c'|=1.     (AFC3)

The velocity-center/time terms cancel. The standard stable scaling
cancels the density/time factors, leaving the same lambda,Lambda.
The affine offset, rL, time change and mark scaling are simply absorbed
into the Borel a. There is no passage from a small coefficient b' to
approximate position independence, which would be invalid for a
merely measurable a. The class is closed EXACTLY at every classical
stage, even if the normalized parameters vary arbitrarily with it.

Suppose AFC2 failed at one fixed structural tuple, uniformly over AFC1.
Apply exactly XIH2's original sharp-family reduction, retaining its
classical sequences and both original tags. Each rescaled original
coefficient still has AFC3's class. All initial discrepancies, sharp
moduli, continuous BV source bounds, fixed compact initial data and
uniform stable beta moments required by XIH/LSP remain those of that
same reduction. The later fixed elapsed blocks used below lie in the
ancient native strip; no extension past the original terminal boundary
is required.

## 4. Original finite-stage realization without a class-breaking repair

Use XIH3/ROR's original classical W_j and growing equation boxes.
Extend the coefficient in its TIME AND FORECAST variables by the fixed
even baseline outside the sender image where it is needed. Do not
insert a separate cutoff in x. This is possible because at every time
the map (x,v)->b_j x+(c_j-b_j t)v has rank d: its two scalar coefficients
cannot vanish together. The stable/even representative can be repaired
on (t,y,w) sections, while any joint original equation/source null set
is paid by the finite-stage phase occupation argument, as in XIH.

Replace only |w|<delta_j by the additive lambda-stable baseline, choosing
delta_j after the individual compact velocity Hessian so that its
complete generator error tends to zero. This replacement remains a
function of (t,y,w) alone. Construct the law by the additive small-jump
kinetic baseline and finite measurable proposals above delta_j.
Its acceptances now depend on the full phase THROUGH the one forecast
coordinate; this is a genuine consistent strong Markov PHASE law.

The fixed-j phase absolute continuity used by ROR is still valid. Its
proof uses an additive truncated-stable kinetic density on positive
noise intervals and the finite proposal skeleton. At a prescribed
mark each acceptance map is a Borel partition between identity and a
fixed velocity translation; both preserve absolute continuity. It never
required position independence of the acceptance probability. Thus the
original equation/source exceptional sets have zero expected occupation.
No uniform phase-density bound is claimed as delta_j decreases.

The original martingale identities, actual growing-box exits, complete
receiving values, small-power uniform integrability and relaxed-control
passage of XIH/ROR therefore apply unchanged. In particular the original
native profile is retained as an actual martingale, with the MRP/LSP
clipping and fidelity inputs at their previously audited scope.

## 5. Keep the marked residual law in the same forecast class

Before taking any limit, use the same fixed even finite channel as XIH4,

    J(w)=a0(1+|w|)^(-d-sigma), 0<a0<=lambda/2,
    q_J=int J(w)dw.

Build both the original interlacing law P_j with a separately marked J
driver and the residual law Q_j without that driver. Below delta_j its
additive residual density is lambda nu(w)-J(w); above delta_j the
remaining density has finite proposal rate. It stays between
(lambda/2)nu and Lambda nu. In multiplier notation the residual row is

    a_j(t,y,w)-J(w)|w|^(d+sigma),                    (AFC4)

so it is still a function of the SAME forecast y. No state, tag or
history-dependent channel is substituted for J.

As in the fully audited XIH4 argument,

    dQ_j/dP_j=exp(q_J H_phys) 1_(N_j(H_phys)=0).

Retain the actual count N_j jointly with paths and relaxed controls.
Its fixed continuous localized generator part, the zero-event likelihood,
and the deterministic-time count evaluation pass exactly as in XIH.
Hence the limiting Q_alpha is the PARTICULAR residual law required by
LSP, with the same initial tags, full residual stable bounds, and its
true receiver/classification estimates. Moreover Q_j converges to that
same Q_alpha along the augmented subsequence. No assertion that the
limiting row remains a deterministic forecast function is needed.

## 6. Uniform later blocks give original spatial Fourier regularity

Use XIH's research-time convention X'=-V. At every classical stage
the residual coefficient has the form

    q_j(t,Y,w),  Y=b_j X+tau_j(t)V,
    tau_j(t)=c_j+b_j t,  |b_j|+|c_j|=1.

UFC proves that at least one of [1,2] and [4,5] obeys

    1/8<=|tau_j(t)|<=5

throughout. Choose a subsequence with one fixed such block I. On it
put A=X/tau_j and dr/dt=tau_j^(-2). The exact full generator becomes

    -y.grad_A +(1/2)int qtilde_j(r,y,eta)delta_eta^2 nu(deta),
    qtilde_j=|tau_j|^(sigma+2)q_j(t,y,eta/tau_j).     (AFC5)

The actual transformed velocity family is common and Markov. This
follows from the already constructed finite interlacing recursion:
its transformed increments and acceptances depend only on time,Y and
the marks. Conditional continuation from any A with the same Y is
the same velocity family. At the beginning of the block condition on
the actual full past; the coefficient is already fixed and is NOT
recomputed after conditioning on the tag.

Its lower and upper stable multipliers are bounded respectively by
(lambda/2)8^(-sigma-2) and Lambda 5^(sigma+2). On the latter half of
I the elapsed r is at least 1/50 and at most 64. NDF, with its
harmless transport sign change, therefore gives for each tag i

    |E_(Q_j)[1_(I=i)exp(i xi.X_t)]|
             <=C exp[-c|xi|^(sigma/(1+sigma))],      (AFC6)

uniformly over those physical t, the stage j, alpha, the coefficient,
and the normalized b_j,c_j. The scalar factor X_t=tau_j(t)A_t lies
between 1/8 and 5 in absolute value and is absorbed in the structural
constants. NDF is uniform over all initial velocities and positions,
so the random state at the block's beginning creates no additional
moment or density assumption in AFC6.

For each fixed alpha, take j first on a subsequence with the same
block I. At the outer alpha limit choose that same block again along
a subsequence; there are only two choices. The positions are continuous,
so their tagged Fourier transforms pass at every deterministic time.
The uniform majorant AFC6 is integrable against every polynomial.
Fourier inversion gives smooth original-position densities in both
limits on the latter half of I, with structural derivative bounds.
Neither a velocity density nor a Markov property of the limiting law
is asserted or needed.

## 7. The exact immutable-tag contradiction on that later block

The original LSP conclusion applies to the designated residual Q_alpha
from Section 5, and its outer limit Q has a nontrivial immutable
spatial tag I=chi(t,X_t) for ordinary dt times Q almost every point.
It retains positive initial masses for both tags. The inherited TFS
argument supplies full original spatial support for each tagged law.

There is also a direct check of the support needed here before either
limit. The actual upper stable moment bound places a fixed positive
fraction of either tag in a common compact phase set at the beginning
of the selected block. On this set A and Y are uniformly bounded.
NDF's genuine finite-reset tube lemma gives a uniform positive
probability of placing X_t in any prescribed open spatial ball at a
later time in the half-block. Its center path and margins can be
chosen uniformly over these initial compact states and over the
bounded nonzero tau_j(t). Use a smaller ball and a continuous bump
supported in the prescribed ball to pass this positive probability
through both weak limits. Thus each tagged limiting spatial marginal
has full support there, without identifying a limiting generator.

Choose a deterministic time in that half-block where the LSP spatial
tag relation holds for both tags. The two limiting spatial marginals
are mutually singular, yet Section 6 gives continuous nonnegative
densities. One density is positive on an open ball. Full support of
the other gives positive mass in that ball, and its continuity yields
an open subball on which both are positive. This contradicts mutual
singularity in every dimension d>=1.

The assumed sharp failure family cannot exist at any fixed structural
tuple. The same STF/STE return used in XIH gives AFC2 with a positive
Euclidean exponent and structural constant, uniformly over AFC1.

## 8. Local PDE chart and full receiving-domain check

Away from a focus one can independently see the differential identity
directly in the original forward PDE. Put tau=c-bt, A=x/tau,
Y=bx+tau v and dr/dt=tau^(-2). Then T=(tau^(-2))
(partial_r+Y.grad_A), a velocity mark keeps A fixed and sends
Y to Y+tau w, and the transformed multiplier is

    |tau|^(sigma+2)a(t,Y,eta/tau),                   (AFC7)

while the source is tau^2 h. At fixed nonzero tau the phase map has
Jacobian one: its block matrix is [[tau^(-1)Id,0],[b Id,tau Id]].
The inverse is x=tau A and v=Y/tau-b A. A full Y receiving fiber at
fixed A corresponds to the entire original velocity fiber at fixed
x; the original whole-velocity bound is therefore exactly retained.

Original compact interior sets away from tau=0 contain uniform
transformed kinetic neighborhoods with full receiving spatial strips;
the original and transformed classical regularity and local Euclidean
norms are related by a smooth locally bi-Lipschitz change. A direct
local XIH application consequently gives the away-focus subcase with
chart-dependent constants. Sections 3--7 are what remove those extra
focus-distance dependencies and cover a focus itself. No singular
coordinate map is applied at tau=0.

## 9. Supported outcome and remaining unrestricted problem

This proper class includes arbitrary measurable coefficients of
(t,v,w), of (t,x-tv,w), and of (t,x+(T-t)v,w) for any fixed T, with
one common structural estimate. It includes arbitrary full mark
dependence and all stable orders in the target. It does not cover a
general measurable dependence on the independent x and v variables.

FCF32 constructs an actual common forecast feedback even for a general
native profile, but its OWN-history source defect is still unbounded
in the needed native limit. AFC2 is not obtained by pretending that
defect vanishes. The theorem here is unconditional WITHIN AFC1, by
preserving the original coefficient class throughout the audited XIH
source and residual-law mechanism. The unrestricted target remains
unresolved.
