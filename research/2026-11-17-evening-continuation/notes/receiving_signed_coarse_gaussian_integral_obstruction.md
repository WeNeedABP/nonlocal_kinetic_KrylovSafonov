# A coarse Gaussian integral test for signed local coefficient potentials

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **SCG28**, version 2.
Version 2 explicitly declares the fixed coarse density bounded, so
its complete output range lies in the stated strip. Version 1 is
preserved with its original bytes.
Status: proved extension of the SCB28 local all-gradient obstruction.
Its additional hypothesis is a UNIFORM coarse integral bound for a
declared family of populations. It is not a theorem about an arbitrary
spatially integrated current, nor about the particular native
separated-anchor family unless that hypothesis is separately verified.

## 1. Statement and fixed coarse test

Use the fixed coefficients A0,A1, nonzero Delta, copy rate theta,
and scalar potential Q=P phi(log P,u) from SCB28. Retain zero values
on both pure-color axes and the same all-gradient positive
semidefinite matrix. Global nonnegativity is not assumed.

Let rho be one fixed positive bounded probability density on R^m,
with log ||rho||_infinity<Z. Suppose
there are fixed finite numbers a<b such that

    m_ab=int_{a<=log rho<=b} rho(y)dy>0.             (SCG1)

A centered nondegenerate Gaussian is one example. Assume phi is
defined on the relevant log-density range below Z, including the
unit interval preceding [a,b], and that

    int rho(y) phi(log rho(y),pi)dy >= -C0           (SCG2)

for one fixed pi in (0,1). The integral is understood through its
positive and negative parts. The angular bound below makes the
positive part finite, so SCG2 excludes an infinite negative part.

There is a constant C depending only on the fixed coefficients,
theta, pi, a,b,m_ab, and on M0 in the CSP case, such that

    Z <= b+C(1+C0)^2.                              (SCG3)

The same result holds for the exact CSP matrix when delta Z<=M0
and Z tends to infinity, with the precise small-delta cases
handled as in SCB28. Thus a family of such local potentials
cannot have both arbitrarily long high-density strips and
a uniformly controlled negative coarse Gaussian integral.

SCG2 is a hypothesis about the coefficient fiber at a constant
posterior pi. Section 4 explains one exact common-row population
approximation under which a UNIVERSAL coarse bound implies it.
No assertion is made that a bound on one special native population
automatically implies SCG2.

## 2. One posterior value controls the whole angular section

The angular diagonal condition gives a structural upper barrier
F, with phi<=F, F(0)=F(1)=0 and -F''=c in the Shannon case.
For CSP use the structural multiple of binary Shannon entropy
from SCB20. In both cases

    f(u)=phi(s,u)-F(u)

is convex, f(0)=f(1)=0, and f<=0.

Fix pi in (0,1), and put pi_*=min(pi,1-pi). If u<=pi, convexity
between u and 1 gives

    f(pi)<=[(1-pi)/(1-u)] f(u),

and if u>=pi, convexity between 0 and u gives

    f(pi)<=(pi/u) f(u).

Consequently

    f(u)>=f(pi)/pi_*    for every 0<=u<=1.           (SCG4)

In particular, a lower bound phi(s,pi)>=-D at one posterior gives

    phi(s,u)>=-C_pi(1+D)    for every u.             (SCG5)

This is stronger than simply assuming a lower bound uniformly
over all posteriors: the latter follows from one interior value
because of the required angular quadratic.

## 3. The coarse integral supplies one density value

The angular upper bound gives phi<=B structurally. SCG2 implies

    int rho [phi(log rho,pi)]_- <= B+C0.

Restricting to the fixed set in SCG1 shows that there is some
s_* in [a,b] for which

    phi(s_*,pi)>=-(B+C0)/m_ab.                      (SCG6)

Here it is enough to select an output point from a positive
measure set; only its log-density value is used. Continuity
also permits a harmless arbitrarily small slack if needed.

SCG4--5 now bound phi(s_*,u) below uniformly in u. The radial
condition needs only this ONE density value, not a whole band.
For Shannon, (exp(s)phi_s)' >=0 gives

    phi(s_*,u)-phi(s_*-1,u)
                   <=(exp(1)-1)phi_s(s_*,u).

The preceding value needs only its global upper bound B.
Therefore

    phi_s(s_*,u)>=-C(1+C0).

The same radial monotonicity implies for every s>=s_*,

    phi_s(s,u)>=-C(1+C0)exp(s_*-s),

and hence

    -C(1+C0)<=phi(s,u)<=B
                             for b<=s<=Z.           (SCG7)

For CSP, apply this argument to chi=phi+C_M delta s. The
extra change up to s=Z is bounded because delta Z<=M0;
the fixed band [a-1,b] contributes only structural constants.

On I=[b+1,Z-1] and U0=[1/4,3/4], the SCB rectangle proof
now gives

    int a<=C(1+C0),       int b<=C(1+C0)|I|,

while the integrated off-diagonal term has magnitude at least

    c|I|-C(1+C0).

Positive semidefiniteness bounds it by
C(1+C0)sqrt(|I|). This proves SCG3.

For CSP, the exact mixed coefficient has a fixed sign for small
delta on U0: its bracket tends to Delta, while exp(delta s)
is bounded below on s>=b+1 by a fixed positive number. If
delta is not sufficiently small, delta Z<=M0 already bounds
Z. Thus no formal current limit is used.

## 4. A common-row approximation of the coarse test

The constant-posterior coefficient fiber is not silently declared
to be an actual law with two different rows at the same phase
point. It is the following limit of legitimate distinct-source
snapshots.

Choose two points z_0^epsilon and z_1^epsilon on distinct spatial
slices, both tending to zero, and let

    mu_0^epsilon=(1-pi) delta_(z_0^epsilon),
    mu_1^epsilon=pi delta_(z_1^epsilon).

There is one smooth bounded scalar function a_epsilon(z) with

    a_epsilon(z_i^epsilon)=A_i,
    min(A0,A1)<=a_epsilon<=max(A0,A1).

The full increment-even row q_epsilon(z,w)=a_epsilon(z) is common
to both colors. It has rank-one Hilbert factorization, with
factor norm bounded independently of epsilon. Its velocity
marks act at the two distinct spatial slices. At the snapshot,
the actual colored coefficient moments are exactly A_i mu_i.

Observe the two measures with one fixed nondegenerate Gaussian
rho. Then

    P_i^epsilon=pi_i rho(. -z_i^epsilon),
    N_i^epsilon=A_i P_i^epsilon,

so the coefficient labels in the potential are exactly A_i.
As epsilon tends to zero,

    P^epsilon ->rho,
    u^epsilon=P_1^epsilon/P^epsilon ->pi

pointwise. The row remains a common row for EVERY positive
epsilon; no limiting common row at the coincident point is
required or claimed.

Suppose a proposed local-potential theorem has the uniform
coarse bound

    int P^epsilon phi(log P^epsilon,u^epsilon)>=-C0             (SCG8)

for all these snapshots, with C0 independent of epsilon, Z,
and the candidate. Since phi<=B, SCG8 bounds its weighted
negative part by B+C0. Fatou's lemma gives

    int rho [phi(log rho,pi)]_- <=B+C0.                        (SCG9)

Thus SCG2 holds with a changed structural constant. No uniform
integrability of derivatives or signed dominated convergence
is needed. For a general fixed-label potential this argument
applies to its restriction to the exact fiber N_i=A_i P_i.

This realization tests a UNIVERSAL coarse-bound assertion over
common-row compact initial populations. It is not an original
W solution on a future time strip. In particular, it is not
claimed to satisfy a prescribed normalized separation of the
native near-bit anchors, their fixed geometric lower bounds,
or their own-error history. Those additional requirements can
prevent using this approximating family in a particular proof.

## 5. Consequence and limitations

SCG28 narrows one possible escape from SCB28: replacing pointwise
coarse control by a UNIVERSAL integrated Gaussian coarse bound
does not rescue the same local all-gradient zero-axis potential.
The angular and radial matrix conditions turn that integral
bound into the strip bounds needed for the contradiction.

The result still does not exclude:

- an intrinsically spatially integrated identity whose validity
  does not require the local matrix at arbitrary gradients;
- a coarse estimate valid only on a restricted native family
  that does not contain or approximate Section 4;
- a nonzero pure-axis baseline with its complete boundary
  cancellation retained;
- explicit output/covariance/time dependence and all of its
  actual derivative terms;
- a native-history estimate using the whole physical interval.

It also does not prove a sign for the full stable generator of
the common-row snapshots. Their role is only to test a proposed
coarse boundary estimate for the local-potential ansatz.

## 6. Dependencies and next action

- SCB28 v1:
  receiving_signed_coarse_band_log_density_obstruction.md,
  blob 81a187c270567df328330b03f636ca73277b942a.
- PSO28 v1:
  product_positive_scalar_potential_log_density_strip_obstruction.md,
  blob 0adc1c3371edbed97c45bb8f7a1e1aeb380d6795.
- CSP28 v2:
  product_concave_signed_binary_power_and_small_density_correction.md,
  blob 63c7990674ab58bf8a66cecf64aeb09c3c618a56.

Next action: retain an actual integrated or restricted-native
mechanism when proposing the finite-factor binary current.
A bounded coarse integral alone is not enough to justify the
tested local matrix completion.

Version 1 is preserved at
../versions/receiving_signed_coarse_gaussian_integral_obstruction_v1.md,
with blob e01ad45e648903db2bddf2c9fca3430447c163af.
