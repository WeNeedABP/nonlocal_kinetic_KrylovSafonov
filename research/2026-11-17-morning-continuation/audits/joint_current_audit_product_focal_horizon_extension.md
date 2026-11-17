# Independent audit of the product focal horizon extension and balance

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Verdict: **NO_GAP_FOUND** in the precise auxiliary scope of PHE27 v2.

## Frozen source and correction history

Audited source:
`../notes/alternative_product_focal_horizon_extension_and_direct_integral.md`,
PHE27 v2, blob **d2c00644fa2785ecb6699be08b630053ccec6c9e**.
The full v1 was read, all displayed calculations were reconstructed, and
the v2 correction was read and checked. V1 is preserved at
`../versions/alternative_product_focal_horizon_extension_and_direct_integral_v1.md`,
blob `0cec230d7a01bd7699f50a34d4c7ce0f3e40774f`.

The only correction requested in this review concerned the prose sign of
the characteristic integrating factor in Section 6. V2 now writes the
exact equation `r'-r/h=C-(b+d)/h` and factor `exp(-tau/h)`. Its intended
decaying source weight, order-h horizon limitation, and all earlier
identities are unchanged. No claim of a closed native current was added.

I previously authored SEE27 and independently audited APF27; this review
therefore checks a new application of the extension calculus, rather than
constituting an independent audit of SEE27 itself. The complete PHE27
argument and its new no-spatial-second-moment step are reconstructed below.

## 1. The conditional feature conversion is exact

At a literal product receiving prior, the projected receiver has density
`c(1+|w|^2)^(-(m+gamma)/2)` with `gamma=D+2sigma`. Conditional on projected
velocity w, the dummy velocity coordinates have mean zero and are independent
of the source `(X,I)`. Conditioning also on `Y=x+tau w` does not alter that
fact. Their cross term in the affine square is zero and their own square
is nonnegative, so their optimal slope is zero.

At fixed output y and positive tau, `w=(y-x)/tau`; hence the affine spans
of `(1,w)` and `(1,x)` coincide. PHE3 is therefore the same full-V affine
risk, with a different feature parametrization, not a new risk or projected
natural process. Integrating the full D-dimensional eta receiver gives
exactly the tail margin gamma and Student kernel in PHE4.

## 2. Positive horizons pay the conditional spatial Gram without E|x|2

For fixed `(tau,y)`, the function `(1+|x|^2)k_tau(y-x)` is bounded because
`m+gamma>2`. Its bound is locally uniform for positive tau and bounded y.
Thus the conditional affine Gram is finite even when the original spatial
second moment is infinite. Kernel positivity makes its null space equal to
the fixed affine relations of the original spatial prior. Reducing to that
fixed affine span yields a positive definite Gram at every output.

The relative first and second derivatives of the Student kernel are bounded
on compact positive-tau intervals by the stated inverse powers of tau.
Differentiating the finite conditional normal equations therefore projects
`e times a bounded score` onto the same finite-dimensional conditional affine
space. Its L2 norm is at most the corresponding score bound times the
conditional residual norm. The second differentiation uses the same bound
and the already controlled first derivative. Integration over y pays these
norms by the finite risk R_B, without integrating the possibly infinite
unconditional Gram trace.

This also justifies the global envelope calculation. For example the first
output derivative of the optimized risk density is the kernel score times
e^2, so its L1 norm is at most `C R_B/tau`. A spatial cutoff can therefore
remove the integrated Laplacian with a boundary error tending to zero.
Equivalent kernels on compact positive-tau intervals pay the parameter
limits. No hidden global spatial moment is needed.

The kernel extension equation and the differentiated affine normal equations
then give exactly the two negative optimizer squares in PHE5. In particular,
the output-gradient square is retained; it has not been replaced by only a
horizon derivative. The bounded nonnegative global risk is concave in
tau^gamma and consequently nondecreasing, with the latter conclusion using
global boundedness as in SEE27.

## 3. Both endpoints and the global energy identity

At tau decreasing to zero, conditional independence of the observation noise
and I given x gives the lower bound by `E Var(I|x)`. Bounded continuous
approximations to the spatial posterior supply admissible intercept-only
predictors with the reverse bound. The fixed-noise coupling tends to x
almost surely and requires no spatial moment. Thus PHE6 is exact.

For the infinite-horizon endpoint, restriction of the nonnegative loss to a
compact spatial submeasure before taking the infimum gives a valid lower
bound. The finite-moment SEE endpoint applies to that compact measure.
The increasing compact-core affine minima converge to the unrestricted
finite-loss affine minimum: one fixed compact core with a positive affine
Gram bounds every approximately minimizing coefficient vector. A convergent
subsequence, followed by loss convergence on each compact core and monotone
exhaustion, supplies the global finite-loss affine predictor. The opposite
bound is immediate by restricting any global competitor. The global affine
competitor is also admissible at every finite horizon, proving PHE7.

Bounded concavity in tau^gamma gives `tau R_B'(tau)->0` at both endpoints.
Multiplying PHE5 by tau and integrating therefore yields PHE8 with the
coefficient gamma/2 and the stated sign. The decreasing weighted derivative
and Tonelli give PHE9. No reflecting condition is imposed at tau=0.

## 4. The original focal coefficients retain the conversion terms

At fixed y,x, differentiating `w=(y-x)/tau` gives the velocity increment
`-w/tau` in the horizon direction and `Id/tau` in each output direction.
Since the dummy slope is zero, this yields exactly

    partial_tau H=partial_tau Phi-(b.V)/tau,
    grad_y H=grad_y Phi+(P b)/tau.

These are PHE10, with the signs in the candidate. Thus PHE11 is the same
energy expressed in the original focal coefficients. Dropping either feature
conversion term would give a different, unproved quantity. APF supplies a
positive finite-horizon source face for its actual aged parents, so monotonicity
also gives its stated affine-spatial coarse lower bound. The raw spatial Brier
term is still its actual source ambiguity and must be paid by its own native
budget.

## 5. Actual ordinary balance, source chronology, and remaining transfer

For immutable I, the forward collision contribution to affine risk is
`-2E[e L_Q^tau F]+E Gamma_Q^tau F`, the negative of C_nu in the source.
Physical transport of Y at fixed tau equals the parameter derivative obtained
by increasing tau, since both shift Y by PV with the same fixed prior and
feature V. A genuine renewal source contributes
`(R_B+D_B-R_nu)/h`; conditional affine orthogonality under the literal B
proves its positive refit term exactly. Rearranging gives PHE12.

Integration over the declared horizon interval gives PHE13 with the faces
`R_nu(t,tau0)-R_nu(t,tau1)`. This is a direct integral of individual observed-
horizon risks. It is not a Bayes risk after hiding the horizon, and it does
not differentiate a frozen substitute for the actual physical-time parent.
Original finite masses and birth records remain those of the source ledger.

Along `t+tau=T`, the derivative is `partial_tau-partial_t`. Thus v2's
`r'-r/h=C-(b+d)/h` and `exp(-tau/h)` are correct. Solving toward the fine
endpoint leaves the decaying source weight `h^(-1)exp(-tau/h)`, which samples
horizons of order h. The claimed vanishing-age limitation follows. It is a
scaling observation, not an assumed estimate for the collision.

The unresolved quantity is still the complete ordinary integrated current
minus its literal source refit debit, PHE14, together with the two exact
horizon faces. The source-only extension and source-only collision estimates
cannot be assigned to that ordinary prior. The candidate accurately retains
this gate and makes no target-level resolution claim.
