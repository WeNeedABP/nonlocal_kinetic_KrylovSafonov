# Root audit: raw optimized moments and the endpoint logarithm

Date: 19 November 2026 UTC. Reviewer: `/root`.

Reviewed the complete RMO32 argument in
`notes/receiving_subquadratic_raw_optimizer_and_endpoint_log_bound.md`,
Git blob `7b2db2463e6aa4e2fad6881c1396a8e98f831071`.

**Verdict: NO_GAP_FOUND in the stated auxiliary scope.** This is a
written mathematical review, not formal verification or a resolution of
the unrestricted problem.

## Checks

1. The pointwise range for the signed hinge derivative retains the raw
overshoot. For `1/2<=u<=1`, the logarithmic derivative in RMO4 is decreasing
and its value at zero is exactly `-(2-r)/2`. This proves the claimed
compensated-power inequality. The separate `u>=1` estimate and reflection
cover the entire expanded decision interval without an eta/delta loss.
The constrained minimizer signs imply `lambda E[Y|y]<=0`, so the
compensation is actually usable at the SAME posterior optimizer.

2. Integration over the observation returns the original unconditional
overshoot moments. No conditional moment estimate is assumed. The integer
binomial bound uses `ceil(r(Q-1))<2Q` for fixed r<2 and large Q. The identity
`ell=|Y|^(Q/(Q-1))/2` gives the stated true-loss Ls bound for fixed s<2.
The constants are not uniform as s tends to two; the CMM32 counterexample
at the endpoint remains consistent with this result.

3. The causal commutator and exact kinetic scaling give the displayed
endpoint identity including its `-v.grad_x log p` term. The global first
score bound then yields `J_+<=C(1+|z|)log(3+|z|)`. Chernoff for the actual
bounded-jump law gives its own-noise exponential moment. This argument
does not substitute an unrelated output measure.

4. Integrating first over birth age gives the exact identity
`R C'(R)=sigma E_end(R)`. The cap estimates, the positive saddlepoint
formula and the bounded higher log derivatives imply `I_R/J(z_R)->sigma`.
The radius-1/R balls have logarithmic probability `-I_R+O(R)` and
relative J variation tending to zero. Thus moments above the rate sigma
diverge and the generic bounded-weight logarithmic coefficient cannot
be smaller than `1/sigma`. This calibration concerns arbitrary weights;
it does not assert saturation by a native optimizer.

5. The lower paired-kernel bound controls both the small removed marks
and the full annulus, giving `|J_(>r)|<=J_++C`. Holder with the actual
loss Ls bound therefore justifies full endpoint convergence as well as
absolute finiteness. The nonnegative regret identity is preserved. The
tail split at a multiple of `log(C/B)` proves the stated SAME-prior
endpoint bound `C B(1+log(C/B))/h`.

## Limits retained

This proves neither a fixed linear risk clock nor the sign of the
combined physical reserve minus endpoint. The scalar Osgood comparison
retains an exponential in a negative power of the fine age, and the
displayed noise-tail certificates do not dominate it at the generic
critical coefficient. Complete full-mark physical current and actual
history cancellations remain separate obligations. No theorem range or
target counterexample follows from this audit.
