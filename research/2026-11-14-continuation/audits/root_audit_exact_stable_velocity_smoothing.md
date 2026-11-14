# Independent written audit of exact stable velocity smoothing

Date: 2026-11-14 UTC. Reviewer: /root.

Reviewed SVS v1, `notes/exact_stable_velocity_smoothing_and_native_age_derivative.md`, exact Git blob `9dce9829c633bccbe2fe62fb62fa0976eafd9fa4`. This is a written mathematical review, not formal verification. The inherited NGB/NLA inputs retain their previously stated scopes.

## Kernel proof

The Gaussian frozen-row bound is uniform in its variance. Near the Gaussian scale, splitting marks at that scale gives the required scale power. Far from the center, the inner paired Taylor integral is bounded by a polynomial consequence of Gaussian decay, and the outer incoming integral uses the full Gaussian mass. The L1 paired estimate integrates to C r^(-sigma/2), also for signed even rows. Thus positive subordination is legitimate in L1 by the explicitly computed negative subordinator moment.

The subordinator construction uses only its positive Levy measure and the elementary Laplace integral. Its negative-moment formula gives precisely the powers used for Gaussian derivatives. The resulting frozen-row stable kernel H is even, has zero integral, and is bounded by C nu uniformly in the reference age. For q=1 its semigroup derivative is valid pointwise by Fourier inversion at each positive age. The off-origin initial limit is zero, because the Gaussian kernel at a fixed nonzero point is bounded as a function of variance and vanishes at variance zero. Integrating the uniform derivative bound gives p_a(y)<=Ca nu(y), with no circular appeal to a stable heat-kernel estimate.

The relative derivative proof also passes. The subordinator tail estimate follows directly from its Laplace transform. Integration of the absolute derivative of r^(-(d+k)/2)exp[-|y|^2/(C r)] against that tail gives the stated far derivative bound. For the lower bound, one jump of size in [R,2R], no other jump above R, and a small-jump sum at most R have combined probability at least cR^(-sigma/2) for large R. On that event the Gaussian variance lies in [R,3R]. Compact positivity and scaling complete the lower bound. Dividing the near and far bounds yields SVS9.

## Native application and age derivative

SVS14 is the exact same centered ground identity as VSC, with the row held frozen at the original sender. SVS15 uses the positive kernel bound rather than an absolute receiving-curvature estimate. The full Student potential bound gives comparison of P_a g with g on every fixed finite age interval. These facts justify the signed-row duality leading to the curvature estimate for F_a.

In SVS21, the original field F is held fixed at the same physical (t,x) while the independent smoothing age varies. The algebra is exact:

    partial_a F_a = (g/g_a) C_a^1 F
                       +(F-F_a)(L_0 g_a/g_a).

The first term is bounded by the original A_gF, and the second by Ca A_gF times a uniformly bounded potential. Hence the total reference-age variation on 0<a<=A is paid at the original sender. No inverse-age singularity is introduced. There is no identification of this parameter with physical time or source age.

## Conclusion

No gap found in SVS v1. It extends the positive velocity-smoothing interfaces to the exact isotropic stable semigroup at every order 0<sigma<2 and supplies a useful linear variation bound in its independent age. It does not control a later spatial position, transfer work to a hybrid continuation, or prove a stopping-time trace of A_gF. Those limitations remain material to the target.
