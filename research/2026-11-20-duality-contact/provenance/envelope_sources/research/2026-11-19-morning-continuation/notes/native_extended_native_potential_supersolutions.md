# Simultaneous extended native potentials and the original off-contact equation

Date: 2026-11-19 UTC. Author: `/root/native_law`.
Identifier: **EPI32**, version 1.
Status: auxiliary compactness and viscosity-limit reduction; independent
audit requested. The finite-domain propagation theorem in Section 7 is
OPEN. This note does not prove the unrestricted target.

The point of this reduction is to retain the equation at every original
sender. Contact-only zero-work statements do not do this: the exact
PZG31 calibration has zero receiving gaps and bounded normalized contact
work, but its original off-contact material source diverges. The limit
below retains precisely the information that excludes that calibration.

## 1. Native classical diagonal and conventions

Use the exact original fields of ZBU32,
`native_zero_birth_union_source_budget.md`, blob
`13364903477669cc33c67f721b252a011b191c57`, with its audit
`8cdb95cbcb92dc3cb72bc585b2434829d8358900`. Write the original
source variables as `(t,y,v)` and the compatible envelope centers as
`(t,x,c)`. The common reflection and time convention are those of ZBU:

    T = partial_t + v.grad_y,
    nu(dw) = |w|^(-d-sigma) dw,
    L_k h = (1/2) int k(w) delta_w^2 h nu(dw),
    0 < sigma < 2,       lambda <= k(w)=k(-w) <= Lambda.

For alpha_n decreasing to zero, choose a sufficiently late classical
index j_n at each alpha_n. Put

    h_(i,n) = [i+(1-2i)W_(j_n)+G_(i,alpha_n)+E_(j_n)]/alpha_n,
                 i=0,1.                                  (EPI1)

Choose the diagonal so that delta_(j_n)/alpha_n tends to zero and the
normalized classical and cutoff source errors tend to zero. The
original source boxes and their strict future buffers exhaust the
fixed limiting strip and every fixed phase compact. The all-contact
geometry is the one proved in ZBU Section 3: at each fixed alpha take
j sufficiently large BEFORE imposing any finite list of compatible
metric/compact requirements. A countable list of those requirements
can be met by the diagonal. No uniform original derivative bound is
asserted as n varies.

These are globally nonnegative classical functions, with their complete
original receiving tails. On every fixed source compact, for all large n,

    |T h_(i,n)+L_(k_n) h_(i,n)| <= A_*                 (EPI2)

for one structural finite A_*. ZBU7 states the upper half; the lower
half follows from the SAME ZBU5 absolute residual, ZBU4 absolute
barrier derivative/curvature bounds, and the absolute cutoff-generator
bound. No new equation is assigned outside the original source boxes.

The exact anchor competitor gives h_(i,n)(0,z_(i,n)) tending to zero,
with the two anchors in a fixed compact. Pass to a subsequence so their
positions converge. The original sharp same-time modulus and the raw
barrier implication remain

    |U_alpha(t,z)-U_alpha(t,z')| <= d_0(z,z')^alpha,
    h_(i,n)(t,z)<=H
       => i+(1-2i)W_(j_n)(t,z) <= alpha_n(H+c_0),      (EPI3)

where d_0 is ZBU's EXACT eighth-power kinetic metric. The classical
comparison error in the first inequality is 2 delta_(j_n). The
barriers G_i are allowed to be negative; their lower bound is the
one already included in c_0. Nonnegativity is asserted for h_i itself.

Define the scalar extremal integrand

    F(a)=lambda a_+ - Lambda a_-,
    P^- h = (1/2) int F(delta_w^2 h) nu(dw).           (EPI4)

It is increasing in a. Equation EPI2 implies T h_(i,n)+P^-h_(i,n)<=A_*.
With the generator sign used here this inequality is tested from BELOW.
Calling it a supersolution below always means this precise convention.

## 2. A simultaneous spacetime Gamma subsequence

There is a single subsequence along which BOTH h_(0,n) and h_(1,n)
Gamma-converge on the limiting open spacetime strip to nonnegative
lower semicontinuous functions

                  H_i : (t,y,v) -> [0,infinity].      (EPI5)

This elementary compactness needs neither a density theorem nor the
envelope estimates. Here is the construction. Take a countable basis
of relatively compact open balls. For every basis ball B and both
colors, diagonalize the numbers inf_B h_(i,n) in the compact extended
interval [0,infinity]. Write their limits a_(i,B), and set

    H_i(z)=sup_(B containing z) a_(i,B).              (EPI6)

Balls can be taken arbitrarily small. The resulting function is lower
semicontinuous. If z_n tends to z, eventually z_n belongs to each fixed
neighborhood B of z; therefore

                 H_i(z) <= liminf_n h_(i,n)(z_n).     (EPI7)

Conversely, for H_i(z)<infinity choose shrinking basis neighborhoods
and approximate minimizers of h_(i,n) in them. A slow diagonal in their
radii gives z_n tending to z with

                    h_(i,n)(z_n) -> H_i(z).          (EPI8)

The same subsequence n is used for every recovery construction and for
both colors. The individual recovery points may differ. At H_i=infinity
the Gamma upper inequality is vacuous. This is full spacetime Gamma
convergence, not two unrelated phasewise liminf subsequences.

At a limiting own anchor, nonnegativity and EPI7 give H_i=0 if the birth
slice is included with its one-sided topology. The PDE argument below
is made only at interior times.

## 3. The original off-contact equation survives, with full outer tails

Fix an interior point z_*=(t_*,y_*,v_*) with H_i(z_*) finite. Suppose a
smooth phi touches H_i from below in a neighborhood of z_*. A standard
strictification and an additive constant reduce to a strict local
minimum of H_i-phi, with equality at z_*.

For completeness, this touching passage uses the Gamma recovery EPI8,
not pointwise convergence. Minimize h_(i,n)-phi on a small closed
spacetime ball. Compactness, EPI7 and strictness keep its minimizers
z_n in the interior, force z_n to z_*, and give h_(i,n)(z_n) to H_i(z_*).
At z_n the classical first derivatives equal those of phi. Adding the
constant h_(i,n)(z_n)-phi(z_n) to phi gives the literal touching test.

Take r>0 small enough that all physical velocity translates |w|<r of
the touching points remain in the testing neighborhood. There
delta_w^2 h_(i,n)>=delta_w^2 phi. Monotonicity of F and EPI2 imply

    T phi(z_n)
     +(1/2) int_(|w|<r) F(delta_w^2 phi(z_n)) nu(dw)
     +(1/2) int_(|w|>=r) F(delta_w^2 h_(i,n)(z_n)) nu(dw)
        <= A_*.                                      (EPI9)

No outer receiver has been replaced by a test function. For the outer
integral, nonnegativity gives

    delta_w^2 h_(i,n)(z_n) >= -2 h_(i,n)(z_n).

The right side is uniformly bounded, and nu(|w|>=r) is finite.
For each fixed w, EPI7 applies separately at the two moving original
receivers z_n+(0,0,+w) and z_n+(0,0,-w). Hence the outer integrands
have the required liminf bound. Apply Fatou after adding a fixed
integrable lower bound. The small test integral converges by its
quadratic bound and sigma<2. We obtain

    T phi(z_*)
     +(1/2) int_(|w|<r) F(delta_w^2 phi(z_*)) nu(dw)
     +(1/2) int_(|w|>=r) F(delta_w^2 H_i(z_*)) nu(dw)
        <= A_*.                                      (EPI10)

Here the outer second difference is an extended nonnegative sum minus
the finite number 2H_i(z_*), so it never has the indeterminate form
infinity-infinity. The negative outer part is integrable. EPI10 in
particular asserts finiteness of its positive outer part. No dominated
convergence assumption on the positive tails was used.

Thus H_i is an extended-valued lower-test supersolution of the ORIGINAL
extremal equation at every finite point. Nothing is imposed at points
where H_i=infinity. Adding A_*(T-t) on a finite strip ending at T turns
EPI10 into a zero-source inequality, preserves nonnegativity and leaves
the finite domain unchanged; this is only a convenient equivalent
normalization, not a removal of a source from an earlier path ledger.

## 4. Both finite domains are nonempty at every interior time

This conclusion uses the all-order LRS32 theorem, not only the abstract
Gamma construction. Use the separate compatible envelopes

    U_(i,n)(t,x,c)=inf_(y,v)[h_(i,n)(t,y,v)+Q_t(x,c;y,v)]

for ONE fixed positive quadratic metric and one fixed horizon. LRS32,
`receiving_constant_lower_row_contact_source.md`, blob
`83d0d9c242c1f88cb2d42d2ff8632b2f689086c8`, and its independent audit
`a65c0c3c9d87df9fcb88f97407fb570c4ab1df9a`, give the actual additive
q_0=lambda/2 stable center law, full original receivers, honest exits,
and

    E U_(i,n)(t wedge tau_n,Z_(t wedge tau_n))
       <= 2(b_(i,n)+A_* t)+(2 K_Q t)^(2/sigma),       (EPI11)

where b_(i,n) tends to zero at the own anchor. All constants are finite
at the fixed metric. The growing original source exits tend to infinity
in probability under this known additive law; a fixed compact center
event at any prescribed t has probability bounded below.

At each fixed t>0, the nonnegative bound EPI11 therefore supplies a
center in a fixed compact with U_(i,n)<=C_t, for all large n. Its true
contact satisfies h_(i,n)<=C_t and Q_t<=C_t, so those original contacts
also lie in a fixed compact. Take a convergent subsequence of contacts.
EPI7 gives a finite point of H_i at THAT SAME prescribed t. The limit
H_i was already fixed; this extraction does not replace its common
Gamma subsequence. Consequently both finite domains meet every interior
time slice. This does not identify their spatial projections.

## 5. The two finite domains are disjoint

We use OTM32 rather than assume any new modulus of the original h_i.
The complete source `root_constant_row_one_sided_time_modulus.md`, blob
`d344d0ff20abe2b745d6ee49c3345c8176064325`, and its review
`receiving_audit_one_sided_envelope_time_modulus.md`, blob
`31af253520e51e6eb36cfee5cde95a3d93972736`, were read. At bounded entrance
height and each fixed metric they give a uniform upper future modulus
for the compatible envelope, with exponent 1/(1+sigma). All literal
source exits and original tails are retained before the small-noise
event is used.

Suppose H_0(z_*) and H_1(z_*) are both finite at one interior spacetime
point. By EPI8 there are simultaneous recoveries along the SAME n,
with times t_(i,n) and phases z_(i,n) tending to z_* and heights at most
H_i(z_*)+o(1). Fix a number H exceeding both finite heights by one.
Choose L>2H+2c_0+10. Then choose b large and delta small, ONCE, so
the metric Q focused at the limiting time t_* has the following
property: any two contacts of height and penalty at most H+1 at one
center and at times tending to t_* have d_0-distance <=exp(-L).
This is exactly ZBU14; the terms containing |t-t_*| vanish.

At each recovery, the zero-penalty competitor bounds the corresponding
envelope. OTM moves both envelopes to

                   t_n=max(t_(0,n),t_(1,n)),

with vanishing height increments. The exact square-root metric
Lipschitz bound aligns their nearby centers, with another vanishing
increment. Since the metric was fixed first, its possibly large
constants cause no problem. Thus at one common center and time the
two separate envelopes are at most H+o(1).

Their actual original contacts now satisfy EPI3. The raw profile
difference is at least 1-2alpha_n(H+c_0+o(1)), while the original
same-time sharp modulus bounds it by exp(-alpha_n L)+2delta_(j_n).
Consequently

    1 <= exp(-alpha_n L)+2alpha_n(H+c_0+o(1))
                          +2delta_(j_n).             (EPI12)

Divide by alpha_n, use delta_(j_n)/alpha_n ->0, and send n to infinity.
The result L<=2H+2c_0 contradicts the fixed choice. Therefore

               {H_0<infinity} intersect {H_1<infinity}
                             is empty.              (EPI13)

This proof permits asynchronous recovery times and uses no spacetime
modulus of the original profiles. It requires the simultaneous Gamma
subsequence; combining two unrelated liminf subsequences would not
justify EPI12.

## 6. A concrete original-velocity finiteness consequence

At any finite LOWER-TEST point z_* of H_i, equation EPI10 forces

    int_(|w|>=r) [H_i(t_*,y_*,v_*+w)
                        +H_i(t_*,y_*,v_*-w)] nu(dw) < infinity
                       for every small r>0.         (EPI14)

Indeed the test part and T phi are finite, the negative outer part is
bounded by 2Lambda H_i(z_*)nu(|w|>=r), and lambda>0 multiplies the
positive part. The elementary identity
sum of receiver values = delta_w^2 H_i+2H_i(z_*) then proves EPI14.
Taking a countable sequence r down to zero gives

        H_i(t_*,y_*,v)<infinity for Lebesgue-a.e. v.   (EPI15)

This is a full original receiving-fiber statement, not a property of
center values or of a smoothed posterior. In particular there cannot
be finite lower-test points of BOTH colors over the same pair (t,y):
their two finite velocity fibers would each have full Lebesgue measure
and would intersect, contradicting EPI13.

Every finite point can be approximated by finite quadratic lower-test
points in full spacetime: minimize H_i(z)+m|z-z_0|^2 on a small compact
ball and let m grow. The minimizing values remain bounded by H_i(z_0),
the minimizers tend to z_0, and the associated paraboloid is a lower
test there. This observation is useful but DOES NOT say EPI15 holds
at the original projected pair (t_0,y_0), because the approximating
times and positions may move. No such upgrade is made here.

The PZG31 infinite-well limit fails EPI10 explicitly. At a finite well
it is zero for every velocity and infinity away from the spatial well
set. An arbitrary spatial affine function is then a local lower test
at that well. Its vertical generator vanishes; choosing its spatial
gradient to make v.grad phi arbitrarily positive contradicts the
finite source bound whenever v is nonzero. This identifies the exact
off-contact information absent from PZG's zero-gap contact ledger.

## 7. Exact remaining finiteness-propagation obligation

The new reduced problem is the following.

> Can two nonnegative lower semicontinuous extended-valued functions
> H_0,H_1 on a common interior kinetic strip satisfy the full-tail
> lower-test inequality EPI10, have a finite point on every time slice,
> and nevertheless have disjoint finite domains? The two functions
> here also arise as the simultaneous native Gamma limits in Sections
> 1--5; this extra provenance may be used, but must be stated.

A negative answer, with the stated strip/source geometry, would close
this native segregation reduction. It has NOT been proved here.
The immediately executable local version is to propagate the projected
finite lower-test fibers from EPI15 under transport until the two
colors share one projected pair (t,y). At such a pair EPI15 supplies
the common finite original phase without any phase-density assertion.

Several shortcuts are insufficient:

- The finite domain of a lower semicontinuous extended function is only
  an F_sigma set. It need not be open. Dense domains or topological
  reachability alone do not make the two finite domains intersect.
- A support theorem for a process only gives positive mass to open
  sets. It does not imply positive mass for an arbitrary competing
  finite domain, nor uniform absolute continuity of the contact image.
- EPI15 is proved at lower-test points. Merely approximating a finite
  point by such points does not preserve its exact (t,y) fiber.
- Infinite values on thin or polar sets can occur for nonnegative
  supercaloric-type functions. Demanding finiteness everywhere would
  be an unnecessarily strong and potentially false intermediate claim.
- LRS's constant center law does not make its selected ORIGINAL contact
  image absolutely continuous uniformly in the native index. PZG and
  the Maxwell/contact-image audits explain this distinction.

Thus the missing theorem is a genuine off-contact transport/positivity
statement, not another qualitative common-center support statement.

## 8. Optional fixed-metric envelope compactness, with its exact scope

LRS gives useful deterministic bounds on every one fixed-metric family
U_(i,n). They can be obtained without a general heat-kernel theorem.
Fix a compact target phase box K and a finite horizon T. Start the
known additive stable center law from a smooth compactly supported
full-phase density p_0, bounded below on a sufficiently large box.
The own-anchor competitor bounds the initial mean envelope by a
constant independent of n.

There is an event E of strictly positive probability on which
sup_(s<=T)|L_s|<=1. To see this directly, exclude all jumps larger
than a small rho (finite rate), and use Doob's L2 inequality for the
independent compensated smaller-jump martingale, whose expected
quadratic variation is C T rho^(2-sigma). Choose rho so its supremum
is at most one with probability at least one half. The symmetry means
no truncation drift is inserted.

Conditional on any such noise path, initial phase to time-t phase is
an affine kinetic shear of determinant one. For every t<=T and z in K,
its inverse initial point lies in the box where p_0 has its fixed
positive lower bound. All intervening paths lie in one larger compact
center box and hence avoid the honest growing source exit for large n.
Consequently the ALIVE additive center measure at each t has a
Lebesgue minorant c_K 1_K dz. This is proved by translation of the
chosen initial density, not by a claim about transition densities from
an atom, killed densities, or arbitrary rough-row laws.

Apply the LRS endpoint and nonnegative-cost bounds to this prior.
They give, uniformly in n,

    sup_(t<=T) int_K U_(i,n)(t,z) dz <= C_K,
    int_0^T int_K [A_(U_i,n)+ell_(i,n)] dz dt <= C_K,  (EPI16)

where ell is exactly the minimizing true-contact cost in LRS10.
The global square-root metric inequality then converts the first
bound into a local uniform height bound and a uniform spatial/velocity
Lipschitz bound on each smaller compact.

At almost every differentiability point the compatible envelope has
T_c U_(i,n)=T_v h_(i,n) at EVERY active contact. Select the contact
realizing ell. EPI2 and |L_k h|<=(Lambda/2)A_h give

    |T_c U_(i,n)| <= A_*+(4Lambda/lambda)ell_(i,n).    (EPI17)

Together with bounded c and the phase Lipschitz estimate, EPI16--17
bound the L1 norm of partial_t U_(i,n) locally. Translation estimates
therefore give strong local spacetime L1 compactness. After extraction,
the fixed-metric envelopes converge locally uniformly in phase for
almost every time; use the uniform phase Lipschitz bound and a rapidly
convergent L1 subsequence. A countable collection of fixed metrics may
be diagonalized along the same native sequence.

These constants depend on the chosen metric. They do not provide
uniform original-contact image integrability as the metric sharpens.
Nor does this paragraph silently identify every exceptional-time
envelope representative with the original H_i; that requires the
appropriate Gamma/time-alignment argument. The core reduction in
Sections 2--7 does not depend on such an identification.

## 9. Provenance and review scope

Load-bearing new-window inputs are ZBU32, LRS32 and OTM32 at the exact
blobs listed above, together with their matching audits. The complete
sources and audits were read. The inherited compatible identities are
the PJL/UGL identities already used and reviewed in those sources.

The following relevant method obstructions were also read in full:

- PZG31, `research/2026-11-18-late-continuation/notes/root_compatible_lift_zero_jump_gap_spatial_calibration.md`,
  blob `2fde948636011d1e5e03565c8c0de1b18649c45e`, audit
  `72ff14b126e0aa32143063d7c9a6037e2a78b97c`;
- STP31, `native_static_spatial_template_persistence_barrier.md` in that
  same window, blob `bf120c2290a0de5e68f48936a227471787497aa8`, audit
  `b36313161ae41056a74fe16d5d27572fe3bdfa02`;
- CML31, `communication_complementary_maxwell_contact_ledger_obstruction.md`
  in that window, blob `4d3f1b3d2852b2e2ba07cfad265f07edfae3f859`, audit
  `501f2ddf141ebe1765e15d5c29ccf86c0f177ff1`.

An additional exact provenance check was completed after writing the
first version. The older FLR source,
`research/2026-11-04-window/challenge_native_finite_locus_reduction.md`,
blob `9b1d427185a693d19b7930ff652bf8a839cddb37`, and its audit
`core_audit_native_finite_locus_reduction.md`, blob
`ad0ad58a21bcd480dfd2a9079dfb11c8afd143a4`, were then read in full.
FLR already proves synchronized common epigraph limits, finite-sublevel
separation, the original full-tail lower-test/Fatou passage, and the
almost-everywhere original receiving-fiber consequence. Its source
has the form C_H H and its synchronization uses the earlier NET
selected continuation. It already states essentially the same open
finite-height propagation gate.

Accordingly EPI32 reconstructs and refines that EXISTING reduction on
the current ZBU/LRS/OTM chain: the structural ADDITIVE source is
retained, LRS gives properness at every prescribed interior time, OTM
gives an independent fixed-metric recovery-time alignment, and Section
8 adds the stated deterministic envelope bounds. The off-contact
viscosity and finite-fiber mechanism itself is not first introduced
here. The final transport propagation remains the inherited explicit
mathematical obligation.
