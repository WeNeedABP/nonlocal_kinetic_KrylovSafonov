# Audit of the homogeneous maximizer-compression calibration

Date: 2026-11-04. Auditor: /root/core_response.
Source: `challenge_homogeneous_maximizer_compression.md`,
Git blob `6a20a2913ef99f249154da646d2af908cea4a15d`.
Disposition: **NO_GAP_FOUND in the stated auxiliary calibration.**

The source-zero field, exact winner map, measure pushforward, and
confinement passage were reconstructed independently.

1. Choosing \(\theta>\max(0,\sigma-1)\) makes the bounded
\(C^{1,\theta}\) potential have uniformly integrable absolute paired
stable curvature. The Cantor measure has dimension \(\theta\), and its
distribution function is \(\theta\)-Hölder by the elementary
construction-interval mass estimate. Even extension causes no
regularity issue at zero because the distribution function vanishes
on a neighborhood of zero.

2. The scaled smooth background contributes
\(R^{2-\sigma}L_0q(v/R)\). Since \(2-\sigma>0\) and \(L_0q(0)>0\),
one fixed sufficiently large \(R\) makes it dominate the bounded
Cantor-potential generator on the full source neighborhood. Convolution
commutes with the absolutely integrable paired operator and preserves
the displayed positivity bounds on the smaller neighborhood.
The smooth reciprocal row, joined by a cutoff to the constant row,
therefore remains between the fixed constants \(1/2\) and \(2\).
The equation for \(W_{\rho,n}\) then cancels exactly; no source estimate
has been substituted for an identity.

3. The mollified potential remains nonnegative with minimum at zero
by the unimodal-convolution argument. It is convex on the compact
winner neighborhood. The fixed large quadratic penalty excludes
all other global competitors. Hence the unique winner solves
\[
c=v+\psi_n'(v)/(2b),
\]
and the uniform \(C^1\) convergence of the potentials gives uniform
convergence of the inverse winner maps on the stated center interval.
The winners lie strictly inside the original source ball.

4. The inverse limit map
\(\Psi(v)=(1+1/b)v+\kappa C(v)/(2b)\) is a continuous strictly
increasing homeomorphism. Pushing Lebesgue measure on its image through
\(\Psi^{-1}\) gives precisely its Stieltjes measure:
\[
(1+1/b)\,dv+\frac{\kappa}{2b}\,\mu_K.
\]
Both the positive singular mass and the positive Lebesgue component
are therefore present. The former rules out uniform integrability
of the smooth winner populations, while the latter prevents this
example from ruling out a lower common-part argument.

5. In the homogeneous field the paths are exactly
\(x_n(t,c)=t\beta_n(c)\). Their limit charges the spacetime-null set
\(\{(t,x):1/2\le t\le1,\ x/t\in K\}\) by \(\kappa/(4b)\).
Thus the asserted failure is for time-position occupation itself,
not merely for the velocity winner population.

6. With the literal confinement added at amplitude
\(\rho_n\zeta_n\), its transport derivative vanishes and its original
source and full absolute curvature are \(O(\rho_n\zeta_n)\).
On the fixed winner compact its normalized second derivative is
\(O(\zeta_n)\), so the strict convexity of the quadratic objective
survives. The minimizers converge uniformly in the retained compact
variables. Their path velocities consequently converge uniformly
to the homogeneous \(\beta(c)\), which proves the same occupation
limit without any uniform derivative bound on the winner maps.

The one-color oscillation is \(O(\rho)\), so the construction lacks
the sharp low/high anchors separated by a fixed normalized distance.
Its original equation is asserted on a fixed velocity source ball,
not on the expanding native cylinders. These omissions are correctly
stated and are essential to its scope.

The calibrated conclusion is valid: NET's source, buffer, exact
gradient, and one-color budget premises do not imply an upper
occupation-density estimate. The calculation leaves open a lower
coverage or common-part theorem for the sharp two-color family.
