# Local classical Holder regularity for the smooth reciprocal sparse-shell class

Date: 2026-10-29. Author: `/root`.
Status: complete proper-class candidate; independent audit requested.
The authoritative arbitrary-kernel problem is still unresolved.

This note uses the SMALL physical clock length in REO's entropy bound.
It does not infer a Holder estimate just from occupation AC at one fixed
scale, and it does not replace the original forward generator.

## RSH1. Exact class and local conclusion

Work in dimension one, with 0<sigma<2. Fix a positive live velocity
interval J=(v_-,v_+) compactly contained in (0,1), an interval
J1 compactly contained in J, constants a0>epsilon>0, and a smooth
nonzero even profile rho supported in 1<|z|<2, with 0<=rho<=1.
Fix an odd B large enough for BCS with digit cost D=1, and also so
Q=B^(1/(1+sigma))>2.

For any kappa>0 put n_j=kappa B^j and M_j=n_j^(1/(1+sigma)).
Let m_j(x) be finite real functions, each continuous at every point
outside a countable set of spatial levels, in the full ambient topology
(including approaches through that exceptional set). The union of the
exceptional sets is denoted D. Mere continuity of a restriction to the
complement is not the intended hypothesis. No uniform derivative,
size or reset-rate bound on the m_j is imposed.

Fix smooth positive bounded g and a smooth positive-velocity cutoff
0<=chi<=1, both with bounded global data, such that
g(v)=v^(1+2sigma) and chi(v)=1 on a neighborhood of the closure of J.
The cutoff is supported away from v=0. Suppose a supplied GLOBAL
extension of the original multiplier is

    k(t,x,v,w)=g(v){a0+epsilon chi(v) sum_j
                   cos(n_j t+m_j(x)/v) rho(M_j w/v^2)}.       (RSH1.1)

The perturbation is defined to be zero where chi=0 before division
by v. The positive global lower and upper bounds of g give fixed
stable ellipticity bounds, since the mark supports are disjoint.
Arbitrary constant phases theta_j may also be added inside each
cosine. They have unit Fourier modulus and pay the phases introduced
by translations of the original physical time.
Allow also the reflected/time-reversed versions needed by the backward
martingale convention; equivalently the sign of n_j and of m_j may
change together or separately. BCS has the corresponding symmetric
spatial frequencies and is unchanged.

The global extension agrees with the original coefficient for almost
every equation base and mark. This is an additional class hypothesis.
The conclusion is a local estimate

    ||f||_{C^gamma((1/2,1) x B_(1/2) x J1)}
       <=C (||f||_{L_infinity(Domain)}+||h||_{L_infinity(Q)}), (RSH1.2)

for some gamma in (0,1), C finite, depending on the fixed data above
and the distance of J1 from the complement of J, but NOT on kappa,
the m_j, their reset locations or their sizes. The domain, classical
interface and full receiving strip are those of the exact problem.
This is a proper-class theorem on a positive velocity subinterval,
not the requested unrestricted theorem on all velocities.

The sources are:

- REO, trace_reciprocal_equivalence_occupation.md,
  e14dfb936ab8fd0987671d4e1adad8a5cf880479;
- BCS, trace_bounded_copy_spectrum_uniform_occupation.md,
  9787c61555d466c8384379df896b0bb8ee569412;
- SCH, trace_sparse_spectrum_holder_class.md,
  58f34d7791c9500987326f5bbebd7ad78efa8765, especially SCH3--6;
- its conditional communication audit,
  root_sparse_holder_communication_audit.md,
  23c51bcc4a64854e03b41204d5d251620e8c8e66;
- ASH, trace_all_orders_singular_line_hitting.md,
  4c695d135f9940f65d825d140fac0874a66daa90;
- the original STF/STE/DSC/OCM/OLU and TFS inputs at the exact hashes
  and scopes listed in SCH. No new unrestricted realization theorem
  is substituted for those inputs.

## RSH2. Exact original laws and exceptional PDE bases

For each coefficient RSH1.1, finite-small-mark baseline replacement
constructs approximate actual laws as in ASH3. For a compact C2 phase
test the original shell tail is bounded by

    C_test sum_(j>J0) M_j^(sigma-2) ->0.

Each finite head has a continuous test generator off the countable
spatial levels D. Therefore the whole bounded generator is continuous
there. Stable control compactness, PTC's zero occupation of V=0,
and the absolutely continuous identity X'=V give zero occupation of
each level X=c. The prescribed state generator passes to the limit.
This yields an exact conservative actual law from every initial
probability. The argument needs only the stated continuity of each
m_j off its countable exceptional set. No uniform modulus of that
continuity is used. The law need not be unique.

Here this exact law may be used directly for a bounded compact test
g_j cut from an ORIGINAL normalized classical solution. There is no
need to replace the law's small marks when testing that solution.
The classical transport derivative is continuous, and the compact
test's collision generator is continuous off D. Thus its actual
equation defect is continuous off D. If its absolute value is at
most e_j almost everywhere in the inner equation cylinder, it is
at most e_j at EVERY point outside D: a strict violation at a point
of continuity would give a positive-Lebesgue-measure violation.

This pays the a.e. source and extension-agreement interface. The
whole receiving-tail cutoff is the ordinary OCM test cutoff; its
uniform error is retained. No continuity of the uncut exterior
velocity data is required.

After a Galilean/kinetic rescaling, or the backward spatial reflection,
the exceptional sets are countably many affine spatial-time planes.
Their occupation is still zero. Indeed the coordinate transverse to
such a plane is absolutely continuous and its derivative is V+c
for a fixed c; PTC gives zero time occupation of V=-c. Consequently
the exact normalized original laws may be used for the original
classical martingale realization, with every source debit paid.

## RSH3. A conditional comparison at a small physical scale

Fix an original deterministic restart time t0 and a velocity center
v0 in a fixed compact subinterval of J. Let ell>0 be a small physical
kinetic scale, and normalize

    t=t0+ell^sigma u,
    x=x0+v0 ell^sigma u+ell^(1+sigma)y,
    v=v0+ell z.

Condition on ANY positive past event, or bounded nonnegative past
weight, whose normalized initial position and velocity lie in a
fixed small box |y0|,|z0|<=1/4. The event may contain the immutable
initial tag and retained controls or marking coins. Its probability
does not enter any constant.

Stop at the first exit of the original velocity from J. The stopped
reciprocal clock is s=X_t, its position is Y_s=t, and its velocity is
R_s=1/V_t. Use the normalized reciprocal coordinates

    u'=(s-x0)/ell^sigma,
    y'=(Y-t0-(s-x0)/v0)/ell^(1+sigma).

The exact planar coordinate change is

    u'=v0 u+ell y,            y'=-y/v0,                    (RSH3.1)

and its absolute Jacobian is one. Also

    (R-1/v0)/ell = -z/[v0(v0+ell z)].

The reciprocal initial clock u'_0=ell y0 may be random. It lies in
[-ell/4,ell/4], and conditioning on it is an initial-past conditioning.

Fix the normalized original observation window
J_tau=[tau/2,tau], and test only |y|<1. For ell sufficiently small,
RSH3.1 sends this cylinder into a fixed buffered reciprocal strip

    J'=[v_- tau/4, 2 v_+ tau].

Run the pasted reciprocal law to the upper end of this strip; after
the original cone exit append the exact BCS target as in REO.
Every original observation before exit and within the tested cylinder
is captured. REO gives, conditionally on the complete initial past,

    H(Q_rec | P_target) <= C ell^sigma.                 (RSH3.2)

Indeed the physical position-clock horizon is O(ell^sigma); all
entropy-rate constants in REO are uniform in kappa and the m_j.
The target after reciprocal kinetic/Galilean normalization is still
BCS with the same a0,epsilon,B,D=1. Its spatial lattice factor becomes
ell^(1+sigma)kappa. Its velocity frequencies and time phases change,
but BCS allows them without any bound.

The random initial clock causes no loss: disintegrate it, apply BCS
on J' with its fixed positive elapsed-time buffer, and mix. Jensen
preserves the same L2 bound. Hence the target spatial occupation on
J' has a uniformly bounded L2 norm.

Let phi be a bounded nonnegative continuous test supported in
J_tau x (-1,1), and let phi' be its image under RSH3.1. On the original
prefix, du=R du' and R<=1/v_-. Thus the stopped occupation is bounded
by (1/v_-) times the reciprocal occupation of phi'. Pinsker applied
to RSH3.2 bounds the difference of expectations of this bounded path
functional by C ||phi||infinity ell^(sigma/2). Cauchy--Schwarz under
the target law, and the unit Jacobian, then give

    E_Q int_(J_tau) phi(u,y_u) 1_(before cone exit)du
       <=C_tau ||phi||2
                       +C_tau ||phi||infinity ell^(sigma/2). (RSH3.3)

The initial velocity has a fixed positive distance from the outer
cone boundary for small ell. The original stable maximal bound gives

    P(cone exit before tau ell^sigma | past)
                                             <=C_tau ell^sigma.

The full original conditional occupation consequently satisfies

    E_Q int_(J_tau) phi(u,y_u)du
       <=C_tau ||phi||2
        +C_tau ||phi||infinity (ell^(sigma/2)+ell^sigma).      (RSH3.4)

This estimate concerns the actual original future. It does not assume
that a target path after the append time has a positive velocity or a
globally invertible physical clock. Only the unchanged positive prefix
is transformed; the target is used to upper-bound its nonnegative test.

## RSH4. The error vanishes in the INNER original sharp-law limit

Suppose RSH1.2 fails. Use SCH's exact inherited same-time failure,
temporal extension and two-anchor machinery, restricting original
blowup centers to J1. The original blowup scales r_j tend to zero
and the original velocity centers remain in a fixed compact part
of J. Fix alpha during this inner construction.

Cut only the normalized original classical TEST function as in OCM.
By RSH2 the exact actual law of its original global coefficient
pays the vanishing source, including a.e. equation exceptions and
the full receiving-tail error. The standard compact stopping with
actual overshoot, phase beta moments and square uniform integrability
therefore realizes the exact sharp limit as a true martingale.
No selector from the limiting Pucci sandwich is introduced.

Consider any fixed restart time and normalized kinetic scale r>0
of this inner sequence, with normalized velocity center zero and
initial normalized phase in the small entry box. Its physical scale
is ell_j=r_j r. For every sufficiently large j the original velocity
center and entry box lie inside the same live cone. RSH3.4 applies
with constants independent of j and the probability of the retained
past event. Its final error tends to zero.

For bounded continuous past-cylinder weights, weak convergence of
the tagged paths and controls therefore gives

    int phi dmu_W <=C_tau ||phi||2                    (RSH4.1)

for every nonnegative compact continuous phi in the normalized
spatial cylinder. The dual characterization of L2 supplies a local
spatial occupation density of norm at most C_tau there. Position
paths are continuous; deterministic velocity evaluations and control
prefixes have no fixed-time atoms, exactly as in SCH3.

Arbitrary positive past events supported in the entry box follow
by bounded continuous past-cylinder approximation. Use a slightly
larger entry box for those approximants and a cutoff supported there;
the same confinement and comparison constants are valid. Approximate
from strict inner boxes when needed. The estimate is uniform in the
event probability. It holds for each fixed restart, spatial center
and scale r of the already selected limit. No uncountable diagonal
subsequence is required.

Only LOCAL spatial L2 for entry-box conditional laws, with normalized
velocity center zero, is claimed. That is precisely enough for the
density-cylinder communication below. No global L2 estimate on the
original physical law or on an unbounded cone-exit continuation is
inferred.

## RSH5. The OUTER tag limit and local communication

The exact inner sharp laws retain MRP/OLU's two anchors, compact
initial moments, O(alpha) near-bit deficit and jump energy, the sharp
modulus, and the continuous clipping source. Taking alpha to zero
gives the nontrivial immutable spatial tag from OLU.

The local conditional L2 property RSH4.1 is closed under this second
joint tagged path/control limit by SCH3's same variational/dual
argument and past-cylinder approximation. No Fourier representation
of either relaxed limiting control is asserted.

For completeness, local entry-box L2 suffices to start communication.
By tagged full support TFS, at any interior deterministic restart
one can condition tag one into a small position/velocity entry box.
Stable confinement gives positive occupation in the corresponding
buffered spatial cylinder. Its local L2 density is carried by
A1={(t,x):chi(t,x)=1}, so A1 has positive Lebesgue measure.

Choose an anisotropic Lebesgue density point of A1. The SCH4 argument
now uses a sufficiently small cylinder ending there, a tag-zero
entry event with |normalized position|,|normalized velocity|<1/4,
and the same local conditional L2 constant. Tagged full support
gives this event positive probability. Confinement gives at least
3tau/8 occupation in the cylinder, whereas the small-volume complement
of A1 costs at most tau/8 by Cauchy--Schwarz. This contradicts the
immutable tag. The local buffer is retained throughout.

The contradiction proves RSH1.2 for the stated supplied global class.
A standard reduction of the exponent gives the displayed Euclidean
Holder norm, through the same STF/STE interface used in SCH. The
constants may depend on the fixed live-cone and mark-profile data.

## RSH6. What is new, and what remains outside the theorem

The positive bridge is small ENTROPY on a shrinking original clock
interval, not a claim that a lower-order generator remainder is harmless
for arbitrary rough coefficients. Uniform path comparison survives
the target's arbitrarily high frequencies; pointwise convergence of
generators alone would not have paid that interface.

The countable reset-plane continuity is used only for exact original
existence and the exceptional-PDE-base payment. REO itself permits
more general clocks for any already existing original law; this
classical theorem does not silently inherit that broader existence
claim. Smooth mark profiles are essential to the uniform entropy rate.

The ASH prescribed focal hit remains singular and nonatomic even
inside this local classical Holder class. This reinforces that a
generic hitting-time AC assertion is not a necessary intermediate
for the PDE estimate. The exact unrestricted problem permits kernels
without this sparse reciprocal spectrum, smooth mark comparison,
or countable-reset generator structure. It remains unresolved.

