# Independent audit of the subcritical diameter and high-shadow clock

Date: 23 November 2026 UTC. Auditor: /root.
Status: PASS under the whole-original-prior diameter hypothesis.

Reviewed SDH37, notes/repair_subcritical_prior_diameter_and_selected_high_shadow_clock.md,
exact Git blob e01edb62ea0ea94839df8bc902ebe81a4084523b.

The whitened log-Laplace identity and convexity of H hold for an arbitrary
finite prior, including one unbounded in the orthogonal directions.
Its directional posterior means lie in the convex hull of the original
projected support. Integrating their difference gives delta_h^2 H<=D*r,
where r=kappa*|w|. The integrated identity in D5 is valid as a difference
of finite relative entropies, without assuming finite differential
entropy of P. Gaussian data processing bounds each relative entropy
by M*|h|^2/2 and confirms the sign.

For the intrinsic-floor passive test, direct differentiation gives
the logarithmic derivative p(1-p)x^2(x+e)^(p-2)<=p and the nonnegative
second derivative p(1-p)x^2(x+e)^(p-3)*(p*x+2e). Convexity applied to
the paired logarithmic increment therefore gives D6, including its
two-slot factor. Backprojection and the exact original source/output
identity retain the negative-part inequality and give D7. The global
bounded test gives the last entry of min(p*r^2,p*D*r,1).

When p*D^2<=1, the two crossing radii are exactly D and 1/(p*D).
Integration of all three radial pieces gives the displayed p^sigma,
p*log, and p regimes with their stated D factors. In normalized
coordinates t=D*sqrt(p), these are p^(sigma/2) times a function tending
to zero at t=0. The D=0 case has a constant directional feature ratio
and zero base increment. No uniform constant as sigma approaches one
is required by the statement.

The selected residual keeps the signed term pi*c. At the actual raw
dual lambda, retaining only negative-curvature marks gives
Q*(A+lambda*|d|)_+>=Q*lambda*|d|-Q*A_-. Combining this with the original
capacity lower bound gives D12 exactly. On the stated high-shadow set
its first coefficient and full-J source margin are nonnegative. The
PHR colored down-curvature bound plus the complete base negative-part
bound proves D14; the global joint floor is not charged a second time.

Both posterior directional means lie in the same projected convex hull,
so the Fisher bound D15 is valid. The floored factor is bounded by x^p
since (x/(x+e))^(2-p)<=1. All constants asserted independent of c and
the intrinsic floor have the claimed scope.

This is a whole-prior result. Replacing the original prior by local
packets would change its posteriors and is not justified here. Nor does
the high-shadow residual estimate by itself pay low-shadow sources,
critical separations, the complete copy, or the native problem. Later
extensions require their own exact statements and audits.
