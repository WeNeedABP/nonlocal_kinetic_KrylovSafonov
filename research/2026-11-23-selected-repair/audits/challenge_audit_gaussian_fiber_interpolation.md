# Audit of Gaussian-fiber mean-variance interpolation

Date: 23 November 2026 UTC. Reviewer: `/root/proof_frontier`.
Source: `../notes/potential_gaussian_fiber_mean_variance_interpolation.md`,
exact **90be61ed523293f77c9160b2cc309fceff1642d9** (GFI37).
Verdict: **NO_GAP_FOUND in the finite-Gaussian, full-stable, and
literal conditional-fiber inequalities**.

The complete source was read. I rebuilt the two Hermite contractions,
the completed square, the stable normalization constant, and the
kinetic conditional covariance. I audited the related PJB37 source
and contributed central-midpoint calculations; the nonlinear power
extraction and actual-copy identification are not part of this audit.

## 1. Finite Gaussian argument

Let X=(Y+W)/sqrt(1+r). Its correlations with W/sqrt(r) and with
Y are sqrt(r/(1+r)) and 1/sqrt(1+r). For every centered Hermite
degree n>=1, the conditional expectation operator multiplies
that component by the corresponding correlation to power n.
Consequently the variance B is at most rA/(1+r). Cauchy on
the two centered expansions gives C<=sqrt(AV/(1+r)). This
requires no equality of the two functions after their Gaussian
standardizations and covers vector Gaussian Hermite expansions.

The left side of G1 expands EXACTLY as
A-(1-delta)B+V-2C+delta m^2. The sign 1-delta>=0 is required
to insert the upper bound for B. After the two contractions,
completion of the square in sqrt(A) leaves
V-V/(1+delta r)=delta r V/(1+delta r). This proves G1 for
the stated L2 class by ordinary Gaussian approximation.

## 2. Full stable constant and compensators

With G_s=N(0,2sI), its characteristic function is exp(-s|xi|^2).
Thus the displayed beta-stable Gaussian mixture has precisely
the normalization int(1-cos(xi.w))nu_sigma=|xi|^(2beta).
After scaling the original Gaussian variance s_0^2, G1 has
r=2s kappa^2. Its nonnegative lower bound integrates to

    [beta/Gamma(1-beta)](2delta kappa^2)^beta
                    int_0^infinity t^(-beta)/(1+t)dt
      =Gamma(1+beta)(2delta kappa^2)^beta.

This is the constant 2^beta Gamma(1+beta) in G4. Tonelli is
legitimate before knowing whether the physical energy is finite.
No small-mark approximation or stable-tail truncation occurs.

For a markwise compensator independent of the hidden Gaussian,
E(a-Delta f)^2=Var(Delta f)+(a-E Delta f)^2. Adding delta
E(Delta f)^2 and dropping the nonnegative extra terms proves G6.
The compensator may depend on the physical source and mark, but
not on the hidden fiber variable. That restriction is essential.

## 3. The kinetic fiber and exact source scope

For the scalar-block covariance in G7, the conditional output
velocity covariance at fixed source and observed position is
S I, S=C-B^2/A. The vv block of Gamma^(-1) is S^(-1)I,
so ||Gamma^(-1/2)L||^2=1/S as stated. A physical velocity
shift leaves the observed position fixed. Applying G4 on this
ordinary conditional Gaussian and then integrating the source
and position variables gives G8 without any posterior refitting.

An arbitrary nonnegative source weight is permitted outside that
conditional Gaussian. A tilt depending on its hidden velocity
output is not such a source weight and cannot be silently moved
outside. The source explicitly retains this distinction. Applying
the inequality covariance by covariance and using Tonelli also
does not factor the inverse clock away from the decision variance.

## 4. Sharp scale and remaining application

For sin(sqrt(delta)y), the Gaussian sine variance is of order
delta, while the centered cosine variance is of order delta^2.
The stable integrals of both squared oscillatory mark factors
scale as delta^beta. The first variance contribution is therefore
O(delta^(1+beta)); the mean contribution has the extra delta
prefactor and is of the same order. This proves the stated
sharpness of delta^beta for this isolated inequality.

The theorem is an exact quadratic interpolation mechanism for
arbitrary tests on literal Gaussian fibers. It does not show that
the nonlinear joint power Bregman dominates this energy with
uniform weights, or that its right side equals or controls the
actual optimized covariance copy. Those are expressly separate
gates. No correction requested.
