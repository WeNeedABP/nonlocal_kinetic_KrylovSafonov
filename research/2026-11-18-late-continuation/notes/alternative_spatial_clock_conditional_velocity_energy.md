# Spatial-clock conditional velocity dispersion and time-erased phase energy

Date: 18 November 2026 UTC. Author: `/root/alternative`.
Identifier: **SCV31**, version 3.
Status: proposed complete auxiliary theorem; independent audit requested.
No joint physical-time--position density or unrestricted target conclusion
is asserted. Version 2 made the harmless choice kappa<1 explicit and
derived the final vector-ball extension from the already cited scalar
barrier. Version 3 changes the identifier to SCV31 because SCE31 already
names the distinct source-weighted coefficient-energy note in this window.
The equation labels SCE1--SCE13 below are retained to keep the existing
audit references exact. Versions 1 and 2 remain unchanged in versions/.

This note combines the inherited actual refresh clock with the inherited
nondegenerate terminal barrier **after a monotone spatial time change**.
Its addition is a uniform tube estimate for every Borel graph over the
time-erased scalar position, and the resulting conditional velocity energy.
In particular it supplies phase energy strictly above dimension one at
every stable order, including the subcritical and critical orders. It is
an averaged-law statement, not a pathwise phase-energy statement.

Exact antecedents read at this use point:

- OST, `research/2026-11-08-endpoint-communication/notes/oscillation_partition_time_erased_spatial_density.md`,
  blob `c5797a8b33d7d6c8c57eddc1f406e256dc3e7277`: actual refresh count
  and bounded time-erased spatial density on a speed band.
- BCP30, `research/2026-11-18-afternoon-continuation/notes/scalar_all_order_broad_cohort_potential.md`,
  blob `bbb9892c9fa91b8730486da840ca9c2b5a4d92d5`: the conditional
  nondegenerate terminal small-ball estimate with mark factor one.
- ICG, `research/2026-10-28-window/label_rigidity_inverse_clock_graph.md`,
  blob `e9e7fd65d0bb522df7d6fc00ca3fd20c3872ddc0`, Sections 3--5:
  the stopped spatial clock, actual overshoot, independent extension,
  and the exact obstruction created by physical-time dependence.
- SPE, `research/2026-10-28-continuation/source_supercritical_phase_energy.md`,
  blob `949229a264af502508ae6230ff7a87a02d079adf`: the earlier uniform
  phase Frostman estimate for sigma>1.
- PCD, `research/2026-10-28-continuation/source_subcritical_phase_length_diffuseness.md`,
  blob `f157ce11569001a447f7e5e9c424b201f3cdbd78`: the earlier
  sigma-finite-H^1 diffuseness theorem for sigma<1.

ICG already excludes the exact graph v=b(x), as the zero temporal-modulus
case of its stronger regular-physical-time theorem. The quantitative
**uniform tube estimate**, conditional energy, and all-order phase-energy
consequence below are the additional assertions. Neither the spatial
time change nor qualitative exclusion of such graphs is claimed as new.

## 1. Setting and quantitative statement

For clarity first take d=1. Let (X,V) be an actual conservative kinetic
law on [0,H], with X'=V, finite cadlag velocity, no continuous velocity
martingale part, zero symmetric-cutoff drift, and full predictable even
jump density

    lambda |w|^(-1-sigma) <= K_t(w) <= Lambda |w|^(-1-sigma),
    K_t(w)=K_t(-w),                 0<sigma<2.

No Markov property, entrance moment, phase density, or coefficient
regularity is assumed. Fix a positive speed band [m,M], 0<m<M<infinity.
There are kappa in (0,sigma) and C<infinity, depending only on this band,
H, sigma, lambda and Lambda, such that for every finite Borel b:R->R,
every deterministic J=[a,a+h] subset [0,H], and 0<epsilon<=1,

    E integral_J 1_{m<=V_t<=M}
           1_{|V_t-b(X_t)|<=epsilon}dt
      <= C (1+h) epsilon^kappa h^(1-kappa/sigma).       (SCE1)

The factor 1+h can be incorporated in C_H. Its display records the
short-interval dependence. The same statement holds on a negative speed
band after reflecting (X,V). Every additional measurable path weight
between zero and one is permitted by domination of this positive bound;
no conditional original-generator assertion is made for that weight.

Define the positive-band time-erased phase occupation

    mu(B)=E integral_0^H 1_{m<=V_t<=M}1_B(X_t,V_t)dt.

Its spatial marginal is A(x)dx with a uniformly bounded density. Write

    mu(dx,dv)=A(x) dx pi_x(dv),                         (SCE2)

where pi_x is a probability when A(x)>0. For every 0<gamma<kappa,

    integral A(x) I_gamma(pi_x) dx < infinity.          (SCE3)

Moreover, for every 0<s<1+kappa,

                         I_s(mu)<infinity.             (SCE4)

Here I_s is ordinary Euclidean Riesz energy, and the constants in SCE3--4
are uniform over all admitted original laws. In SCE4 a harmless total-mass
term pays distances larger than one. In particular s can be chosen >1
at **every** sigma in (0,2).

## 2. The inherited finite refresh count

Put eta=min(1,m/8). Begin an OST refresh partition at the deterministic
time a and terminate it at a+h. Decompose velocity increments into the
compensated martingale of marks |w|<=eta/8 and all larger marks. End each
block at the next larger mark or a small-martingale displacement eta/2.
Keep its actual post-mark velocity when starting the next block.

If S_k,D_k are the consecutive block endpoints, then before D_k

    |V_t-V_(S_k)|<=eta,
    E N <= 1+C h eta^(-sigma).                         (SCE5)

The small-mark optional quadratic-variation packing and larger-mark
compensator prove SCE5; see OST4--6 or SOP31 Section 3. The count includes
the entire inner activity, not only accepted annular marks.

If the block ever has V_t in [m,M], its starting velocity belongs to

    A_k={m-eta<=V_(S_k)<=M+eta} in F_(S_k).

On A_k its entire live interval lies within

    c<=V_t<=C_0,
    c=m-2eta>0,             C_0=M+2eta.                 (SCE6)

Thus only these past-selected blocks need be counted. Their scalar
positions are strictly increasing. This also proves the inherited
band-density bound: each such path segment pushes dt to a density
bounded by 1/c on its exact spatial image. Summing and averaging gives

    ||A_J||_infinity <= c^(-1) E N
                         <= C(1+h eta^(-sigma)).       (SCE7)

Restricting the segment to times with velocity in [m,M] only lowers its
positive occupation measure. No regularity of that restricted time set
is needed for SCE7.

## 3. Conditional terminal dispersion in spatial time

Condition at S_k on A_k. On its true live interval define

    y=X_t-X_(S_k),       t=T_k(y),
    Z_y=V_(T_k(y)),      ell_k=X_(D_k)-X_(S_k).

The clock is continuous, strictly increasing, and its inverse consists
of physical stopping times. It has derivative dT_k/dy=1/Z_y before ell_k.
At ell_k retain the actual velocity receiver V_(D_k), including a possible
exit jump. Append an independent constant-row symmetric stable velocity
process after that receiver, without an additional jump at gluing.
Call the extended process bar Z, on the deterministic spatial horizon
[0,C_0 h]. The gluing instant ell_k is a stopping time in the new
filtration. The actual inverse-clock compensator substitution gives,
before gluing,

    new jump density = K_(T_k(y))(w)/Z_(y-).             (SCE8)

This is still increment even, with deterministic lower bound lambda/C_0
and upper bound Lambda/c. No velocity coordinate transformation is made,
so no asymmetric cutoff drift is introduced. The appended row is chosen
within these enlarged bounds. The extended process therefore satisfies
the same nondegenerate predictable-law barrier uniformly, regardless of
the original future dependence of K or the true exit mechanism.

For each deterministic y>0, the scalar target

                         b(X_(S_k)+y)

is F_(S_k)-measurable. BCP30 with mark factor one, or its direct velocity
version SOP7, consequently gives some kappa_0>0 such that

    P(|bar Z_y-b(X_(S_k)+y)|<=epsilon | F_(S_k))
       <= C min(1,epsilon^kappa_0 y^(-kappa_0/sigma)).   (SCE9)

Choose 0<kappa<min(kappa_0,sigma,1), once for this fixed band. Decreasing
the exponent and integrating the positive bound yields

    E[ integral_0^(ell_k)
          1_{|Z_y-b(X_(S_k)+y)|<=epsilon}dy
          | F_(S_k)]
       <= C epsilon^kappa h^(1-kappa/sigma).            (SCE10)

Indeed ell_k<=C_0h; drop the live indicator only after comparing with
the extended law at the same deterministic y. The integral of
min(1,epsilon^kappa y^(-kappa/sigma)) on [0,C_0h] has the stated bound.
This estimate also holds when h<epsilon^sigma because its right side
then dominates the interval length, up to the fixed C_0 constants.

Convert dy back to dt using dt<=dy/c, multiply by the past event A_k,
take expectations, and sum using SCE5. The result is SCE1. There is
no conditioning on a successful future quiet event. The independent
extension is used only to bound the original live contribution; no
claim about the original path after D_k is needed.

## 4. Measurable selection and conditional energy

For r>0 set

    Q_r(x)=sup_c pi_x([c-r,c+r]).                         (SCE11)

We may use a countable supremum over rational centers and enlarge r by
a factor two. The resulting function is measurable. At every x choose
the first rational center attaining at least half that supremum; this
is a Borel selector. Apply SCE1 with that selector and h=H. Enlarging
the tube radius by the fixed factor and then taking a supremum gives

    integral A(x) Q_r(x) dx <= C r^kappa,
                                  0<r<=1.              (SCE12)

One may instead use successively finer countable grids and monotone
convergence. Either argument only selects a deterministic Borel function
from the already defined occupation; no path conditioning is involved.

For every probability pi,

    I_gamma(pi)
      =gamma integral_0^infinity r^(-gamma-1)
                   integral pi([v-r,v+r]) pi(dv) dr.

The inner integral is bounded by Q_r. Integrating against A dx and
using SCE12 on (0,1), and the total occupation mass on (1,infinity),
proves SCE3 whenever gamma<kappa. Thus pi_x has positive-dimensional
velocity dispersion for A(x)dx-almost every time-erased position.

## 5. Full averaged phase energy above dimension one

Let

    P(r)=(mu tensor mu){ |x-x'|<=r, |v-v'|<=r }.

Using the disintegration SCE2 and then bounding the receiving velocity
ball by Q_r(x') gives

    P(r)
      <= integral A(x')Q_r(x')
                   [integral_(|x-x'|<=r) A(x)dx] dx'
      <= 2r ||A||_infinity integral A(x')Q_r(x')dx'
      <= C r^(1+kappa),                 0<r<=1.         (SCE13)

Euclidean distance at most r implies both coordinate inequalities in
SCE13. The layer-cake energy formula now gives

    I_s(mu) <= C_s integral_0^1 r^(kappa-s)dr
                                      +mu(R^2)^2 < infinity

for s<1+kappa. This proves SCE4 without a pointwise uniform Frostman
bound on every phase ball. The distinction matters: SCE12 is an averaged
conditional concentration bound, whereas SPE supplied a pointwise ball
bound in its supercritical range.

Countably many positive and negative bands cover the occupation outside
V=0. The latter has zero occupation by the original nondegenerate velocity
barrier. Hence the complete time-erased phase occupation is carried by
countably many restrictions with finite Riesz energy of some order >1.
The positive exponent may depend on the band. It follows in particular
that it annihilates every Borel set of Hausdorff dimension at most one.

This does not imply the same assertion for almost every single realized
phase-path occupation. For sigma<1 each realized path has a rectifiable
completion, as PCD explains, so its phase-path measure can be carried by
a set of dimension one. SCE concerns averaging over the original law.

## 6. Projection extension and physical-time limitation

In arbitrary dimension fix one unit spatial direction e. The same proof
applies to (e dot X,e dot V), since the projected velocity has a predictable
even stable-comparable scalar row. Thus SCE1--4 hold for this scalar
phase projection. Alternatively retain the full V in the spatial clock
y=e dot(X-X_start). On a band m<=e dot V<=M the vector row is K/|e dot V|.
Project that velocity onto any fixed unit direction and apply the same
scalar barrier: a vector ball |V-b(e dot X)|<=epsilon is contained in
the scalar slab with the projected center. This proves the Borel
vector-graph tube estimate using the stated scalar input alone.
Disintegration with vector-ball concentration and the same pair estimate
then gives the energy conclusion for (e dot X,V). Only a scalar spatial
coordinate is retained in that assertion.

The proof does **not** cover a general target b(t,x). In the spatial clock
its value is b(T_k(y),X_start+y). The current physical clock T_k(y) is
not F_(S_k)-measurable. Replacing this target by a deterministic one in
SCE9 would therefore be false bookkeeping. ICG handles a specified
critical temporal modulus by a different transformed kinetic escape
argument; the present proof does not improve that regular-time class.

In particular SCE does not eliminate the monokinetic conditional graph
of a singular joint physical-time--position component. Erasing time
mixes potentially different graph values at the same x. The transfer
from these genuine conditional velocity energies to ordinary joint
spacetime uniform integrability remains unproved.
