# Independent audit: coherent Gaussian matrix rank entropy

Date: 2026-10-30. Auditor: `/root/matrix_pressure_trace`.
Verdict: **NO_GAP_FOUND in the stated full-row identities and cone scope.**

Frozen source: `geometry_coherent_gaussian_rank_rectangle.md` (CGR),
Git blob `fe9b0b6bc75a35c535ea154566c851c7e6064a41`.
The ordered zero-base-heat trace remains open. The independently
verified scalar boundary-layer diagnostic is
`geometry_gaussian_entropy_scalar_boundary_layer.md`, Git blob
`b0e55587e52763fa065627885111f6947c62a597`.

## ACG1. Gaussian matrix gain

On a fixed compact departure-velocity set, the covariance of
`(1,z)exp(-|z|^2/4)` over a receiving ball is strictly positive
definite. A linear combination constant on that ball would, by
analyticity, be a linear polynomial equal to a constant multiple of
`exp(|z|^2/4)`, which is possible only for the zero combination.
The stable lower bound therefore gives the claimed uniform carré-du-
champ coercivity. Bounded C2 norms and Young's inequality pay the
linear generator term.

At large departure velocity, the centered small-jump error is
exponentially small and the finite large-jump receiving ball gives a
positive matrix of order `(1+|z|)^(-d-sigma)`. The large-jump upper
bound follows by splitting receivers at |y|=|z|/2; on the complementary
part the jump norm is at least one and the Gaussian polynomial is
integrable with an exponentially small tail. Thus both sides of CGR1
hold uniformly for arbitrary admissible even rows. The stated
Gaussian-polynomial domination by w follows immediately.

This proof uses the full stable lower tail. If a separate argument
suppresses all large jumps to obtain moments, that changed law must
not silently be substituted here. CGR's spatial periodization avoids
that issue and keeps the original full velocity jump row.

## ACG2. Raw features and finite entropy

The identity
`partial_ai g_r(a-v)=(v_i-a_i)g_r/r^2` gives the exact current
`F_i=a_i M+r^2 partial_ai M`. All features are fixed raw functions
of latent velocity when the Gaussian scale is differentiated; hence
`partial_r M=r Delta_a M` has no changing-label error.

At fixed center and scale, congruence by
`[[1,0],[a,rI]]` multiplies the determinant by r^(2d), leaves the
00-entry unchanged, and therefore multiplies f_alpha by r^(2d alpha).
This proves the normalized source formula and the required Hessian
transformation rules.

The bound on the center-integrated entropy uses only the observation
noise: V-a=-rG. Its averaged posterior covariance is at most r^2 I,
without an unconditional velocity moment. AM--GM and Jensen give
0<=E_alpha<=1. On the center tail, Holder yields exactly
`P(|V+rG|>L)^(1-d alpha)`, uniformly in the base heat parameter.
This pays the center truncation in the fixed-alpha raw-base limit.

Positive Gaussian weighting preserves affine span. Thus on a raw base
fiber contained in an affine hyperplane its determinant contribution
is zero, and on every other fiber it tends to the scalar mass as alpha
decreases to zero. The domination by one fixed larger exponent pays
the latter limit. Evaluating the determinant before center integration
is essential and is done in CGR.

## ACG3. Source coercivity with M_00 normalization

For P=N/m, P_00=1 implies both lambda_max(P)>=1 and
`tr(P^(-1))>=1`. If `L=-log det P>=0`, arithmetic-geometric mean
on the d remaining eigenvalues gives
`tr(P^(-1))>=d exp(L/d)`. This is the correct replacement for the
trace-normalized spectral inequality in RPE.

The exact source derivative is CGR10. For z<=1 its positive part is
bounded by `C alpha b(L+D)` and the retained negative term has
exponential growth in L. Keeping a fixed fraction of that negative
term gives CGR11 with structural constants. For 1<=z<=2 the positive
coefficient is at most 2D alpha; for z>=2 it is nonpositive. This
checks the entire signed-center range, not just the case Phi>=0.

The coercivity `alpha z S_P>=c[(1-z)_++alpha]` then gives a lower
bound for the SIGNED center entropy because its positive part
dominates its integral. The scalar loss is favorable only after the
center entropy is integrated; CGR does not improperly declare every
pointwise center defect nonnegative.

## ACG4. Exact mixed current and backward velocity heat

For a concave homogeneous f, integration by parts gives
`partial_r integral f(M)=r integral B_f(partial_a M,partial_a M)`.
Differentiating the normalizing factor r^(-2d alpha) gives precisely

    A_r=2d alpha E_alpha-r partial_r R_alpha.

The spatial heat identity gives `D_epsilon=-R_epsilon`. The exact
mixed current has coefficient r^(2-2d alpha), so Cauchy--Schwarz
gives r sqrt(D_epsilon A_r), with no missing factor of r.

The global heat identities remain meaningful although the raw matrix
trace can have infinite total velocity mass. The concave entropy
integral itself is finite; its distributional heat equation tested
against spatial/center cutoffs has an error controlled by the finite
entropy integral and the cutoff Laplacian. Positive dissipation passes
by monotone limits. The torus cancels the free a current for each fixed
center before center integration, avoiding a first velocity moment.

For CGR15, the raw derivative is directly
`partial_ai M=r^(-1) A_(a,r)J_i A_(a,r)^T`; differentiating the
right-hand congruence without its N derivative would be incorrect,
but the direct Gaussian score proves the stated identity. Schur
Cauchy--Schwarz gives `J_i N^(-1)J_i<=K_i`; the scalar version gives
`((J_i)_00/m)^2<=(K_i)_00/m`. Gaussian-polynomial domination by b
then pays both parts of the exact mass-normalized Hessian and proves
`A_r<=C P_alpha`. A decreasing r consequently costs only the stated
`|r'|/r` multiple of A_r; its normalization contribution has the
favorable sign.

## ACG5. Correct cone and logarithmic averaging

Time integration retains an endpoint allowance at most r^sigma.
Young's inequality moves BOTH derivative terms to the left with plus
signs, giving CGR17. Its characteristic is

    epsilon(r)=epsilon0+(r^p-r0^p)/(4delta^2 p),
    p=2+2sigma.

Thus the condition epsilon0>=r0^p/(4delta^2 p) is necessary for that
characteristic to remain in the admitted nonnegative heat domain.
The integrating factor r^(c/delta) kills the bounded lower-r face
and gives the displayed coefficient of r0^sigma.

On a fixed cone, the chain rule gives CGR19 with the stated signs.
Its left side is nonnegative; logarithmic integration and bounded R
therefore give an O(alpha) Cesaro mean, with the endpoint divided by
the logarithmic interval length. The transport on that cone is at
most a fixed multiple of Abar+epsilon Dbar, so the same conclusion
for the retained source is valid.

These calculations concern the cone, not the heat interval below it.
The coherent scalar countermodel GBL satisfies all those scalar sign
and scale relations while keeping positive raw rank entropy in an
exponentially thin layer. It is not asserted to satisfy the full
Gaussian moment compatibility or the actual kinetic equation.
Additional matrix or actual-law structure is still required for the
ordered raw spatial limit.
