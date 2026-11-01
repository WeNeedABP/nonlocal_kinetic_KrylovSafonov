# Independent audit of the common terminal graph kernel

Date: 2026-11-01. Auditor: `/root/stable_diagnostic/audit_entropy`.
Source: `stable_diagnostic_common_terminal_graph_kernel.md`.
Verdict: NO_GAP_FOUND in CTG1--8, conditional on the audited JFG
actual construction. All comparisons concern the unconditioned
joint circle endpoint and initial labels preceding the additive wait.

## Actual kernel and Fourier coercivity

The strong finite-stage solution maps are jointly measurable in the
initial focal state and noise. Their terminal limit exists with
probability one for every initial point by the bounded stochastic
integral. A measurable default on the convergence-failure set defines
a measurable kernel R; point-dependent null failure sets cause no
problem. Periodicity of the coefficient makes the focal torus kernel
well-defined. Independent future driving noise gives the stated
deterministic-time composition P R.

Restricting the initial additive exponent to [0,T/2] gives a
continuous positive function of the unit frequency direction.
A nonzero affine function (T-t)k+l cannot vanish almost everywhere
on that interval. Compactness and degree-sigma homogeneity therefore
give A(xi)>=c|xi|^sigma. The differentiated Fourier series is
absolutely summable at every order. This proves the smooth upper
density bound independently of the later cascade.

## Two-mark lower density

The scalar Gaussian channel is dominated by the scalar stable Levy
measure because its ratio has a positive minimum away from zero and
infinity and diverges at those extremes. It may be split independently
from this ADDITIVE waiting process. The event probability in CTG4
is correct: both bands have length T/8, lie before t0, and t0<T.

For the two conditional Gaussian marks, the determinant is precisely

    det[(e1,e2)(e1,e2)^T]=(r2-r1)^2,

bounded below by (T/4)^2. The trace has the stated uniform upper
bound, so both covariance eigenvalues have positive finite uniform
bounds. On the compact fundamental square, one term of every
periodized Gaussian therefore gives a strictly positive uniform
density lower bound relative to normalized Haar measure. The
remaining focal additive stable increment is independent of this
event and these Gaussian marks. Convolving with its arbitrary law
preserves the lower bound. Averaging the times and event probability
proves CTG5.

This argument is specific to the additive waiting interval and
does not assert a Gaussian component in the later variable-field
endpoint.

## Terminal comparison, smoothing, and information

A common positive kernel R preserves both measure inequalities,
so all initial focal points have endpoint laws comparable to the
SAME mu=pi R. JFG's singular position and terminal graph support
then carry every such endpoint law. This is fully compatible with
a common singular support.

For a bounded periodic terminal test, R phi is bounded. Convolution
by the waiting kernel propagates that bound into all the displayed
initial-state derivative bounds. The physical-to-focal initial map
is linear and has the stated T-dependent derivative constants.

For a label affecting only the initial focal point while leaving the
future channel common, every conditional output and its mixture lie
between c mu and C mu. Their relative density is at most C/c, so
the KL and mutual-information bound follows. It concerns the joint
endpoint modulo 2pi. Late hidden Gaussian marks, or retained future
clocks, do not satisfy this initial-channel premise.

Nothing in this audit supplies the fixed occupation-source,
time-averaged information stability still required by TGI.

