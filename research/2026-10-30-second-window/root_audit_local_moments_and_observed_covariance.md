# Independent audit: local moments and retained-velocity covariance

Date: 2026-10-30. Reviewer: /root, independently reconstructing proofs written by /root/age_entropy and /root/fractional_flux. This is a scoped mathematical review, not formal verification or a resolution of the unrestricted target.

## Sources and review scope

- LVM: age_local_velocity_moments.md, frozen blob d38f7561fe2289173f580da7c92810fc8b12ed45.
- VOC: flux_velocity_observation_covariance.md, frozen blob 503c222067bf015787f1c814423f5396eb0bec66.
- Exact target: ../../launch_message.txt, retained verbatim in ../../checkpoint.md.

VERDICT: NO_GAP_FOUND in LVM1--8 and VOC1--6 at their stated scopes. Neither source proves the zero-observation entropy bound, a common spatial evolution, or spatial communication.

## 1. Reconstruction of the actual increment estimate

For a predictable even row bounded above by Lambda, decompose velocity increments at an arbitrary radius r. The number of jumps larger than r has expectation at most C T r^(-sigma). The compensated marks at most r form a square-integrable martingale with expected quadratic variation at most C T r^(2-sigma). Annular changes of compensation have zero drift, by evenness and the finite annular first moment. On the event of no large jump, the velocity increment equals this small martingale. Doob therefore yields the tail bound min(1,C T r^(-sigma)), after changing its structural constant. Integration of this tail gives every p moment with 0<p<sigma. This argument is valid conditionally on initial information and does not require a moment of a large jump before the probability split.

The maximal increment moment, together with the assumed initial moment, supplies one integrable pathwise envelope for all stopped endpoints. This is enough for uniform integrability even when the initial moment is assumed at exactly the exponent used by the test.

## 2. Reconstruction of the transport tests

For beta<min(1,sigma), psi(u)=u(1+u^2)^((beta-1)/2) has bounded second derivative and a global beta-Holder bound. Thus its paired generator is uniformly bounded by the integrals of |w|^2 on |w|<=1 and |w|^beta on |w|>1. A bounded nondecreasing Phi_R with Phi_R'=1 on [-R,R] gives

    v.grad_x[Phi_R(e.x)psi(e.v)]
      =Phi_R'(e.x)(e.v)^2(1+(e.v)^2)^((beta-1)/2)>=0.

This controls |e.v|^(1+beta) on the selected strip, with an additive bounded error. Nonnegativity outside the strip prevents an unaccounted exterior transport term. The stopped formula, maximal endpoint moment, bounded generator and Fatou establish LVM1. Summing coordinate strips controls the spatial ball.

When sigma>1, psi(u)=u has exactly zero compensated stable generator: the small-mark compensated increment is zero pointwise and the large-mark first moment is absolutely integrable and odd. The transport term is Phi_R'(e.x)(e.v)^2. Its stopped expectation is bounded solely by the initial and maximal first moment, proving LVM2 with no collision-time term. This gives a local spacetime second moment; it does not contradict the infinite global second moment of stable velocities.

Positive integration over actual old/birth continuations proves LVM6--7, with the displayed source moments. A Gaussian receiving source pays these moments. An arbitrary old population is not assigned a first moment merely from its mass. The retained-born representation is needed where the proof invokes it.

## 3. Reconstruction of the observation identity

Augment any finite latent prior by independent noise Z with finite variance, and retain Y=V+Z together with the additional common observation W. For nu=r0 mu, 0<=r0<=M, conditional expectations give

    K-rJ=-p Cov(Z,r0 | W,Y).

On bounded Y sets, |V|<=|Y|+|Z| pays both fluxes, so this identity never subtracts undefined global first moments. Conditional Cauchy--Schwarz and r0^2<=M r0 give

    |K-rJ|^2/n <=p Var(Z|W,Y)(M-r).

The r=0 convention is correct because nonnegative r0 vanishes conditionally there. Integration gives M E|Z|^2 mu(total). The Bessel characteristic function yields covariance a R^2 I by differentiation at zero. Cauchy--Schwarz against grad_x log r gives VOC6 with the coefficient 1/(4 theta).

This bound requires the observed Y. Removing Y changes the conditional covariance back to the original velocity covariance; data processing for entropy does not preserve the flux estimate. An added static background also needs its exact independently assigned flux.

## 4. The localized interface and remaining obligations

A compact spatial restriction of a Gaussian-born population has the second velocity moment needed in LVM8 when sigma>1. Its covariance includes intrinsic conditional velocity variation unless a valid globally monokinetic subsystem is supplied. Restricting a normal current to its singular projection is not automatically such a subsystem.

Spatial cutoffs produce source terms grad chi.J and grad chi.K. Their age-weighted entropy contributions are paid by the local absolute flux and the explicit logarithmic factor; no claim of a vanishing normalized boundary budget follows. Time traces must also remain.

The two results remove distinct technical premises: LVM pays actual local higher moments; VOC pays a phase-observation commutator without any original velocity moment. They do not jointly eliminate smoothing, since the latter retains velocity observation and the former has no observation-decay rate.

MOST_FRAGILE_STEPS_RECONSTRUCTED: stopped linear test at sigma>1; annular compensation and large-jump overshoots; local definition of the observed flux; division on the zero-density set; preservation of exact observation variables.

SOURCE_AND_HYPOTHESIS_CHECKS: exact actual-law upper stable bound, increment evenness, finite horizon and specified initial/source moments; no Markov, phase-density, row-continuity or source-receiver-symmetry premise introduced.


## 5. Independently reconstructed strengthening and sharp threshold

Later frozen LVM version: 185c4f649cd7dadaf589f3a22903e1079dc20a1c. It extends beta to the whole range 0<beta<sigma, hence local velocity powers p=1+beta<1+sigma. The earlier frozen proof remains covered by sections 1--4. I independently checked the new generator estimate: split marks at r=(1+|u|)/2; the small-mark paired Taylor difference is bounded by C(1+|u|)^(beta-2)|w|^2, and the remaining difference by C|w|^beta. Both integrated contributions are bounded by C(1+|u|)^(beta-sigma), hence uniformly bounded. Initial and stopped endpoint beta moments remain available because beta<sigma. The proof and all positive-cohort integrations therefore extend as stated. The exact beta=1 zero-generator improvement is unchanged.

Threshold source: age_local_moment_threshold.md, frozen 98d16ae906f3c2f191ca58cf88a3eeabbd312277. VERDICT: NO_GAP_FOUND in its additive stable example. At annular impulse scale A, the rate is C A^(-sigma); the uniformly positive compact prestate event holds on a short deterministic interval. Conditional independent future increments stay within A/4 for c/A with probability at least one half for large A. The resulting speed is in [A/2,3A] while the position remains in the chosen ball. Two successful intervals at one scale cannot overlap, because another jump of size at least A violates the first interval's future-increment bound. Thus that velocity band contributes at least c A^(p-1-sigma). Taking A=8^n gives disjoint velocity bands and divergence for p>=1+sigma. This is a sharp local moment obstruction even for Gaussian initial velocity, not a failure of the target Holder estimate.
