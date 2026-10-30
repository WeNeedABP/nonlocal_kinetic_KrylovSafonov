# Projective pullbacks of Fourier occupation classes in every dimension

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete proper-class candidate; author reconstructed every new
dimensional interface; independent audit requested. This does not resolve
the unrestricted measurable-kernel target.

The new point is a projective velocity map whose nonlinear jump defect has
order sigma/2, together with an actual angular reference law for the
original finite-principal-mark realizations. The local conclusion includes
the original final-time edge t<1. The supplied global representation below
is an additional hypothesis and is retained throughout.

## PGF0. Frozen inputs and exact scope

The following sources were read in full at their stated scopes.

- RBF, `root_reciprocal_borel_fourier_holder.md`,
  54ad394e5dbfd4546677819d713429c7a4749ebf, with the independent review
  `cutoff_audit_reciprocal_borel_fourier_holder.md`. The new work below
  reconstructs its dimension-dependent generator, original-law, and clock
  interfaces rather than invoking a formal change of dimension.
- LFC, `current_lower_order_fourier_comparison.md`,
  3636fc9cb6fa1fcdc1b0598c334e32c7531ee0f7. Its actual-law Fourier comparison
  is proved in every d. It is only an analytic comparison, not an existence
  or pasting theorem.
- SDH, `../2026-10-29-window/trace_sparse_fourier_holder_all_dimensions.md`,
  431de202ffcac6bb349d1cbdbf1e1d2e47688bf0, and its root audit,
  06f6762964c7405ac02a2d44f449da9c55fc6881. This supplies actual target laws,
  uniqueness, and buffered spatial L2 occupation, uniformly in all initial
  probabilities and in the permitted spatial lattice scale and orientation.
- FSD, `../2026-10-29-window/trace_finite_spatial_generator_density.md`,
  11a0b1681eac7ca7c9098d96cd1d4246befb142e, and its root audit,
  d7689fbb24bbcaa1de2d16bfe71a3fd8aa840992. This supplies an alternative
  all-dimensional target occupation class.
- PEA, `../2026-10-29-window/root_factorized_power_occupation.md`,
  6b070a27abe74cc07f319026ce1036ddfd7f0b54, with its independent audit
  4008fd383d09be5fe7eb1c1e0b1fe9f29bb7a79f. Only phase occupation AC for an
  EXISTING bounded-Hilbert-factorized law is used below.
- BCR, `../2026-10-29-window/coupling_borel_clock_reciprocal_holder_realization.md`,
  410ff5f5412a4c820db4fed9a6b8d607264bded4, especially its exact finite-rate
  likelihood and classical null-set payment.
- RCG, `../2026-10-29-window/coupling_reciprocal_clock_generator.md`,
  eb05e2790378d92ae58269a5194d84d2825a52e3, for the one-dimensional
  paired-mark calculation. Its vector analogue is derived explicitly here.

SCH/SDH/RSH's original STF/STE/DSC/OCM/OLU/TFS interfaces are used at the
hypotheses and proof versions recorded in those sources. Their original
classical strip, source, contact and tag assumptions are unchanged. This
file does not replace them by an arbitrary measurable Pucci selector.

## PGF1. The supplied global projective coefficient

Fix d>=1, 0<sigma<2, a0>epsilon>0. Write v=(v1,v_perp), and choose bounded
open velocity regions K1 compactly inside K, with the closure of K compactly
inside {v1>0} intersect B1. Constants may depend on these fixed regions and
their positive margins. Choose fixed smooth cutoffs 0<=chi,chi0<=1 with

    chi=1 on a neighborhood of closure K,
    supp chi compactly inside {v1>0},
    chi0=1 on a neighborhood of supp chi,
    supp chi0 compactly inside {v1>0}.

On v1>0 define the involution and its derivative

    F(v)=(1/v1, v_perp/v1),
    J(v)=DF(v)
        = [ -v1^(-2)                 0
            -v_perp v1^(-2)     v1^(-1) I_(d-1) ],
    |det J(v)|=v1^(-(d+1)).                              (PGF1.1)

For theta on the unit sphere set

    B(v,theta)=v1 |det J(v)| |J(v)theta|^(-d-sigma)
              =v1^(-d)|J(v)theta|^(-d-sigma),

    b(v,theta)=1+chi0(v)[B(v,theta)-1].                  (PGF1.2)

The term containing chi0 is defined as zero off its support before using
v1 in a denominator. Thus b is globally smooth in v and theta, even in
theta, uniformly positive and bounded, and is equal to 1 outside a compact
velocity set. All angular derivatives are uniformly bounded. On K it equals
B. In d=1, this is exactly b(v,+1)=v^(1+2sigma) on the live cone.

Let Gamma_(s,z) be a jointly measurable finite complex measure on
R^d times R^d with

    ||Gamma_(s,z)||_TV <= epsilon,
    Gamma_(s,-z)=Gamma_(s,z),
    Gamma_(s,z)(-A)=conjugate(Gamma_(s,z)(A)).             (PGF1.3)

No mark regularity, common profile, or velocity-frequency bound is imposed.

First permit SDH's spatial support: for one kappa>0 and one orthogonal U,

    supp Gamma_(s,z) subset
      {(kappa U k,m): k in Z^d,
                        ell_(B,d)(k)<=D, m in R^d}.      (PGF1.4)

Here D is fixed, ell_(B,d) is the sum of coordinate balanced-base-B digit
costs, and the fixed finite odd B satisfies SDH1.2 for this dimension,
stable order and variation ratio. Arbitrary Borel dependence on s,z is
permitted. Extend the data by zero at unused clock values if needed.

Alternatively replace (PGF1.4) by FSD's fixed finite-generator condition

    supp Gamma_(s,z) subset
      {(sum_(j=1)^N k_j n_j,m): |k|_1<=D, m in R^d},      (PGF1.5)

where the N arbitrary vectors n_j are fixed across s for each coefficient.
Their sizes, spacing and linear relations are unrestricted. Constants may
depend on N,D, but not on the vectors.

Write s=x1, Y=(t,x_perp). Assume that a SUPPLIED GLOBAL extension of the
original multiplier is

    k_ext(t,x,v,w)
      =b(v,w/|w|) {a0+chi(v)
           integral exp(i[n.Y+m.F(v)])
                          Gamma_(x1,J(v)w)(dn dm)}.       (PGF1.6)

As above the perturbation is set to zero where chi=0 before evaluating
F or J. The formula is real and increment-even. Its stable bounds are

    (a0-epsilon) inf b <= k_ext <= (a0+epsilon) sup b.

The extension agrees almost everywhere in base and mark with the original
equation coefficient. The original receiving strip, bounded h and original
classical convention remain exactly those in the authoritative target.

CLAIM PGF. For either support alternative there exist gamma in (0,1) and
C<infinity such that

    ||f||_(C^gamma((1/2,1) x B_(1/2) x K1))
       <=C [||f||_(L_infinity(Domain))+||h||_(L_infinity(Q))]. (PGF1.7)

Constants depend on d,sigma,a0,epsilon, the stated complexity data, fixed
cutoffs and cone margins. They do not depend on Gamma's Borel clock or mark
variation, on its velocity frequencies, or on the permitted spatial
frequency magnitudes. No distance from original t=1 occurs.

This is a local positive-velocity-cone statement for a proper supplied
coefficient class. It is not the unrestricted estimate on all of B_(1/2)
in velocity. Fixed orthogonal changes of the original x,v coordinates give
the corresponding statement for another fixed clock direction.

## PGF2. An actual angular baseline with phase occupation AC

The original reference multiplier is

    k_base(v,w)=a0 b(v,w/|w|).                           (PGF2.1)

It has an actual conservative kinetic law from every initial probability.
Choose 0<lambda0<inf k_base, and first use

    k_base^delta(v,w)
       =lambda0+[k_base(v,w)-lambda0] 1_(|w|>delta).

Each approximant is an additive lambda0-stable process plus finite
dominating Poisson proposals on |w|>delta, accepted with the displayed
bounded nonnegative state ratio. It is increment-even and has the same
stable bounds. The centered smooth-test generator error is bounded by

    C ||D_v^2 phi||_infinity delta^(2-sigma).

The stable compactness argument in BCR2 applies in every dimension.
For the present limit the prescribed test generator is continuous in
phase: b is continuous in v, and the centered test difference is dominated
by C min(|w|^2,1)|w|^(-d-sigma). Thus localized martingale passage identifies
the actual baseline generator, rather than only a relaxed coefficient.
Uniform stable maximal bounds provide compact containment; restricting an
arbitrary initial probability to successively larger compact sets removes
any initial moment assumption. The continuous velocity martingale and the
symmetric-truncation drift both remain zero.

Here is an explicit bounded real Hilbert factorization, avoiding any
unproved angular factorization assumption. Choose a smooth radial cutoff
rho on R^d, equal to 1 near |z|=1 and supported in 1/2<|z|<3/2. On the
periodic cube [-2,2]^d, extend

    H_v(z)=a0 rho(z)b(v,z/|z|)

by zero near its boundary and near z=0. It is real and even in z. Its
Fourier coefficients beta_n(v), n in Z^d, are real, satisfy beta_-n=beta_n,
and have uniformly bounded weighted square sums of every fixed order.
Indeed all z derivatives of H_v are bounded uniformly in v on this fixed
cube. Choose an integer p>d/2. In the real Hilbert space ell2(Z^d), put

    B_H(v)_n=(1+|n|)^p beta_n(v),
    C_H(w)_n=(1+|n|)^(-p)
                    cos((pi/2) n.(w/|w|)).             (PGF2.2)

The first factor is bounded by the uniform H^p norm of H_v; the second is
bounded because sum_(n in Z^d)(1+|n|)^(-2p)<infinity. Both are strongly
measurable (indeed continuous in their displayed variables). C_H is even
in w. Weighted Cauchy--Schwarz makes the Fourier series absolutely and
uniformly convergent, so its pointwise value on the unit sphere gives

    <B_H(v),C_H(w)> = a0 b(v,w/|w|).                    (PGF2.3)

This construction also works for d=1. It needs no spherical-harmonic
convention or special treatment of the zero-dimensional sphere.

PEA therefore applies to the EXISTING baseline law and gives phase
occupation AC on every finite horizon, uniformly over initial probabilities.
For finite tagged initial mixtures it applies to each tag separately.
Only AC is needed; the quantitative power estimate is not transferred
through a cutoff-dependent likelihood.

## PGF3. Finite principal marks realize the original classical equation

For delta>0 define

    Gamma^delta_(s,z)=1_(|z|>=delta) Gamma_(s,z),

and let k_ext^delta be (PGF1.6) with Gamma^delta. On the compact support
of chi, J and J^(-1) have fixed finite operator-norm bounds M_J,M_inv.
Consequently the multiplier ratio k_ext^delta/k_base differs from 1 only
on physical marks

    |w|>=delta/M_J.

It lies in [1-epsilon/a0,1+epsilon/a0], strictly separated from zero.
The baseline intensity of the changed region is bounded by C delta^(-sigma).
BCR3's finite-rate likelihood is therefore a true L2 martingale with a
strictly positive terminal value on every fixed horizon. Changing measure
constructs an exact law with multiplier k_ext^delta. The initial probability
and each initial tag probability are preserved.

The physical symmetric-truncation drift correction is zero: the finite
absolutely convergent integral of

    1_(|w|<=1) w(k_ext^delta-k_base) nu(dw)

vanishes by oddness in w. No absolute first moment of the large-mark tail
is asserted when sigma<=1. Path-law equivalence transfers
phase occupation AC and hence pays all joint time/phase exceptional sets
of the original PDE and the supplied extension. No regularity of Gamma's
clock or mark variables is used. Likelihood constants need not be uniform
in delta.

The omitted part is confined, where chi is nonzero, to

    |J(v)w|<delta, hence |w|<M_inv delta.

For each stopped original compact smooth test g_j, the centered difference
therefore gives

    |(L_k-L_(k^delta))g_j|
       <= C_j ||D_v^2 g_j||_infinity delta^(2-sigma).    (PGF3.1)

Choose delta=delta_j after fixing the individual original classical
prelimit and its kinetic scale, so the debit is at most 1/j. The original
h term and the full receiving-tail cutoff error remain those of OCM.
Phase occupation AC, rather than continuity of the full Borel coefficient,
pays the original equation and extension null sets.

The original overshoot, stable beta moment, square uniform integrability
and stopped-test convergence then realize each exact fixed-alpha sharp
law by the inherited all-dimensional OCM/SDH argument. Neither existence
nor uniqueness of the FULL untruncated original Borel state law is asserted.
Only the exact finite-principal-mark original laws are used before the
controlled limit.

## PGF4. The exact projective clock and its principal row

Stop an original law when its velocity first leaves K. Before that time
use the strictly increasing continuous clock s=X1_t and define

    Y=(t,X_perp),             R=F(V).

Since dt/ds=1/V1 and dX_perp/ds=V_perp/V1, the transformed transport is
exactly

    dY/ds=R.                                           (PGF4.1)

The exit jump is retained. If its receiving velocity lies on v1=0, F is
undefined, but this event has probability zero: from each live departure
the jump compensator is absolutely continuous in all d marks and the
receiving hyperplane has Lebesgue measure zero. A continuous cone exit
lands on a boundary still separated from that hyperplane.

Put v=F(r) and use the LINEAR mark z=J(v)w. Direct substitution into
(PGF1.1), in every dimension, gives the exact receiving increment

    F(v+w)-F(v)=psi_r(z)=r1 z/(r1-z1).                  (PGF4.2)

The exceptional mark hyperplane z1=r1 is null. For small |z|, uniformly
over the fixed live cone,

    |psi_r(z)-z|<=C_K |z|^2.                            (PGF4.3)

The stable-density Jacobian and time change cancel exactly:

    (1/v1) k_ext(v,w)|w|^(-d-sigma)dw
       =a(s,Y,r,z)|z|^(-d-sigma)dz,

    a(s,Y,r,z)=a0+integral exp(i[n.Y+m.r])
                                         Gamma_(s,z)(dn dm). (PGF4.4)

Indeed (1/v1) B(v,w/|w|)|det J|^(-1)
times |w|^(-d-sigma) is |Jw|^(-d-sigma).
The live cutoff is exactly chi=1. The same identity holds with Gamma^delta.

Pair the ORIGINAL even mark before performing this linear substitution.
The exact transformed generator on a bounded smooth h(r) is

    (1/2) integral [h(r+psi_r(z))+h(r+psi_r(-z))-2h(r)]
                                                    a(s,Y,r,z) nu(dz). (PGF4.5)

Its principal generator replaces psi_r(z),psi_r(-z) by z,-z.
The difference retains the full nonlinear small-jump drift; no
compensator or truncation drift is deleted.

For a plane wave h(r)=exp(i eta.r), the receiving difference on small
marks is bounded by min(2,C_K |eta||z|^2). Integrating the stable radial
measure gives C_K |eta|^(sigma/2). All remaining marks have uniformly
finite intensity and cost at most a constant. Hence

    |(L_projective-L_a)exp(i eta.r)|
       <=C_K[1+|eta|^(sigma/2)].                        (PGF4.6)

This proof never compares Gamma at two different marks. It uses only its
uniform variation bound. It is uniform over delta and over every spatial
or velocity frequency.

At reciprocal kinetic scale ell, the clock time is scaled by ell^sigma
and reciprocal velocity by ell. Thus the normalized actual remainder is

    |r_(ell,s)(eta)|
       <=C_K[ell^sigma+ell^(sigma/2)|eta|^(sigma/2)].    (PGF4.7)

The multiplier a remains a target of exactly the same class after this
normalization. Spatial frequencies are multiplied by ell^(1+sigma),
velocity frequencies by ell, and Galilean center terms only rotate the
complex measures by unit phases depending on s. The sparse lattice factor
kappa is rescaled by one SCALAR, and the finite-generator alternative
simply rescales its fixed vectors. No arbitrary linear invariance of the
SDH lattice is being assumed.

## PGF5. Receiving tests, actual target continuation and Fourier comparison

The composed projective exponential is not globally smooth across v1=0.
In d>1 its derivatives may also grow at large v_perp. Use bounded smooth
receiving approximations that agree with it on the live departure cone,
change it only in |v1|<1/N and in |v|>M, and first localize other phase
variables as in the bounded exponential martingale identity.

From a live departure velocity, the rate of marks landing in |v1+w1|<1/N
is at most C/N: integrate the other d-1 coordinates of the stable density
first, obtaining a constant multiple of |w1|^(-1-sigma), while
|w1| is bounded away from zero in that strip. The rate of receiving
|v+w|>M is at most C M^(-sigma) for M sufficiently large. These bounds pay
the generator errors and the actual receiving exit value. Let M,N tend
to infinity. This justifies stopped Dynkin for the exact bounded
projective exponent, including the actual exit jump.

Append the exact deterministic target coefficient a after cone exit,
starting from that retained exit phase. SDH or FSD supplies its unique
actual laws from every time and phase. The same finite-proposal
approximations and unique weak limits that prove those statements give
measurable start-time/state kernels, so this is an actual pasting.
Before exit the principal coefficient is a; after exit it is still a
and the remainder is zero. Only the remainder's on/off flag depends on
the past. It does not alter the Fourier coefficient.

On any fixed normalized clock horizon, compare this pasted law to the
target law from the identical initial probability. LFC with tau=sigma/2
and (PGF4.7) yields

    sup_(u,xi,eta) |Phi_pasted-Phi_target|
                  <=C_T ell^(sigma/2)/(1-epsilon/a0).   (PGF5.1)

This follows directly from the exact free backward plane wave,
the principal contraction epsilon/a0, and

    integral P0 |eta_u|^(sigma/2) du
       <=sqrt(T/(a0 c_(d,sigma))).

It requires neither a moment of the projective receiving overshoot nor
path-law equivalence. All drift contributions are already included in
(PGF4.5). The post-exit target construction, rather than LFC by itself,
provides existence and the correct common initial law.

For each fixed smooth compact test phi(u,y), Fourier inversion at eta=0
therefore gives

    |E_pasted integral phi(u,Y_u)du
        -E_target integral phi(u,Y_u)du|
       <=C_T ell^(sigma/2)
                          integral ||hat phi(u,.)||_L1 du. (PGF5.2)

This is a test-dependent weak estimate. No fixed-ell spatial density or
total-variation estimate for the actual original law is claimed.

## PGF6. Exact all-dimensional normalized clock geometry

At a physical scale ell around (t0,x0,v0), write the original kinetic
coordinates as

    t=t0+ell^sigma u,
    x=x0+v0 ell^sigma u+ell^(1+sigma)y,
    v=v0+ell q.

Normalize the projective clock at (s0,Y0,R0)=(x01,(t0,x0_perp),F(v0))
with the SAME scale ell. Then exactly

    u'=v01 u+ell y1,
    y1'=-y1/v01,
    y_perp'=y_perp-(v0_perp/v01)y1.                    (PGF6.1)

The full (d+1)-dimensional spacetime Jacobian has absolute value one:
the spatial block has determinant -1/v01 and the time block contributes
v01. The inverse gives the transformed test

    phi'(u',y')
      =phi(u'/v01+ell y1',
                    -v01 y1', y_perp'-v0_perp y1').    (PGF6.2)

For v0 in a fixed compact part of K and 0<ell<=1 these transforms of one
fixed compact smooth phi have common compact support and uniformly bounded
spatial derivatives of every fixed order. Choosing an even derivative
order greater than d bounds their spatial Fourier L1 norms uniformly
(by applying (1-Delta_y')^m before Fourier inversion). In particular

    integral ||hat phi'(u',.)||_L1 du' <= C_phi,
    ||phi'||_L2(du' dy')=||phi||_L2(du dy).              (PGF6.3)

The linear spatial shear is used only in this smooth-test transfer. It is
not applied to the target frequency support, which was already normalized
by a standard kinetic/Galilean transform in PGF4.

For a restart with original normalized u0=0 and initial entry phase in a
fixed small box, the initial clock u0'=ell y01 may be random. Disintegrate
that initial clock together with the tagged initial phase and past data.
For ell small, the original buffered window J_tau=[tau/2,tau], |y|<1 maps
into a common compact clock interval a positive distance after every u0'.
Target occupation estimates are uniform over all such conditional initial
probabilities. Mixtures retain the same L2 bound by Jensen. The finite-
generator alternative gives this L2 bound from its stronger buffered
L-infinity marginal estimate.

Before cone exit, du=(1/V1)du' and 1/V1 is uniformly bounded. For a
nonnegative phi in C_c^infinity(J_tau x B1), its pre-exit occupation is
bounded by a fixed multiple of the full pasted occupation of phi'.
The original stable maximal bound pays the lost post-exit part by
C_tau ell^sigma ||phi||_infinity, uniformly over the entry box and all
conditioned initial probabilities. Equations (PGF5.2)--(PGF6.3) give

    E_original integral_(J_tau) phi(u,y_u)du
       <=C_tau ||phi||_L2
             +C_phi ell^(sigma/2)
             +C_tau ell^sigma ||phi||_infinity.         (PGF6.4)

The constants are independent of the principal-mark cutoff delta and of
the probability of any conditioned positive past event. The source law
continues to have the prescribed deterministic original coefficient under
such a past conditioning; it is not selected from the eventual bit.

## PGF7. Both limits and the original final-time conclusion

Assume (PGF1.7) fails. Use the all-dimensional sharp-failure, temporal
extension and two-anchor machinery of SCH/SDH, with velocity centers in K1.
For each fixed alpha, realize the original classical inner sequence by
PGF2--3. Each individual receiving-test error is paid before taking its
controlled limit. The physical blowup scales r_j tend to zero.

At any fixed normalized restart and scale r>0, the physical scale in
(PGF6.4) is ell_j=r_j r. For each FIXED nonnegative smooth compact test
and bounded continuous past-cylinder weight, the two errors vanish.
Tagged weak path/control convergence therefore gives

    integral phi dmu_W <=C_tau ||phi||_L2.              (PGF7.1)

Smooth duality suffices: approximate the absolute value of a smooth test
by positive smooth tests on a slightly enlarged compact set, obtain a
bounded linear functional on a dense L2 subspace, and use Riesz
representation. This identifies the local conditional spatial occupation
measure with an L2 density. There is no requirement to bound C_phi by the
supremum norm before taking this limit.

As in SCH3/RSH4, approximate arbitrary positive past events by bounded
continuous past-cylinder weights with slightly enlarged entry support.
The same conditional L2 property follows because its constants are
independent of the weight's probability. The property is closed under
the subsequent OUTER alpha->0 weak limit by the same smooth dual argument.
There is no need to identify a limiting Fourier representation or to
diagonalize over all coefficient data.

The inherited sharp law retains the two anchors, true unclipped
martingale, quantitative modulus, stable bounds, and O(alpha) deficit,
source and energy budgets. OLU then provides a nontrivial immutable
spatial tag. SDH4's all-dimensional buffered density-cylinder argument
contradicts this tag using exactly the local entry-box conditional L2
property just established: tagged full phase support produces the
opposite-tag entry event, stable confinement gives a fixed occupation
fraction, and Cauchy--Schwarz pays the small Lebesgue complement near a
spatial density point. This proves (PGF1.7).

The original final-time geometry is preserved before the clock swap.
For the backward original convention, reflect all spatial coordinates
after reversing original time. If the old position is -x_new and
t=t_* - u, the new clock is x_new,1, the target spatial vector is
(u,x_new,perp), and the Fourier change is n -> -n, m -> m with a unit
phase exp(i n1 t_*); clock dependence is reflected arbitrarily. Both
(PGF1.4) and (PGF1.5) are preserved, and b,chi are unchanged. The original
blowup and source localization thus supply the same t<1 edge as SCH/RSH.
No projective inflow trace or boundary value at original t=1 is assumed.

## PGF8. Supported extension and remaining target obligation

The exact projective change enlarges the already checked one-dimensional
reciprocal class to every d, at every stable order 0<sigma<2, including
arbitrary Borel mark profiles. Its new angular baseline is genuinely
realized and its phase null sets are paid. The transform does not impose
an unproved phase density on the full arbitrary-Borel original law.

The proof depends on a supplied projective Fourier representation with
variation strictly below a0 and one of the stated spatial complexity
bounds. Uniform stable ellipticity and increment evenness alone do not
imply any of these premises. No unrestricted communication theorem, no
cutoff-uniform immutable-tag transfer, and no counterexample to the
authoritative target follows from PGF.
