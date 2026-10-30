# Exact covariance payment for the recent-base transport commutator

Date: 2026-10-30. Author: /root/scalar_defect.
The parent independently reconstructed the covariance and heat identities
before this note was written. Status: exact auxiliary lemma; independent
audit requested. Its output is the retained conditional-variance debit,
not a vanishing commutator or a resolution of the target.

Input read fully: RTE, scalar_recent_base_transport_entropy_identity.md,
f7feeb2443fc758a98eab3fa57169c9739912b00. The RTE source, time trace,
and spatial boundary terms remain present in every application below.

## RCV1. One common observation and exact posterior covariance

Fix a nonzero finite positive base measure mu on R^d. Let b:R^d->R^d
and r0:R^d->[0,1/delta] be measurable, with

    integral |b|^2 dmu<infinity,
    integral r0 dmu>0,                delta>0.

This is the global monokinetic setting J=b mu and K=b r0 mu. In an
actual application it requires a finite second moment or a FULLY PAID
bounded-velocity subsystem; the full stable tails do not automatically
provide the displayed second moment. Merely cutting a singular current
or its velocities and dropping the resulting source is not permitted.

Let G_a be the Gaussian density of covariance a I, with a>0 denoting
the heat variance, not birth age. Define

    m=G_a*mu,          n=G_a*(r0 mu),
    J=G_a*(b mu),      K=G_a*(b r0 mu),
    r=n/m,            bbar=J/m,       C=K-rJ.

The assumptions make m,n strictly positive everywhere and all these
convolutions finite. For the posterior probability

    pi_(a,x)(dy)=G_a(x-y)mu(dy)/m(x),

one has EXACTLY

    r=E_pi r0,       bbar=E_pi b,
    C=m Cov_pi(b,r0).                                  (RCV1.1)

Cauchy--Schwarz, and r0^2<=r0/delta, give

    |C|^2/n
       <=m Var_pi(b) Var_pi(r0)/r
       <=m Var_pi(b)(1/delta-r).                       (RCV1.2)

Here Var_pi(b)=E_pi|b-E_pi b|^2 is the vector variance. The same
formula, with a zero convention at n=0, holds for any nonnegative
common observation kernel. The Gaussian is used next for its heat
identity, not to justify an independence between b and r0.

## RCV2. Exact relative Fisher identity in the heat parameter

Put

    E_a=n log(n/m)-n+m.

Since both m and n satisfy partial_a f=(1/2)Delta f, direct differentiation
of this perspective function gives the pointwise identity

    partial_a E_a-(1/2)Delta E_a
                       =-(1/2)n|grad log r|^2.          (RCV2.1)

For a compact smooth spatial cutoff chi,

    d/da integral chi E_a
       =(1/2)integral E_a Delta chi
                    -(1/2)integral chi n|grad log r|^2. (RCV2.2)

Thus the boundary term is retained explicitly. Globally it can be
removed in this static finite-measure setup: 0<=r<=1/delta bounds
E_a by a fixed constant depending on delta times m, uniformly in a.
Integrating (RCV2.2) between any 0<a1<a2 and using spatial cutoffs with
||Delta chi_R||_infinity=O(R^-2) proves

    integral E_(a2)-integral E_(a1)
       =-(1/2)integral_(a1)^(a2) integral
                                      n|grad log r|^2. (RCV2.3)

All endpoint entropies are finite, and the Fisher integral on a positive
compact heat-parameter interval is justified by this identity. No
boundary assertion at a=0 is required. The calculation concerns the
SAME heat convolution of numerator and denominator.

## RCV3. Payment and the exact remaining debit

For any eta>0, Young's inequality and (RCV1.2) give pointwise

    |C.grad log r|
       <=(eta/2)n|grad log r|^2
             +(1/(2eta))m Var_pi(b)(1/delta-r).        (RCV3.1)

This is the commutator in RTE's global monokinetic subcase, BEFORE any
unjustified limit. The first term can be paired with the negative
relative-Fisher term in (RCV2.1). For example, under sufficient physical-
time smoothness, a simultaneous heat variance satisfying a'(t)=eta
produces exactly that negative eta/2 Fisher term in the chain rule for
the physical entropy. With localization one must also retain the heat
boundary term in (RCV2.2) and every physical boundary/source term from
RTE3. The second term in (RCV3.1) remains.

In particular, a crude valid bound for its spatial integral is

    (2eta delta)^(-1) integral m Var_pi(b)
       <=(2eta delta)^(-1) integral |b|^2 dmu.          (RCV3.2)

The sharper factor 1/delta-r is exact and should not be discarded when
further age/source structure is available. Its sign is nonnegative by
the recent-cohort cap. It does not itself give a small integrated bound.

For a FIXED monokinetic prior with finite second moment,

    integral m Var_pi(b) ->0 as a->0.                  (RCV3.3)

To verify this without a regularity assumption on b, approximate b in
L2(mu) by a bounded continuous compactly supported vector q. Conditional
expectation minimizes square error, so the left side is at most
mu(R^d) E|b(Y)-q(Y+sqrt(a)G)|^2, with Y distributed as mu/mu(R^d)
and independent standard G. Uniform continuity of q and dominated convergence
make its second approximation error tend to zero; then let the L2(mu)
approximation error tend to zero. This proves only qualitative decay.
It supplies no rate uniform in a family of priors or relative to delta.

## RCV4. Application limits that remain essential

- The second moment is an actual hypothesis. Full stable laws can have
  infinite velocity variance, so (RCV3.2) is then only an extended-value
  statement unless a localization and its sources have been paid.
- A common finite-second-moment observation controls the algebra, but
  neither PWI nor NGB provides the upper variance decay needed to remove
  the 1/delta factor in this certificate. Their positive covariance and
  integrability conclusions cannot be reversed into such an upper rate.
- Equal static positive backgrounds used in RTE have zero assigned
  physical flux. They must not be called b times that added mass. If a
  background is used in a heat-parameter calculation, it must itself
  evolve by the same heat kernel for (RCV2.1) to remain unchanged.
- PSH's singular component alone does not supply the global monokinetic
  continuity subsystem assumed here. A restriction must first be shown
  to retain controlled source and boundary measures.

Thus the proposed renormalization payment is now explicit: relative
Fisher information pays the transport gradient only after incurring
the conditional velocity-variance cost (RCV3.1). The original stable
source dynamics have not yet been shown to pay that cost together with
the aged-source and time-boundary terms. No cancellation or complete
Holder estimate is claimed.
