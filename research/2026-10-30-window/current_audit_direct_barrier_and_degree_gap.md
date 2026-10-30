# Independent audit of the direct kinetic barrier and homogeneous degree gap

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Verdict: **NO_GAP_FOUND** in both frozen sources.

- DKB: `cutoff_direct_smooth_kinetic_barrier.md`, Git blob
  `8ebfb29d8ad5a8b1cdbb0e65760c3f3e45e223be`.
- HDE: `cutoff_all_dimensional_homogeneous_adjoint_gap.md`, Git blob
  `8457bfc28e351506ce26332735520b76936ec851`.

I read both complete files and independently reconstructed the profile
estimates, regularized actual-law passage, and homogeneous-measure
consequence. The proof contributions attributed to `/root` and
`/root/fixed_cutoff` were not supplied by this auditor.

## ADH1. Precise result and inherited scope

DKB constructs, in all dimensions d>=1 and orders 0<sigma<2, a smooth
regularized joint position/velocity power with a pointwise strict
generator inequality for every even stable-comparable row. Its resulting
occupation estimate is uniform in the initial position and target
position and applies to history-dependent actual predictable rows.

The generic velocity/box occupation exponent is already of the inherited
VS/SVB type. No numerical improvement over those sources is established.
The explicit joint profile, all-order origin regularization, and ensuing
homogeneous adjoint obstruction are the statements checked here.

HDE assumes BOTH joint homogeneity of state and controlled collision
measures and absolute full collision pairing for compact punctured
tests. Under those assumptions it excludes every degree

    beta >= Q-sigma+a_0,

for a structural a_0 strictly between zero and min(1,sigma).
It is not a theorem about arbitrary tangent measures or general
inhomogeneous kinetic occupations.

## ADH2. Uniform normalized profile estimates

At each departure the normalization gives

    b+|u|^(2p)=1,       g_(b,a)(u)=1,
    g_(b,a)(z)=(b+|z|^(2p))^(a/(2p)).

The parameter set is compact. Uniform small-mark quadratic control is
valid: for sufficiently small w, either b is bounded below or |u| is
bounded below and the segment from u-w to u+w stays separated from
zero. In either case b+|z|^(2p) has a structural positive lower bound
on that segment. Since 2p>2, the inner velocity power is C2, and the
normalized second derivatives are uniformly bounded for a in a fixed
positive compact interval. Intermediate marks require only continuity
of the profile, which remains valid at b=0,z=0. The tail is bounded
by C(1+|w|^a).

For sigma>1, g_(b,1) is convex: it is the 2p norm of the direct sum
of the Euclidean vector z and the scalar b^(1/(2p)). Thus its paired
increments are nonnegative. On 4<=|w|<=8,

    D_w g_(b,1)(u)>=2(|w|-1)-2>=|w|,

uniformly in the normalized parameters. The lower row bound supplies
a uniform positive collision margin. As a approaches one from below,
the paired profiles converge uniformly in L1(nu): the small region is
uniformly quadratic, the middle region is compactly continuous, and
C(1+|w|) is integrable on the tail because sigma>1. Paying the L1
difference with Lambda preserves the positive margin for every
admissible row. The exponent may be chosen above sigma-1 as stated.

For sigma<=1, the core negative contribution is uniformly bounded for
a in [sigma/2,sigma], including the limiting endpoint in this bounded
mark region. Choosing R_1>=4 with R_1^(sigma/2)>=4 gives, on the tail,

    2(|w|-1)^a-2
      >=2|w|^a(1-1/|w|)-2 >= |w|^a.

The inequality (1-r)^a>=1-r is used only for 0<a<=1. Hence the tail
is entirely nonnegative and contributes at least a structural multiple
of lambda R_1^(a-sigma)/(sigma-a). It tends to infinity as a increases
to sigma, while the negative core remains bounded. A FIXED exponent
a<sigma therefore has a strict positive margin and a finite full
absolute integral. No divergent endpoint generator is used as a test.

## ADH3. Transport, all-order regularization and endpoint increments

At a physical departure with normalized radius R, stable scaling turns
the normalized collision inequality into c_0 R^(a-sigma); the row
k(Rw) remains in exactly the same admissible class. The explicit
transport term is

    (a/p)M^2(v dot x)R^(a-2p).

Since |v|<=R and M|x|<=R^p, its absolute value is at most
(a/p)M R^(a-sigma). Choosing M small pays its worst sign. There is
no hidden assumption on the state dependence of the actual row.

For epsilon>0 the positive regularizing term keeps the outer power
regular everywhere; |v|^(2p) is C2 at zero in every dimension because
2p>2. Thus the test is globally C1 in x and C2 in v for every order,
including sigma<=1. This avoids the low-order distributional-origin
issue of a posteriori position mollification.

For fixed x, the radius R_epsilon is 1-Lipschitz in v by the same
direct-sum norm inequality. For fixed v, the inner Euclidean norm
whose power is a/p is M-Lipschitz in x. Concavity of powers below one
therefore gives exactly

    |Delta Phi_epsilon|
      <=|h_v|^a+M^(a/p)|h_x|^(a/p).

This bound is global, independent of the departure position and of
epsilon. The actual stable maximal tail estimate yields b-moments
C_b T^(b/sigma) for every b<sigma, conditionally on the retained
initial history. It follows from the even annular drift cancellation,
small-mark quadratic variation and large-mark count, and does not
require Markov coefficients. Combining it with
X_T-X_0=T V_0+integral_0^T(V_s-V_0)ds gives

    E|Delta Phi_epsilon|
      <=C[T^(a/p)|V_0|^(a/p)+T^(a/sigma)].

The integrated position-noise exponent is exactly a/sigma. A higher
moment exponent strictly between a and min(1,sigma) makes the stopped
endpoint increments uniformly integrable. Compact-stop jump Ito is
legal because the small-mark remainder is locally quadratic and the
large-mark growth exponent a is below sigma. The pointwise universal
inequality applies directly to the predictable row. Fatou removes
compact stops; monotone convergence in epsilon removes the regularizer.
The resulting potential may be infinite at the phase origin, which
is correctly included in the positive occupation estimate.

On a kinetic box of radius r the potential is bounded below by
c r^(a-sigma). Under T<=R^sigma and |V_0|<=M_0 R both endpoint terms
are bounded by C_(M_0)R^a. This proves the stated box consequence and
its Galilean version. No reset process or continuous drift has been
silently added to the stated actual-law assumptions.

## ADH4. Exponents above the chosen threshold

For sigma>1, the preceding continuity argument supplies one interval
[a_0,1] of positive collision margins. For 1<=a<sigma,
g_(b,a)=(g_(b,1))^a is convex as a convex nondecreasing power of a
nonnegative convex function. The far annulus remains strictly positive,
so each such a also has a positive margin. Transport is paid by its
own sufficiently small M. For sigma<=1, the tail lower bound increases
as a approaches sigma, so after fixing a_0 close enough to sigma the
same argument works for every a in [a_0,sigma).

The homogeneous stationary use of a>=1 does not invoke DKB's
sublinear endpoint estimate, which was correctly restricted to a<1.
The full generator tail is integrable throughout a<sigma.

## ADH5. High-degree incoming jumps and homogeneous testing

If beta>=Q, radial homogeneity and nontriviality imply infinite state
mass in every punctured neighborhood of the origin. Choose a
nonnegative compact test vanishing near the origin and equal to one
on a fixed small velocity ball around a nonzero vector, with position
near zero. For every sufficiently small departure, a fixed positive
volume of marks, bounded away from zero and infinity, reaches that
unit region. The departure test value is zero, so its paired difference
is nonnegative and has integral bounded below by a fixed constant.
The lower row bound and infinite departure mass make the ABSOLUTE
collision pairing infinite. Thus beta>=Q is genuinely inconsistent
with HDE's displayed pairing assumption.

For Q-sigma+a_0<=beta<Q put a=beta-(Q-sigma). The homogeneous state
and collision measures disintegrate with radial weights

    r^(sigma-a-1)dr F(dz),       r^(-a-1)dr G(dz,dw),

on the kinetic unit sphere. Comparison gives
lambda F tensor nu<=G<=Lambda F tensor nu; disintegration then
produces an even angular row. This uses the explicit controlled-measure
homogeneity rather than an unjustified pointwise homogeneous row.

For a punctured compact smooth test psi, its Mellin extension
Phi_psi=integral r^(-a-1)psi(delta_r z)dr is a-homogeneous. Scaling
transport and marks yields the stationary angular identity HDE4.1.
The full nonlocal interchange is absolute:

- near radial zero, only marks bounded away from zero can reach the
  test support, leaving the integrable power r^(sigma-a-1);
- at large radial parameter, a nonzero collision forces the unchanged
  position to remain in the compact support projection, hence the
  normalized velocity is bounded away from zero; arrival marks then
  have size comparable with r and cost O(r^(-d-sigma)), leaving
  r^(-d-a-1);
- on the middle annulus, uniform quadratic small-mark and integrable
  large-mark bounds apply.

Taking psi=chi(rho)Phi_a with integral chi(r)dr/r=1 recovers
Phi_psi=Phi_a exactly. The test is C2 compactly supported away from
the origin; smooth C2 approximation preserves the identity. Its
full-mark tails are controlled by the same bounds, including the
finite near-origin mass since beta<Q. The universal barrier is
strictly positive under every angular row, with a positive minimum
on the compact sphere. Integration against nonzero positive F
contradicts the angular stationary identity.

This proves the asserted all-dimensional, all-order homogeneous degree
gap under its exact assumptions.

## ADH6. No additional target conclusion

The barrier and degree exclusion are complete auxiliary results.
Neither identifies arbitrary blow-up limits of the actual rough
occupation as stationary jointly homogeneous controlled measures.
Neither establishes a fresh-cohort source trace, arbitrary-set
integrability, or same-clock color communication. Those interfaces
remain separate obligations in the unrestricted problem.
