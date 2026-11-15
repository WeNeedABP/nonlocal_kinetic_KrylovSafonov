# Root audit: conservative evolution of the critical reference kernel

Date: 2026-11-15 UTC. Auditor: /root.

CANDIDATE_VERSION: KCO version 2,
`notes/lag_critical_reference_kernel_has_a_conservative_convolution_flow.md`,
exact Git blob `7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: The root read the complete candidate,
reconstructed its rational reciprocal approximation, compound-Poisson
Laplace transform, infinite-kernel convolution identity, and both bridge
factorizations. The author and root exchanged corrections before version
2: the actual soft-exponential terminal and b_*>AH are explicit, and the
root proposed and derived the coefficient-one clock in Section 9. Thus
this is a separate derivation of Sections 1--8 and a collaborative written
check of Section 9, not an independent blind audit of that last section.
It is neither formal verification nor external expert review.

SCOPE_CHECKED_AND_NOT_CHECKED: KCO1--22, including the conditional transfer
of the inherited native fine classifier and buffered source floor. The
original physical-current transfer is a separate obligation, addressed in
the companion fixed-ground note. No estimate for terminal dilation, no
common transition in observed F for the velocity bridge, and no target
regularity theorem are certified.

VERDICT: NO_GAP_FOUND within this scope.

## Reciprocal representation and the full reference channel

The finite exponential approximations have mass one, first moments tending
to one, and G_n(0) tending to infinity. The zeros of their Stieltjes
transforms interlace the poles. Their strictly negative derivatives give
negative residues for 1/G_n, hence positive c_j in

    1/G_n(x)=x+a_n+sum c_j x/(x+s_j).

The constant identity a_n+sum c_j=int t nu_n(dt) is essential. It bounds
the representing masses. On compactifying [0,infinity], r(0+)=0 removes
an atom at zero, while r(x)-x->1 removes mass at infinity. The resulting
rho is a probability on the OPEN positive half-line. No unproved
Bernstein-function theorem or finite mean of its reciprocal scale is
needed.

The proposed Levy measure has total mass log(b/a), and its Laplace
exponent is precisely int_a^b r(tx)dt/t. Its deterministic clock b-a and
compound-Poisson part therefore give the stated probability Q_(a,b).
This also proves the composition law. The added resolvent jump rate is
exactly 1/a, not a removable lower-order error at small age.

One can make the infinite-mass Fourier step entirely explicit. For a
Schwartz test phi, interchange Q_(a,b), the positive age integral, and
phi by first replacing phi with its absolute value. The physical pairing
is finite since K_a is bounded and phi is integrable. On the Fourier
side the absolute majorant is |hat phi(xi)| E_1(a psi(xi)); this is
integrable because the singularity at zero is logarithmic and the
multiplier decays at infinity. The Fourier transform is therefore the
ordinary product hat Q_(a,b) E_1(a psi)=E_1(b psi). This avoids multiplying
an arbitrary tempered distribution by a nonsmooth multiplier. Both
convolutions are continuous finite functions at fixed positive age, so
the distributional equality is pointwise.

The generator identity is also legal on the displayed kernels: their
bounded derivatives at positive age give the small-mark integral, and
their boundedness gives the large-mark integral. The positive resolvent
mixture has mass one. Integrating L_0 p_t=partial_t p_t by parts gives
L_0 K_a=-p_a/a+H_a, with the stated sign. Thus
R_a K_a=K_a-aH_a is positive and the age bulk is retained exactly.

## Finite bridges and native scope

Both factorizations follow by positive Fubini. For a fixed terminal, the
intermediate kernel acts on the INPUT, with normalizer Z_b(v); it changes
the prior. For the coevolving terminal, K_a*k_a=Z_* and the common Doob
transition acts on W. The candidate correctly refuses to call this a
common observed-F transition when X is hidden.

For the actual soft terminal, Z_* is comparable to <v>^-d. The lower
bound uses one compact terminal ball; the upper bound splits near the
origin in the convolution variable and its rapidly decaying complement.
The two-part moment estimate uses p<=d exactly in the far part. It gives
the required weighted first displacement moment even for d=1 and
sigma<1; it does not require an original first velocity moment. The
parent marginal is exactly g(V)mu, so the inherited bad-parent fidelity
and finite-prefix classifier inputs are unchanged. The source lower
bound uses compact positive reference ages and the actual two-color
birth assumption. These conditional interfaces do not prove a signed
reaction estimate.

## Actual characteristic and critical clock

Along a=A tau, the derivative of K_a contributes -L_a/tau. The ballistic
y transport contributes -sigma L_a/tau-D_k/tau. The derivative of k_a
contributes -A E[(A_a k_a)/k_a times loss]. The fixed ground g/Z_* has
no age derivative. These give KCO20 with all three signs.

The soft terminal satisfies L_0 k_*>=-Ck_*. Probability convolution
preserves this inequality; stable semigroup differentiation gives
P_t k_a>=exp(-Ct)k_a. Substitution into the full resolvent yields

    A_a k_a/k_a >= -C-(1/a) int aC/(s+aC)rho(ds)
                 =-r(aC)/a.

The factor A/a=1/tau then gives KCO21. The logarithmic derivative of
E_1(CA tau) is exactly -r(CA tau)/tau. Its leading logarithm has
coefficient one. No multiple depending on ellipticity has silently
entered this clock. The remaining signed dilation D_k is still open.

ISSUES: No requested correction to the frozen version. The additional
physical-current lemma and every future native reaction estimate require
their own version-specific checks.
