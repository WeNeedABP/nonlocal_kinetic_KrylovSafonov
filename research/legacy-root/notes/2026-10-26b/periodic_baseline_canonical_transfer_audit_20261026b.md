# Independent audit of the periodic baseline and all-q canonical transfer

Date: 2026-10-26. Reviewer:
`/root/clock_hessian/general_prior_passive`.
Verdict: NO_GAP_FOUND in the complete auxiliary scopes stated below.

Frozen complete files independently read and reconstructed:

- `periodic_passive_baseline_and_real_prior_20261026b.md` (PBR),
  git blob `9ec408e297be41a75769e77d522464d5cfe0f234`.
- `all_current_sizes_canonical_transfer_20261026b.md` (ACT),
  git blob `96a09052429b31d7728bf2a2615fd8f106c8db1d`.
- Their centered-Gaussian tail input FHP,
  `many_scale_full_horizon_passive_obstruction_20261026b.md`,
  git blob `653720384456ed3692ba3bc63b8c25e5154eb595`.

This review does not accept the author's verdict as evidence. The formulas
and limiting operations were reconstructed below. PBR and ACT alone are
conditional transfer results; a positive periodic construction must be
supplied independently. They do not prove the target Holder statement.

## Review 1. Gaussian reduction and exact periodic baseline

For C=[[M2,-M1],[-M1,M0]], conditioning the copied Gaussian's spatial
component on velocity v gives mean -mu v and variance 2aB, where
mu=M1/M0 and B=M2-M1^2/M0. Hence w=x+mu v is the sufficient scalar
observation. A uniform spatial phase remains uniform after convolution,
so its posterior is P_(aB)f, with P_t=exp(t partial_xx). The independent
velocity density cancels from the posterior ratio.

For a common additive jump cB_q, both pre- and post-observation spatial
phases are uniform. The integrated m^2 term therefore cancels exactly.
The remaining f/m heat correlation is

    2 sum_j |fhat_j|^2 e^(-2aB xi_j^2)
                             (e^(-c^2mu^2q xi_j^2/2)-1).

Thus PBR2.1 has the correct factor two, heat-time convention, sign, and
zero-mode cancellation. Integrating the nonnegative negative of this
formula against nu gives the stable Laplace factor
k_alpha(c^2mu^2 xi_j^2/2)^alpha.

The marginal copied covariance scaling gives
B_h=h^(2+1/alpha)B_1 and mu_h=h mu_1 in law. The h integral has exponent
(2alpha+1)/(2+1/alpha)=alpha, so the frequency power cancels exactly.
The coefficient is the stated
Gamma(alpha)/[(2+1/alpha)(2aB_1)^alpha]. All series/integral exchanges
apply Tonelli to -T_q. Parseval applies to every bounded measurable f.
The constant is finite because mu_1<=1 and B_1>=lambda_min(C_1), with
all negative moments of the latter available from FPV. It is positive.
Consequently the complete signed AND absolute baseline are exactly a
fixed constant times -Var(f) and Var(f), respectively, only for this
uniform periodic prior. No arbitrary-prior variance bound is inferred.

## Review 2. Finite-band replacement and real probability priors

The centered Gaussian L1 estimate gives E|T_q|<=C min(1,q h^(-1/alpha)).
Its integral in h is C q^alpha, because alpha<1. On a finite union of
compact positive q bands, the remaining q integral is a finite multiple
of integral dq/q. Thus the replacement contribution is absolutely
integrable for each member of the family. Subtracting the nonpositive
baseline inside the modified bands has the inequality direction claimed
in PBR3.2.

For a real uniform interval prior, the conditional Gaussian factorization
gives precisely PBR4.2. If w is R away from the endpoints, both missing
mass and missing colored mass are bounded by the Gaussian R-tail; the
posterior error is at most a constant times that tail once it is below
one half. Initial points near the endpoints occupy a fraction O(R/M).
The pre/post displacements are uniformly tight for fixed q,C,a because
of the common Lipschitz bound on the maps. Truncating those displacements,
then letting M tend to infinity and the boundary buffer tend to infinity,
proves convergence. Averaging a periodic comparison expression on an
integer number of periods gives exactly its circle average. Boundedness
permits the copied-covariance average and finite positive parameter-
rectangle passage. No uniform positive moment of C was used.

## Review 3. All-q representation invariance

For fixed Sigma the posterior may be complicated, but its test function
psi_(z,F)=2F m-m^2 is bounded. Symmetry allows replacing the endpoint
Gaussian difference by its symmetric second difference. Translation
invariance of L1 norm and the directional Gaussian Hessian identity give

    ||Delta_w G_Sigma||_1<=C min(1,w^2 ell),
    ell=e_v^T Sigma^(-1)e_v.

Conditional second moments and concavity of min(1,x) then give
E||Delta_J G||_1<=C min(1,q ell). Its q^(-1-alpha) integral is finite
at both endpoints. Thus ACT1.1 follows by absolutely justified integration
against the mixed Levy measure. For alpha>=1/2 this reasoning does not
make an illicit absolute first-moment integral: the symmetric second
difference is retained throughout. Since the resulting expression uses
only K_z, the all-q first variation is exactly representation invariant.

## Review 4. Canonical tail maps and uniform constants

Tail comparability gives
(lambda/c_sigma)^(1/sigma)b<=T_z(b)<=
(Lambda/c_sigma)^(1/sigma)b with the directions shown in ACT2.
On every compact positive interval, the tail is absolutely continuous,
strictly decreasing, and its derivative is bounded above and away from
zero. Its inverse is therefore absolutely continuous there. Differentiating
the tail identity yields
T_z'=c_sigma b^(-1-sigma)/K_z(T_z(b)), and inserting the pointwise map
bounds gives exactly ACT2.2. Integration extends the uniform Lipschitz
and inverse-Lipschitz bounds through zero. The inverse-tail construction
is jointly measurable. Odd extension preserves the even-kernel pushforward.
The reference c_sigma is understood as the normalization generated by
the stipulated Brownian/stable clock, as in the source files.

The standard subordinated Brownian measure identity and the pushforward
identity show that the canonical q-independent maps generate the SAME
K_z. Hence all-q invariance applies without changing the original kernel.
The constants depend only on alpha and the fixed ellipticity bounds,
not on the number of coded scales.

## Review 5. The necessary order of all-q and real-prior limits

On 0<h_-<h<h_+ the majorant satisfies

    integral dh integral q^(-1-alpha)min(1,q h^(-1/alpha))dq
                                  =C integral dh/h<infinity.

It is uniform over periodic and real interval priors and, after
canonicalization, over the new maps with their uniform bounds. Thus ACT3
correctly extends real-prior convergence to all q on a finite h interval.
ACT4's order is justified:

1. Use each periodic example's full absolute integrability to truncate h
   while keeping all q.
2. Transfer that all-q finite-h integral to an actual real probability prior.
3. Canonicalize, preserving the all-q integral exactly.
4. Only then truncate q, using the finite-h uniform majorant.

Selected q-band contributions are not claimed to be individually
representation invariant. This ordering is the substantive reason ACT
can transfer a complete signed divergence to one canonical map per state.

## Scope of the verdict

PBR's special periodic baseline and ACT's conditional all-q transfer are
valid in their stated scalar frozen-prior setting. Given an independently
proved positive periodic family satisfying the listed finite-band
hypotheses, they produce arbitrarily large signed currents on actual
finite q/h rectangles with canonical maps and fixed stable ellipticity.
They provide no bounded-source classical physical-time realization, no
source/energy estimate for such a realization, and no target verdict.
