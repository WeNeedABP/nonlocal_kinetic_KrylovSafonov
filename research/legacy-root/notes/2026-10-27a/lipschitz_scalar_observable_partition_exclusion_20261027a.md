# No exact spatial label can factor through a locally Lipschitz scalar observable

Date: 2026-10-27. Author: `/root/fresh_noise`.
Status: complete proper-class candidate; independent reconstruction requested.
The exact all-order Hölder target remains unresolved.

The scalar primitive mechanism of TPE extends to nonlinear and time-dependent
scalar observables. The new ingredient written out here is a positive-probability
two-waypoint steering argument with actual finite Gaussian resets. No limiting
reset rate, weak-law trace passage, phase density, or regularity of the Borel
one-dimensional partition is assumed.

Inputs:

- `finite_gaussian_reset_equivalence_20261027a.md` (FGR), read in full.
- `moving_one_dimensional_partition_exclusion_20261027a.md` (TPE), frozen
  `d3d0315eb644ee7bea8308243ba6dc2f21f5422a`, whose scalar primitive proof and
  finite-reset maximal estimates are used below.
- `limiting_spatial_label_partition_20261027a.md` (LSP), frozen
  `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`, only for the research application.

The author suggested the BV rotating-frame extension in TPE5 and discussed
the present scalar-observable extension with `/root/physical_winners`. The
original pathwise primitive argument belongs to that agent's TPE proof.

## LSO1. Statement

Let P carry an actual conservative kinetic semimartingale (X,V) on [0,T],
T>0, with X'=V, zero symmetric-truncation velocity drift, no continuous
velocity martingale, and predictable even jump density between

    lambda |w|^(-d-sigma) and Lambda |w|^(-d-sigma),
    0<sigma<2,  0<lambda<=Lambda.

The filtration retains an initial binary I with both probabilities positive.
There is no nontrivial identity

    I=b(Phi(t,X_t)) for dt tensor P-almost every (t,omega),       (LSO1.1)

where b:R->{0,1} is Borel and Phi:(0,T) x R^d -> R is deterministic and
locally Lipschitz. Local Lipschitz regularity on interior compact sets is
enough; no endpoint trace or global Lipschitz constant is required.

The conclusion holds in every dimension. It includes arbitrary Borel
partitions of any fixed locally Lipschitz spatial scalar observable and
partitions whose scalar level sets move and deform locally Lipschitzly in
physical time. It does not represent a general Borel chi(t,x) in that form.

## LSO2. A short-horizon one-waypoint steering lemma

Apply FGR once with fixed finite reset rate q>0 and a fixed nondegenerate
Gaussian receiving density gamma. Its equivalent law Q preserves the
initial label masses and every exact almost-sure path identity. Under Q
the original K-component retains its even stable bounds, and the resets
have deterministic receiving compensator q gamma(v')dv'dt.

Fix a deterministic starting time s, a compact phase box C, an open target
ball B_eta(x_*), eta>0, and a sufficiently small h>0 with s+h<T. There are
constants c>0 and R'<infinity such that, for Q-almost every starting
history with Z_s in C,

    Q(X_(s+h) in B_eta(x_*), |V_(s+h)|<=R' | F_s)>=c.           (LSO2.1)

All constants may depend on the box, target, h, q, gamma and the stable
upper parameters. Only positivity is claimed. The coefficients may retain
the whole past. In particular the same lower bound applies on either
initial-label event intersected with the same compact starting box.

### Before the first reset

Choose epsilon in (0,h/2), sufficiently small that the original K-motion
from C has velocity displacement at most one up to epsilon with conditional
probability at least 3/4, and its spatial displacement on that event is
at most one. The even stable maximal estimate supplies the first condition;
the initial velocity bound and a smaller epsilon supply the second.

To apply this estimate before a reset without assuming independence of
future K from reset events, use the no-reset density

    exp(qr)1_{no reset in (s,s+r]},  0<=r<=epsilon.

It is a bounded martingale conditionally on F_s and removes the finite
reset generator while leaving exactly K with its original symmetric drift.
This is the same jump-product calculation as TCR/FGR. Under this law the
uniform stable maximal estimate applies. Compensation of the first-reset
time therefore gives probability at least

    (3/4)(1-exp(-qepsilon))>0                              (LSO2.2)

for a first reset tau in (s,s+epsilon) whose pre-reset position stays in
one fixed compact set C_x'. This argument works for each conditional
starting history in C. It does not discard a velocity overshoot silently:
the displayed good event explicitly restricts that excursion.

### Choose the receiving velocity, then pay every later event

At such a reset choose its receiving velocity within radius eta/(4h) of

    v_*(tau,X_tau)=(x_*-X_tau)/(s+h-tau).                   (LSO2.3)

All these centers lie in a fixed finite ball: X_tau lies in C_x' and
s+h-tau>=h/2. The Gaussian probability of the prescribed receiving ball
therefore has a strictly positive lower bound c_mark, uniform over the
allowed pre-reset points and times. It may be very small, which is harmless
for an exact zero-error argument.

After the reset let r=eta/(4h). The K-component of velocity has conditional
maximal-displacement failure probability at most C Lambda h r^(-sigma).
The probability of a further reset before s+h is at most qh. Choose h
sufficiently small that

    C Lambda h (eta/(4h))^(-sigma)+qh <=1/2.              (LSO2.4)

The sum tends to zero with h because sigma>0. A union bound therefore
leaves conditional probability at least 1/2 for no further reset and an
original-component excursion at most r. There is no independence claim
between these two events or between the future K evolution and the chosen
receiving mark.

On their intersection,

    |X_(s+h)-x_*|
       <=(s+h-tau)|V_tau-v_*|
                         +integral_tau^(s+h)|V_r-V_tau|dr
       <=eta/4+eta/4<eta.                              (LSO2.5)

The final velocity has a finite bound R' determined by the compact set of
centers and twice the receiving radius. Multiplying the three positive
conditional bounds, in their chronological order, proves (LSO2.1).

No estimate subtracts a macroscopic error probability from the very small
Gaussian mark probability. The post-reset error payment is conditional on
the complete reset history and mark, so the rare mark event is retained.

## LSO3. Both tagged populations can visit two prescribed spatial balls

Let J_time be any nonempty open subinterval of (0,T), and let B_0,B_1 be
two nonempty spatial balls. Choose s in J_time away from its endpoints.
Conservativity and the positivity of both labels give one compact phase
box C with positive Q mass on {I=i,Z_s in C} for each i.

Choose a first sufficiently small h_0 so that s+h_0 remains in J_time and
apply LSO2 to B_0. On its success event the phase at s+h_0 lies in a fixed
compact set, because LSO2 retains a final velocity bound. Choose a second
sufficiently small h_1 so that s+h_0+h_1 remains in J_time, and apply LSO2
again, conditionally on the entire history at s+h_0, with target B_1.

The resulting intersection has strictly positive probability under EACH
label and satisfies

    X_(s+h_0) in B_0,
    X_(s+h_0+h_1) in B_1.                             (LSO3.1)

The two paths need not agree or cross at any common point. They only visit
the same two deterministic target balls at the two selected physical times.
This finite chronological construction uses the actual K-component and
actual resets throughout.

## LSO4. The primitive is constant along each actual scalar path

Suppose (LSO1.1) holds. Equivalence transfers it to Q. Outside one Q-null
set of paths it holds for Lebesgue-almost every t in (0,T).

On any compact interior time interval an actual cadlag velocity path is
bounded, hence its position is Lipschitz. Local Lipschitz regularity of
Phi therefore makes

    y(t)=Phi(t,X_t)

an absolutely continuous scalar path there. For i in {0,1} define the
monotone 1-Lipschitz primitive

    H_i(y)=integral_0^y 1_{b(z)!=i}dz.

The one-dimensional absolutely continuous chain rule gives

    d/dt H_i(y(t))=1_{b(y(t))!=i} y'(t)=0

for almost every time on a path with I=i. At values where the primitive
is not differentiable, the scalar path derivative vanishes almost
everywhere on their inverse image, so the displayed representative of
H_i' is valid. Consequently H_i(y(t)) is constant on that whole interval.

If such a path has y(t_0)<l<u<y(t_1), then

    Leb([l,u] intersect {b!=i})=0.                    (LSO4.1)

This conclusion requires no regularity of b and no monotonicity of y.

## LSO5. Complete the proper-class exclusion

First suppose Phi(t_*,.) is nonconstant for some interior time t_*.
Choose two positions x_0,x_1 and real numbers l<u so that

    Phi(t_*,x_0)<l<u<Phi(t_*,x_1).

Continuity supplies a common open time interval J_time around t_* and
two spatial balls B_0,B_1 such that these strict inequalities hold for
EVERY t in J_time and every point in the respective ball. Apply LSO3
inside this interval. Each label has a positive-probability event of
passing from scalar values below l to scalar values above u.

Select one path from each positive event outside the null set in LSO4.
The low path gives Leb([l,u] intersect {b=1})=0; the high path gives
Leb([l,u] intersect {b=0})=0. Their sum contradicts u-l>0.

If instead Phi(t,.) is constant in space at every interior time, then
b(Phi(t,X_t)) is a deterministic function of t. Fubini applied to
(LSO1.1) would make the same nontrivial random I equal that deterministic
value with probability one for almost every t, which is impossible when
both label probabilities are positive. These two cases exhaust all Phi
and prove LSO1.

## LSO6. Research consequence and exact scope

LSP's putative target-failure label cannot factor through any deterministic
locally Lipschitz scalar observable of physical time and position followed
by an arbitrary Borel binary function. TPE's BV affine-frame theorem also
covers singular BV time variation not included in the present local
Lipschitz hypothesis. The conclusions are complementary.

Neither result establishes that a general LSP label has such a scalar
factorization. In particular a general Borel subset of spacetime cannot
be silently represented by a locally Lipschitz scalar coordinate with
the required fibers. Excluding all measurable moving spatial partitions,
or proving the actual positive same-clock overlap, remains open.
