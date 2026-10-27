# Signed transport of the whole even remainder

Date: 2026-10-26. Provenance: `/root/entropy_flux` proposed the signed
rank enlargement during the RPA computation; `/root` proposed the
paired-mass dual objective and independently checked its finite MILP;
`/root/assignment_coupling` reconstructs the marginal, compensation,
minimax, and implementation arguments here.
Status: exact auxiliary control and bounded finite minimax. No global
profile, numerical cell certificate, or target resolution is asserted.

Inputs are `whole_remainder_rank_permutation_20261026b.md` (RPA,
bbe27bedefc71c904113fb83c2c15141ff24bb2e) and
`whole_remainder_mass_box_transport_20261026b.md` (MBT,
db968bc915b12829420176e9067fa6ebafbdd934).

## SWT1. Even marginals do not require a centrally symmetric joint law

Let k_0,k_1 be the even remainders with a stable lower and upper bound
a,A. On a finite symmetric physical annulus each marginal has zero
coordinate-truncated first moment. Thus ANY finite joint measure Pi
with exactly those marginals, allowing a null coordinate, satisfies

    integral [w_0 1_(|w_0|<=1)-w_1 1_(|w_1|<=1)]dPi=0.

Its relative-velocity generator contribution is exactly

    integral [g(W+w_0-w_1)-g(W)]dPi.                (SWT1.1)

This does not require Pi to be invariant under (w_0,w_1)->(-w_0,-w_1).
The finite measure makes the compensation argument absolutely integrable.
Under a different truncation convention for the DIFFERENCE jump one
must retain the corresponding drift correction; SWT1.1 uses the original
coordinate convention. No asymmetric drift is added to either marginal.

The same argument applies to a finite common quantile-rank band. In
signed rank space S={-1,+1} x [q_-,q_+], use any joint rank measure
with both marginals counting measure in the sign times dq. Send

    (e,q;e',q') -> (e x_0(q), e' x_1(q')).

Both finite physical marginals are even and exact. Their first moments
vanish separately, and the action is the raw cost

    g(W+e x_0(q)-e' x_1(q'))-g(W).                 (SWT1.2)

The total joint rank mass is 2(q_+-q_-), exactly the previous QSR band
proposal rate. Arbitrary finite signed-cell permutations or bistochastic
plans are allowed. The unchanged outside-band QSR control completes
the two whole remainder marginals. The SCI condition RPA4.1 preserves
the exact band quantiles and supplies the same finite implementation.

This enlarges the actual control class to include KP13-type asymmetric
cycles on the WHOLE unequal remainder. UBA already permits asymmetric
finite flows, but only on an identical separately reserved common floor.
No new marginal intensity is spent here.

## SWT2. Physical signed bins and an exact robust dual

Use MBT's positive physical bins B_i in [epsilon,R], stable masses mu_i,
and actual positive masses m_i,n_i in [a mu_i,A mu_i]. Introduce signed
bins B_(+i)=B_i and B_(-i)=-B_i. Their actual masses satisfy the paired
constraints

    m_(+i)=m_(-i)=m_i,  n_(+i)=n_(-i)=n_i.        (SWT2.1)

The conditional distributions in a reflected pair are likewise reflected.
For alpha,beta in the 2N signed labels choose upper costs

    C_(alpha,beta)>=sup_(w in B_alpha,z in B_beta)
                         [g(W+w-z)-g(W)],
    C_(alpha,0)>=sup_(w in B_alpha)[g(W+w)-g(W)],
    C_(0,beta)>=sup_(z in B_beta)[g(W-z)-g(W)].     (SWT2.2)

Use the partial-transport constraints of MBT1.2 on these signed bins.
Product conditional measures inside each positive matrix entry preserve
each actual signed marginal exactly. The joint matrix need not have any
reflection symmetry. SWT1.1 proves its raw generator is bounded by its
matrix cost. In particular, there is NO factor two or centered difference
in this signed objective.

The dual remains

    phi_alpha+psi_beta<=C_(alpha,beta),
    phi_alpha<=C_(alpha,0), psi_beta<=C_(0,beta).   (SWT2.3)

Set Phi_i=phi_(+i)+phi_(-i) and Psi_i=psi_(+i)+psi_(-i). Since the
mass of each reflected pair is one common unknown m_i or n_i, the
exact worst-mass upper value is

    U_signed=max_D sum_i mu_i[a Phi_i+(A-a)(Phi_i)_+]
                       +sum_i mu_i[a Psi_i+(A-a)(Psi_i)_+]. (SWT2.4)

It would be incorrect to replace the positive part of each SUM by
the sum of two positive parts: that would permit unequal positive and
negative masses and lose the original evenness constraint.

Every mass-box point in SWT2.1 is attained by even coefficients constant
on each positive/reflected bin pair. Both suprema commute exactly as
in MBT3; equivalently the convex transport value reaches its box maximum
at a vertex. No kernel regularity or unsupported minimax exchange enters.

## SWT3. Bounded potentials, padding, and numerical direction

Individual potential bounds are still

    Uphi_alpha=C_(alpha,0), Upsi_beta=C_(0,beta),
    Lphi_alpha=min(C_(alpha,0),min_beta(C_(alpha,beta)-Upsi_beta)),
    Lpsi_beta=min(C_(0,beta),min_alpha(C_(alpha,beta)-Uphi_alpha)).

The clipping proof from MBT3 applies without change. Increasing an
individual potential increases its paired sum, and each support function
a z+(A-a)z_+ is increasing. Thus clipping all potentials upward to
their lower bounds preserves feasibility and cannot decrease SWT2.4.

Bound each paired sum Phi_i between Lphi_(+i)+Lphi_(-i) and
Uphi_(+i)+Uphi_(-i), and similarly for Psi. Apply MBT3.3 to the
positive part of these actual SUM variables, with their defining linear
equalities retained. This gives an exact MILP with at most 2N binary
variables, despite having 4N individual potentials. Group bounds need
not be individually sharp; they are valid finite bounds for the exact
positive-part relation.

For a padded implementation take

    M>2 sum_i A mu_i+2 sum_j A mu_j.

The null-null mass is then strictly positive for every plan. The null
potentials can be gauged to zero exactly as in MBT2. The clock has
rate M, NOT 2M: its sampled signed marks already encode both signs.
Its null-null events are self loops. All remaining marginals are the
actual original finite signed measures.

`signed_mass_box_duality_probe_20261026b.py` and its saved JSON check
the grouped MILP against complete mass-vertex primal enumeration for
three positive bins and five test angles. The input costs in that
probe are point samples, so the test checks the finite algebra only.
A maximizing MILP incumbent is a LOWER bound on U_signed. A generator
upper certificate still needs a global MILP upper bound or exhaustive
vertex primal upper certificates, plus genuine cell-cost enclosures.

## SWT4. Uniform approximation and whole-remainder exterior

Let I_signed(k_0,k_1) be the optimal raw annulus action among ALL
couplings of the actual even signed annulus marginals, allowing null
marks. With exact rectangle supremum costs, the same cell-aggregation
argument as MBT4 gives

    I_signed<=V_C(actual paired masses)
       <=I_signed+omega[2 sum_i m_i+2 sum_j n_j].   (SWT4.1)

Here omega is the largest raw-cost oscillation on a signed-bin rectangle
or a one-null cell. Therefore

    sup_even_k I_signed <= U_signed
       <=sup_even_k I_signed+4A mu(E) omega.       (SWT4.2)

Reflection constraints on the actual within-bin shapes do not invalidate
this estimate: it holds for EVERY actual pair, and every paired mass
vector is attained by an even piecewise constant coefficient. The
rectangle replacement changes only the cost of an aggregated feasible
plan. For bins of width at most h, omega<=2h sup|g'| on the relevant
compact evaluation region. Thus this is a uniformly convergent minimax
upper approximation on a FIXED annulus as the bin mesh tends to zero.

Outside the annulus keep the exact independent even one-coordinate
channels from MBT5. Their upper cost remains

    2A integral_outside [Delta_w g(W)]_+ w^(-1-sigma)dw.

It tends to zero at the small end under local C2 and at the large end
under growth beta<sigma. For SCI choose eta<epsilon; the annulus is
exact and all its flows use a finite clock, while the established
additive floor handles the microscopic part. This is a whole-remainder
control with exact marginals, not an assertion about a new infinite-rate
measurable coupling process.

The unrestricted signed class contains the centrally symmetric class.
However a COARSE signed PRODUCT-cell approximation need not contain a
central pointwise sign selector acting inside those same cells. Nor do
separate suprema of raw costs necessarily improve a supremum of a
centered minimum. Retain the central candidate as an explicit alternative
if comparing finite upper bounds. Class inclusion and SWT4 concern the
actual continuum control and the vanishing-mesh limit.

## SWT5. Exact strict gain where every central band action is zero

Take sigma=1 and k_0=k_1=|w|^(-2), which belongs to the contrast-two
box [a,A]=[1,2]. Thus x(q)=1/q. Fix 0<d<1/2 and use rank intervals
I_H=[1/2,1/2+d] and I_L=[1,1+d] inside one finite common band.
For each u in [0,d], let

    H=1/(1/2+u), L=1/(1+u).

Apply the signed three-cycle

    -L -> H,  H -> L,  L -> -L,

with all other signed rank points fixed. It preserves counting-sign
times dq exactly. Its three difference marks are -(H+L), H-L, 2L.
Choose a smooth bounded odd g equal to z^3 for |z|<=3. Then at W=0
every centered difference Delta_z g(0) is zero, so every centrally
symmetric control has zero action. The three-cycle instead has action

    integral_0^d [-(H+L)^3+(H-L)^3+(2L)^3]du
       =-6 integral_0^d L(H^2-L^2)du <0.          (SWT5.1)

All used differences have magnitude at most three. Their summed first
moment is zero, as required by the even marginals, but their third
moment is negative. This is a finite exact asymmetric-cycle gain with
no extra marginal floor, not a formal uncompensated drift.

As in RPA5, one can embed this receiving slice in a positive homogeneous
kinetic cost: choose a constant M0>||g||_infinity, keep phi=M0+g on
a compact interval containing ALL receiving values W+w_0-w_1 from
the selected band (for example [-4,4] here at W=0), and smoothly match
phi(z)=|z|^beta farther out, 0<beta<1. Then
G(Y,V)=|Y|^(beta/2)phi(V/|Y|^(1/2)) is smooth away from the kinetic
origin after the exact-power tail extension. At (Y,V)=(1,0), the same
strict band comparison holds. This example does not furnish a global
negative kinetic generator or a worst-kernel sign certificate.
