# Independent audit of the Student boundary fractional energy

Date: 2026-11-17 UTC. Auditor: `/root/joint_current`.
Candidate: BFE27 version 1,
`notes/audit_pressure_student_boundary_fractional_energy.md`,
Git blob `9b52028b9217721865fb8beb2eba8020961e9bde`.

**Audit result: NO_GAP_FOUND in the written auxiliary theorem and its
product-edge calibration.** This is a written review, not formal
verification. The positive spatial Gram-density premise is not supplied
by the native problem or by this audit.

## 1. Exact assumptions and orthogonal decomposition

The matrix measure E[phi phi^T; X in dx] has an integrable density M(x)
which is positive definite Lebesgue-almost everywhere on ALL of R^m.
This full-output-space condition is essential. The cross-moment density
c is integrable by the given second moments and Cauchy--Schwarz. Its
conditional affine projection theta_X has finite predictor L2 norm.

For any finite-loss noisy affine predictor, conditioning on X and the
independent noise makes the cross term with G-F_X vanish by the exact
X-affine normal equations. This proves BFE6 with the UNnormalized source
Gram M(x). The integrals are legitimate: both the candidate predictor
and F_X are square integrable; bounded truncations give the same
conditional-orthogonality identity if needed. There is no extra density
factor at y and no replacement of the actual noisy optimizer.

## 2. Both boundary inequalities and the exact constant

I reconstructed the common-Lebesgue-point convergence of k_epsilon*M
and k_epsilon*c. The Student kernels are positive radial decreasing
approximate identities. The far region is bounded by
C epsilon^nu delta^(-m-nu) times the L1 norm, and the near region is
handled by ball averages. Positivity of M at almost every output then
gives theta_epsilon(y)->theta_X(y).

After dividing the exact optimized loss decomposition by epsilon^nu,
the kernel converges off the diagonal to
c_(m,m+nu)|x-y|^(-m-nu). Nonnegative Fatou yields the lower bound by
the displayed double integral, including an infinite value. For finite
energy, theta_X(y) is an admissible noisy candidate: the same kernel
quotient is bounded above by that limiting power kernel, so its excess
loss is finite and bounded by epsilon^nu times the energy. This gives
the matching upper bound. No domination of the varying optimizer or
regularity of its coefficient field is required.

The exact symmetry factor one half in BFE7 follows by swapping x and
y. The remaining M(x)+M(y) factor is correct. The bounded Lipschitz
example has finite energy precisely by the near-diagonal radial
integral with exponent 1-nu and the integrable far tail when 0<nu<2.

For f(r)=R(r^(1/nu)), SEE's bounded increasing concavity and endpoint
f(0)=R_X imply that the right derivative at zero equals the excess-risk
secant limit, including infinity. Thus q(0+)=nu D_nu has the exact
factor stated in BFE5. This step is a one-dimensional concavity fact;
it does not impose a zero normal derivative.

## 3. Product-edge calibration and localized scale term

For a positive smooth spatial density rho, bit I=1_(X>0), and an
independent full natural eta_D receiver of finite covariance, the
noisy affine velocity slope is identically zero at the genuine birth.
Consequently both its full actual feature work and projected pressure
are zero, even though the true collision row is present. All spatial
and normal-noise derivatives of the velocity slope are zero there.

The half-line integral is exactly
int_(xy<0)|x-y|^(-1-nu)dy=|x|^(-nu)/nu. Multiplication by the source
Gram entry rho(x) gives BFE9, including its strictly positive finite
normal-flux constant for 0<nu<1 under the stated integrability.

With R_X=0 and finite D_nu, concavity gives both f(r)=D_nu r+o(r)
and f'(r)->D_nu. Substituting in SSC's exact identity yields
(1+nu)L=nu[f(r)-r f'(r)]=o(r). Since 0<=L2<=L, the asserted smaller
leading order of L2 follows. Thus the retained localized production
cannot be silently identified with the nonzero leading boundary flux.

The intercept predictor scores need not vanish and do supply the SEE
extension energy. The exact q=1 product-birth cross-moment forcing
shows why this is an edge calculation rather than a time-persistent
native counterexample. A general rough row retains its additional
force and pressure terms.

## 4. Limits and provenance

If M vanishes on an output region, the zero-noise coefficient field
there is not fixed by the prior, while the noisy risk sees that region
at order epsilon^nu. The candidate correctly excludes an arbitrary
extension formula in that case. Singular spatial laws are likewise
outside this particular energy representation; SEE's general flux
theorem still applies to them.

This audit reconstructs the new energy formula and calibration. I am
the author of the SEE/SSC auxiliary inputs; those identities have their
own independent audits, so this is not an additional independent audit
of those inputs. Frozen inputs used: SEE27 v1
`bba22b78d98bab5da37db48fb3fcd6a37c871b9a`; SSC27 v1
`7f2a7d1cf6e1cb03c7d0df73693e9423e7c9ed90`; BND27 v1
`a4aef614305a92f05e037910e5e8cd9f69ee95dd`; NML v2
`4e3c82f3e99140dcb5623cce6f500514d923e758`.

The complete boundary quantity has been identified under an explicit
proper-class density premise. Its native positive-time payment and the
original Holder target remain unresolved.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
