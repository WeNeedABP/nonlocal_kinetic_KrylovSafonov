# Independent audit of smooth-shell Mobius path-law equivalence

Date: 2026-10-29. Reviewer: `/root/coupling`.
Verdict: **NO_GAP_FOUND at the precise stopped Cauchy-law scope.**

## MEA1. Frozen source and the exit-jump clarification

Complete candidate read: `root_mobius_shell_equivalence.md`,
`ac020a10563ad91c381e9dd4d28de9ecc72fdbb2` (HME).
This version explicitly defines the likelihood integrand with
1_[0,tau_K], evaluated at the pre-jump state, retaining the actual
cone-exit jump. The preceding version was mathematically unchanged
apart from making that predictable convention explicit.

The complete algebraic RCG source is
`coupling_reciprocal_clock_generator.md`,
`eb05e2790378d92ae58269a5194d84d2825a52e3`.
The complete smooth-carrier SEC source is
`trace_smooth_shell_endpoint_cone_carrier.md`,
`368f441dc47a034c7d94047e6997b9e4fa907087`, independently audited in
`coupling_audit_smooth_shell_endpoint_carrier.md`,
`f7112a112e5ebadda75593744510d6aec81b0f14`.

## MEA2. Two shell costs with no hidden first-intensity bound

On a compact positive r-cone, the involution obeys
phi_r(z)=-z+O(z^2), uniformly at small marks. If either rho(M_j z)
or rho(M_j phi_r(z)) is nonzero, involutivity places z in a fixed
comparable annulus of radius M_j^(-1). Smoothness and evenness of
rho give an amplitude difference O(M_j^(-1)) there. The state
factor theta_j is identical in the two terms; its arbitrary Borel
dependence contributes no derivative or comparison error.

Those enlarged annuli have uniformly bounded overlap for the fixed
geometric shell ratio. Their Cauchy masses are O(M_j). Squaring
the amplitude and summing with the overlap bound therefore costs
sum M_j^(-1). Multiplying the amplitude by |z| instead gives the
same summable first-moment cost. Both estimates are uniform in the
live state. In contrast, the zeroth absolute intensity can cost a
constant per shell and is not assumed finite. This distinction is
retained throughout HME.

## MEA3. True likelihood and strict equivalence

The ratio b=delta/a is predictable, bounded by 1/2 after choosing
the first shell sufficiently small, and has a deterministic bound
on its squared compensator rate. The stochastic integral against
the original compensated jump measure is thus well defined in L2.
The stopped stochastic exponential obeys the Ito square estimate
E Z_t^2<=1+D integral_0^t E Z_s^2 ds. Gronwall gives a uniform L2
bound at all localization levels. Uniform integrability removes the
localization and proves E Z_t=1; this is a true likelihood rather
than merely a positive local martingale.

Strict positivity is separately paid. The compensated log integral
has finite L2 norm, while its correction has absolutely finite
variation by |log(1+b)-b|<=C b^2. Hence log Z_S is finite almost
surely. The resulting Q and P are mutually absolutely continuous
on the fixed horizon. A finite entropy estimate alone would not
have supplied this conclusion. Since Z starts at one and is a true
martingale in the filtration retaining the initial data, conditional
expectation also preserves the complete initial law.

The construction stops the likelihood after the cone exit, rather
than reapplying it after a possible reentry. This history dependence
is correctly retained at this intermediate path-law stage; its
reciprocal interpretation is only required up to that first exit.

## MEA4. Compensator and PV drift agree exactly

The product rule with Z for finite-intensity predictable jump tests
gives the new compensator a_M nu before exit, including the exit
jump. Square-integrable truncations extend it to the required
martingale identities. The kinetic finite-variation relation Y'=R
is unchanged by equivalence, and no continuous velocity covariance
is introduced.

In the symmetric truncation h(z)=z 1_(|z|<=1), rewriting the old
compensated jump integral under Q adds exactly

    integral h(z)[a_M(z)-a(z)]nu(dz).

This is absolutely convergent by the independently paid first-moment
cost. Since the old a is even, it is precisely the symmetric-PV
first moment of a_M. Adding it to the compensated a_M generator
therefore yields PV integral [g(r+z)-g(r)]a_M(z)nu(dz), exactly
RCG's transformed generator. Leaving the drift at zero would indeed
be an error; HME does not do so.

## MEA5. Carrier transfer and remaining scope

SEC's terminal null carrier is a probability-one event under the
fixed target law. Mutual absolute continuity preserves it. The
positive compact-cone survival event also remains positive, because
the likelihood is strictly positive on every original event of
positive probability. These transfers occur on one fixed path space;
there is no weak passage through a null-set indicator.

The note consequently supplies the exact stopped-law equivalence
needed by the reciprocal construction. It does not alone establish
a global single Borel original kernel, an independent-pair crossing
law, or an immutable spatial tag. Those distinctions are stated
correctly and remain separate from this clean likelihood audit.
