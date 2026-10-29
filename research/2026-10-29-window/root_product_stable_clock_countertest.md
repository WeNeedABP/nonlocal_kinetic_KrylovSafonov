# Product birth does not guarantee a finite stable concentration clock

Date: 2026-10-29. Author: `/root`.
Status: proved auxiliary composition, independent audit requested.
This strengthens SCC to a genuine product initial probability under
the same exact scalar coefficient.

## PCK1. The fixed-parameter conclusion

There exist fixed d=1, sigma in (0,2), and 0<lambda<=Lambda<infinity,
one autonomous increment-even full stable kernel, and an initial
PRODUCT probability

    P_0(dx,dv)=rho_0(x)dx r_0(v)dv

such that for every prescribed finite horizon T>0 there is an actual
law on that horizon with this same kernel and initial probability,
whose spatial occupation has a density rho(t,x) and satisfies

    P(integral_0^T rho(t,X_t)dt=infinity)>0,             (PCK1.1)

and, on an event of positive probability,

    liminf_(epsilon->0) integral_0^T
           (law(X_t)*phi_epsilon)(X_t)dt=infinity.      (PCK1.2)

The initial velocity factor is smooth and positive, has bounded
relative first and second derivatives, and is a legitimate finite
receiving profile for the stable lower kernel from bounded departure
velocities. Both initial factors have a finite positive sub-sigma
moment; the tempering parameter can pay any specified finite list
of initial moments compatible with the displayed product factors.

Here the spatial factor may be unbounded at zero. This is an exact
product birth with an independent initial velocity, not a claim that
it is the literal first selected receiver cohort of a sharp classical
failure family. That latter source-history interface remains unpaid.

## PCK2. Exact inputs

- SCC: `root_stable_concentration_clock_countertest.md`,
  `723aae583bf43261d87ae67aad14032ccf389fea` (scope-corrected).
  Its independent audit is
  `coupling_audit_stable_clock_countertest.md`,
  `f2f2b61e9eeb6f97e2fd6ec0edd23ab9c5a4d311`, for the identical
  mathematical argument before that final-paragraph scope correction.
- NSH: `root_near_two_stable_superharmonic_hitting.md`,
  `b4e632ad4d44aa79df0b848454f879555fac5855`, and independent audit
  `c0165a639461de16e9b5c780be168127aaf825fe`.
- OCE: `coupling_origin_clock_explosion_cutoff.md`,
  `ed96e8b17678d4240d2f3aaf8c3507948005dcd3`.
- EAR: `binary_exact_coefficient_axis_repair.md`,
  `193aa435ced23002ff839a5eb5f6b88a41834c1e`.
  This is an independent reconstruction of the exact-coefficient
  repair proposed by the present author, followed by a full proof.
- FST: `trace_nonlocal_finite_source_tempering.md`,
  `5467103a2bc346823b2f575a3c63c6cad3cccdfe`.
- FRA: `../../finite_rank_nonlocal_adjoint_entropy_20261027a.md`,
  `2f510031b18ab0f23d485fe1b806a6c45185c454`.

EAR and FST were read in full for this composition. FRA's exact
existing-law, scalar-factor and initial-moment hypotheses were checked,
rather than using an informal entropy slogan.

## PCK3. Exact original coefficient and product law

Fix the same gamma=11/4 and any one sigma sufficiently close to two
for NSA and NSH. Set p=1+sigma. Use the original NSA scalar a_sigma,
including its factor 2-sigma in the physical kernel bounds.

FST gives a probability

    q(x,v)=Z^(-1)(1+x^2+|v|^(2p))^(-m) mu_sigma(x,v),

with finite positive source Cq+A_sigma* q>=0 of mass C, for m large.
EAR proves that NSR's finite-source realization retains EXACTLY a_sigma
in this case. The proof order is material: first NSR gives an actual
relaxed scalar law; PTC excludes its occupation of x=0; only then
uniform convergence of the sheared flux quotient off that axis pins
the limiting coefficient to a_sigma(Z_(t-)). Its resulting marginals
satisfy P_t^q>=e^(-Ct)q dz.

The global domination

    q(x,v)<=C |x|^(-gamma/p)(1+x^2)^(-m/2)
                                         (1+v^2)^(-pm/2)

allows separate normalization of the two factors to rho_0 and r_0.
Choose m large enough that pm>=1+sigma and all desired initial
moments are finite. Then q<=C_pi rho_0 r_0. Mix a sufficiently small
positive multiple of P^q with EAR's actual law from the complementary
initial probability. EAR proves existence of that complement under
the SAME a_sigma; it does not mix a different hidden coefficient.
The resulting P^prod has the exact product initial law and

    P_t^prod>=c e^(-Ct)q dz.                            (PCK3.1)

The receiver condition follows directly from the polynomial tail:
for each bounded departure set |v|<=R,

    sup_(|v|<=R,v') r_0(v') |v'-v|^(1+sigma)<infinity.

Thus a positive finite multiple of r_0(v')dv' is dominated by the
stable lower receiving measure on those departures. Differentiating
log r_0=constant-(pm/2)log(1+v^2) also gives the stated relative
derivative bounds.

## PCK4. Density, hitting, and the two clocks

The one-factor scalar entropy theorem FRA applies to this EXISTING
actual law and its finite initial sub-sigma moment. It gives a
spacetime phase-occupation density, hence an ordinary spatial
occupation density rho(t,x). It does not claim density of every
deterministic-time phase marginal.

Integrating PCK3.1 in velocity and using FST's retained singularity
gives, as a spacetime measure inequality,

    rho(t,x)>=c_T zeta_0(x)|x|^(-(gamma-1)/p)             (PCK4.1)

for a fixed cutoff near zero and all t in the observation horizon,
outside an irrelevant dt dx null set.

The product rho_0 r_0 assigns positive mass to every small phase
neighborhood of the origin. NSH's finite-horizon hitting estimate
applies directly to P^prod, since its actual coefficient is a_sigma,
and gives P(tau_0<T/2)>0. No alignment of a hidden mixture branch
with the hitting event is needed.

OCE applies with eta=3/8 and m_density=gamma-1=7/4. The strict
inequality sigma-eta<m_density<p is already checked in SCC.
It forces the spatial power clock to diverge immediately after an
actual origin hit. Occupation absolute continuity makes PCK4.1 valid
along dt times the original path law. This proves PCK1.1.

For PCK1.2 use the marginal lower measure PCK3.1 directly, convolve
its spatial projection with phi_epsilon, and apply pathwise Fatou as
in SCC. This part does not require the entropy theorem; the
Gaussian-clock conclusion remains valid from the measure lower bound
and the original hitting/clock argument alone.

## PCK5. Consequence for the open proof route

A finite independent initial velocity factor, its score bounds,
stable receiving domination, full original ellipticity, finite
initial moments and even spatial-occupation absolute continuity do
not by themselves imply either finite-clock premise in PCC. The
failure occurs under one fixed scalar state coefficient, with all
receiving marks retained.

This does not show that PCC's weighted rank contradiction is false,
nor does it show that a sharp failure family has an infinite clock.
Any route through PCC must now use additional information from that
family: its actual immutable spatial tag, its vanishing jump energy,
its precise two-anchor/first-source history, or another structural
constraint. Product birth alone cannot supply the missing premise.

No bounded classical counterexample is constructed. Autonomy of this
dimension-one coefficient must not be confused with stationarity of
the unknown solution: `stationary_holder.md` assumes the latter and
does not by itself settle this time-dependent problem. This auxiliary
obstruction remains compatible with the requested Holder estimate
being true; any separate scalar-class implication needs its stated
original-coefficient realization and entropy premises.
