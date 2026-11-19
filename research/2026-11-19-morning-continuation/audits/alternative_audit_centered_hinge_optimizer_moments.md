# Independent audit of CMM32

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.
Candidate: `notes/receiving_centered_hinge_moments_and_raw_optimizer_boundary.md`,
Git blob `42a830b2fbd09a3a6ce4c9d78db1fc79f3233988`.
Verdict: **NO_GAP_FOUND in the stated moment/source and countercalibration
scopes.**

The complete candidate and its FGH/NPF/RHI inputs were read. In
particular the raw expanded decision range, normalized loss and
actual original source are the ones in RHI28, rather than a clipped
replacement.

## 1. Centered moments and the actual first variation

At a=delta/2 the normalized hinge is at most 1/2+O/delta for every
raw W. The binomial bound uses
binom(n,k)<=(en/k)^k, canceling the k^k in the overshoot moment.
For n<=4Q the imposed ratio makes the resulting geometric sum at
most two. Multiplication by 2^(Q-1) gives exactly each constant
in CMM4, including 2^(1/r-1) in the rQ estimate.

The same joint input/output measure has mass at most one. Its optimal
Q-th loss is bounded by the centered competitor, so Holder on this
joint measure gives CMM5 with factor c_Q^(1/Q)<2. This does not require
any higher optimizer moment. Multiplying the real RHI source by its
first-variation coefficient then gives CMM6. The deterministic-in-time
source premise is explicitly retained, as is the fixed-alpha classical
limit before the growing native moment order.

## 2. The genuinely bounded-raw optimizer

If W lies in [0,1], decisions outside [0,delta] cannot improve the
loss. At either endpoint, positive risk makes the derivative point
strictly into the interval, so a positive-risk minimizer is interior.
Its first-order condition is exactly E Z=0. The two tail distances
are bounded by u and 1-u, respectively, giving the displayed interval
for Z. The elementary inequality

    Z^2 <= (a-b)Z+ab,        -b<=Z<=a,

then proves CMM8 with no missing normalization by posterior mass.
The factor c_Q^2=4^(Q-1) cancels its maximum 4^(-(Q-1)). The
Lr reformulation uses rQ=2Q-2 and gives precisely 1/2. These are
pointwise posterior statements under the literal no-overshoot premise.

## 3. The raw two-atom optimizer and its growth rate

For the proposed atoms, O=C alpha_p x with x=rho p z. The inequality
x^k exp(-x)<=(k/e)^k holds for every x>=0, so all the claimed overshoot
moments are satisfied with the SAME constant C. The centered moment
condition follows from rho>=64 and large p.

The optimal tail losses have sum 1+z and satisfy
epsilon A_L^p=(1-epsilon)A_R^p. Solving these two equations yields
CMM11. For z=rho^-2 the limiting decision is strictly inside (0,1),
so the actual admissible range contains this unique optimizer. It is
not an artificially imposed nonoptimal decision.

Squaring the first-order weights gives

    E A^(2p)=(1+z)^(2p) epsilon(1-epsilon)/S^(2p),

and hence CMM12 after multiplying by 4^p. Since
epsilon^(1/p)=exp(-rho z), the logarithmic rate simplifies exactly
to 2log(1+z)-2log cosh(rho z/2). The elementary lower bounds in
the candidate give 7/(4rho^2)-1/rho^4>0, confirming exponential
growth in p.

This disproves the claimed UNIFORM optimizer L2 transfer from those
unconditional moments alone. It remains compatible with the weaker
first-variation bound and with a separately priced small power loss
in alpha. The example is not asserted to realize balanced native
color cores, an actual kinetic observation history, or the full
original PDE. Those scope distinctions are correctly preserved.
