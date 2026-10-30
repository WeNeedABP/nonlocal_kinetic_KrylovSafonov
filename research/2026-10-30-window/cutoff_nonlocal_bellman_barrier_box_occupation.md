# A one-dimensional nonlocal Bellman barrier and kinetic box occupation gain

Date: 2026-10-30. Author: /root/fixed_cutoff.
Position-uniform endpoint refinement: /root.
Status: complete auxiliary candidate for d=1 and 1<sigma<2;
independent audit requested. The unrestricted Holder target is not resolved.

The input NAE excludes homogeneous stationary adjoint measures of degree
at least three using an exact positive nonlocal flux. This file proves
a uniform strict gap by compactness, separates it into one universal
homogeneous Bellman barrier, and applies that barrier to every actual
predictable even stable law. No phase-density theorem is used.

## NBB1. Conventions and theorem

Fix 1<sigma<2 and 0<lambda<=Lambda. Write

    p=1+sigma,        Q_hom=p+1=sigma+2,
    delta_r(x,v)=(r^p x,rv),
    rho(x,v)=(x^2+|v|^(2p))^(1/(2p)).

Thus rho(delta_r z)=r rho(z). The exponent beta below is a DENSITY
degree: a homogeneous measure has scaling r^(Q_hom-beta). It is not
the shell-mass exponent.

For an arbitrary even Borel row a(w) between lambda and Lambda, let

    L_a Phi(x,v)=1/2 integral
       [Phi(x,v+w)+Phi(x,v-w)-2Phi(x,v)]
                                 a(w)|w|^(-1-sigma)dw.

There exist alpha in (0,1), a function Phi that is C^2 on the punctured
plane and continuous at the origin with Phi(0)=0, and c,C>0 such that

    Phi(delta_r z)=r^alpha Phi(z),
    |Phi(z)|<=C rho(z)^alpha,
    v partial_x Phi(z)+L_a Phi(z)
                     >=c rho(z)^(alpha-sigma)       (NBB1.1)

for every z!=0 and EVERY such row a. The constants and alpha depend
only on sigma,lambda,Lambda. Phi need not be positive. Its full-mark
generator is well defined because alpha<1<sigma.

Let (X,V) be any actual conservative kinetic law with X'=V, no
continuous velocity martingale, zero symmetric-truncation drift, and
predictable increment-even jump density k_t(w)|w|^(-1-sigma) satisfying
lambda<=k_t<=Lambda. The row may depend on all retained history.
Then, for deterministic T>0 and y in R,

    E integral_0^T rho(X_s-y,V_s)^(alpha-sigma)ds
       <= C[T^(alpha/p)|V_0|^(alpha/p)+T^(alpha/sigma)]
                                                            (NBB1.2)

conditionally on any fixed initial phase and retained initial history.
The bound is independent of X_0 and y. In particular, for T<=R^sigma,
|V_0|<=M R and 0<r<=R,

    E integral_0^T
       1_{|X_s-y|<=r^p, |V_s|<=r}ds
                  <=C_M R^alpha r^(sigma-alpha).    (NBB1.3)

The same assertions hold in any fixed Galilean frame, replacing X_s-y
by X_s-y-cs and V_s by V_s-c, with the corresponding initial relative
velocity bound. No initial position moment is required. Restricting an
actual path to a stopping time only decreases the positive occupation.
Additional receiving resets or a continuous velocity drift are not
included in (NBB1.2)--(NBB1.3).

The exponent sigma-alpha is strictly larger than sigma-1. That gain
over the elementary convex velocity-strip exponent is ALREADY supplied
by inherited SVB, with its own structural exponent, and its velocity
bound also bounds a kinetic box by inclusion. No improvement over SVB's
numerical exponent is proved here. The new content is the homogeneous
adjoint degree gap and the joint smooth barrier construction; the box
consequence is not a new unrestricted integrability theorem.

## NBB2. Homogeneous controlled stationary measures

Let Omega=R^2 minus the origin and W=R minus zero, with
nu(dw)=|w|^(-1-sigma)dw. An admissible pair of degree beta consists of
a nonzero positive Radon measure mu on Omega and a positive Radon
measure N on Omega x W such that

    lambda mu tensor nu <=N<=Lambda mu tensor nu,
    N is invariant under w->-w,
    mu(delta_r E)=r^(Q_hom-beta)mu(E),
    N(D_r A)=r^(2-beta)N(A),
    D_r(z,w)=(delta_r z,rw),                         (NBB2.1)

and, for every compact smooth test phi on Omega, extended by zero
near the origin,

    integral v phi_x dmu
       +1/2 integral D_w phi(z) N(dz,dw)=0.          (NBB2.2)

The collision integral is required to be absolutely defined. The
comparison in (NBB2.1) gives a Borel even Radon--Nikodym row k(z,w)
between lambda and Lambda. Formulating joint homogeneity for N avoids
choosing a pointwise homogeneous representative for that row.

NAE6 applies to this formulation. In coordinates x=s^p,v=sy,w=sz on
x>0, homogeneity gives

    dmu=s^(p-beta)ds F(dy),
    dN=s^(1-beta)ds G(dy,dz),
    lambda F tensor nu<=G<=Lambda F tensor nu.

Disintegrating G gives the angular even row. Its equation is exactly
NAE1.3. Thus there is no admissible pair with beta>=3.

There is an admissible pair of degree two: take the constant scalar
stable kinetic law from the origin and integrate its phase law over
time from zero to infinity. Its kinetic scaling gives mass homogeneity
r^sigma, hence beta=Q_hom-sigma=2. This Green measure is locally finite
on the punctured plane. On a compact set, the time integral up to one
is at most one. For large time, Fourier inversion of

    exp[-c_sigma a integral_0^t |eta+u xi|^sigma du]

gives a density bound C t^(-Q_hom/sigma), integrable at infinity.
The unit-time Fourier exponent is comparable to |xi|^sigma+|eta|^sigma
by compactness on their unit sphere, so this inversion bound is direct.
Dynkin's identity for a test vanishing near the origin gives (NBB2.2),
since its expected terminal value tends to zero at infinite time.

Let beta_* be the supremum of admissible degrees in [2,3]. We next
prove

    2<=beta_*<3.                                    (NBB2.3)

## NBB3. Normalized compactness gives a strict degree gap

Suppose admissible pairs (mu_j,N_j) have beta_j tending to three from
below. Choose continuous chi>=0, equal to one on 1<=rho<=2 and
supported in 1/2<rho<4. Normalize integral chi dmu_j=1. Homogeneity
ensures this integral is positive for every nonzero pair.

On A_0={1<=rho<=2}, mu_j(A_0)<=1. Its dyadic dilates cover Omega,
and homogeneity gives uniform mass bounds on every compact annulus.
After discarding finitely many j we can use 2<=beta_j<=3 throughout.
In particular

    mu_j{rho<=r}<=C r^(sigma-1),       0<r<=1,        (NBB3.1)

and, for R>=1,

    mu_j{R<=rho<=2R}<=C R^(Q_hom-beta_j)
                              <=C R^sigma.          (NBB3.2)

The first estimate follows by summing the small dyadic annuli; their
exponent Q_hom-beta_j is uniformly at least sigma-1>0.

The comparison of N_j with mu_j tensor nu gives uniform masses on
compact subsets of Omega x W. A diagonal vague subsequence therefore
converges to positive Radon measures (mu,N). The normalization passes,
so mu is nonzero. Positivity, evenness, both comparison inequalities
and both homogeneity identities pass on compact continuous tests.
Their limiting degree is three.

It remains to pass the FULL collision integral; compact-mark vague
convergence alone would be insufficient. Fix phi compactly supported
in Omega. The following uniform estimates pay the omitted parts.

1. Near the departure origin, phi and its transport derivative vanish.
   A jump reaching the support of phi has mark bounded away from zero,
   so integral |D_w phi(z)|nu(dw)<=C_phi there. Equation (NBB3.1)
   makes its contribution at rho<=r at most C_phi r^(sigma-1).

2. For a departure at large velocity and x in the fixed compact
   projection of supp phi, phi(z)=0 and marks reaching its support
   have size comparable to |v|. Thus

       integral |D_w phi(x,v)|nu(dw)<=C_phi |v|^(-1-sigma).

   When x is outside that compact projection the integrand is zero.
   On such large-velocity annuli rho is comparable to |v|. Their
   contributions are at most C R^(1-beta_j)<=C R^(-1), which is
   summable over dyadic R and vanishes in the far tail.

3. On a fixed compact departure annulus, small marks contribute at
   most C_phi delta^(2-sigma), by the second-difference bound. Large
   marks contribute at most C_phi M^(-sigma). The same estimates hold
   for the limiting measures by their comparison bounds.

After these tails are removed, the paired test is continuous with
compact support in Omega x W, so vague convergence applies. The
transport term is already a compact continuous test. This proves
(NBB2.2) for the nonzero limiting degree-three pair, contradicting NAE.
The strict gap (NBB2.3) follows. This compactness argument retains the
near-origin collision influx and the far-velocity arrival tail; neither
is discarded as a formal local analogy.

## NBB4. Compact row-profile space and separation

Choose any alpha with

    beta_*-2<alpha<1.                               (NBB4.1)

In particular 0<alpha<1<sigma. Let A be the set of even equivalence
classes a in L^infinity(nu) with lambda<=a<=Lambda, endowed with its
weak-star topology. It is compact and metrizable: it is a weak-star
closed bounded subset, and L^1(nu) is separable. Let Sigma={rho=1}.

For each C^2, alpha-homogeneous Phi on Omega, define on Sigma x A

    B_Phi(z,a)=v Phi_x(z)+L_a Phi(z).                (NBB4.2)

This is a continuous real function. To verify the only nonlocal point,
the map z->D_w Phi(z) is continuous into L^1(nu), uniformly on compact
subsets of Omega. Small marks have the uniform O(w^2) bound, large
marks are bounded by C(1+|w|^alpha), and the origin-crossing mark is
away from w=0 and has bounded integrand because Phi extends continuously
by zero at the origin. Dominated convergence gives the L^1 continuity.
Weak-star pairing with a, together with its uniform L^infinity bound,
then gives joint continuity in (z,a).

The functions B_Phi form a linear subspace of C(Sigma x A). If it
contains no strictly positive function, Hahn--Banach separation from
the open cone of strictly positive functions gives a nonzero positive
continuous functional annihilating this subspace. Riesz representation
and normalization give a probability Pi on Sigma x A with

    integral B_Phi(z,a) Pi(dz,da)=0                 (NBB4.3)

for every such Phi.

## NBB5. Radial extension and full-mark Fubini

Define positive measures by their integrals against nonnegative tests:

    mu(F)=integral_(Sigma x A) integral_0^infinity
           r^(sigma-alpha-1) F(delta_r z)dr Pi(dz,da),

    N(G)=integral_(Sigma x A) integral_0^infinity
           r^(-alpha-1) integral a(w)G(delta_r z,rw)nu(dw)dr
                                                   Pi(dz,da). (NBB5.1)

The inner a-pairing is defined as an L^infinity--L^1 pairing. No
pointwise jointly measurable representative a(w) on the compact
weak-star row space is needed. On compact phase/mark sets these are
positive finite functionals, hence Radon measures. A change of mark
variable shows lambda mu tensor nu<=N<=Lambda mu tensor nu. The
measures are nonzero, even in the mark, and jointly homogeneous of
density degree

    beta=2+alpha:
    mu(delta_s E)=s^(sigma-alpha)mu(E),
    N(D_s A)=s^(-alpha)N(A).                         (NBB5.2)

For a compact smooth test psi on Omega, define

    Phi_psi(z)=integral_0^infinity
                      r^(-alpha-1)psi(delta_r z)dr.  (NBB5.3)

It is smooth on Omega, alpha-homogeneous, and extends continuously
by zero at the origin. On Sigma its radial integral is over a fixed
compact annulus, so its derivatives there are finite.

The transport scaling and the mark change of variables give

    B_(Phi_psi)(z,a)
       =integral_0^infinity r^(sigma-alpha-1)
         [(rv)psi_x(delta_r z)
                    +L_(a(. /r))psi(delta_r z)]dr.   (NBB5.4)

Here L_(a(. /r)) means that the physical mark w has multiplier a(w/r).
The equality includes an interchange with the full mark integral. It
is absolutely justified as follows, uniformly for z in Sigma.

- As r tends to zero, the departure phase approaches the origin,
  outside supp psi. Marks reaching supp psi have size bounded away
  from zero, so the physical collision integral is bounded. The
  remaining radial weight r^(sigma-alpha-1) is integrable since
  alpha<sigma.
- As r tends to infinity, a nonzero collision requires the unchanged
  position r^p x to lie in the compact position projection of supp psi.
  On Sigma this then forces |v| bounded away from zero, so the
  departure velocity has size comparable to r. The physical collision
  integral is at most C r^(-1-sigma), leaving radial order
  r^(-alpha-2), which is integrable.
- On the intervening radial annulus, ordinary second-difference and
  tail estimates apply uniformly.

The transport term has compact radial support. Integrate (NBB5.4)
against Pi and use (NBB4.3). The result is exactly the stationary
identity (NBB2.2) for (mu,N). Thus (NBB5.1) is an admissible pair of
degree 2+alpha>beta_*, a contradiction.

Consequently the subspace contains a strictly positive B_Phi. Its
positive minimum on compact Sigma x A is c>0. Homogeneity and the
fact that every rescaled row is again in A yield (NBB1.1) for every
point and every even stable-comparable row. The growth bound follows
from boundedness of Phi on Sigma. This completes the barrier theorem.

## NBB6. Position mollification preserves the universal inequality

Let eta_epsilon be a nonnegative smooth approximate identity in x and
put Phi_epsilon=eta_epsilon *_x Phi. Homogeneity and C^2 regularity
away from zero give

    |Phi_x(x,v)|<=C rho(x,v)^(alpha-p),
    |Phi_vv(x,v)|<=C rho(x,v)^(alpha-2).

For the second bound, the uniform-in-v majorant near x=0 is
C|x|^((alpha-2)/p), locally integrable because
alpha>2-p=1-sigma. For Phi_x the corresponding exponent is
alpha/p-1>-1. The first v derivative has an integrable majorant as
well. Fubini on the one-dimensional slices away from the exceptional
coordinate origin identifies these as the distributional derivatives;
there is no additional distribution supported at the origin.

Thus Phi_epsilon is smooth in x and twice continuously differentiable
in v everywhere. Its full stable generator is defined. At a fixed
departure (x,v), hold the actual row profile k_t(w) fixed while
convolving in x. Since (NBB1.1) holds for EVERY such profile at every
shifted point, it gives

    [v partial_x+L_(k_t)]Phi_epsilon(x-y,v)
       >=c [eta_epsilon *_x rho^(alpha-sigma)](x-y,v).
                                                            (NBB6.1)

The same row is used on both sides of the convolution; no coefficient
derivative or translated coefficient is introduced. The lower bound
is nonnegative. Absolute Fubini follows from the local derivative
majorants and alpha<sigma at the mark tail.

## NBB7. A global increment bound removes the initial position

The homogeneous barrier satisfies

    |Phi(x+h_x,v+h_v)-Phi(x,v)|
          <=C[|h_x|^(alpha/p)+|h_v|^alpha].           (NBB7.1)

Here is a direct verification. Put a=|h_x|^(1/p)+|h_v|. If the original
point has rho at most a fixed multiple of a, the quasi-triangle
inequality and the growth bound pay both values by C a^alpha. Otherwise
rescale the original point to rho=1. The rescaled displacement is at
most C a/rho in velocity and C(a/rho)^p in position. Its segment stays
in a fixed annulus. Bounded derivatives there give difference at most
C a rho^(alpha-1), which is at most C a^alpha because alpha<1 and
rho>=c a. The two coordinate powers in (NBB7.1) are comparable to
a^alpha. Positive position convolution preserves this increment bound
with the same constant, uniformly in epsilon.

The actual stable maximal estimate gives, conditionally on the retained
initial history, for every 0<b<sigma,

    E sup_(s<=T)|V_s-V_0|^b<=C_b T^(b/sigma).         (NBB7.2)

It follows by truncating at the desired velocity radius, using the
small-mark quadratic variation and the large-mark count, then
integrating the tail bound min(1,CT R^(-sigma)). Evenness removes the
annular drift; no state regularity is used.

Since X_T-X_0=T V_0+integral_0^T(V_s-V_0)ds, equations
(NBB7.1)--(NBB7.2) give

    E|Phi_epsilon(X_T-y,V_T)-Phi_epsilon(X_0-y,V_0)|
       <=C[T^(alpha/p)|V_0|^(alpha/p)+T^(alpha/sigma)].
                                                            (NBB7.3)

The exponent in the integrated-noise position term is exactly
(alpha/p)(1+1/sigma)=alpha/sigma. The estimate is uniform in X_0,y
and epsilon. It also holds with T replaced inside the path by any
bounded stopping time, using the same maximum bound on [0,T].

## NBB8. Actual-law occupation inequality

Apply the actual jump Ito formula to Phi_epsilon(X_s-y,V_s), stopped
on compact phase sets. The function is globally C^1 in x and C^2 in v,
and its sublinear growth exponent alpha<sigma makes large-jump terms
integrable. Small-jump terms are locally controlled by its bounded
second v derivatives. At each compact stop the expected martingale
term is zero and (NBB6.1) is available for the actual predictable row.

The stopped endpoint INCREMENTS are uniformly integrable as the stops
increase: apply (NBB7.1) and choose a moment exponent strictly between
alpha and min(1,sigma)=1 in the stable maximal bound. This argument
does not require integrability of Phi(X_0-y,V_0) under an arbitrary
initial position law. One can first condition on that initial phase;
the resulting bound is uniform in its position.

Conservativeness makes the stops tend to T. Nonnegativity of the
generator lower bound and Fatou therefore give

    c E integral_0^T
       [eta_epsilon *_x rho^(alpha-sigma)](X_s-y,V_s)ds
       <=C[T^(alpha/p)|V_0|^(alpha/p)+T^(alpha/sigma)].

Let epsilon decrease to zero. The positive convolution converges to
rho^(alpha-sigma) away from the origin and to positive infinity at
the origin. Its x singularity there is locally integrable because
(alpha-sigma)/p>-1. Another application of Fatou proves (NBB1.2),
including the absence of positive occupation of the origin.

On the kinetic box |X-y|<=r^p, |V|<=r, rho<=C r. Since alpha-sigma<0,
the potential is at least c r^(alpha-sigma). Multiplying (NBB1.2) by
r^(sigma-alpha), then using T<=R^sigma and |V_0|<=MR, proves (NBB1.3).
The Galilean statement follows by applying the same theorem to
(X_s-cs,V_s-c), whose increments and stable bounds are unchanged.

## NBB9. Source attribution, exact gain and remaining target interface

NAE, cutoff_nonlocal_angular_adjoint_exclusion.md,
de94b4b5e03aa17171988dd6d7b3f8d36cb6eb44, supplies the genuinely
nonlocal angular exclusion. Its primary-source inspiration is
Loher--Mooney--Mouhot, *From Doblin to Aleksandrov*,
https://hexagonmath.org/pdf/2610.00618v1, Appendix B, printed pages
59--61. That source's local degree-gap/separation architecture is
credited. The full stable row-profile compactness, radial nonlocal
tail/origin passage, and position-mollified actual jump estimate are
proved here rather than imported from the local diffusion theorem.

Read in full for the priority check: sublinear_velocity_barrier_20261025.md,
151c350cd656a8dbadee88bc50f1bc9d625b7c50 (SVB), with its independent
audit 3392c4ce522740eaa608776785a2f754b7700bdd. SVB already supplies a
sublinear full-class velocity barrier and inverse-occupation exponent
strictly larger than sigma-1. Its box bound by inclusion is not
relabelled as a new gain here. This proof instead gives an independent
homogeneous adjoint degree gap and a smooth joint kinetic barrier;
there is no comparison proving a better numerical exponent than SVB.

Arbitrary predictable full stable rows are admitted in the occupation
estimate. Pure phase
singularity and prescribed singular terminal spatial laws are compatible
with such a box estimate; neither phase nor spacetime spatial absolute
continuity is concluded.

Turning this gain into the unrestricted research target still requires
an actual source/communication or arbitrary-set integrability argument.
The local companion also uses an independently established strip Green
density and Harnack comparison before summing visit counts; those inputs
have not been established here for arbitrary nonlocal rows. No such
transfer is implicit in (NBB1.3).

The order restriction sigma>1 is essential to the present positive
full-mark flux and compactness near the punctured origin. No extension
to sigma<=1 or to more than one spatial dimension is asserted.
