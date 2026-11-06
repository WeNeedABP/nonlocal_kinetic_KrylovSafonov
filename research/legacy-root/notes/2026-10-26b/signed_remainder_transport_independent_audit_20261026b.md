# Independent review of signed whole-remainder transport and its mass-box dual

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidates read completely:

- `signed_whole_remainder_transport_20261026b.md` (SWT), final Git
  `12584edf673a58de7eb23fa09bb71c76ce86c514`.
- `whole_remainder_mass_box_transport_20261026b.md` (MBT), Git
  `db968bc915b12829420176e9067fa6ebafbdd934`.

Verdict: **NO_GAP_FOUND in the stated continuum constructions, finite
duality, and fixed-annulus approximation**. This is a separate inherited-
context reconstruction. The reviewer did not design the signed control,
paired dual, or MILP probe. The review does not independently certify the
saved numerical MILP calculations or a global kinetic sign.

One wording correction requested during review is included in the final
SWT: its homogeneous embedding agrees with M0+g on ALL relative receiving
marks from the chosen band, for example [-4,4], not merely the individual
coordinate marks. That range is needed to preserve the central-band
comparison after extending the profile.

## Exact even marginals with an asymmetric joint measure

On a finite symmetric physical annulus the coordinate-truncated first
moment of each actual even marginal is zero. Integrating the coordinate
compensation against ANY joint measure with those marginals therefore
gives zero, whether or not the joint law is centrally symmetric. Null
coordinate marks contribute zero and represent permitted one-coordinate
jumps. The resulting raw difference action is SWT1.1. A difference-jump
truncation would generally have a different drift correction, and is
correctly not substituted here.

The signed rank construction pushes counting-sign times dq to precisely
the positive and negative actual physical marginal tails. A bistochastic
signed plan preserves those marginals and total rank-band mass 2|B|.
The unchanged outside-band control supplies the remaining original
intensity. No central doubling may be applied to this already signed
construction, and SWT does not apply one.

For physical bins, the actual positive and negative conditional measures
are reflected and their masses are equal. A signed matrix plan need not
share that reflection symmetry; multiplying each nonzero matrix entry by
the corresponding actual product conditional distributions still preserves
both signed marginals exactly. Its raw action is bounded by the stated
cell supremum costs. The same-bin cost is not incorrectly declared zero.

## Partial transport, padding, and the exact worst-mass objective

The partial-transport primal is finite, compact and nonempty. Its dual
has phi+psi bounded by paired costs and individual potentials bounded
by their one-null costs. These are the ordinary dual constraints of the
UNPADDED problem, so zero null potentials require no initial gauge claim.

Padding to a common total M strictly exceeding the SUM of both maximal
physical marginal masses gives

    P_00=M-total(m)-total(n)+paired_nonnull_mass>0.

Every partial plan then extends, and every padded plan restricts, with
the same cost. Complementary slackness at the strictly positive 00 cell
forces the sum of its dual potentials to zero; the opposite gauge shift
sets both to zero. Padding only to the larger individual mass would not
be equivalent. In the signed model those physical totals are 2sum m_i
and 2sum n_i, so SWT's displayed M bound is correct and its proposal
clock has rate M, not 2M.

For fixed paired masses, the dual objective is
sum m_i(phi_+i+phi_-i)+sum n_i(psi_+i+psi_-i). Maximizing each unknown
mass in [a mu_i,A mu_i] gives the support function
mu_i[a z+(A-a)z_+] of the SUM potential z. Thus SWT2.4 is exact.
Taking positive parts before adding the reflected potentials would be
the wrong box, as the source warns. Only two suprema are interchanged.
Equivalently the transport value is convex in the paired masses and its
box maximum is attained at a vertex. Every such mass vector is realized
by an even coefficient constant on each reflected physical-bin pair.

## Bounded dual and finite positive-part representation

The lower potential bounds in MBT3/SWT3 are valid because every feasible
opposite potential is already at most its one-null upper bound. Raising
a potential to its prescribed lower bound therefore keeps all pair
constraints valid. Raising the other side afterwards uses the unchanged
individual upper bounds. The paired support function is increasing,
so this clipping cannot lower the worst-mass objective.

The resulting finite individual bounds give finite bounds on each actual
paired SUM. The binary constraints quoted from MBT3.3 enforce exactly
t=z_+ on that bounded interval, with the defining sum relation retained.
There are 2N such sums in the signed model, hence at most 2N binary
variables despite 4N individual potentials. The maximal MILP value is
the exact worst MASS value of the chosen matrix; an incumbent of a
maximization gives a lower bound, not a generator upper certificate.
The source correctly requires a global upper bound or exhaustive vertex
primal upper certificates, plus verified continuum cell costs.

## Continuum approximation and implementation

After adding the null point, the finite annulus is compact and the raw
cost is continuous. An optimal continuous transport plan exists. Aggregating
it into physical cells changes its cost by at most the cell oscillation
times its nonnull mass. Conversely every finite plan is implemented using
the actual conditional shapes and has action no larger than its upper
matrix cost. This proves both directions of SWT4.1 and MBT4.1.

In the signed case nonnull mass is at most 2sum m_i+2sum n_i, bounded
by 4A mu(E). Since every paired mass vector is attainable, maximizing
gives exactly the SWT4.2 uniform error. Reflection constraints on shapes
create no gap: the first comparison holds for every actual reflected
shape, and only mass attainment is used in the second. A bin width h
gives raw-cost oscillation at most 2h sup|g'| on the compact receiving
range. This is convergence on a FIXED annulus, not an assertion about
all possible cross-boundary couplings or an infinite-activity limit.

Actual masses and conditional sampling kernels are measurable in the
base state. An optimal finite primal plan may be selected measurably:
enumerate the finitely many LP bases, retain the feasible ones at the
given mass vector, and use deterministic cost tie-breaking. Thus the
uniform padded finite clock supplies an actual interlacing construction.
Outside the annulus, the independent even one-coordinate channels have
exact action int Delta_wg(k_0+k_1)dw and upper bound
2A int[Delta_wg]_+ w^(-1-sigma)dw. The small and large tails vanish under
the stated local C2 and beta<sigma hypotheses. A microscopic SCI cutoff
below the annulus leaves that annulus exact and uses the established
additive small-jump construction for the rest.

## Strict cubic gain

The equal-length signed-rank cycle maps -L to H, H to L, and L to -L,
preserving signed dq exactly, while all other ranks are fixed. Its three
relative increments sum to zero. For the odd receiving slice equal to
z^3 on [-3,3], their raw action is

    -(H+L)^3+(H-L)^3+(2L)^3=-6L(H^2-L^2)<0.

Here H>L>0 and every tested increment has magnitude at most three.
Every centrally symmetric band action for the odd slice is zero. The
profile extension now explicitly preserves that slice over all possible
relative band increments [-4,4], so the same strict band comparison
survives inside a positive homogeneous kinetic cost. Exact power tails
make the extension smooth away from the joint kinetic origin.

The control class is genuinely enlarged, but a coarse signed product-cell
upper matrix need not dominate a central pointwise selector at the same
mesh. The candidate correctly retains that distinction. The strict cubic
example is one actual pair and one angular point; no global worst-kernel
sign, complete Lyapunov estimate, or target resolution follows.
