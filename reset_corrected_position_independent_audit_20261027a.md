# Independent reconstruction of corrected position and the noisy-label bridge

Date: 2026-10-27. Reviewer: `/root/final_geometry`.
Candidate: `reset_corrected_position_noisy_label_bridge_20261027a.md`,
frozen Git blob `ce09bb668a9ebf93d3526d4e5c8dc485928b64bf`.

Result: **NO_GAP_FOUND in the stated bounded-test, beta-moment, and
positive-noise information comparison.** The reviewer reconstructed the
generator, covariance normalization, unbounded Lyapunov passage, and Bayes
risk comparison directly. No claim about a Brownian limit, uniform occupation
integrability, or persistence of a Borel label at a vanishing q-dependent
noise scale is included in this verdict.

## ZNA1. Corrected drift and the two noise normalizations

For Z=X+V/q, ordinary transport contributes V dot grad phi(Z). A receiving
reset replaces V by sqrt(q)G, where G is standard Gaussian, so its increment
in Z is (sqrt(q)G-V)/q and its rate is q. Its mean contribution is exactly
-V dot grad phi. These terms cancel. The residual reset generator is
therefore the compensated finite-jump term displayed in ZNB2.1.

The original K part is still increment-even in w. Its centered second
difference uses the shift w/q; no integral of w over the untruncated stable
tail is needed. Changing variables w=q a gives the factor q^(-sigma) in
ZNB3.3, with the small-a Hessian and large-a boundedness estimates.

Writing y=V/sqrt(q), the reset increment is (G-y)/sqrt(q). The rate times
its second moment is Id+y tensor y, so the coefficient in the generator
is (1/2)(Id+y tensor y):D^2 phi. The factor of one half and the simultaneous
rate-q/covariance-q choices are correct. A C^(2,theta) Taylor remainder
has exactly q^(-theta/2)(1+|y|^(2+theta)) size. The candidate explicitly
does not integrate this remainder using a merely beta-order moment.

On bounded pre-stop regions, all compensated test terms are integrable;
the bounded phi keeps actual terminal overshoots harmless. This justifies
the localized true-martingale assertion. At sigma<=1, the absence of a raw
integrable Z martingale is correctly retained. At sigma>1, finite initial
first moments and the usual small/large-jump decomposition give the stronger
integrable assertion if it is wanted; it is not used by the main result.

## ZNA2. The beta Lyapunov estimate, including localization

For 0<beta<min(1,sigma), Phi(v)=(1+|v|^2)^(beta/2) has uniformly bounded
Hessian and global beta-Holder increments. Hence its centered stable
generator is bounded above by C Lambda, uniformly in the base state and
predictable history. The two radial integrals are finite because sigma<2
and beta<sigma.

The reset contribution is exactly q(c_q-Phi), with
c_q=E Phi(sqrt(q)G)<=C(1+q^(beta/2)). An especially direct justification
of the localization passage is to use the nonnegative integrating-factor
Lyapunov function. Before each compact exit,

    e^(qt) Phi(V_t)-integral_0^t e^(qs)(C Lambda+q c_q)ds

is a local supermartingale. On a fixed finite horizon its negative part
is bounded by a deterministic constant. Standard localization followed
by Fatou therefore yields

    e^(qt) E Phi(V_t)
       <=E Phi(V_0)+(C Lambda+q c_q)(e^(qt)-1)/q.

This is exactly ZNB4.3. It preserves the true overshooting value and does
not require a uniform first or second velocity moment. Smooth concave
truncations provide the alternative described by the author: concavity
keeps the original generator upper bound uniform and permits the same
localization. Integrating the resulting inequality in t gives ZNB4.4,
including the initial contribution of order (qT)^(-1).

## ZNA3. The information comparison uses the actual coupling

At each physical time the two noisy observations are coupled by the actual
identity Z-X=V/q. The Gaussian translation estimate bounds the L1 distance
of each tagged convolved measure by
C E[1_{I=i} min(1,|V|/(qr))]. Summing the two tags gives the same bound
without a factor depending on either label probability.

For binary labels the posterior variance integral is H(a,b)=ab/(a+b).
Its derivatives are b^2/(a+b)^2 and a^2/(a+b)^2, both in [0,1]. Thus H
is Lipschitz in the sum norm on the entire nonnegative quadrant, including
the origin by continuity. Applying this after the tagwise L1 comparison,
then averaging the revealed uniform physical time, proves ZNB5.2.

The inequality min(1,a)<=a^beta and the actual beta moment give the leading
scale q^(-beta/2)r^(-beta). For r=q^(-kappa), kappa<1/2, it tends to zero
at rate q^(-beta(1/2-kappa)). The initial contribution is
q^(-1-beta(1-kappa)), as stated. Neither argument assumes an unsmoothed
position density or continuity of a possible spatial partition.

## ZNA4. Accepted scope and remaining gap

Equivalence of each fixed finite-reset law with a reference law preserves
I=chi(t,X_t) at zero observation noise separately for that law. It does
not imply R_q^X(q^(-kappa))->0 uniformly along increasing q. The candidate
retains precisely this missing trace estimate. If it were supplied,
ZNB5 would transfer it to corrected position at that scale; a separate
actual mixing/lower-risk estimate or sufficiently strong limit would
still be needed for a contradiction.

In particular, weak convergence to a diffusion and the small displacement
V/q do not control an arbitrary fine Borel label. No assertion resolving
the unrestricted research target follows from this accepted auxiliary
bridge alone.
