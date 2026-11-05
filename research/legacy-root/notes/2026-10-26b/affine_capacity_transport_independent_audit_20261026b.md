# Independent review of affine enclosures and synchronous capacities

Date: 2026-10-26. Reviewer: `/root/alternative_analysis`.
Candidates read completely:

- `affine_compensation_cell_enclosure_20261026b.md` (ACE), Git
  `999e884346359bb2948abed145b0252b21217b5c`.
- `whole_remainder_synchronous_capacity_20261026b.md` (SCP), Git
  `1d6775509029f4db65385ca1f67d17a3c0847e97`.

Verdict: **NO_GAP_FOUND in the stated finite-annulus interfaces**.
This is a separate inherited-context reconstruction; the reviewer did
not design or implement the signed mass-box helper. The review does not
certify its numerical experiments or a global generator sign.

## Affine compensation and scalar cell costs

The full first moment of each finite even annulus marginal is zero.
Hence integrating ell(w_0-w_1) against any joint coupling gives zero.
After the SAME finite submeasure is removed from both marginals, their
first moments still agree, even if the removed measure is not itself
even. The relative affine term therefore still integrates to zero.
The same statement with coordinate truncations verifies the compensated
generator convention. The affine slope may be chosen at the current
state; no derivative of that fixed generator-test slope is introduced.

The difference of two compact intervals is exactly the scalar interval
stated in ACE. Since the compensated cost depends only on that difference,
its rectangle supremum is precisely the one-dimensional supremum. Null
marks give the corresponding singleton-versus-interval differences.

If H''>=m on a length-h interval, subtracting its linear chord gives
H(d)-chord(d)<=-m(d-d_0)(d_1-d)/2. Thus the excess over the larger
endpoint is at most (-m)_+h^2/8. This uses a LOWER curvature bound,
and the sign in ACE2 is correct. For a same-sign same-bin rectangle,
ell=g'(W) gives H(0)=H'(0)=0 and an UPPER curvature bound M gives
H(d)<=M d^2/2 on [-h_i,h_i]. Consequently the supremum is at most
(M)_+h_i^2/2; if M<=0 it is exactly zero because the rectangle contains
d=0. This is an honest rectangle bound for unequal shapes, not an
assertion of actual synchrony. All inequalities retain negative costs.

The derivative of H is g'(W+d)-ell, so its stated local Lipschitz bound
is valid. Choosing the smallest of several separately verified COMPLETE
upper bounds preserves the generator upper direction. No cellwise slope
switch is silently integrated against uncancelled first moments.

## Exact common submeasures and compensation

For signed bin alpha, the measure (z_alpha/mu_i)nu restricted to that
bin is dominated by both actual remainder densities whenever
0<=z_alpha<=f_alpha<=a mu_i. Removing it from both and coupling it
exactly on w_0=w_1 gives zero relative action. The residual densities
are nonnegative; a zero-mass residual bin carries no product edge.

Independent positive and negative extractions need not preserve evenness
of each residual marginal separately. They do preserve equality of the
two residual first moments, including their coordinate-truncated moments,
because the identical removed measure is the only change from the two
original even marginals. Thus the residual RELATIVE compensation cancels.
The diagonal submeasure has zero relative compensation pointwise.
Adding it back restores each full original even marginal. In a finite
proposal implementation the individual asymmetric subchannel moments
cancel in the combined original marginal; one must not regard them as
independently zero-drift compensated marginals. The candidate's combined
finite construction respects that distinction.

Product-cell supremum bounds remain valid after extraction because they
bound every remaining pair of marks, regardless of its conditional shape.
The affine compensation remains valid by the equal residual moments.
A positive residual density floor is not preserved automatically, as
the source explicitly warns.

## Capacity dual, clipping and epigraph variables

Use row/column dual multipliers phi,psi. The product and null variables
give the old feasible set D. Minimizing the remaining Lagrangian term
-z_alpha(phi_alpha+psi_alpha) on [0,f_alpha] gives exactly
-f_alpha(phi_alpha+psi_alpha)_+. This is a finite-capacity penalty,
not the hard inequality phi_alpha+psi_alpha<=0.

For fixed capacity parameters, maximizing the ORIGINAL paired masses
gives the same support functions of the reflected sums Phi_i,Psi_i as
in SWT. The capacity penalty is independent of those unknown masses
and remains on its individual signed pair sum. Thus SCP3 follows by
interchanging two suprema, with no minimax step.

Increasing one individual potential by h>=0 raises its original paired
mass support by at least a mu_i h. Its unique capacity penalty increases
by at most f_alpha h<=a mu_i h. The total objective is therefore
coordinatewise nondecreasing. The old feasible upward-clipping argument
still confines the maximum to the same finite individual potential box.
For reflection-paired extraction the penalty is
-f_i(Phi_i+Psi_i)_+, and the same one-coordinate estimate applies.

For a negative positive-part penalty, t>=sum,t>=0 suffices: maximizing
-f t chooses t=sum_+, or can choose it when f=0. The finite upper bound
max(Uphi+Upsi,0) always permits that choice. No binary variable is needed
for these negative penalties. The positive original mass-support terms
still require the previously stated exact grouped positive-part encoding.

## Finite clocks and scope

The synchronous and residual product/null edges together preserve the
original finite signed marginals. Their total nonnull joint mass is no
larger than the sum of the two original marginal masses, so SWT's
sufficiently padded clock still applies, with extra 00 events as self loops.
With the microscopic cutoff below the annulus, all extracted measures
are exact original finite resources. The unchanged exterior channels and
additive small noise restore the original SCI marginal law, without
spending the same floor twice or positing a new infinite-rate rough process.

Setting z=0 recovers the previous control, so the strengthened robust
upper value cannot be worse for the same verified matrix. The estimates
provide enclosure and resource interfaces only. Endpoint/curvature
enclosures, global MILP upper bounds, exterior tails and a global angular
profile remain separate obligations.
