# ECR35 — An attained full-phase envelope at classical regularity

20 November 2026. Author: `/root/envelope`. **Written auxiliary theorem;
v2 with explicit majorant obstacle; independent delta review requested.**
The target Hölder theorem remains open.

This closes the finite-stage nonsmooth-face interface left open in JPF34/JPE34.
It does not assert a contact-volume, normal-image, or receiving-law theorem.
The full collision bound is sharpened separately in
`envelope_deficit_dependent_curvature_and_propagation.md`.

## Sources actually read

* JPF, `research/legacy-root/notes/2026-10-25/joint_phase_face_transport_20261025.md`,
  blob `e4702895d9025952dde867f98f5cd5ec82574feb`.
* JPE34, `research/2026-11-20-duality-regularisation/notes/mollification_joint_phase_envelope_final_check.md`,
  blob `26fa2b1055d94d51794700d700c45b106509166f`; individual-contact review
  `fc83cc7a1d32353f66bf31951db5cf151db4c896`.
* ACH34, `research/2026-11-20-duality-regularisation/notes/mollification_actual_source_contact_height_transfer.md`,
  blob `35bb207c4373f797db340e3c4b72c469944bbd08`; review
  `83ba1f9fed05024bd44f7d0ff59a787fba2bd36a`.
* ACI30, `research/2026-11-18-afternoon-continuation/notes/forecast_angular_contact_envelope_source_interface.md`,
  blob `24e659d24516e5728b6b85f8c781940508091718`.

All arguments needed for the extension below are given directly. The older
smooth-moving-face differentiation is not assumed.

## 1. Exact setup and regularity

Let `n=2d`, `z=(x,v)`, `b(z)=Bz=(v,0)`, and

    Y = partial_t + Bz dot grad_z.

Changing B to −B gives the reversed kinetic direction used for the exponential
heights in ACH34. Let I be an open time interval and let Q(t) be a positive
definite C1 matrix satisfying

    Q' + B^T Q + Q B = 0.                                      (E1)

Set q(t,z)=z^T Q(t)z/2, so Yq=0. Let f be the ORIGINAL globally bounded Borel
field on I×R^n, with 0≤f≤M. Take an auxiliary globally continuous majorant
fhat with f≤fhat≤M, agreeing with f on the legal contact region O declared
below. Define Gamma(t,·) as the largest finite convex minorant of
q(t,·)−fhat(t,·), and put U=q−Gamma. This convex minorant exists because q−M
is one; it satisfies

    q−M ≤ Gamma ≤ q−fhat ≤ q,       0≤f≤fhat≤U≤M.              (E2)

The majorant can be chosen with global classical regularity at the finite
stage: take a smooth cutoff chi=1 on a neighborhood of the entire possible
contact compact, supported in a slightly larger smooth ORIGINAL source
region, and put fhat=chi f+(1−chi)M. On the support of chi only smooth legal
source values are used; outside its support fhat=M. This is a majorant since
f≤M. Enlarging the smooth source region by a fixed margin before making this
choice suffices. The construction imposes no regularity on original exterior
receiving data. Global continuity makes Gamma and U jointly Borel (indeed
continuous locally in spacetime), avoiding an uncountable-Borel-envelope
measurability assumption. A bounded original field already globally
continuous may simply use fhat=f.

Every original receiving value in the PDE and in D_i below remains f,
NOT fhat. The favorable receiver gap is U−f, which may be larger than
U−fhat. At all active legal contacts fhat=f with the same local derivatives.

Let C be a relatively compact open spacetime region in which the comparison
will be used. Require an open legal-contact region O with the following
margin: for every (t,z) in a neighborhood of the closure of C, every z' with

    |Q(t)^(1/2)(z'−z)| ≤ 2 sqrt(2M)+1                          (E3)

lies in O_t, and the union of these displayed sets has compact closure in O.
The number 1 is an arbitrary fixed positive margin. A larger compact region
may always be declared instead.

On O assume that f is C1 in (t,x,v), is C2 in v, and these derivatives are
continuous and bounded on the just-declared compact contact neighborhood.
The C2_v premise can be replaced by local uniform C1,1_v. No C2_x premise is
needed for the differential comparison. Outside O only the original bounded
Borel receiving values are needed. In particular, bounded data outside the
velocity equation region are not silently regularized.

For the PDE comparison, at every point of O assume

    Y f(t,z) ≤ L_k f(t,z)+a(t,z),       a(t,z)≤A,                (E4)

where A≥0 is constant and

    L_k f(t,x,v) = (1/2) integral delta_w^2 f(t,x,v) k(t,x,v,w) nu(dw),
    nu(dw)=|w|^(−d−sigma) dw,       0<sigma<2,
    lambda≤k≤Lambda,       k(t,z,w)=k(t,z,−w).                  (E5)

The true receiving values f(t,x,v±w) in E5 are retained for every w. The
original field can be extended boundedly outside its original spatial domain
when defining its global majorant, provided E3 keeps all source contacts in
the original domain and the ORIGINAL field f on each such complete velocity
fiber is supplied unchanged to E5 and E15. Neither a source equation nor
original receiving values are assigned to fhat outside its contact region.

## 2. Attainment and finite contact representations

Fix (t,z) in C. A finite convex Gamma has a supporting affine function

    ell(z')=Gamma(z)+p dot(z'−z).

Write z_c=Q^(-1)p. Since ell≤Gamma≤q globally, completing the square gives

    q(z')−ell(z')=(1/2)|Q^(1/2)(z'−z_c)|^2+c,       c≥0.       (E6)

At z this difference is U(z)≤M. Let

    g=q−fhat,       A_p={z': g(z')=ell(z')}.

The infimum of g−ell is zero: if it were ε>0, ell+ε would be a convex minorant
larger than Gamma at z. Every sequence approaching this infimum satisfies
q(z')−ell(z')≤M+o(1), hence, by E6,

    limsup |Q^(1/2)(z'−z)| ≤ 2 sqrt(2M).                       (E7)

Thus all nearly minimizing points lie eventually in the smooth compact
legal-contact region, where fhat=f. The infimum is attained there. A_p is
nonempty and compact, and every element satisfies E7 without the limsup.
Globally continuous fhat and quadratic coercivity already give attainment;
the localization is what certifies the actual original source legality.

Moreover z belongs to the convex hull of A_p. Here is a direct justification
that does not assume a smooth face. If not, strict separation gives a vector
e and δ>0 with e dot(a−z)≥δ for every a in A_p. By compactness, this inequality
with δ/2 holds in a neighborhood of all near-minimizers of g−ell. On its
complement in a sufficiently large fixed compact set, g−ell has a strictly
positive minimum; outside that compact set quadratic coercivity dominates a
small affine perturbation. Consequently, for sufficiently small ε>0 one can
raise ell at z while decreasing it on the minimizing set:

    ell_e(z')=ell(z')+εδ/4−ε e dot(z'−z) ≤ g(z')

everywhere. This contradicts Gamma(z)≥ell_e(z)>Gamma(z). The positive minimum
on the compact complement follows from continuity of g−ell, compactness,
and its separation from the minimizing set.

By the elementary finite-dimensional convex-hull reduction, z has an attained
representation with at most n+1 contacts:

    z=Σ_i theta_i z_i,       theta_i≥0,       Σ_i theta_i=1,
    Gamma(z)=Σ_i theta_i [q(z_i)−f(z_i)],       z_i in A_p.      (E8)

Zero weights may be discarded. The reduction follows by eliminating a
nonzero affine dependence whenever more than n+1 points occur. Every contact
lies within E7, independently of its weight. This recovers JPE's individual
contact bound and proves the attainment needed here.

## 3. Phase differentiability and velocity regularity

Every supporting slope of Gamma at z is the same. Indeed let p' be another
one. Its affine support lies below g; averaging over E8 shows that its gap
from g is zero at every positive-weight z_i. Since g is differentiable there,

    p'=grad_z g(z_i)=p.

A finite convex function with a unique subgradient is differentiable. Its
gradient is continuous on the open region where the subgradient is unique:
any convergent sequence of points has locally bounded subgradients, and every
subsequential limit is a subgradient at the limit point. This also proves
joint continuity in t after the time-continuity established below. Hence U
is C1 in phase on C. At every active contact,

    grad_z f(z_i)=Qz_i−p,
    grad_z U(z)=Qz−p.                                         (E9)

For h=(0,w) small, translate the entire contact representation by ±h. Its
barycenter becomes z±h and its quadratic variance is unchanged. The envelope
definition therefore gives

    delta_h^2 U(z) ≥ Σ_i theta_i delta_h^2 f(z_i).              (E10)

Convexity of Gamma gives the complementary bound

    delta_h^2 U(z) ≤ h^TQh.                                  (E11)

The finite-stage lower bound on D_v^2 f on the contact compact makes the
right side of E10 at least −C|w|^2. Thus U is locally C1,1 in velocity, with
constants allowed to depend on the declared finite classical stage. This
follows also distributionally by mollifying the second-difference bounds,
obtaining −CI≤D_v^2 U≤Q_vv and then passing to the limit. These constants are
used only to justify the calculus, not asserted to be structural estimates
for the original solution.

If a lower bound on the full phase Hessian of f is additionally available,
the same common-translation proof works for all h and yields local full
phase C1,1. That optional stronger conclusion is not needed below and is not
inferred merely from the target's classical kinetic regularity.

## 4. Time Lipschitz regularity and the a.e. exact transport identity

For an active representation at (t,z), put y_i=z_i−z. Its formula is

    U(t,z)=Σ_i theta_i f(t,z+y_i)
                    −(1/2)Σ_i theta_i y_i^T Q(t)y_i.          (E12)

For nearby t', the same weights and offsets are a legal competitor in the
global envelope at (t',z). Derivative bounds on the common compact contact
neighborhood and E7 bound the change in this competitor by C|t'−t|. Apply
the same argument starting with an active representation at t' to obtain
the reverse inequality. Thus U is locally Lipschitz in time, uniformly on
compact sender sets.

At every point where the time derivative U_t exists, comparison with the
same active competitor for positive and negative time increments gives

    U_t(t,z)=Σ_i theta_i f_t(t,z_i)
                  −(1/2)Σ_i theta_i y_i^T Q'(t)y_i.           (E13)

This holds for EVERY active representation, without differentiating its
weights or vertices. Lipschitz regularity supplies U_t for almost every
(t,z). From E1,

    −(1/2)y_i^TQ'y_i=(By_i) dot Qy_i.

Using E9, Σ theta_i y_i=0, and linearity of B gives

    Σ_i theta_i (Bz_i) dot grad f(z_i)
      =(Bz) dot grad U(z)+Σ_i theta_i (By_i) dot Qy_i.

Adding this identity to E13 proves the exact kinetic formula

    YU(t,z)=Σ_i theta_i Yf(t,z_i)                    a.e.      (E14)

The only temporal derivative is the locally bounded weak derivative of U;
no moving-face smoothness or a.e. full phase Hessian is substituted for it.

## 5. Full receiving gaps and collision comparison

Let W=U−f≥0. At a genuine contact z_i, W(z_i)=0 and the supporting plane
implies the global upper bound U(z_i+h)≤q(z_i+h)−ell(z_i+h). The local C2_v
expansion of f and contact gradient E9 consequently give

    0≤W(t,x_i,v_i+w)≤C_i|w|^2                     for small w.

The constant is finite at the fixed classical stage. Since W≤M globally,

    D_i=integral W(t,x_i,v_i+w) k(t,z_i,w) nu(dw) < infinity.  (E15)

In particular the individual receiving gap is absolutely integrable; the
identity uses all true receiver values and requires no receiver symmetry:

    L_{k_i} f(z_i)=L_{k_i}U(z_i)−D_i.                         (E16)

For every w, Jensen applied to the shifted contact representation gives

    delta_w^2 Gamma(z)≤Σ_i theta_i delta_w^2 Gamma(z_i),
    delta_w^2 U(z)≥Σ_i theta_i delta_w^2 U(z_i).               (E17)

All full stable integrals in E17 converge: at z use E10–E11, at a contact
use the preceding support bounds, and at infinity use 0≤U≤M. Therefore

    Σ_i theta_i L_{k_i}U(z_i)
      ≤ L_lambda U(z)
        +(Lambda−lambda)/2 Σ_i theta_i
                            integral (delta_w^2 U(z_i))_+ nu(dw). (E18)

Here L_lambda is the constant-row operator with multiplier lambda. Combining
E4, E14, E16 and E18 yields the a.e. nonsmooth-envelope comparison

    YU ≤ L_lambda U + A − Σ_i theta_i D_i
         +(Lambda−lambda)/2 Σ_i theta_i
                            integral (delta_w^2 U(z_i))_+ nu(dw). (E19)

The actual barycentric source can be retained instead of A. If E4 contains a
nonnegative favorable term −B_f at contacts, E19 retains
−Σ theta_i B_f(z_i) as well. E19 is the exact useful form; the companion note
prices its nonnegative error using the envelope deficit.

## 6. Selection, scope, and next obligation

The globally continuous majorant fhat makes the compact active-representation
multifunction have closed graph on compact sender sets. One may choose a
Borel selection, or retain a specified Borel active kernel as an explicit
premise when defining integrated contact-gap terms. For completeness, a
selection can be constructed by nested rational closed boxes: the parameter
set where the compact fiber meets a given closed box is closed on a compact
sender patch; choose the first box meeting the fiber, then recursively choose
a smaller meeting box inside the previous one. Their diameters tend to zero,
and the limit is a measurable point of the fiber. Countably many compact
sender patches cover the region. E19 without a selected D term holds
independently of a selection. Every selected active representation satisfies
all displayed pointwise estimates, with ORIGINAL f in D_i.

The first version, bf574d2c4b36cb15c9bfaa34fcdc01ae270c2a77, is preserved in
`../provenance/envelope_versions/envelope_nonsmooth_contact_kinetic_comparison_v1.md`.
The present revision makes the exterior measurability convention concrete;
it does not substitute the majorant for the original PDE receivers.

No volume comparability of the contact pushforward and Lebesgue measure has
been proved. Neither local C1,1_v nor the exact a.e. transport identity gives
such comparability. The global extension, legal-contact margin, full receiver
values, and actual boundary exits must remain in subsequent applications.

The next concrete action is to use the deficit-dependent price and the
retained D_i with the SAME reference carrier, then test whether the resulting
contact occupation can force full-phase communication between the native
complementary features. A mere small contact displacement in Wasserstein
distance does not establish overlap of potentially singular contact laws.
