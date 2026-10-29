# An exact stable law with an infinite spatial concentration clock

Date: 2026-10-29. Author: `/root`.
Status: proved composition of the specified auxiliary results.
The product-start strengthening is a separate interface, not assumed here.

## SCC1. Statement

There exist ONE fixed sigma in (0,2), ONE autonomous scalar coefficient
a_sigma(x,v), and fixed positive finite kernel bounds lambda,Lambda
such that the full increment-even kernel

    K(x,v,v+w)=(2-sigma)a_sigma(x,v)|w|^(-1-sigma)

has the following property. On every prescribed finite horizon T>0
there is an actual conservative kinetic law with this exact coefficient
and an initial probability density q for which:

1. Every one-time phase marginal has a density p_t and
   e^(-CT)q<=p_t<=e^(CT)q almost everywhere, 0<=t<=T.
2. Its spatial occupation density rho(t,x) is well defined, but
   with strictly positive probability
       integral_0^T rho(t,X_t)dt=infinity.
3. For any sequence epsilon_n decreasing to zero, the original-law
   Gaussian collision clocks satisfy, on an event of positive probability,
       liminf_n integral_0^T
           (law(X_t)*phi_(epsilon_n))(X_t)dt=infinity.

All these statements concern one original actual law. They are not
obtained by conditioning its future and then reusing its compensator.
In particular they refute generic finiteness of the two clock premises
in PCC for actual stable laws, even when the full occupation is absolutely
continuous. They do not refute PCC's conditional rank theorem.

## SCC2. Exact sources and audit status

The proof uses these frozen files:

- NSA: `coupling_nonlocal_adjoint_non_l2_stationary_density.md`,
  `292227a25792001eea041490b653049cc5182ca5`.
- NTP: `trace_nonlocal_tempering_bounded_potential.md`,
  `d1211bfccf13ce382aa6177521c0f0328aa5de91`.
- NSR: `root_nonlocal_subsolution_realization.md`,
  `e0d60aaaa37b3b0b3fa403748f12b392847bdce1`, specifically NSR2,
  which retains the exact Borel coefficient and gives TWO-sided density bounds.
- NSH: `root_near_two_stable_superharmonic_hitting.md`,
  `b4e632ad4d44aa79df0b848454f879555fac5855`.
  Independent audit `coupling_audit_near_two_superharmonic_hitting.md`,
  `c0165a639461de16e9b5c780be168127aaf825fe`, reports NO_GAP_FOUND.
- OCE: `coupling_origin_clock_explosion_cutoff.md`,
  `ed96e8b17678d4240d2f3aaf8c3507948005dcd3`.
- PCC: `coupling_pathwise_collision_clock_rank_criterion.md`,
  `4af8c18e370aa9efa79149d34116546cb4009f0b`.

NTP, NSR, NSA and their earlier supporting audits were read during
this window. NSH was written after reading its exact local inputs.
OCE was read in full and its stopped-cutoff proof reconstructed here.

## SCC3. The actual coefficient and finite density

Use NSA with gamma=11/4. Choose and FIX any sigma<2 sufficiently close
to two for both NSA and NSH, and put p=1+sigma. The spatially homogeneous
degree of NSA's stationary adjoint density is -gamma; its angular
profile phi_sigma is positive and comparable to (1+|z|)^(-gamma).
The uniform scalar bounds imply fixed physical bounds
lambda=(2-sigma)a_*>0 and Lambda=(2-sigma)a^*<infinity.

NTP supplies the probability density

    q(x,v)=Z^(-1) sqrt((1+v^2)/(1+x^2+v^2)) mu_sigma(x,v)

and the exact identity A_sigma* q=Bq with bounded B and integral Bq=0.
NSR2 then supplies an actual law for the SAME coefficient a_sigma,
initial q, and two-sided bounds e^(-Ct)q<=p_t<=e^(Ct)q, C=||B||_infinity.
This bounded-potential interface requires neither uniqueness nor an
unbounded-killing theorem. It cannot be replaced silently by NSR3's
more general relaxed-coefficient conclusion.

For a smooth cutoff zeta_0 supported near zero and equal to one on a
smaller neighborhood, the explicit NTP lower bound gives

    q_X(x):=integral q(x,v)dv
       >=c zeta_0(x)|x|^(-(gamma-1)/p).              (SCC3.1)

Consequently rho(t,x)>=c_T f(x) almost everywhere for all the times
in the horizon, with f the right-hand power and a fixed c_T>0.
The two-sided bounds also prove the absolute continuity of the
full time-space occupation. No entropy-to-L2 implication is invoked.

## SCC4. Origin hitting and the divergent clock

NSH constructs a positive F_sigma comparable to the kinetic radius
to the power eta=3/8, and proves A_sigma F_sigma<=0 off the origin
with the derivative and full receiving-tail bounds required by OCE.
It also gives a positive probability of hitting the phase origin
before T/2 from every sufficiently small initial phase neighborhood.
The density q is positive there and assigns that neighborhood
positive probability. Applying the stopped estimates conditional
on the initial state or an initial small-level event therefore yields

    P(tau_0<T/2)>0.                                  (SCC4.1)

Only conditioning on initial information is used; the actual
coefficient and its compensator remain unchanged.

Put m=gamma-1=7/4. The exponent condition in OCE is

    sigma-eta<=m<p.

The first inequality is strict for sigma<2 since sigma-3/8<13/8<7/4.
The second is satisfied since p>gamma>m. OCE therefore implies,
immediately after any origin hit and on every subsequent positive
time interval,

    integral f(X_t)dt=infinity.

The density lower bound along the path is legitimate: its exceptional
set has dt dx measure zero, and absolute continuity of the spatial
occupation implies that the actual path spends zero dt time there,
almost surely. Thus on the event in SCC4.1,

    integral_0^T rho(t,X_t)dt
                >=c_T integral_(tau_0)^T f(X_t)dt=infinity.

For Gaussian clocks the measure inequality itself gives, pointwise,

    (law(X_t)*phi_epsilon)(x)>=c_T(f*phi_epsilon)(x).

At every nonzero x, the right side tends to c_T f(x), while at x=0
it tends to infinity. Fatou's lemma along each actual path yields
the claimed divergent liminf. No absolute continuity would be needed
for this last implication, although it has already been proved here.

## SCC5. Audit of the singular cutoff and source interfaces

The following are the material points in OCE that were checked:

- For G=zeta F with 0<=zeta<=1, G=F in the stopped inner phase ball,
  every incoming difference decreases. Thus AG<=AF there even for
  the FULL nonlocal operator.
- The inner cutoff G_epsilon is uniformly within C epsilon^eta of G.
  At departures of radius at most 4epsilon its generator is bounded
  by C epsilon^(eta-sigma). At larger departures the removed
  receiving core contributes at most
  C epsilon^(eta+1)r^(-1-sigma)<=C r^(eta-sigma).
- This pays a single bound C[1+r^(eta-sigma)] at all departures;
  nothing about far receiving velocities is hidden in a local limit.
- Stopping at the actual clock level N makes this bound integrable.
  Passing to the limit in the bounded-test identity makes the
  nonnegative stopped G a supermartingale from value zero.
- The only possible spatial interface has zero occupation away
  from the phase origin because X is absolutely continuous and
  X'=V. Under a finite clock, the origin itself also has zero
  occupation. In the present NSH application F is actually C1 in x
  off the origin.
- A path forced to remain at the origin on a positive interval
  contradicts the original stable jump intensity. Counts with
  marks h<|w|<1 have a uniformly positive rate tending to infinity
  as h tends to zero; their survival probability on a fixed
  interval tends to zero. No changed future-conditioned law is used.
- At a stopping-time origin hit the same stopped calculation is
  valid by optional sampling. It requires no excursion decomposition.

The preceding checks establish OCE for this use. The separate NSH
audit pays the near-two approximation and the actual hitting event.
Every coefficient in the composition is the same exact a_sigma.

## SCC6. What is and is not excluded

PCC obtains a contradiction for an immutable spatial tag under an
additional finite-clock premise. SCC shows that actual ellipticity
and even absolute continuity of the full occupation do not supply
that premise. It is strictly stronger than a failure of unweighted
spatial L2 integrability: the clock diverges along a positive set of
actual paths.

The initial density here is not a product of independent spatial and
velocity factors. A product-start strengthening requires both a
faster finite-source tempering and retention of the exact coefficient
through that realization. Those obligations are explicitly separate.

No immutable spatial tag, near-binary sharp profile, small quadratic
energy, or bounded classical solution is produced. The coefficient
is autonomous in dimension one, but this alone does not invoke
`stationary_holder.md`: that theorem requires the SOLUTION itself
to be independent of physical time. The clock construction rejects
a proposed general proof premise, not the exact target. Any separate
scalar-coefficient regularity implication retains its own original-law
realization and entropy interfaces.
