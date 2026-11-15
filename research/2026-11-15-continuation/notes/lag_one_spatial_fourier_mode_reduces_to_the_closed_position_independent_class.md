# One spatial Fourier mode reduces to the closed position-independent class

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **OSM**, version 1.
Status: exact ansatz exclusion, using the repository's established
nonlocal position-independent theorem. No unrestricted target conclusion.

This check is made BEFORE allocating an optimizer to a one-mode ansatz.
The time dependence below is arbitrary and can be genuinely nonstationary.
It nevertheless does not escape the already proved class.

Provenance: CP7 in
`../../legacy-root/notes/undated/counterexample_probe.md`, blob
`af3b2eb21f418a3d8942e6d967aa2eef46b9c316`, already proves the stationary
pointwise complex convex-set criterion, including the forcing distance.
Its expressly open interface is a jointly measurable row selection.
OSM extends that existing geometry to arbitrary smooth time dependence,
supplies uniform finite-band continuous approximate selectors, and then
applies the later established exact nonlocal XIH theorem. The convex
geometry itself is not claimed as a new result.

## 1. The precise nonlocal theorem recovered

The complete following sources were read, not inferred from a local-paper
analogy:

- XIH, `../../2026-10-28-continuation/position_independent_exact_holder.md`,
  blob `94d5aba1342b871016686e06c4137afea11b685e`.
- Its full interface audit,
  `../../2026-10-28-continuation/position_independent_exact_holder_counter_audit.md`,
  blob `c7f67091f5850bac927673bf26b7548d2c4cdea8`.
- NDF, `../../2026-10-28-continuation/coupling_nonlocal_doblin_fourier.md`,
  blob `0f184cb691962419934f90accfa723bed27e1a36`, and its root
  reconstruction, blob `ef27d915b8f85a4ab7ed970af3ace66ca7beb472`.

XIH proves the EXACT classical target when the coefficient has a Borel
representative k(t,v,w) independent of x. It permits arbitrary t,v,w
dependence, every stable order, every contrast, and every dimension.
It requires no finite mark family or bounded Hilbert factor norm.
Its exponent is qualitative and structural. The explicitly retained
STF/STE/DSC/MRP/LSP reduction dependencies and NDF are those recorded
in the theorem and audited interface; OSM does not newly re-prove them.

NDF's Fourier cancellation is proved for actual nonlocal finite-reset
channels and a common velocity continuation. Its source explicitly
distinguishes this construction from the local Loher--Mooney--Mouhot
paper that inspired it. No local result is transferred to the nonlocal
class here.

## 2. Complex geometry for one real spatial harmonic

For definiteness use the exact d=sigma=1 periodic Cauchy setting of
FRC/IRC. Let

    f(t,x,v)=Re[exp(i k x) F(t,v)],                 (OSM1)

where F has finite velocity Fourier degree and smooth polynomial time
coefficients. Assume the target spatial interval (-1,1) contains a
whole phase period 2pi/|k|, as is true for every high-frequency sequence
with |k|>=pi. A globally constant additive background is harmless.
A nonconstant spatial mean F_0(t,v) is NOT included in OSM1.

Set c=(lambda_0+Lambda_0)/2 and d=(Lambda_0-lambda_0)/2. Define

    G=F_t+i k v F-cL_0F,
    Delta_w F=[F(v+w)+F(v-w)]/2-F(v),

    Z_F={ d int u(w) Delta_w F nu_0(dw):
                          u real, even, measurable, |u|<=1 }. (OSM2)

This is a compact convex centrally symmetric set in C, identified
with R^2. The integrand is absolutely integrable, including both the
small-mark second-difference cancellation and all physical tails.
Compactness follows, for example, from weak-star compactness of the
bounded control ball and continuity of the two L1 integral coordinates.
Its support function in a unit direction n is exactly

    h_(Z_F)(n)=d int |n . Delta_w F|nu_0(dw).        (OSM3)

Pairing n with exp(i kx) identifies IRC's scalar residual at that
spatial phase. The exact full-phase optimum is therefore

    sup_x (|Re[exp(i kx)G]|
                      -d int |Re[exp(i kx)Delta_w F]|nu_0)_+
                               =dist_(R^2)(G,Z_F).             (OSM4)

For completeness, if G is outside a closed convex Z, its nearest
point z_* has supporting normal n=(G-z_*)/|G-z_*|. Thus
n.G-h_Z(n)=|G-z_*|. Every other unit direction gives at most that
distance. If G lies in Z all support deficits are nonpositive.
Central symmetry permits the absolute value in OSM4. The phase
directions in one harmonic traverse the ENTIRE unit circle; this is
the essential fact which fails for several spatial modes.

At each (t,v), every complex point of cL_0F+Z_F is attainable by ONE
real even mark row q(t,v,w)=c+d u(w), independent of x. Selecting a
nearest point consequently attains the same optimum as an x-dependent
row, for the uniform x-phase source norm. The following finite-band
argument supplies the needed parameter measurability without assuming
an unproved measurable choice in an infinite-dimensional control space.

## 3. Uniform finite-band approximation and a continuous selector

Use the complex mark polynomial P_(t,v)(theta) from IRC8, so that

    Z_F=(d/R) int_0^pi [-P_(t,v)(theta),P_(t,v)(theta)]dtheta.

Choose a sufficiently fine FIXED theta partition and put

    A_b(t,v)=L_b F(t,v),
    Z_(F,B)=sum_b d[-A_b,A_b].                      (OSM5)

These are actual full periodized bands. Their support functions obey
the same scalar estimate IRC14 in every direction n. On the compact
time/velocity equation region, the finite polynomial has a uniform
bound L for |partial_theta P|. If the largest theta-cell width is h,

    Z_(F,B) subset Z_F subset Z_(F,B)+epsilon_B unit_ball,
    epsilon_B<=pi d L h/(3R).                       (OSM6)

Thus dist(G,Z_(F,B))<=dist(G,Z_F)+epsilon_B, uniformly in (t,v).

For a fixed epsilon>0, minimize on the finite cube [-1,1]^B

    |G-d sum_b u_b A_b|^2+epsilon sum_b u_b^2.       (OSM7)

The minimizer is unique by strict convexity and continuous in (t,v):
for any convergent parameter sequence, compactness gives a minimizer
subsequence, and continuity plus uniqueness identifies every limit.
Its collision row q_b=c+d u_b is therefore an admissible Borel row
independent of x. Comparison with an unregularized nearest point gives

    |G-d sum_b u_b A_b|
       <=dist(G,Z_(F,B))+sqrt(epsilon B)
       <=dist(G,Z_F)+epsilon_B+sqrt(epsilon B).      (OSM8)

For every eta>0 choose the partition for epsilon_B<=eta and then
epsilon for sqrt(epsilon B)<=eta. These choices may depend on the
INDIVIDUAL finite F. The resulting row retains the SAME fixed physical
ellipticity tuple, and XIH's constants do not depend on B or those choices.

Under this x-independent row the same explicit f has source

    h_eta(t,x,v)
       =Re[exp(i kx)(G-d sum_b u_b A_b)],

whose uniform norm is at most the full-class optimal source norm of f
plus 2eta. It is a bounded classical target example directly, since f
is smooth and h_eta is defined from its exact equation. No process
selection or semigroup approximation is used in this step.

## 4. The one-mode optimization class is therefore closed

Suppose an arbitrary original position-dependent row realizes OSM1
with source norm H. At almost every fixed (t,v), its pointwise scalar
reachable-interval inequalities at the full set of spatial phases give
dist(G,Z_F)<=H by OSM4. The support deficit is continuous in phase,
so essential source bounds suffice. Apply XIH to the x-independent
row in Section 3 and its exact source h_eta. Its structural constants
alpha,C do not depend on F,k,eta,or the mark partition. Therefore

    ||f||_(C^alpha(target interior))
                <=C(||f||_(L_infinity(D))+H+2eta).

Let eta decrease to zero. This gives the same estimate with H. Thus
NO genuinely nonstationary one-spatial-harmonic sequence can refute
the target through this inverse-residual architecture. In particular
the amplitude at an interior point, compared between opposite phases
a distance pi/|k| apart, must obey a structural positive-power bound
relative to the global solution and source norms. No numerical value
of that positive exponent is asserted.

The conclusion is exact for the stated single harmonic, not a claim
that arbitrary kernels themselves become x-independent. The replacing
row may depend on the particular classical profile. That is enough:
the target estimate is uniform over all rows in XIH's proved class.

## 5. Consequence for a genuinely new inverse optimization

With two independently evolving nonzero spatial modes, the physical
phase traces a trigonometric curve in R^4 rather than the entire unit
sphere. Scalar inequalities along that curve do not force the full
complex-vector residual into a common-row convex set. Hence OSM4
does not extend by the same argument. A nontrivial time/velocity-dependent
spatial mean also changes the direction geometry; it was explicitly
excluded from OSM1. Neither observation proves that such an expanded
ansatz succeeds.

The next feasible numerical coordinates should therefore keep at least
two independently evolving spatial harmonics and genuine time dependence,
with the entire [0,1] time profile and all periodic velocity values in
the solution norm. The exact full-class source evaluator IRC and its
global norm checks can then be applied. A stationary, travelling-wave,
or one-harmonic nonstationary result must not be promoted as new
unrestricted-target evidence.

