# A single bounded smooth source separates every fixed entropy budget

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: proved quantitative separator and necessary density/entropy
growth for scalarizing label probes; independent audit requested.
This is a structural diagnostic inside the hypothetical sharp-profile
setting, not a proof or counterexample for the unrestricted target.

CBF gives a measurable occupation separator, ULC gives matching smooth
approximants, and FME gives uniform likelihood integrability for bounded
source variations. This note combines those statements quantitatively.
For each fixed likelihood entropy bound, ONE smooth bounded source is
enough to separate the entire equivalence class from scalar identities.
No approximation of chi under the scalar law is required: scalar tagged
overlap gives a uniform lower bound for every soft classifier.

## ENS1. Baseline, scalar overlap, and smooth mismatch sources

Let P be a tagged kinetic path law on [0,T] with initial law mu, with
both tag masses positive, and suppose

    I=chi(t,X_t) for dt times P-almost every point.      (ENS1)

Let S be the scalar kinetic law with multiplier m>0 and the SAME initial
joint law mu. Fix a smooth function eta>=0 supported in an interior
time band, not identically zero, and put L=integral_0^T eta(t)dt. For
convenience take 0<=eta<=1. The scalar tagged spatial marginals have
strictly positive densities h_0(t,x),h_1(t,x) at every t>0. Indeed their
position noise is isotropic stable with scale t^(1+1/sigma), whose
Gaussian-subordination density is strictly positive; convolution with
each nonzero initial tagged phase measure preserves strict positivity.
Consequently

    kappa=integral eta(t) min(h_0(t,x),h_1(t,x))dt dx>0. (ENS2)

For the inherited family of initial laws, kappa has a uniform positive
lower bound on a fixed interior band: the uniform initial moment and
positive tag masses place a fixed amount of each tag in one compact;
the scalar density has a positive minimum when that compact, a fixed
observation ball, and the fixed time band are prescribed.

Choose g_j smooth, compact in (t,x), with 0<=g_j<=eta and

    E_P integral |g_j(t,X_t)-eta(t)chi(t,X_t)|dt--->0.  (ENS3)

Such functions exist for the finite Radon occupation measure: approximate
chi in L1 by continuous [0,1]-valued functions on large compacts,
approximate those uniformly by smooth bounded functions, then multiply
by eta and a spatial cutoff. Alternatively use ULC's constructive common
approximants when uniformity over a fixed-cost class is wanted.

Define the smooth tagged mismatch source

    d_j(t,x,i)=(1-i)g_j(t,x)+i[eta(t)-g_j(t,x)],
    A_j(path)=integral_0^T d_j(t,X_t,I)dt.

Then 0<=A_j<=L, and ENS1--3 give

    a_j=E_P A_j--->0.                                (ENS4)

The scalar source mean has the lower bound

    b_j=E_S A_j
       =integral[g_j h_0+(eta-g_j)h_1]dt dx
       >=integral eta min(h_0,h_1)dt dx=kappa,          (ENS5)

uniformly in j. The inequality uses only 0<=g_j<=eta.

## ENS2. One bounded smooth scalar residual

Let phi_j^i be the scalar backward potential of d_j(.,.,i), as in BSP.
It has terminal zero, A_m phi_j^i=-d_j, and ||phi_j^i||<=L. Define

    F_j=A_j-phi_j^I(0,X0,V0).                         (ENS6)

This is a smooth-test scalar residual with |F_j|<=L. For EVERY law Q
with the same initial tagged distribution mu,

    E_Q F_j=E_Q A_j-b_j.                              (ENS7)

The second term is independent of Q. In particular E_S F_j=0, while
the baseline expectation tends to a number at most -kappa. These are
backward-source probes with uniformly bounded payoff, independent of
their derivative complexity.

## ENS3. A necessary entropy lower bound for approximate scalarization

Suppose Q has the same initial law and

    |E_Q F_j|<=epsilon<kappa.                         (ENS8)

Then E_Q A_j>=b_j-epsilon>=kappa-epsilon. If 0<a_j<L,
the entropy variational inequality and the convex chord bound give,
for theta>0,

    H(Q|P)>=theta E_Q A_j-log E_P exp(theta A_j),
    E_P exp(theta A_j)<=1+(exp(theta L)-1)a_j/L.

Choose theta=L^(-1)log(L/a_j). The last expression is at most two,
and therefore

    H(Q|P)>=[(b_j-epsilon)/L] log(L/a_j)-log 2
            >=[(kappa-epsilon)/L] log(L/a_j)-log 2.    (ENS9)

If a_j=0, then A_j=0 P-almost surely; no Q absolutely continuous with
respect to P can satisfy ENS8. Its required entropy is infinite.

Thus approximate scalarization of this sequence of ONE-dimensional
bounded-source probes requires entropy tending to infinity. This does
not rely on the law Q having a generator or any profile decomposition.

Equivalently, for every fixed H_0<infinity, all Q with H(Q|P)<=H_0
and the same initial law obey

    E_Q F_j <= L(H_0+log 2)/log(L/a_j)-b_j.            (ENS10)

For one sufficiently large but fixed j, the right side is at most
-kappa/2. That single smooth source separates the ENTIRE fixed-entropy
class from its scalar identity. The argument is uniform over Q; it
does not select j separately after selecting Q.

## ENS4. Stronger bounds when likelihood moments or barriers are given

If Z=dQ/dP lies in Lp(P), p>1, Holder and 0<=A_j<=L give

    E_Q A_j <= ||Z||_p L^(1/p) a_j^(1-1/p).

Under ENS8 this forces

    ||Z||_p >= (b_j-epsilon)/[L^(1/p)a_j^(1-1/p)].     (ENS11)

If instead Z<=B almost surely, the elementary bound is sharper:

    B >= (b_j-epsilon)/a_j.                           (ENS12)

These are lower bounds on density norms/barriers. They are not lower
bounds on GCV's actual enriched cost: that cost and a density upper
bound are different quantities. FPS transfers cost using a barrier,
but that transfer inequality cannot be inverted to infer a cost lower
bound from ENS12.

## ENS5. Compactifying the source probes before applying FPS

FPS is stated for compact PHASE probes; the potentials phi_j^i need
not be phase compact. The following cutoff repairs that distinction
with error uniform in the source complexity. Choose a smooth phase
cutoff zeta in [0,1], equal to one on a unit ball, and put

    zeta_R(t,x,v)=zeta((x-tv)/R,v/R),
    psi_(j,R)^i=zeta_R phi_j^i.

Then (partial_t+v.grad_x)zeta_R=0 exactly. Its velocity increments
satisfy uniform bounds from derivatives of size C_T/R and C_T/R^2.
Stable scaling gives

    ||L_m zeta_R||<=C_T R^(-sigma),
    sup_(t,x,v) integral |Delta_w zeta_R|^2 nu(dw)
                                                   <=C_T R^(-sigma).

The product identity is

    A_m(zeta_R phi_j^i)
       =-zeta_R d_j^i+phi_j^i L_m zeta_R
                        +m integral Delta_w zeta_R Delta_w phi_j^i nu(dw).

BSP's uniform FIRST-increment square energy and Cauchy--Schwarz bound
the cross term by C_T R^(-sigma/2), independently of j. Thus the
compact probes have uniformly bounded supremum and scalar kinetic
generator; their residual normalization need not grow with source
derivative complexity. Each fixed j,R still has all smoothness required
by FPS; no uniform derivative bound is asserted.

Let F_(j,R) be the sum of the two tagged residuals of psi_(j,R)^i.
The terminal terms vanish. Initial cutoff error and the occupation
error from (1-zeta_R)d_j are bounded using the common initial moment
and every actual structural law's own maximal beta moment. Hence

    sup_Q E_Q |F_(j,R)-F_j|
             <=C_T[R^(-beta)+R^(-sigma/2)]--->0,       (ENS13)

uniformly in j. Here Q ranges over the actual structural family under
consideration with the common initial moment bound. The quantity
|X_t-tV_t| is bounded by |X_t|+T|V_t|, so the stated phase moment pays
the kinetic cutoff as well as an ordinary phase cutoff.

Fix epsilon<kappa/2 and choose one sufficiently large R, independent
of j, so ENS13 is at most epsilon. Apply FPS to the fixed pair of
compact tagged probes psi_(j,R)^i. Its actual scalarizing law has
zero F_(j,R) expectation and therefore |E F_j|<=epsilon. Along its
baseline-convergent subsequence the same bound passes, because F_j
is bounded and continuous on kinetic paths: d_j is smooth and its
initial potential is continuous. If its limiting density barrier
relative to P is B_j, ENS12 gives

    B_j>=(b_j-epsilon)/a_j>=(kappa-epsilon)/a_j.        (ENS14)

Thus no family-independent likelihood barrier is possible along this
label-approximating source sequence. ENS9 likewise excludes a
family-independent entropy bound even for this fixed-error approximate
scalarization. No direct application of FPS to a noncompact phase
potential is being used.

## ENS6. Full-mark variations and the fixed-cost class

FME's full-mark variations of a fixed baseline have uniform two-sided
Lp bounds and entropy, even for source choices depending on alpha.
Their weak limits remain in one fixed-entropy class relative to the
baseline limit. ENS10 therefore provides a single smooth source whose
scalar residual is strictly negative for all those limit laws. This
explains precisely why their uniform square energy and likelihood
integrability do not by themselves force a scalar identity.

For a fixed GCV cost class, ULC gives ENS3 uniformly over all its limit
laws. ENS5 then directly supplies a uniform negative residual for one
smooth source, without using entropy. This is consistent with the
finite-probe theorem because FPS's constant depends on the chosen
source. It does not bound that dependency or close the growing-family
loop.

## ENS7. Remaining mathematical interface

The new estimates quantify a necessary cost of changing support-relevant
expectations. They do not show that the hypothetical readable baseline
exists independently of the unresolved target assumptions, nor that
the exact target is false. A complete contradiction could still come
from a stronger structural argument that constructs scalar identities
while preserving one fixed readable class. The present local
finite-energy perturbations do not supply that construction, and their
response formula retains FME13's uncontrolled signed covariance.

Sources within the repository: CBF,
`geometry_common_baseline_finite_probe_obstruction.md`; ULC,
`geometry_universal_label_and_fixed_cost_approximation.md`; BSP,
`geometry_bounded_source_scalar_potential_limits.md`; FME,
`geometry_full_mark_entropy_variations.md`; FPS,
`geometry_finite_probe_scalarization_from_annular_stability.md`.
