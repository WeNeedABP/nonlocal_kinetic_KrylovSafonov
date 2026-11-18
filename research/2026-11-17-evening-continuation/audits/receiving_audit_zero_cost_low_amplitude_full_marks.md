# Independent audit of the all-mark zero-cost low-amplitude construction

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Candidate: ZLC28 v1,
notes/product_full_mark_zero_cost_low_amplitude_current.md,
blob 116eb49d31e8cb43a4c536d86531ba46de722484.
Verdict: **NO_GAP_FOUND at the written one-time source-current scope.**

## Ellipse, cap and common field

Lagrange multipliers give the stated unconstrained ellipse maximizer. For h>0, c_plus increases and c_minus decreases. Therefore y0^2=2c/[c_minus(1+c_minus/c_plus)] increases strictly from one to infinity, so there is a unique transition y0=2. The constrained branch y=2 and its positive x agree with the unconstrained formula at that transition.

The harmonic-mean point has sum two, lies strictly inside the square, and has cost strictly less than 2c by Gaussian log concavity. Thus the maximizing sum is strictly greater than two for every nonzero mark. This argument does not omit the large marks.

The angular smoothing stays on the cost ellipse exactly. On a compact transition neighborhood the sum excess has a positive minimum, so a sufficiently close smoothing preserves positivity and the relaxed cap three. Taking u_s strictly below delta/3 and retaining a sufficiently small buffer leaves the actual coordinate cap and raw interval valid. Near zero the reflected formulas are smooth: switching h to -h exchanges the two unconstrained components. At large marks the binding formula is smooth. No output-dependent receiver is introduced.

## Complete current and the native drift ratio

For a paired generator L_k u=(k/2)int delta_h^2 u nu, the sender time jet is T u=-(k u_s/2)int D nu. The actual square tangent is 2u_s/delta^2. Their product, summed over the two source masses and their active backprojections, is exactly

    J=-k E int D nu.

Every auxiliary-row receiving curvature is exactly zero on the ellipse. Thus there is no missing factor two, and no uncounted convex birth.

For the actual constant q_high at the two occupied sources, b_q u=(q_high-k)u_s int D/2 and A_u=u_s int D. The sourcewise SAC bound follows from q_high-k>=lambda/2. The positive native square tangent equals (q_high-k)E int D, giving exactly the stated ratio -J/[native tangent]=k/(q_high-k).

This ratio is a genuine relation between the bad full current and favorable native drift at the snapshot. It is not an integrated excursion bound, and the candidate correctly retains that distinction.

## Full stable integral and size

The local symmetric expansion gives D=O((A+1)^2 b^2 h^2); the global relaxed cap bounds D. This yields absolute integrability for every 0<sigma<2. On bh=t/A with t in [1/4,1/2], the Gaussian tail ratios converge uniformly to exp(plus/minus t). The unconstrained branch remains below its cap there, and the sum converges to 2sqrt(cosh t), giving the claimed positive annular lower bound. The quadratic/local and bounded/tail split gives the matching upper scale [b(A+1)]^sigma.

## Scope retained

Only the native inequality at the actual occupied source points is proved. No fixed future-strip original PDE solution, later receiver-state SAC inequality, or original near-cap initial law is supplied. The deterministic barrier's actual time derivative is separately retained. These omissions are stated limitations rather than hidden premises.

This diagnostic applies to the minimum of two squared feature channels. It does not automatically apply to the complete optimized interval Bayes risk, whose source-label KKT subgradients and dominant-source kink arrivals are different. That is a distinct current under active investigation.

No repair is requested.
