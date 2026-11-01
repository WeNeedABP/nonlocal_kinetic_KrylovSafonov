# Testing the entropy-current bridge to CPK's actual plane roughness

Date: 2026-11-01. Author: `/root/carrier_packing`.
Status: source-interface reconstruction and exact unresolved obligation.
No new unrestricted closure and no counterexample to the stable target.

## CPE1. The question tested

CPK proves that a positive Borel conditional-hyperplane carrier requires
large, rapid variation of its affine planes under actual transverse-jump
Palm sampling. In d=1 the plane is the point b(t,x). The connected probe
was whether the measure-valued divergences of ALL velocity entropy
currents automatically bound these Palm oscillations.

The existing repository already contains the relevant exact algebra in
VRA, source_velocity_resolved_anomaly.md, and the dual-density closure in
CRR, label_rigidity_cdf_rank_renormalization.md. The calculation below
reconstructs their interface with CPK; it is not relabeled as a new VRA
theorem. The strongest source-sensitive remainder is retained explicitly.

## CPE2. What the full actual entropy family really supplies

For a one-dimensional bounded-jump actual velocity martingale with
finite local third moments, let mu=dt Law(X_t) and assume temporarily
the STRONGER whole-law monokinetic property V=b(t,X_t). Then for every
smooth eta with compactly supported eta'',

    partial_t[mu eta(b)] + partial_x[mu b eta(b)] = S_eta,

    S_eta(dz) = mu(dz) integral eta''(xi) m_z(xi) dxi,             (CPE1)

where m_z is the actual nonnegative jump-segment density

    m_z(xi) = integral_(|xi-b(z)|)^R
                    (a-|xi-b(z)|) k(z,sgn(xi-b(z))*a) da.        (CPE2)

It is positive off b(z) within the retained jump radius. No deterministic
rank construction has this identity merely because its unconditional
jump-time marginal is diffuse: the ACTUAL predictable compensator is
used in (CPE1).

Let p_r,u_r,pi_r be VRA's spatially observed mass density, mean velocity,
and variance density. Its exact perspective calculation is

    S_eta*phi_r = partial_t D_eta,r + partial_x F_eta,r
                           + eta''(u_r) pi_r partial_x u_r.     (CPE3)

Whole monokineticity and finite third moments imply that both error
currents D_eta,r and F_eta,r tend to zero in L1 on compact time buffers.
Consequently the simultaneous velocity-resolved defect is

    pi_r partial_x u_r delta_(u_r)(dxi) dt dx
                 --> mu(dz) m_z(xi) dxi                         (CPE4)

when tested against smooth compact products in z and xi. The right side
is diffuse away from the graph, whereas the approximating signed defect
lives at the observed mean. Its absolute density relative to observed
mass is

    f_r = (pi_r/p_r) |partial_x u_r|.

VRA's exact conclusion is that on suitable nonzero compact source
cutoffs, integral (f_r log f_r-f_r+1) p_r diverges to infinity. This
uses actual positive stable source production. It does not upper-bound
the defect or the CPK Palm oscillation; it shows how a hypothetical
whole graph would have to sustain a concentrating transport defect.

The bounded observation score only gives

    |partial_x u_r| <= C r^(-1)
                           E[|V-u_r| | observed (t,x)],
    integral pi_r |partial_x u_r| dx
         <= C r^(-1) E|V-u_r(t,X+rG)|^3.                       (CPE5)

The cubic prediction error tends to zero but has no supplied rate.
The factor r^(-1) is the exact unpaid product. Finite signed entropy
divergence does not permit deleting it, taking absolute values after
the distributional limit, or inserting the nonsmooth conditional field
as a test. The CPK event depends on precisely this unresolved actual
field variation.

## CPE3. A singular-component application has an additional gate

CPK only assumes a hyperplane constraint on a positive carrier E.
PSH does not make the ENTIRE phase occupation monokinetic. Hence (CPE1)
cannot be restricted to E and then used as a whole-graph equation.

The exact finite-reset diagnostic VSF demonstrates the omitted term:
its conditional variance vanishes on the waiting singular component,
but the variance flux of the complementary absolutely continuous
population has a normal-trace jump equal to the positive source on that
component. VSF lacks stable lower activity; it is a localization
countertest, not a counterexample to CPK or the target.

For the full actual stable law, the weighted variance identity WVP is

    partial_t U_r + div_x F_r
                      = S_r - 2 rho_r C_r:grad_x b_r.           (CPE6)

Its lower source bound is genuine. It yields a cubic prediction debit
for the WHOLE population, but the complementary flux and the signed
covariance-gradient contraction remain when one tries to isolate E.
Neither the polar rank condition nor the finite variation of Div M
supplies the needed trace or renormalization.

## CPE4. Concrete outcome and next success test

The proposed automatic bridge from finite entropy-current divergences
to a CPK Palm-freezing estimate is NOT established. Its earliest unpaid
step is an absolute bound on the covariance-gradient product in (CPE3)
or a legal carrier localization of (CPE6). The already inspected Airy
and Hencl examples explain why rank-one positive matrices and generic
pure-jump paths cannot fill this step: they do not possess the full
actual diffuse predictable stable source.

A precise useful next claim is an estimate, for the SAME actual law,
giving CPK's plane-oscillation probability d_j <= 1-epsilon along
infinitely many shells, with epsilon>C_0 a. One possible sufficient
mechanism would bound the absolute defect (CPE5) in a source-localized
class strongly enough to transfer weak current tests to the actual
Palm occupation events. That mechanism has not been proved here.

CRR already closes the WHOLE-graph case under dual local Lebesgue
density integrability, including rho,j in L2. This criterion must not
be claimed from the mere measure-valued divergence statements. Existing
subcritical Airy examples and actual high-Lp failures leave that density
premise unpaid.

## Inspected exact supporting files

- ../2026-10-28-continuation/source_velocity_resolved_anomaly.md: VRA2--5.
- ../2026-10-28-window/weighted_velocity_variance_production.md: WVP3--6.
- ../2026-10-28-window/weighted_variance_singular_flux_probe.md: VSF3--5.
- ../2026-10-28-window/label_rigidity_convex_entropy_source_gap.md: CEV1--4.
- ../2026-10-28-window/label_rigidity_cdf_rank_renormalization.md: CRR1--5.
- ../2026-10-28-continuation/source_airy_rank_one_source_gap.md: ARG1--4.
- ../2026-10-28-continuation/entropy_compatibility_dual_weak_sard_countertest.md:
  exact geometric scope and missing positive finite entropy source.
- ../2026-10-28-continuation/rank_hencl_pure_jump_compensator_obstruction.md:
  HPJ2--4's predictable-versus-unconditional compensator distinction.

These are reconstruction sources, not a new external theorem application.
The exact authoritative target remains unchanged and unresolved.

## CPE5. Updated pressureless-entropy equivalence source check

Checked 2026-11-01 in the primary published text: Jose Antonio Carrillo
and Sondre Tesdal Galtung, *Equivalence of entropy solutions and gradient
flows for pressureless 1D Euler systems*, Mathematische Annalen 395,
article 93 (24 June 2026), DOI
https://doi.org/10.1007/s00208-026-03522-5 .

Definition 4.5 imposes Kruzhkov entropy inequalities for the cumulative
mass M and its specified mass-coordinate flux. Section 4.1 relates that
flux to initial velocity and forcing through the characteristic/rank
description. These are not the same hypotheses as knowing all the
rho-weighted convex velocity entropy currents in CPE1.

Accordingly the equivalence theorem does not presently supply either
the mass-coordinate chain rule for our unrestricted actual law or a
regulated representative of its velocity graph. That conversion would
need a separate proof. The paper therefore does not close the weighted
pressureless entropy-rectifiability obligation in CDO5; no such closure
is claimed from its title or from the word entropy.
