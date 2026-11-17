# Independent audit of the positive sublinear Gaussian kernel clock

Date: 2026-11-17 UTC. Reviewer: `/root/material_time`.
Source: **PKC28**, version 2,
`../notes/product_positive_sublinear_gaussian_kernel_clock.md`,
blob `1a2f08e4b985937f2b112bac7dd6f3323ccc9841`.
Verdict: **NO_GAP_FOUND in the stated frozen-label, positive-padding
theorem and its explicitly conditional source/face scope.**

I read the complete source and independently reconstructed all kernel,
matrix, homogeneity and finite-edge identities. I also read the complete
BIR28 v2 and ZGR28 v1 source files, and the CPB use-points. This audit
does not promote the unproved live commutator to a complete current.

## 1. Positive first variation and exact covariance pairing

For the normalized losses 0<=L_a<=1, the active derivative of the padded
degree-p functional is

    ell=p rho^(1-p)(B+epsilon rho)^(p-1)L_a.

Thus ell>=0, ell<=p epsilon^(p-1), and its pairing with the ACTUAL
population is p rho^(1-p)(B+epsilon rho)^(p-1)B, at most p times the
padded integrand. The padding is a fixed output function, not latent
mass. Its covariance derivative is zero under the declared convention.
The reference rho is fixed in the prospective-horizon free chart, so
there is no omitted reference derivative.

The proof uses the same active derivative for both the physical and
covariance pieces. It is therefore a comparison of the actual first
variations, rather than a calculation at a frozen but incorrect optimizer.
The negative-power-mean map preserves monotonicity, concavity and
degree-one homogeneity in its positive coordinates. Its displayed
Hessian follows by differentiating sum c_j Q_j^(-r) and applying
Cauchy--Schwarz. Version 2 uses the strictly positive coordinates
Q_j+zeta rho, including when an actual loss is identically zero. This
coordinate padding is fixed at the output. Positivity and full Euler
homogeneity imply sum Q_j partial_j B_r<=B_r for the ACTUAL coordinates,
so the required Euler upper bound persists. No fictitious particle
padding or its covariance derivative is inserted. The exact smooth
derivative bound is sum partial_j B_r<=c_min^(-1/r); equal grid weights
give N^(1/r), uniformly bounded for r>=log N. For arbitrary positive
weights one chooses r relative to log(1/c_min). The zeta limit is taken
at the fixed positive covariance and epsilon floor.

## 2. The pointwise inequality retains the sign of the heat term

With b=h^T Gamma^(-1)h and xi=h^T Gamma^(-1)(y-z), direct Gaussian
differentiation gives

    J_h g/g=exp(-b/2)cosh(xi)-1,
    partial_hh g/g=xi^2-b.

For b<=1, exp(-b/2)/2>=c0=exp(-1/2)/2. Thus

    J_h g>=c0 partial_hh g
                    -[1-exp(-b/2)-c0 b]g.

The bracket is nonnegative, since 1-exp(-b/2)>=c0 b on this interval.
The weaker bound J_h g>=-[1-exp(-b/2)]g also holds. Applying the first
bound only to the constant lambda part of q and the second to q-lambda
gives exactly PKC5, including its coefficient
Lambda(1-exp(-b/2))-lambda c0 b. Replacing that coefficient by Lambda b/2
is a valid further weakening. For b>1, positivity of the two receivers
gives J_h g>=-g and hence PKC6.

The potentially signed second derivative is never multiplied by the
variable remainder q-lambda. This is the decisive valid feature of the
comparison. Increment-evenness is sufficient to pair the original marks;
no source-receiver symmetry is used.

Multiplying by ell>=0, integrating original senders and outputs, and
using partial_Gamma[hh^T]g=(1/2)partial_hh g produces exactly
lambda exp(-1/2) L M(A)L^T:partial_Gamma E. The error is at most
p Lambda Psi(A)E by the Euler upper bound. This verifies PKC8.

## 3. Explicit kinetic covariance and constants

The free chart z=(x+(T_*-t)v,v) cancels the deterministic transport and
has mark map L_t=(tau I,I)^T. The prospective horizon T_* is fixed before
integration. With q0=2/sigma, the 2 by 2 coefficient matrix in PKC11 has
determinant

    1/[q0(q0+2)(q0+1)^2].

Consequently

    (1,1) M_2^(-1)(1,1)^T=2(q0+1)=chi,
    L_t^T Gamma^(-1)L_t=(chi/a0)tau^(-2/sigma)I.

Polar integration over w^T A w<=1 gives the stated M(A); integrating
min(w^T A w,1) over the inside and outside radial intervals gives the
coefficient 2/[sigma(2-sigma)] in Psi(A). Both full-tail formulas are
finite for 0<sigma<2.

Differentiation of the Gramian yields
Gamma'=-a0 tau^(2/sigma-1)L_tL_t^T. Equating it to PKC9 is equivalent to

    a0^(sigma/2)=lambda exp(-1/2)m_(d,sigma)
                                      chi^((sigma-2)/2),

so PKC13 has the correct exponent and constant. Substituting it back
into Psi gives

    Psi(A_t)=exp(1/2) 2d chi/(sigma lambda tau).

The clock gamma=p(Lambda/lambda)exp(1/2)2d chi/sigma is therefore exact
for the chosen upper error bound. It can be made less than one by a
fixed structural choice of p. No fine-floor or interval-width factor
is hidden in it. For the CPB fold law the actual lower and upper row
bounds must of course be inserted; the source correctly states the
theorem for whichever fixed interval is being used.

## 4. Full marks and the optional constant-row reserve

At fixed epsilon>0 the bounded first variation makes the absolute
observation-integrated Gaussian stable generator pairing finite. One
may integrate the Gaussian second difference in L1 before its stable
marks: small marks cost O(|h|^2), large marks cost O(1). Covariance
derivatives likewise have finite L1 norm. This works for a singular
latent prior; no phase density is needed.

For an unpadded degree-p concave F, the Bregman expression

    D(t,s)=DF(mu_s)[mu_t]-F(mu_t)+(1-p)F(mu_s)

is nonnegative by concavity and Euler's identity. Expanding the two
D terms and changing output variables reconstructs PKC16, including
the fixed-weight term int F J_h W. A lower log-Hessian bound for W
gives J_h W>=-[1-exp(-C|h|^2/2)]W; positivity gives the large-mark bound
-W. Its stable integral is a bounded physical-time clock on a fixed
strip because L_t is bounded there. Reserving lambda/2 and using the
residual row for the kernel comparison is legitimate; it at most
doubles the displayed main clock.

The source expressly does not use this homogeneous unpadded reserve
formula for the deterministically padded functional without its extra
affine term. That restriction is necessary and has been retained.
At epsilon=0 it likewise asserts only the finite-annulus identity and
a lower extended inequality when the covariance term has a declared
limit, not a subtraction of two unrelated infinite currents.

## 5. Faces, true sinks and live-source orientation

Every normalized loss vanishes on [delta,1-delta]. Deleting a true
receiver there leaves every Q_a, their infimum and the padded functional
exactly unchanged. This is a finite difference statement, valid at atoms
and at B=0. Opposite-endpoint overshoots and box exits are not included.

Holder against the fixed probability rho proves the mass bound and
epsilon^p padding difference. If the good labels fit one admissible
interval, B<=P_bad and the same Holder estimate gives the claimed fine
face. BIR/ZGR supply that interval and the coarse original-bit cores
under their actual native hypotheses and fixed-alpha limit order.
PKC does not independently create those hypotheses.

Finally, expanding the true receiver loss at f+D and then adding and
subtracting its sender-label derivative gives exactly PKC19: a positive
receiving convex remainder plus the signed difference of active
gradients, in addition to the native signed drift. The physical
Gaussian comparison does not bound that difference. The source's
remaining-obligation statement is therefore accurate.

## Audit conclusion

PKC28 proves a floor-independent O(p) frozen kinetic clock by a direct
positive Gaussian kernel comparison. It has a different normalization
from the degree-one GFC/DFG entropy and does not require their Fisher
bridge. The common full row, deterministic output padding, literal gray
sinks, and complete stable tail are consistently retained. The raw or
clipped live-label commutator and non-gray true receiving losses remain
separate mathematical obligations.

Version provenance: the exact version-1 audit is preserved at
`../versions/material_audit_positive_sublinear_gaussian_kernel_clock_v1.md`,
blob `5be40a73086b53240f6200ce2952238eaa6ce449`. The present review also
checks version 2's explicit positive-coordinate convention; no kernel,
covariance or clock formula changed.
