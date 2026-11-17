# Independent audit of the PCJ27 pure-color and power-potential tests

Date: 2026-11-17 UTC. Reviewer: `/root/joint_current`.
Target: `notes/root_pure_color_cones_and_power_potential_jet_obstruction.md`,
PCJ27 v1, blob `979cad3a8c6ead8d7ebc7f19fee19f3d29f4bd59`.
Result: **NO_GAP_FOUND** at the explicitly pointwise/all-jet scope.

## 1. The abstract cone implication

Every admissible two-color state splits into two states in its pure-color
cones. Convexity at their doubled values gives PCJ1 exactly; homogeneity
is not needed because the function vanishes on the WHOLE pure-color
cones. A continuous nonnegative such convex function is consequently
zero on the entire admissible cone.

The proposed all-jet sufficient criterion PCJ2 implies local
semiconvexity `Hess Q_epsilon>=-C_K epsilon Id`. Locally uniform
convergence passes this distributional bound to the limit, giving
convexity on the interior. Continuity up to the cone boundary extends
that conclusion. The hypotheses concerning fixed compact jets and
pure-color boundary convergence are written; they are not claimed
to follow from a native chronology. The criterion cannot admit a
nonzero order-one positive conditional-variance limit.

## 2. Independent reconstruction of both quadratic forms

Differentiating the physical and copy powers and integrating by parts
gives PCJ3 with the displayed copy-minus-physical sign. For an affine
variation of the linear numerators, `P''=0` and `u''=-2g u'`.
Consequently differentiating `P^p q_p(u)` twice gives

    P^p [p(p-1)q_p g^2+2(p-1)q_p' g u'+q_p''(u')^2],

which verifies the important mixed coefficient in PCJ5. Directly
differentiating PCJ4 gives PCJ6.

At `u=1/2,u'=1`, one has
`P_i'/P=g/2 +/-1`. The sum of the colored squares in PCJ3 is therefore

    2^(2-p)[(A_*-theta)(g^2/2+2)+Delta g].

Subtracting it from the total square gives PCJ9. With
`g=-epsilon^(-1/2)` and
`2^(2-p)=2-2epsilon log 2+O(epsilon^2)`, the density current is
`P^p[Delta sqrt(epsilon)+O(epsilon)]`, whereas the density risk is
`P^p[epsilon log 2+O(epsilon^2)]`.

For the potential Hessian, `q_p(1/2)->Delta^2/4`,
`q_p'(1/2)->0`, and `q_p''(1/2)->-2Delta^2`. The first term in
PCJ5 tends to `Delta^2/4`, its mixed term vanishes, and the last
term tends to `-2Delta^2`. This proves the claimed negative limit
`-7Delta^2/4`. For every fixed nonzero contrast and fixed finite M,
these signs are strict for sufficiently small epsilon.

Thus every nonnegative multiplier of that Hessian contributes a
nonpositive right side, while a fixed `C kappa R_p` is smaller than
the positive current by a factor of order `sqrt(epsilon)`. PCJ12
indeed fails for arbitrary such multipliers, not just for one chosen
normalization.

## 3. Same-prior Gaussian realization and exact limits of the result

The masses in PCJ13 satisfy `w_i phi(m_i)=constant`, so at y=0 the
two observed densities are equal. Their log scores are exactly
`m_0=g-2,m_1=g+2`, giving the prescribed total score and posterior
derivative. The unit Gaussian covariance fixes kappa=1. The small
common density multiplies every compared expression by the same
positive `P^p`, so it does not weaken the strict sign comparison.
The coefficient label remains fixed at its own original-color atom;
no independently refitted label enters.

The optional balanced-mass extension is valid at each fixed epsilon:
halve the old masses and put each color's missing mass at sufficiently
remote atoms. Their Gaussian values and first derivatives at zero
tend to zero, and the strict inequalities persist by continuity.
No uniform compact support or positive-age native realization is
claimed.

The conclusion is an all-jet/integrand obstruction. Integration by
parts, other spatial terms, true receiving currents, and native
restrictions can change an integrated inequality. This audit does
not turn a single adverse jet into an integrated or target
counterexample, and does not alter SFF's selected fine-face result.
