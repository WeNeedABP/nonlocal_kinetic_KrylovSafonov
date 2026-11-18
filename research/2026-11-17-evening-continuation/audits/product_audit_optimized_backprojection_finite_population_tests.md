# Independent audit of the output-integrated optimizing-row tests

Date: 2026-11-18 UTC. Auditor: `/root/product_current`.
Candidate: **OBC28 v1**, `notes/receiving_optimized_backprojection_finite_population_tests.md`.
Candidate Git blob: `4ac49a73e5f7ca7e0181b43c849fdb0b28baa7ed`.
Verdict: **NO_GAP_FOUND in the stated finite-population, finite-mark scope**.
The full-stable/native comparison and the target are not decided by these tests.

## 1. The current and the two-source saddle

I reconstructed the first variation with the Gaussian output integrated BEFORE the source coefficient is chosen. The coefficient at a given sender is the single backprojection (c_i(z)); its two receiver values are (c_i(z+h)) and (c_i(z-h)). Consequently OBC3 contains the one common auxiliary (q) multiplying the full paired cost, while the original PDE coefficient (k) multiplies the sender-held-fixed tangent. Replacing (k) by (q) there would indeed change the equation.

For the symmetric two-atom prior the two Gaussian densities cross only at zero. Hence the active loss coefficients are the complementary half-lines, and their backprojections are precisely the two Gaussian distribution functions in OBC4.

With (r=(c/2)(c_+^{-1}+c_-^{-1})) and the two receiving amplitudes in OBC5, direct substitution gives

    c_+ u_+^2+c_- u_-^2=2c u^2,
    u_++u_-=2u sqrt(r).

This proves A=0 and the factors B=4cu^2(sqrt(r)-1)/delta^2 and J=-2kcu^2(sqrt(r)-1)/delta^2. It also confirms that the negative effect is not an outputwise minimization: the same two receiving amplitudes work for the entire output integral.

At fixed q the exact quadratic minimizers are u_sign=(k/q)(c/c_sign)u, with paired value (cu^2/delta^2)(2k-q-k^2r/q). Its maximum is at q=k sqrt(r). This lies strictly inside the allowed enlarged interval for all sufficiently small h, because every k in [lambda,Lambda] is strictly inside [lambda/2,Lambda+lambda/2]. The cap also remains legal at fixed u<delta by continuity as h tends to zero. Thus the claimed saddle equality, including constrained amplitudes for sufficiently small h, is correct.

The reciprocal Taylor expansion gives
(r-1=h^2[(c'/c)^2-c''/(2c)]+O(h^4)).
At the correct rare tail of the Gaussian half-line these derivatives are R_0/epsilon and A_0 R_0/epsilon^2, with R_0/A_0 tending to one. The ratio in OBC8 therefore grows like A_0^2/2. Both mass-1/2 source contributions agree, so the normalization by the full min-risk in OBC8 is correct. Increasing Gaussian variance has positive derivative, as stated.

## 2. The four-source constant-reservoir test

I checked the decision set for ALL y>0, not only near the central crossing. After inserting OBC9, the wrong-side/main-side mixture ratio is

    theta (a/b) sinh(by)/sinh(ay)<theta<1.

This follows from strict increase of sinh(s)/s on positive s. Reflection gives the complementary negative half-line. There are no outer decision components.

The common amplitude choice in OBC10 makes
((C+c_+)u_+^2+(C+c_-)u_-^2=2(C+c)u^2).
Thus the full cost curvature including the constant reservoir vanishes, and OBC11 follows from the original tangent term. In particular, the two receiver choices in Sections 2 and 3 are intentionally different: the first is the saddle choice, whereas the second uses equal receivers to isolate the original coefficient-weighted curvature.

Writing (d=C+c) and
dbar=d+(h^2/2)c''+O(h^4) gives

    2k d [1-sqrt(d/dbar)]=(k/2)h^2 c''+O_C(h^4).

Summing the actual masses therefore yields
(u^2/delta^2) h^2 m a phi(a) (lambda-Lambda theta).
This is strictly negative for the declared theta, and its leading coefficient is independent of C. The fixed-h limit as C tends to infinity also gives exactly (kJ_hc). The unweighted curvature remains positive, so this construction does not contradict ordinary Gaussian concavity.

## 3. Scope, field realization, and barriers

The six or twelve prescribed locations can be kept distinct by shrinking h. Positive amplitude buffers allow one smooth common raw scalar field and a smooth original source coefficient with the asserted values. This is a frozen configuration; no entire native solution strip is constructed.

The barrier identity OBC14 follows directly from
u=s_i W+constant-B:
(Tu=-L_{k^*}u+s_i g_j-(T+L_{k^*})B).
Its first-variation contribution has the displayed sign. A phase-constant barrier can still have a nonzero time derivative, so that term cannot be erased by the finite spatial interpolation. BSH's uniformly controlled decreasing-time barrier must retain it.

The note explicitly keeps the limitations that matter here: a near-cap sender imposes an h restriction; full stable integration introduces cap/transition marks; original time evolution and initial fidelity are extra requirements. The finite-mark test therefore blocks the proposed unrestricted scalar comparison but does not rule out a full-mark comparison using those additional native constraints.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
