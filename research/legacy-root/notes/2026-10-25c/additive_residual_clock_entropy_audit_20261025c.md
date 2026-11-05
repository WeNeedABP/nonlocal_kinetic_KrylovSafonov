# Independent audit of additive residual clock entropy

Date: 2026-10-25. Reviewer: `/root/phase_selection/audit_pas`.

## Source and verdict

The complete source `additive_residual_clock_entropy_20261025c.md`,
authored by `/root/solution_overlap`, was independently read and
reconstructed at frozen Git blob
`429b7d7387ed385d2256dea8f673ae7ed47ea438`.
No source or shared index was changed.

**NO_GAP_FOUND**, unchanged. The result gives actual joint reset-record
overlap for the stated one-dimensional additive sigma=1 class, and for
an additional state-dependent residual of uniformly finite total rate.
All original additive jumps remain present. It does not cover a general
state-dependent infinite-activity stable residual, and any subsequent
localization or likelihood cap still requires its stated removal budget.

## ACE1: scale, convolution and exact entropy

The even kernel `lambda |w|^(-2)` has characteristic exponent
`pi lambda |xi|`. Deterministic integration of this independent-increment
Cauchy process against `(t-r)` therefore gives scale

    a_t = pi lambda integral_0^t (t-r)dr
        = pi lambda t^2/2.

The deterministic displacement is `x_i+t v_i`, and the residual position
variable has a common law under the two labels because its intensity is
additive. The Poisson split into the baseline and residual gives their
independence. No density assumption on that common residual is needed.

For equal-scale Cauchy densities `p_a(x)=a/[pi(x^2+a^2)]`, the exact
translation formula is

    KL(p_a(x)dx || p_a(x-delta)dx)
                      = log(1+delta^2/(4a^2)).

One reconstruction is to apply the Poisson integral identity to
`log((x-delta)^2+a^2)`: its p_a average is
`log(delta^2+4a^2)`. Subtracting the delta=0 value yields the displayed
formula. Equivalently, differentiation in delta gives
`2 delta/(delta^2+4a^2)` and the value at zero is zero.
Passing both translated baseline laws through the same independent
convolution channel decreases relative entropy. With
`delta=delta_x+t delta_v`, the denominator `4a_t^2` is exactly
`pi^2 lambda^2 t^4`, as in ACE1.1. The baseline also supplies absolute
continuity after convolution.

## ACE2: normalized joint law and constants

The first independent rate-q reset before T has mass
`p_T=1-exp(-qT)`. Dividing by p_T makes its time marginal
`q exp(-qt)dt/p_T` on (0,T). Both normalized records have this same
time marginal and the same independent H receiving marginal. Relative
entropy disintegration therefore averages only the position entropy,
with the exact factor q/p_T in ACE2.1.

For real a,b,
`1+(a+b)^2 <= (1+2a^2)(1+2b^2)`. Apply this with
`a=delta_x/(pi lambda t^2)` and `b=delta_v/(pi lambda t)`.
Dropping `exp(-qt)<=1` and extending the two nonnegative integrals gives
the constants in the source. Explicitly, integration by parts yields

    integral_0^infinity log(1+A^2/t^4)dt
      =4 A^2 integral_0^infinity 1/(t^4+A^2)dt
      =pi sqrt(2A),

    integral_0^infinity log(1+B^2/t^2)dt =pi B.

Here `A=sqrt(2)|delta_x|/(pi lambda)` and
`B=sqrt(2)|delta_v|/(pi lambda)`. Thus the sum is precisely

    2^(3/4) sqrt(pi |delta_x|/lambda)
       +sqrt(2)|delta_v|/lambda.

The formulas include A=0 or B=0 by continuity. The logarithmic
singularity as t tends to zero is integrable, so there is no hidden
positive lower cutoff on the reset clock.

For normalized densities P,Q, let their Hellinger affinity be
`A(P,Q)=integral sqrt(dP dQ)`. Jensen gives
`A(P,Q)>=exp(-KL(P||Q)/2)`, while Cauchy--Schwarz gives
`TV(P,Q)<=sqrt(1-A(P,Q)^2)` in the convention
`TV=sup_E|P(E)-Q(E)|`. Their common mass is 1-TV. Multiplication by p_T
therefore gives the first inequality of ACE2.3. The second follows from

    1-sqrt(1-z)=z/[1+sqrt(1-z)] >= z/2,

with z=exp(-D_T). All common-mass and probability normalizations agree.

## ACE3: actual finite-rate sublaw and losses

A state-dependent added residual of rate at most M can be implemented
by an independent rate-M proposal clock with predictable thinning.
Conditioned on no proposal before T, an event of probability exp(-MT),
the path up to T is exactly the additive path. The event is independent
of both that path and the independent reset clock/mark. Thus each full
record measure dominates `exp(-MT) mu_i`. Their meet dominates the
common submeasure obtained by scaling `mu_0 wedge mu_1`, which proves
ACE3.1 with one factor exp(-MT), not its square.

Deleting records on a further event subtracts a positive measure from
each record law. Common mass can decrease by no more than the sum of
the two removed masses. This argument does not itself supply small
exit probabilities or cap losses, and the source expressly leaves
those budgets to the intended cylinder. Likewise it does not assert
a globally bounded reset/kernel likelihood ratio at unbounded source
velocities.

The two limitations are necessary for this proof: an infinite-rate
state-dependent residual has no positive no-proposal event, and a
general state-dependent residual is not an independent common
convolution of the baseline. No wider conclusion is certified here.
