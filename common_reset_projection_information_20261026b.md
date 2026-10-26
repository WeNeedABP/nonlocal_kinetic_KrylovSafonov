# What one common-velocity reset pays, and what spatial relay it still needs

Date: 2026-10-26. Author:
`/root/clock_hessian/general_prior_passive`.
Status: exact measure identities and actual-energy consequence proved below.
This records the common-reset relay interface, not a new overlap lower bound.
It is consistent with, and partly recovers, SRE and the older DFR reset
observability identities. No independent novelty is claimed for the
conditional-variance algebra.

Inputs read: `solution_colored_receiver_energy_overlap_20261026b.md`
(SRE), `near_extremal_exit_color_localization_20261026b.md` (NCL),
`actual_branch_reveal_entropy_cancellation_20261026b.md` (ARE), and
`density_free_reset_observability_20261025b.md` (DFR, baseline blob
7e1cfab1f78c4a24d03bd9df8197b2976a72d2ec).

## CRP1. One mixed population and an exact common reset

Let mu be a finite measure of mass m on (B,V,I), where I in {0,1} is the
low/high population label and B is one COMMON base record, for example
(source record, physical time, spatial position). The base must not add
a population-revealing tag. Let mu_i be the I=i phase submeasure and
rho_i its B projection; put rho=rho_0+rho_1. All the measures may be
singular. Define Radon--Nikodym posteriors

    pi(B,V)=dmu_1/d(mu_0+mu_1),
    a(B)=drho_1/d(rho_0+rho_1)=E_mu[pi|B].                (CRP1.1)

A common reset keeps (B,I) and replaces V by U drawn from a probability
kernel H_B(du) that depends only on B, not on V or I. The post-reset
branch law is EXACTLY rho_i(dB)H_B(du). Its label posterior is a(B),
independent of U. Therefore the noiseless posterior-square loss is

    R_pre-R_post
       =integral pi^2dmu-integral a^2drho
       =integral |pi-a|^2dmu>=0.                        (CRP1.2)

There is no receiving density assumption and no change of either base
measure. This is the information in the old velocity that the reset
discards. A finite-rate real original common-mark channel realizes this
same reset on its actual event occupation; a virtual reset has the same
post-state measure only when its injection is explicitly this pushforward.

## CRP2. The remaining information is exactly a spatial-overlap quantity

The post-reset Bayes error is

    V_B=integral a(1-a)drho
       =integral (drho_0/drho)(drho_1/drho)drho.          (CRP2.1)

If rho_0 wedge rho_1 is the maximal common submeasure, then

    (1/2)||rho_0 wedge rho_1||<=V_B<=||rho_0 wedge rho_1||. (CRP2.2)

Indeed the two densities sum to one, so their product lies between one
half and one times their minimum. The pre-reset Bayes error is
V_phase=integral pi(1-pi)dmu, and

    R_pre-R_post=V_B-V_phase.                            (CRP2.3)

Thus a common reset removes velocity-dependent label information but
leaves exactly the information stored in the common base B. If B includes
physical time and position, generating a positive V_B is, up to a factor
two, the TIME-INTEGRATED projected overlap obligation in SRE. An isolated
spatial path crossing supplies no lower bound for this occupation measure.

## CRP3. Original Gamma pays the reset error on the same occupation

Let f(B,v) in [0,1] be the actual solution color on a common physical
clock. Assume source velocities lie in a bounded set J_0, H_B is supported
in a fixed bounded set J and has a common bounded density there, and the
original kernel has its stable lower bound. Then

    integral H_B(du)|f(B,u)-f(B,v)|^2<=C Gamma_K(f)(B,v). (CRP3.1)

This is SRE2's pointwise coercivity on the SAME spatial position and time.
Put

    d_pre=integral |I-f(B,v)|dmu,
    E_pre=integral Gamma_K(f)(B,v)dmu.

The actual reset-color prediction error obeys

    Q_post:=integral |I-f(B,u)|^2 mu(dB,dv,dI)H_B(du)
                        <=2d_pre+C E_pre.               (CRP3.2)

Conditional expectation minimizes squared error, so

    V_B<=Q_post<=2d_pre+C E_pre,
    R_pre-R_post<=2d_pre+C E_pre,
    ||rho_0 wedge rho_1||<=4d_pre+C E_pre.               (CRP3.3)

These are genuine paid common-reset statements on actual occupations.
They require no receiver-law domination and no density for the pre-reset
velocity. In near-extremal NCL/SRE applications both d_pre and E_pre are
small, so the reset destroys only a small amount of exact-state label
information: almost all surviving label information must be spatial/
clock information in B.

A squared birth-color bound alone gives only a square-root first-color
bound by Cauchy--Schwarz. PMB's all-original-mark Poisson product estimate
supplies the stronger first-color payment when the reset density is
subordinate to a genuine original channel. That is a separate actual-law
input, not a consequence of (CRP3.2).

## CRP4. Why this does not pay the mixed Gaussian reveal defect

The identities above concern an exact base/phase observation. Adding an
external Gaussian before or after a velocity reset produces two different
experiments; their order is not generally a Markov garbling. Consequently
(CRP1.2) does not prove a favorable sign or small bound for ARE's mixed
Gaussian reveal derivative plus copied insertion. The algebra cannot be
used to discard that term.

A relay that only reveals the old birth state, resets velocity with H,
and invokes branchwise CIC therefore has not created common spatial mass.
Its noiseless residual is exactly (CRP2.1), and its smoothed mixed residual
still requires the actual evolving-prior comparison from ARE. To advance
the target, actual transport/renewal must produce a positive lower bound
for the shared (physical time, position) overlap, or provide a new direct
bound for that mixed reveal current. This note proves neither. Its useful
role is to preserve the correct common measure and identify which entropy
loss is genuinely paid by the original Gamma at a reset.
