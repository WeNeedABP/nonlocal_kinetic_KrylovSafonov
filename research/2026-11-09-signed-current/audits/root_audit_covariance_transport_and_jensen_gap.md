# Root audit of covariance transport and the label Jensen gap

Date: 2026-11-09 UTC. Auditor: `/root`.
Frozen source: CTJ,
`notes/covariance_transport_and_linear_label_jensen_gap.md`,
blob `fc1c2b70cc772bb32d4d8de868738af9bc837bd2`.

Verdict: **CHECKED in its stated conditional covariance and algebraic
scope.** The corrected-functional proposal is conditional; the matching
full-current inequality is not proved.

## Covariance equation

For covariance `2Theta`, the identity
`y_v g_Theta=-2(Theta grad g_Theta)_v` gives exactly
`-2Theta_xv partial_xx-2Theta_vv partial_xv` in one dimension.
The covariance directional derivative of the colored overlap is the
same contraction with its density variations. Moving this term to the
left gives CTJ3 with its displayed sign. The trace of the induced
linear map on symmetric matrices is `(2d+1)tr B=0`, so CTJ4 follows
without an omitted zero-order term. Summing the two off-diagonal
directions `sym(e_alpha tensor e_beta)` agrees with the Frobenius
divergence convention; it is not isotropic differentiation of a trace.

The segment-label ellipticity in CTJ5 remains a separate input. A
Gaussian copy alone has not supplied its upper pointwise bound. A fixed
Student factor instead leaves its own mixed flux. Both limitations
are stated explicitly, so the covariance equation does not silently
replace the full physical current.

## Jensen estimate

At one output normalize `x_i=P_i/bar P_i` and
`r=product x_i^a_i`. Then `E x_i=1`, `E r<=1`, and the normalized
linear-potential difference is exactly
`E sum a_i A_i(x_i-r)`. Weighted arithmetic-geometric mean with
the extra constant input of weight `1-p` gives CTJ9. Subtracting
its intermediate bound from `1-p+sum a_i x_i-r` leaves
`(1-p)(sqrt(r)-1)^2`, which fixes the direction of the inequality.
Also `E sum a_i(sqrt(x_i)+sqrt(r))^2<=4p`.
Cauchy--Schwarz proves the constant `2M sqrt(p)` in CTJ7.
Integrating once more gives CTJ10. For a nonconstant output weight,
the additional `K^*w-w` terms recorded in the source are necessary;
no full stable-tail weight estimate was inferred from local scores.

## Joint concavity and its actual size

Along an affine line in `(P,N)`, write `dP_i=P_i s_i` and
`A_i'=T_i`. Direct quotient differentiation gives
`A_i''=-2s_i T_i` and `R''=-RF`, where
`F=sum a_i s_i^2-(sum a_i s_i)^2`.
Differentiating `Q=R(C_0-sum a_i|A_i|^2)` gives exactly CTJ13.
The cross term is bounded by
`4M sqrt(F T/(1-p))<=4M^2 F/(1-p)+T`.
Since `sum a_i|A_i|^2<=pM^2`, the chosen `C_0` leaves
`Q''<=-R(M^2 F+T)`. The bounded-label cone is convex, so this
directional Hessian proof gives joint concavity throughout that cone.
The independent differentiation of the linear potential gives CTJ15.

The upper and lower bounds CTJ12 and the weighted fine-face estimate
CTJ16 follow directly. In particular the concave correction has size
`O(M^2 E)`, even though its subtracted quadratic part has size
`O(pM^2 E)`. The proposed normalized quantity
`E-KQ/(1+KC_0)` is at least `E/(1+KC_0)` and at most E, so its
positivity and fine face are correct under the *separately required*
signed differential inequality. Neither concavity nor the square-root
Jensen estimate proves that differential inequality.

No covariance-boundary payment, common-flow comparison of all original
mark labels, or unrestricted kinetic Holder estimate is asserted or
established by this audit.
