# The original-current Minty bound would pay unweighted rank variation

Date: 2026-11-02. Author: /root/entropy_dissipation.
Status: exact reduction and auxiliary convex-current calibration.
The all-row bounded-bracket-density kinetic gate remains open.
This is not a target counterexample.

## OMG1. The useful conditional lifting argument is correct

Write T for the actual old physical threshold current, and let B be a
bounded nonnegative scalar such that BT is itself normal. Under the
whole ordinary graph the FPE current has precisely this scalar form,
including its vertical hinge-source component. A bounded smooth
nonnegative saturation of the posterior entropy is a natural candidate:
two-sided Ito with bounded first and second derivatives pays a finite
signed physical boundary at each fixed age, without requiring convexity.

Let S_e(t,x)=(t,x)+grad U_e(t,x), where U_e is the old physical potential
smoothed in x; extend S_e by the identity on threshold c. If one had

    sup_e mass((S_e)_# T; K) < infinity                         (OMG1)

on common compact chart regions, then

    mass((S_e)_#(BT); K)
       <= ||B||_infinity mass((S_e)_#T; K).                     (OMG2)

For an injective smooth S_e this follows directly from the polar
representation of the vector measure: multiplication by B changes its
pushed polar magnitude by the same factor at the single preimage. There
is no derivative of B in OMG2. Likewise the total variation of the pushed
zero-current boundary is bounded by that of the original boundary,
after the usual common compact preimage localization. Thus OMG1 would
indeed give locally normal subsequential lifts of BT.

This argument is distinct from multiplying a pre-existing limiting lift
by B composed with its physical projection; the latter need not preserve
normality, as NSL shows. Here the physical boundary is pushed BEFORE the
limit. The conditional argument is not obstructed by NSL.

The missing point is OMG1 for the ORIGINAL unmollified current. PPA,
MEC and TNC construct the old lift using the old spatially observed
current and the potential of that SAME observation. Their estimates
do not state OMG1. The distinction is substantial.

## OMG2. Exact original-current Hessian and rank identities

Let F_e(t,x)=E Phi_e(x-X_t) be the Gaussian-smoothed old CDF and
rho_e=partial_x F_e. Write U_e=E[(x-X_t)_+]*g_e in x. The old velocity
martingale identity gives

    D2 U_e(t,x)
       = E g_e(x-X_t) [[V_t^2,-V_t],[-V_t,1]].                 (OMG3)

At an ordinary graph point sampled by a path (X,V), an independent old
path (X',V') therefore gives

    D2 U_e(t,X)(1,V)
       = E'[g_e(X-X') (V-V')(-V',1)].                          (OMG4)

The old threshold indicator 1_(V<c) multiplies this WHOLE vector.

For the actual smoothed rank R_e(t)=F_e(t,X_t), ordinary differentiation
along the continuous finite-variation position path gives

    dR_e/dt = E'[g_e(X_t-X'_t)(V_t-V'_t)].                     (OMG5)

Consequently the second horizontal component of the pushed old
characteristic current is exactly

    (DS_e(1,V))_2 = V+dR_e/dt.                                (OMG6)

Suppose, for this paragraph, that |V|<=M and choose thresholds in
(M+1,M+2). The indicator is one and the hinge source is zero, so the
physical threshold current there is just the ordinary characteristic
current times dc. Injectivity of S_e and the whole graph give

    mass((S_e)_#T on this threshold sector)
       >= E Var_I(R_e)-E integral_I |V_t|dt.                  (OMG7)

Thus an original-current bound OMG1 implies uniform expected bounded
variation of the observed actual rank. Since F_e(t,X_t) tends to the
continuous actual rank on nonatomic spatial-law strips, lower
semicontinuity implies

    E Var_I(F_t(X_t)) < infinity.                             (OMG8)

This is an unweighted-rank statement. WCP/PWM only pay the weighted
crossing quantity involving (V-V')^2 in the smoothed tube. TNC explicitly
avoids asserting universal unweighted rank BV.

The direct two-path mass estimate from OMG4 asks instead for

    E integral g_e(X-X') |V-V'|(1+|V'|)dt.                    (OMG9)

It has one velocity gap. In the observed-current construction the two
copies are conditioned at ONE observed point, and threshold integration
of the symmetrized indicator difference supplies the second gap.
For the original current, a test is evaluated at S_e(t,X) and
S_e(t,X'), so this symmetrization leaves a two-location error. Bounding
a tag B does not remove that old-current error.

OMG9 is only a sufficient absolute estimate; its possible signed
cancellations are not ruled out. OMG7, however, is a necessary bound in
the explicitly bounded-velocity whole-graph situation.

## OMG3. A bounded martingale with infinitely oscillating survivor paths

The following calibration retains convex Minty geometry, a nonatomic
whole ordinary graph, bounded velocities, a pure-jump true martingale,
and finite total bracket. Its jumps occur at deterministic times and
are not increment-even. It therefore does not satisfy the actual
bounded-bracket-density stable row assumptions.

Work on [0,2]. Put

    t_n=1-2^(1-n),  l_n=t_(n+1)-t_n=2^(-n),
    v_n=(-1)^n 2^(-n),
    phi_n=(-1)^(n+1) (4/5) 4^(-n),           n>=1.

Let phi be linear from phi_n to phi_(n+1) on [t_n,t_(n+1)] and zero
on [1,2]. Then phi'=v_n on the nth interval, because

    phi_(n+1)-phi_n=v_n l_n.

At each t_(n+1), an active path currently moving at v_n either continues
at v_(n+1), or exits forever with velocity w_n=(-1)^n. Choose the exit
probability

    q_n=(v_n-v_(n+1))/(w_n-v_(n+1))
       =3/(2^(n+1)+1).

The conditional expected new velocity is exactly v_n. All active paths
begin at position phi_1 and velocity v_1. Exited paths retain their
exit velocity forever. The probability p_infinity of never exiting is

    p_infinity=product_(n>=1)(1-q_n)>0,

since every q_n<1 and their sum is finite. On this survivor event the
position is phi and the velocity tends to zero at time 1. Assign that
limiting velocity at 1 and afterwards. Bounded martingale convergence
then verifies the martingale property through the accumulation time.
Every path has |V|<=1 and uniformly bounded velocity variation, and

    E sum |Delta V|^2 <=1.

Add, with probability one half, a static path with position and velocity
zero. With probability one half choose the active law above. Finally add
one independent initial position Y to every path, where Y has the
nonatomic singular law constructed next. The actual probability law
then has countably many deterministic velocity/position streams, plus
the surviving stream, translated by the SAME initial distribution.
It is a bounded pure-jump martingale law; its physical characteristic
current is normal with only the time-face boundary.

## OMG4. A singular position distribution with slow correlation decay

Let xi_k be independent fair zero-one digits and set

    Y0=sum_(k>=1) xi_k 4^(-2^k).

Its law mu0 is nonatomic and singular: after the first k digits its
support is contained in 2^k intervals of length at most
C 4^(-2^(k+1)), whose total Lebesgue length tends to zero.

Choose a scale a in [1,2] as specified below, and put Y=aY0, with law mu.
If two copies agree in their first k digits, their distance is at most
C a 4^(-2^(k+1)); the event has probability 2^(-k). Hence, for the
amplitudes A_n=|phi_n|=(4/5)4^(-n),

    sum_(n>=1) P(|Y-Y'|<=A_n)=infinity.                         (OMG10)

Indeed there are order 2^k integers n between 2^k and 2^(k+1)-C0 for
which the matching-first-k-digits event ensures that bound. Each such
block contributes a positive constant to the sum.

The scale may be chosen so that the translated stream laws are mutually
singular whenever the two streams have the same velocity and different
positions on an open time interval. Here is a precise justification.
For ANY nonatomic singular probability mu0 supported on a null set K,

    mu0 is singular to its translate by d
       for Lebesgue-almost every d.

For almost every d, Fubini gives mu0(K+d)=0, while the translated
measure is concentrated on K+d. There are only countably many nonzero
constant position differences d between same-velocity stream pairs.
For each such d, the map a -> d/a is a smooth diffeomorphism on [1,2],
so almost every a avoids that pair's exceptional translate set.
Choose one a outside the countable union.

For stream pairs with different velocities, their displacement is a
nonconstant affine function on each of countably many time intervals.
The same almost-every-shift fact and a change of variables imply mutual
singularity for almost every time in those intervals. Coincident stream
segments have the same velocity and cause no graph conflict.
It follows that, for dt almost every t, the conditional velocity given
X_t is deterministic. Countable disintegration gives a Borel field u
with V_t=u(t,X_t) for dt dP almost every point: a whole ordinary graph.

All spatial marginals are nonatomic. The CDFs are jointly continuous:
their spatial modulus is bounded by the modulus of the nonatomic mu,
uniformly across all translations and convex mixtures, and the paths
are uniformly Lipschitz.

## OMG5. Infinite actual-rank variation and divergent direct push mass

Evaluate the old CDF along the surviving active path X_t=Y+phi(t).
Its static-stream contribution is

    (1/2) F_mu(Y+phi(t)).

The surviving stream itself contributes a constant multiple of F_mu(Y).
For a stream that exits at stage n, its displacement from phi is zero
until the exit and monotone afterwards: its velocity w_n is either 1
or -1, while the surviving velocities stay between -1/2 and 1/2.
Thus its CDF contribution along the survivor is monotone after exit
and constant before it. The sum of the total variations of all such
exited-stream contributions is at most their total probability, at
most one half.

At successive oscillation endpoints phi_n, phi_(n+1), the interval
between their values contains [-A_(n+1),A_(n+1)]. Therefore

    E_Y Var(F_mu(Y+phi(.)))
       >= sum_n P(|Y-Y'|<=A_(n+1))=infinity.                  (OMG11)

The bounded-variation exited-stream correction cannot cancel this
infinite variation. Since the survivor has probability
p_infinity/2>0, the actual expected rank variation is infinite on
every time neighborhood of 1.

The same argument works for F_mu*g_e. Alternatively, first retain any
finite list of oscillation endpoints and pass e to zero there, using
continuity of F_mu; then let the number of retained oscillations grow.
It gives

    liminf_(e->0) E Var(F_e(t,X_t))=infinity.                  (OMG12)

The old potential remains genuinely jointly convex. Distributionally,

    D2 U = E[ [[V^2,-V],[-V,1]] delta_(X_t)(dx)]dt,

because the velocity is a true martingale and X'=V. Each displayed
matrix is positive semidefinite. Atomic velocity-jump times produce
no extra first-momentum drift. Spatial Gaussian smoothing therefore
gives genuine convex U_e and injective maps S_e=Id+grad U_e with
1-Lipschitz inverses. In this atomic-time calibration U_e is locally
C^{1,1}, not generally C2 in time. Its map S_e is locally Lipschitz;
OMG3--6 hold away from the countable deterministic branching times,
which have zero ordinary characteristic-current mass. Normal-current
pushforward under this Lipschitz map, or direct pushforward along its
Lipschitz characteristic curves, gives exactly OMG7. No smoothness in
time beyond this paid Lipschitz calculus is being assumed.

OMG7 and OMG12 prove that the direct original-current Minty masses
diverge in this exact convex geometry, even on thresholds 2<c<3 where
the physical source component vanishes. This is a failure of the
proposed automatic transfer from convex geometry; it does not refute
a bound using the original even stable dynamics and its absolutely
continuous bounded bracket.

## OMG6. What remains useful for the kinetic investigation

The physical-boundary part of the bounded-saturation idea is sound:
if an original-current approximation with uniformly bounded mass can
be produced, no derivative of B is required in its pushforward mass
bound, and the zero-current boundary is automatically controlled.

But the known old normal lift is constructed with a synchronized
observation, and replacing it by direct pushes of the unmollified
current entails a genuinely stronger unweighted-rank estimate.
The calibration shows that whole graph, convex-gradient geometry,
bounded martingale velocities and finite bracket alone cannot supply
that estimate. An actual all-row proof would need to use the even
diffuse source, the bounded bracket density, or another source-specific
cancellation. Neither OMG1 nor its failure has been established under
the exact kinetic auxiliary assumptions.

Sources checked at the initial repository commit:
PPA, blob edf5e14170a5fa5d78ca7ba857409183757c7848;
MEC, blob 0a5de89675a4fa7b169949f60adc026adeedf2a9;
TNC, blob a6df6797bf4dc522d7da34c4478637094c281c0f;
EMD, blob 0aeedd662db594d75d37730eaaa9f16e66bfd946.
FPE supplies the scalar physical threshold current; the calibration
and OMG2--5 are derived here.
