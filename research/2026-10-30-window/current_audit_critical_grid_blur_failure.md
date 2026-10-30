# Independent audit of the critical grid's failure of kinetic-scale observation bounds

Date: 2026-10-30. Auditor: `/root/sharp_current`.
Status: **NO_GAP_FOUND**.

Source read in full: `root_critical_grid_fails_kinetic_blur_bound.md`,
frozen blob `c5471e77d36188e198413f4ed79123d884a034bb` (CGB).
Its CGS input, `fbfc025e5497cd76c383c6cd87bbebb146c95fe3`, and NGB
input, `4c9f15064d9f5327c4c54b5ef6d42d48163d9508`, were separately
read and independently audited by me in the companion ACG and ANG
notes. I had independently noticed the qualitative finite-cell
obstruction at epsilon=R_n before reading CGB; root supplied the
quantitative Diophantine count and the written proof audited here.

## ACB1. Uniform candidate count

Within a level-(n-1) parent, two projected child corners lying within
4R_n of the same observation differ by at most 8R_n. Their normalized
grid difference therefore has |k_a+t k_v|<=8/(M_n+1). At a fixed
velocity index there is at most one spatial index, since the spatial
grid spacing exceeds 8R_n. For distinct velocity indices the all-q
Diophantine estimate forces separation at least
c_(t,e)M_n^(1/(1+e)). Packing such indices in an interval of length
M_n gives C_(t,e)M_n^(e/(1+e)) candidates.

There are exactly P_(n-1)^2=R_(n-1)^(-1) phase parents, so multiplying
the per-parent count gives CGB2.1. Different parents can project onto
the same point; counting them separately is an upper bound and does
not use injectivity. All constants are independent of the observation
y and the level n after a finite initial prefix.

## ACB2. Truncated Gaussian selection really lower-bounds success

The density f_C is the subprobability density of observing y with
the true phase in C AND the independent event |G|<=1. Every phase
point of that square projects within 2.2R_n of its lower-left corner,
so f_C can be positive only within 3.2R_n of that corner. The previous
count bounds the number of nonzero components at every y.

The finitely many component functions are Borel and bounded. Their
finite maximizer with a fixed tie rule is Borel. Selecting its lower
velocity endpoint ensures an error at most R_n whenever that selected
component was the true phase square. Its success probability under
the FULL Gaussian experiment is consequently at least the integral
of the selected truncated component. Since max>=sum/L_n and the
components sum to the event |G|<=1, this proves CGB3.1 with a fixed
positive probability factor. No conditional density of the original
phase law or perfect phase identification is asserted.

## ACB3. Exact scale comparison and scope

For eta=(1-gamma)zeta>0, the NGB-type bound at r=epsilon=R_n is
C R_n^eta. Choose a reciprocal-integer e with kappa=e/(1+e)<2eta.
Dividing the established lower bound by R_n^eta gives

    c R_(n-1)^(1-eta) M_n^(2eta-kappa).

The supergrowth condition turns this into a quantity tending to
infinity, including when eta is at least one. The countable
Diophantine full-measure slope set is fixed before this choice;
there is no uncountable exceptional-set intersection.

Thus CGS fails NGB for every gamma in (0,1) and every zeta>0, although
it has no positive sparse Holder graph piece. This distinction is
valid and substantive. The comparison does not prove that NGB,
PWI and sharp-family Dini information close the target, but it
prevents using the present free geometric countermodels as a
counterexample to their conjunction without a new exact check.
