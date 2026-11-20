# Independent audit of compact conditional Stein minorization

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Verdict: **NO_GAP_FOUND in the stated compact fraction/core scope**.

The complete candidate read was
`notes/duality_compact_stein_conditional_minorization.md`, exact Git blob
**d245328c462a8f2b396b2445610cc613b568b642** (SCM34).
The full inherited construction SDR, exact blob
**ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4**, was reread where it supplies
the smooth approximations, joint weak limit, and actual-law attachment.

## Primary theorem check

I opened the primary paper by J. Lierl and L. Saloff-Coste,
*The Dirichlet heat kernel in inner uniform domains: local results,
compact domains and non-symmetric forms*,
[arXiv:1210.4586v2](https://arxiv.org/pdf/1210.4586), and read
Definition 5.1 and Theorem 5.2(ii), including the local metric hypotheses.
The theorem is the local volume-doubling/Poincare characterization of
parabolic Harnack for symmetric strongly local regular forms. SCM34
uses only that local theorem; its reference to Theorem 7.9 is not an
additional necessary imported step.

For the smooth SDR generators, the speed density `p_n=f_n gamma` is
bounded above and below on each fixed compact ball, uniformly in the
row and in `n`, and the conductivity `tau_n` is uniformly elliptic.
The local geometric hypotheses therefore have uniform constants.
One precise alternative way to organize this verification is to use
the model form `int |grad u|^2 p_n`, whose intrinsic distance is Euclidean,
prove its local doubling/Poincare by the displayed compact density
bounds, and apply Theorem 5.2(iv) to the uniformly comparable symmetric
form with conductivity `tau_n`. There is no lower-order or killing
term. This avoids any need for derivatives of `f_n` or `tau_n` in the
Harnack constant.

## Smooth compact transition floor

The linear OU drift is bounded until exit of the larger compact ball,
and the bracket is uniformly bounded. Doob's inequality and the drift
integral give the claimed small-time displacement estimate, uniformly
from the smaller ball. Hence a killed kernel has at least half of its
mass inside an intermediate ball at a fixed positive time `t0`.
Its maximum is bounded below using the uniform upper bound on the speed
measure of that ball. The starting positive point may depend on the
row and initial state; the subsequent Harnack-chain constant does not.

The chain can use cylinders of radius small enough that its initial
time remains positive and its total traversal time is less than the
fixed gap. Stationary spatial centers fill any remaining time up to
the bounded terminal horizon. All cylinders remain inside the killing
domain. This verifies the uniform Lebesgue lower kernel bound on the
two fixed normalized compact cores.

## Passage to the existing non-Markov limit

SCM3 is a positive measure inequality for every continuous bounded
nonnegative function of the parameter and a finite past window.
Both sides are continuous weak-limit functionals after insertion of
the continuous core cutoff. Thus the inequality passes along exactly
the single subsequence used in SDR; no transition-kernel convergence
is required. Continuous past cylinders determine finite measures on
the Polish past-path space. Extension to Borel past tests, a countable
endpoint determining class, and disintegration give SCM4 retaining the
parameter. Enlarging to the right-continuous completed filtration by
decreasing deterministic times is legitimate by reverse-martingale
convergence and path continuity. Integrated operational statements need
only almost every fraction, which also follows by Fubini.

The conclusion is genuinely conditional on the full Stein past. It
does not assert the Markov property of the weak limit. SDR's attachment
kernel preserves this joint bridge/endpoint law conditional on the
incoming row and original clock mark. Independent future original clock
information may also be retained. Future physical endpoints may not be
disclosed, and SCM34 explicitly excludes such conditioning.

## Native receiving consequence and limits

Scaling normalized endpoints by `sqrt(theta)` gives the density floor
`c theta^(-d/2)` on a ball of radius `A1 sqrt(theta)`.
For `Q>=Q0`, bounded incoming velocities and structural comparability
`theta~Q` allow the two receiving balls to contain one common physical
ball of radius `sqrt(Q)`. Its volume cancels the density factor. This
proves the asserted lower bound for the sum of the two actual arithmetic
heights under the stated same-velocity spatial barrier.

The inverse-power product inequality is elementary and has the correct
power. For fixed positive spatial separation the small-alpha barrier
is logarithmic, not of size `1/alpha`. Finite native boxes, all-mark
tails, the fraction endpoint `s=1`, unbounded normalized intermediate
states, and transfer to the actual retained source remain outside the
claim. The candidate retains all these obligations. This audit does
not close the target theorem.
