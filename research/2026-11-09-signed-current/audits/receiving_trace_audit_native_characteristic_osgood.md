# Independent audit: Osgood closing criterion on native characteristics

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Source: `../notes/native_characteristic_osgood_closing_criterion.md`,
blob `560e5bbde0ca2be5cb3c47d942c5b3647661ec6f` (NOC).
Result: **NO_GAP_FOUND in the stated conditional criterion**.

I read the full source and independently reconstructed the positive-error
measure correction, scalar comparison, endpoint passages, and age average.
I previously audited DCA; I authored supporting NDC and JGR. The scalar
Osgood argument and its measure/error treatment are independently checked
here. JGR is correctly used only as motivation, not as a transferred
full-current estimate.

## 1. Measure representatives and the entire error

Because `0<=r<=1/4`, the upper right side of NOC2 is a finite measure on
the characteristic: `a,b` are integrable and `Phi(r)` is bounded. In
distributions, subtracting its cumulative function makes `r` nonincreasing.
This supplies a bounded-variation representative. Its total negative
variation is also finite, since its positive variation is finite and
its range is bounded. Thus the right-continuous convention at the
countably many atoms is justified, rather than assumed differentiability.

For `E<=1`, the future tail `e((tau,L))` is right-continuous and has
measure derivative `-e`. Every positive atom of `dr` is at most the
corresponding error atom, so `y=r+tail` has only downward jumps. It
lies in `[0,5/4]`. On this interval `r log(8/r)` is nonnegative and
increasing. Therefore replacing `r` by `y` on the right indeed gives
NOC6. No positive error atom is dropped or moved to a nonmatching
physical endpoint.

## 2. Scalar comparison, zero case, and constants

For positive initial data the scalar equality has
`z=log(8/y)` satisfying `z'=-a-b z`. Variation of constants gives

`y(t)<=8 exp(int a) [y(epsilon)/8]^(exp(-int b))`.

One can also obtain this directly by the bounded-variation chain rule:
downward jumps of positive `y` become upward jumps of `z`, improving
its lower inequality. Values at zero are handled by positive initial
comparison and the Osgood divergence of `int dr/[r log(8/r)]`.
No positive solution can appear from zero under that scalar inequality.

The comparison solution need not remain below `5/4`; that bound is
needed only for the replacement `Phi(r)<=Phi(y)` in the actual path.
The scalar equation itself is globally meaningful for positive values,
and the displayed variation-of-constants bound remains valid.
Since the actual initial ratio is below one and `exp(-int b)>=theta`,
with `theta=exp(-K_b)`, the constant is exactly
`C=8^(1-theta) exp(K_a)`, as stated.

At the fine end the future tail increases to the ENTIRE error mass `E`,
while `limsup r<=f`. At the coarse end the tail tends to zero because
the measure is finite on the open interval. This proves
`r(L-)<=C(f+E)^theta` with the actual coarse limit. Atoms accumulating
at either end cause no extra mass loss. For `E>1`, the same bound follows
directly from `r<=1/4` and `C>=1`, so no common good-age selection is
needed. The proof does not infer equality of Bayes risks from weak
convergence or assume a uniform fine-face modulus.

## 3. Averaged error and exact research scope

Concavity of the power `theta in (0,1]` on the interval of length `L_0`
gives precisely the factor `L_0^(1-theta)` in NOC4. The already proved
native fine-face integral and the positive coarse floor then yield the
claimed contradiction if the FULL-current hypothesis NOC2 and the
averaged positive-error hypothesis NOC3 are established.

The criterion therefore genuinely allows integrable Osgood clocks,
including a logarithmic copy-age coefficient, and does not require a
pointwise-in-age small error. It does not admit a critical `1/tau`
clock, transfer a hidden-age law to DCA, or prove the remaining
coefficient-current estimate. The conditional status and exact
unresolved hypothesis are stated correctly.
