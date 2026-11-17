# Independent audit: positive-kernel sublinear Gaussian clock

Date: 2026-11-17 UTC. Auditor: `/root/receiving_exit`.
Identifier: **PKC28-A2**, version 1.
Verdict: **NO_GAP_FOUND** in the exact frozen current, output-padding
regularization, kinetic covariance and reserved-concavity scopes.
The actual live-label commutator remains outside this verdict.

Candidate: `../notes/product_positive_sublinear_gaussian_kernel_clock.md`,
PKC28 v2, exact checked blob `1a2f08e4b985937f2b112bac7dd6f3323ccc9841`.
The entire note was read and all main formulas reconstructed. The
BIR/ZGR definitions are the exact versions developed in this branch;
no independent posterior or reference population was substituted.

## Kernel inequality and actual active derivative

The Gaussian identities are exact:
`J_h g/g=exp(-b/2)cosh(xi)-1` and
`partial_hh g/g=xi^2-b`. For b<=1, replacing the coefficient of xi^2
by exp(-1/2)/2 is valid since xi^2>=0. Splitting q into lambda and
q-lambda preserves the sign of the Hessian term and gives the stated
error, bounded by (Lambda/2)b. At b>1 the lower bound -Lambda g follows
from positivity of the shifted kernels. No derivative of the row is
taken.

Every actual active first variation is nonnegative. Its actual-particle
Euler mass is `p W(B+epsilon rho)^(p-1)B`, which is at most p times the
functional density. Thus the pointwise kernel comparison can be
multiplied before any output or original-prior integration. The
covariance derivative is the actual envelope derivative, because the
same current active first variation acts on the physical and covariance
increments. No log-semiconvexity of the infimum, differentiable optimizer
motion or positive Fisher assumption was imported.

The padding epsilon rho is fixed at the OUTPUT. Its covariance
derivative is zero by definition. It is not reconvolved and is not
part of the actual Euler mass or any receiver measure. These precise
conventions are necessary for the asserted cancellation and are stated
in the candidate.

## Covariance and clock constants

The free coordinate x+(T_*-t)v removes the material transport and gives
the mark vector L_t=((T_*-t)I,I). For q0=2/sigma, the determinant of
the dimensionless 2 by 2 Gramian is
`1/[q0(q0+2)(q0+1)^2]`. Contracting its inverse with (1,1) gives exactly
`2(q0+1)=chi`. Therefore A_t=(chi/a0)tau^(-2/sigma)I, with no missing
transport shear or covariance component.

Polar integration gives both stated M(A) and Psi(A). Substituting
`a0^(sigma/2)=lambda exp(-1/2)m_(d,sigma)chi^((sigma-2)/2)` makes
Gamma' equal the required negative ellipsoidal second moment exactly.
The remaining constant is

    gamma=p (Lambda/lambda) exp(1/2) (2d chi/sigma).

It is independent of delta, epsilon, the number of candidate losses
and the positive fine floor. The actual CPB folded row uses its own
bounds lambda/2 and Lambda+lambda/2 when applying this general formula;
this substitution changes only structural constants. Every prospective
horizon is declared before evolution, while the actual stopping law
can remain the same across horizons.

## Full marks and regularization

With epsilon>0 and bounded labels, the actual first variation is
uniformly bounded. The Gaussian even generator has an L1 majorant
C min(kappa^2|w|^2,1), so the full observation-integrated stable current
is ordinary and absolutely convergent. This is stronger than a formal
finite-annulus statement and does not require a density of the latent
phase law.

The negative power mean is increasing, concave and homogeneous. Its
Hessian formula is nonpositive by the displayed weighted Cauchy--Schwarz
inequality. Adding zeta rho to each COORDINATE at the output makes the
formula legal even for a zero actual loss. Euler homogeneity then gives
the needed upper bound in the unpadded actual coordinates. A sufficiently
large power-mean exponent relative to a finite grid gives a uniform
bound on the sum of derivatives; this is a fixed finite-stage choice,
not an assumed bound for arbitrary r and arbitrary grids. The decision
and coordinate approximations can be removed after the positive-floor
kernel comparison. Actual positive loss padding would be different and
would not have the same zero-gray property.

## Constant-row reserve and exact gray deletion

For p-homogeneous concave F, the candidate's
`D(t,s)=DF(mu_s)[mu_t]-F(mu_t)+(1-p)F(mu_s)` is nonnegative by the
supporting-plane inequality. Substituting it into the paired constant
current leaves exactly the shifted fixed-weight term after changing
variables. Thus PKC16 has the correct orientation and all p factors.
The Student-weight correction has a finite physical-time clock since
its logarithmic lower Hessian is bounded and the original mark map is
bounded on a fixed strip. The note correctly refuses to import this
unpadded homogeneous reserve into a padded identity without its affine
correction.

Finally a true middle receiver has zero value for EVERY candidate loss.
Its deletion leaves every Q_a, the infimum and all deterministic output
padding unchanged, even at an atom or a zero of B. The fine padding
baseline epsilon^p is retained. These are literal finite changes and
do not require multiplication of an infinite derivative by zero.

## Remaining scope

The theorem is a frozen-label current. It does not pay the additional
live gradient, native source, opposite-endpoint overshoot or true box
sink. RHI28 supplies the last two and a favorable fixed-output hinge
drift for its expanded raw family, but its RHI17 cross term still needs
an independent estimate. No complete target resolution follows from
this audit.

Fixed authorized window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
