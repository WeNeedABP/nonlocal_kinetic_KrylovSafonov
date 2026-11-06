# Parent reconstruction of identical-multiplier order discontinuity

Date: 2026-10-27. Reviewer: /root.
Frozen source: projected_occupation_order_discontinuity_20261027a.md (OPO),
5355b5b89fa73df00258ba40a4b50f349c959836.
Named input: the already checked kinetic two-scale extension VPO,
9d38b368a022afdbb60f60ebd46220b0a90b94b2, and its saved VRS microscopic
invariant/core construction.

Verdict: NO_GAP_FOUND in OPO1--OPO5 in the stated scope. The reviewer
read the complete proof and independently reconstructed the new
order-derivative estimate and every transfer below. This is written
mathematical scrutiny, not formal verification. It does not certify
a failure of the target or of parameter openness.

## 1. Uniform order derivatives and the microscopic recurrence

On a compact order interval I inside (0,2), the stable constant c_sigma
and its first two derivatives are finite by the Taylor bound near zero
and the integrable logarithmic tails. After z=k w, the shell fraction
r_k is an integral over [k r_*,2k r_*], divided by c_sigma.
The integration set is independent of sigma. Bounding it by the full
absolute logarithmic integrals gives first and second derivatives
uniformly in k. In particular T_sigma is differentiable in the
l-infinity operator norm, as the proof requires.

For k=1 the original small shell gives

    r1'/r1 >= log(1/(2r_*))-sup_I |c_sigma'/c_sigma| >= 1.

Choosing r_* sufficiently small is legitimate before the amplitude
and finite frequency lists are chosen. The resulting minimum of r1
on I is small but strictly positive, which is all that is needed.

The actual circle kernel a+eta cos(y) on that shell remains positive.
It is realized by additive small jumps and finite larger proposals.
Its unchanged large increments provide the uniform circle reset and
invariant-law uniqueness. Reflection commutation then gives an even
invariant law. Stationarity at cos(k y) is exactly

    m_k = -theta r_k(m_(k-1)+m_(k+1)),  m_0=1,
    theta=eta/(2a).

Thus m=-theta r1 (I+T)^(-1)e1. The bound ||T||<=2theta<1
identifies its unique bounded solution with the actual moment sequence.

## 2. The remainder derivative is paid

Writing D=(1-2theta)^(-1), differentiation gives

    ||m'|| <= theta D r1' + 2 theta^2 C_I D^2 r1.

This uses r1'>0; there is no missing absolute value in that term.
For b=-m1=theta r1(1+m2), the bounds for m and m' imply

    b' >= theta r1'[1-2theta D r1]
          -2theta^3 C_I D^2 r1^2
       >= theta r1'[1-2theta D-2theta^2 C_I D^2].

The last step uses r1<=1 and r1'>=r1, so
r1^2/r1'<=1. With theta<=1/16 and
theta<=1/(8 sqrt(C_I)), D<=2 gives losses at most 1/4 and 1/8.
The stated factor 1/2 is therefore safe. This verifies the derivative
of the entire Neumann inverse, rather than only its leading term.

The additional theta<=kappa/(4a) gives eta<=kappa/2. Thus each fine
shell stays strictly above lambda and below a+kappa, while the separate
coarse gate also stays below a+kappa<Lambda.

## 3. Product gate, finite choices, and the common cutoff

The two invariant means differ by at least c_bias epsilon. The gate
thresholds lie one quarter of this difference from the respective
means. Since each bounded microscopic observable has variance at most
one, N>=128/Delta^2 makes each product-law classification error at
most 1/8. The gate and the entire multiplier are identical for both
orders within a pair.

The separated-shell construction invokes VPO's two-scale limit only
at a fixed order, a fixed epsilon, and a finite number of already
chosen shells. The same successive finite choices approximate both
orders. No simultaneous infinite-frequency limit or uniform-in-N
homogenization rate is required.

The final cutoff repair is made in the multiplier itself, below every
selected shell. Its radius is common to the two orders and chosen
after both finite lists have been fixed. At either order the removed
additive small-jump variance tends to zero. Bounded-perturbation
semigroup convergence for the fixed finite remainder then pays the
additional projected-source error. The actual repaired laws retain
their explicit unique construction.

## 4. Projected detection and the exact logical conclusion

The additive-limit position characteristic function integrates the
velocity exponent over the remaining flight time. For the common
even initial velocity density, its initial characteristic factor is
at least cos(1) on the observation interval. The gate averages differ
by at least 3/4, yielding a fixed strictly positive cosine gap.

The remaining explicit additive formula is uniformly Lipschitz in
sigma on the compact order interval, uniformly over gate averages
in [0,1]. It can therefore absorb the small bare order change while
retaining half the coarse-rate gap. Uniform moment tails pay one
fixed killed-box localization, with no dependence on the shell count.

The same multiplier still satisfies PEC's smooth-test estimate of
order epsilon: centered Taylor differences supply the finite
logarithmic radial integrals. The example shows that this test-level
continuity cannot be upgraded to an operator-uniform projected-law
continuity modulus.

Crucially, the multipliers vary with the sequence index. There is no
claimed discontinuity at one fixed multiplier, no loss of starting-point
Holder regularity for one kernel, and no contradiction to the audited
classical-to-viscosity openness theorem. The kernels even belong to the
position-independent subclass where a Holder theorem is already saved.
