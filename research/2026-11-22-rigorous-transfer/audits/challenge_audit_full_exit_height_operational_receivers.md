# Audit of full exit-height receiving compensation

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.
Candidate: TAR35, `notes/communication_full_exit_height_operational_receivers.md`,
exact `2f43706812ae8805c856dad27914eac436af7321`.
Verdict: **NO_GAP_FOUND in the stated operational receiving and weak-limit scope**.

I reread the complete candidate and exact MAP29 source
`e9f02d2a93d73c5b5c2eb4af031deccbac603d63`, including its coefficient
`1+C_s alpha` asynchronous sharp modulus. HSC's actual full terminal
height estimate was independently reconstructed in this reviewer's
previous audit against `0e8249ad3d1424af7cec8284c31d0acd452aa368`.
The present review checks the new compensation and passage arguments;
it does not claim a new independent audit of all those inherited sources.

## Literal terminal compensation

Every preterminal velocity lies inside the outer guard, whereas the
fixed receiver ball U is outside it. There is at most one counted actual
jump, and if it occurs its reward is exactly the original terminal F.
Other termination mechanisms make the counted sum zero. Thus TA4 is
pathwise correct with the explicitly stated preterminal-source convention.
The predictable integrand includes the terminal jump through the stopped
interval indicator `1_(s<=tau)`, rather than discarding it. Calendar time
and position are continuous, so their receiver values are predictable;
nonnegative truncation and monotone convergence justify compensation
without a prior receiver integrability assumption. TA2 then supplies that
integrability. The lower stable density on the fixed mark geometry yields
TA6--7 with exactly the displayed constant. No original source is applied
on paused auxiliary motion, and no sampled endpoint stands in for its
continuous operational occupation.

## Native logarithmic comparisons

At the same receiving velocity, the native same-time gauge is precisely
`|x-y|^(1/(1+sigma))`. The two original slacks and the complete nonnegative
cutoff terms give TA9, with both classical approximation errors retained.
Marginal domination of an arbitrary time-respecting subcoupling allows
each receiving integral to be bounded separately by TA7. This proves
TA10 and its exact diagonal O(alpha) common-mass consequence.

For unequal calendar times, the receiver velocity has norm at most L,
so the explicit base distance D_R dominates MAP29's spacetime gauge at
the common receiver. On D_R<=1 the extra multiplicative sharp-modulus
factor costs at most C_s alpha; outside that set the clipped logarithmic
cost is zero. This gives TA13--14 without erasing time or assuming any
regularity of a calendar marginal.

## Weak finite measures and arbitrary limiting subcouplings

The compact base supports and bounded expected operational clocks give
weak subsequential compactness of the finite occupation measures. Uniform
integrability of the clocks is not asserted or needed for that fact.
For any limiting subcoupling, adding an isolated cemetery point to each
marginal makes all masses equal to one common finite constant. Couplings
of the converging marginals to their limits can be chosen to converge to
the diagonal. Disintegrating those couplings against the selected limiting
subcoupling, then deleting cemetery pairs, produces dominated prelimit
subcouplings with only vanishing mass loss. Their calendar coordinates
need not agree; the asynchronous inequality is what makes this legitimate.

For every fixed M, the clipped functions
`min((1-r^alpha)_+/alpha,M)` converge uniformly on all r>=0 to
`min(log_+(1/r),M)`, with the value M at r=0. For log_+(1/r)<=M the
error is at most alpha M^2/2; for larger logarithms monotonicity reduces
the same bound to its value at M. Both clipped base costs are continuous
on the compact pair space. The fixed-alpha classical passage, then the
native limit, and finally monotone convergence in M yield TA15. If a
nonzero common limiting measure existed, its diagonal subcoupling would
have infinite logarithmic cost and finite right side. The mutual
singularity conclusion therefore follows at the exact stated scope.

This is a receiving estimate and an exclusion of overlap; it does not
supply the missing positive overlap. A spatial path crossing can have
zero operational occupation for both laws. No trace at such a crossing
or comparison of distinct physical times was inserted implicitly. No
repair was required.
