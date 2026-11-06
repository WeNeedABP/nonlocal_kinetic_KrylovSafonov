# Actual directional tail approximants in every dimension

Date: 2026-10-25. Author: `/root`.
Status: complete auxiliary candidate, author checked; whole review requested.
This extends LTB's actual-law and classical-test interface to every d>=1.
It proves no uniform projected occupation estimate or Holder theorem.

Dependencies read in full: linear_tail_baseline_bridge_20261025b.md and
its scalar TTC representation. The companion directional collision proof
is tail_transport_all_dimensions_20261025b.md. Sphere measure below is
ordinary surface measure, including counting measure on S^0={-1,+1}.

## LTA1. Exact directional representation

Write sigma=2s and k_z(w)=K(t,x,v,v+w), with z=(t,x,v) frozen.
For theta in S^(d-1), define the scalar even kernel

    k_(z,theta)(r)=|r|^(d-1) k_z(r theta), r!=0.

It lies between lambda|r|^(-1-sigma) and Lambda|r|^(-1-sigma).
Polar coordinates, with the two orientations counted once, give

    L_z phi(v)=1/2 integral_(S^(d-1)) integral_R
                 [phi(v+r theta)-phi(v)] k_(z,theta)(r)dr dtheta. (LTA1.1)

The integral is symmetric/principal-value, equivalently evaluated by a
centered second difference. Construct the odd scalar increasing tail map
T_(z,theta) by

    integral_(T(r))^infinity k_(z,theta)(u)du=r^(-sigma)/sigma, r>0.

Then T pushes |r|^(-1-sigma)dr to k_(z,theta)(r)dr and is jointly measurable
in the frozen base, direction and r. Measurability follows from the measurable
strictly decreasing continuous tail and its inverse level sets. Almost
everywhere in r its derivative lies between

    l=lambda^((1+sigma)/sigma)/Lambda,
    L=Lambda^((1+sigma)/sigma)/lambda.

Also lambda^(1/sigma)|r|<=|T(r)|<=Lambda^(1/sigma)|r|. No derivative or
continuity in theta is used. The Gaussian identity is

    c_sigma integral_0^infinity Normal(0,q)(dr) q^(-1-sigma/2)dq
          =|r|^(-1-sigma)dr,
    c_sigma=sqrt(pi)/(2^(sigma/2) Gamma((1+sigma)/2)).

Consequently LTA1.1 is precisely the marginal of events (theta,q,G) with
intensity (c_sigma/2)dtheta q^(-1-sigma/2)dq and displacement
T_(z,theta)(sqrt(q)G) theta, G standard scalar normal.

## LTA2. Actual approximation, with arbitrary Borel base dependence

Fix a>0, b=lambda^(1/sigma), and replace this event map by

    b sqrt(q)G theta,                         0<q<a,
    T_(z,theta)(sqrt(q)G) theta,               q>=a.             (LTA2.1)

For N copies, use the same theta,q and independent Gaussian G_i. Coefficients
may depend on the full pre-jump configuration. The q<a component is an
additive Levy process in (R^d)^N. Its Levy measure satisfies the required
integrability because E sum_i|b sqrt(q)G_i theta|^2=Nb^2 q and
integral_0^a q^(-sigma/2)dq<infinity. The q>=a reference clock has finite,
state-independent rate

    c_sigma |S^(d-1)| a^(-sigma/2)/sigma.

Interlace this fixed additive process with these finitely many Borel state
updates, and set X_i'=V_i (or X_i'=-V_i for backward comparison). This gives
an explicit nonexplosive actual process: the additive cadlag path is bounded
on compact time intervals, there are finitely many added events, and each
finite-dimensional update is finite. Symmetry of each Gaussian mark and
oddness of T ensure even marginal increments and no added compensated drift.
For sigma<=1 this statement does not assert an integrable full-jump mean.

Extend the prescribed coefficient rule by any fixed admissible kernel outside
its comparison source region, construct the global process, and stop before
that extension is used. This is an actual approximation construction, not
an assertion of uniqueness or existence for the raw limiting Borel generator.

## LTA3. Full stable bounds and consistency

Let F_sigma(u)=Gamma((1+sigma)/2)^(-1)
 integral_0^u y^((sigma-1)/2)e^(-y)dy. For w=r theta, r=|w|>0,
polar reconstruction of the scalar formula gives exactly

    ktilde_z^a(w)=k_z(w) F_sigma(T_(z,theta)^(-1)(r)^2/(2a))
       +lambda |w|^(-d-sigma)[1-F_sigma(r^2/(2b^2a))].       (LTA3.1)

This formula is independent of the choice of the two orientations because
the original kernel is increment-even. It has upper bound 2Lambda and lower
bound lambda_tilde times |w|^(-d-sigma), where

    lambda_tilde=lambda min{1-F_sigma(1/2),
                    F_sigma((lambda/Lambda)^(2/sigma)/2)}>0. (LTA3.2)

For r<=b sqrt(a) use the baseline term; for r>=b sqrt(a) use
T^(-1)(r)>=r/Lambda^(1/sigma). Constants are structural and independent of a.

For globally bounded C2 velocity tests with bounded Hessian, the centered
second-difference formula yields

    |(Ltilde^a-L)phi|<=C_(d,sigma,lambda,Lambda)
                           a^(1-sigma/2) ||D_v^2 phi||_infinity. (LTA3.3)

Only q<a differs, each displacement is at most L sqrt(q)|G| or b sqrt(q)|G|,
and integrating the second moment proves the bound. For bounded tests with
only local C2 velocity regularity, restrict source bases to a compact
interior set and choose a fixed neighborhood of its velocities. On small
displacements use its bounded Hessian. On the complement use the bounded
exterior norm and the Gaussian tail P(|G|>c/sqrt(q)); its integral against
q^(-1-sigma/2)dq tends to zero. Thus the residual on any fixed compact
classical source region tends uniformly to zero. No base or angular
regularity of the coefficient is used.

## LTA4. Fixed-a kinetic source absolute continuity in every dimension

For one copy the baseline characteristic exponent is

    psi_a(eta)=(c_sigma/2) integral_S integral_0^a
         [1-exp(-b^2 q(eta dot theta)^2/2)] q^(-1-sigma/2)dq dtheta.

Subtracting the finite tail q>=a from the full integral gives

    psi_a(eta)>=c_(d,sigma,b)|eta|^sigma-C_(d,sigma)a^(-sigma/2). (LTA4.1)

Here integral_S |eta dot theta|^sigma dtheta is a strictly positive
constant times |eta|^sigma by rotational invariance. For the N-copy baseline,
replace (eta dot theta)^2 by sum_i(eta_i dot theta)^2. Its spherical
sigma/2-power integral is comparable to |eta|^sigma in the entire finite
space (R^d)^N: it is continuous and positive on the compact unit sphere.
Thus LTA4.1 also holds jointly, with N-dependent constants.

The kinetic additive increment has characteristic function

    exp[-integral_0^t psi_a(eta +/- r xi)dr].

For vectors A,B in any of these finite spaces, compactness of
|A|^sigma+|B|^sigma=1 and the impossibility of A+uB vanishing for almost every
u unless A=B=0 prove

    integral_0^t |eta +/- r xi|^sigma dr
       >=c[t|eta|^sigma+t^(1+sigma)|xi|^sigma].              (LTA4.2)

The characteristic function is therefore integrable with every polynomial
weight for each fixed t>0,a>0. Fourier inversion gives a bounded smooth
joint kinetic density. This assertion is unconditional on the direction
clock; no conditional isotropic covariance bound is needed.

At deterministic t>0, condition on the last q>=a event and its past.
The remaining interval has positive length almost surely and an independent
additive baseline increment. The same is true when there was no event.
Mixing its densities proves absolute continuity of the actual time-t law
from every initial law. Density bounds are not asserted uniform in a or in
the random last-event age. Fubini gives joint spacetime occupation absolute
continuity. Restricting to trajectories alive before a comparison exit
preserves this nonnegative occupation domination.

## LTA5. Classical comparisons, exterior representatives and scope

Occupation absolute continuity pays essential source norms in Dynkin
comparisons. It is not a statement of terminal absolute continuity at every
stopping time. For a compact comparison region strictly inside the classical
source domain, continuous boundary exits use the continuous classical value,
which is bounded by the essential interior norm. Velocity exit jumps use
the original bounded exterior representative. The Levy-system compensator
of such separated jumps is absolutely continuous in receiving velocity;
its (t,x) source projection is absolutely continuous by LTA4. Consequently
any exterior null set in (t,x,v') has zero expected number of such receiving
jumps. This supplies the usual null-receiver check for those exit values,
not an arbitrary-stopping terminal-density theorem. Standard compact
localization and bounded-test Dynkin apply to f and f^2 with the small
residual from LTA3.

The simultaneous all-dimensional inverse-spread inequalities in the
companion directional TTC note apply also to LTA2, since b lies between l,L
and every frozen directional map has those derivative bounds at every q.
Conditional iid of copies holds if initial states are iid and each rule
uses only its own state, after conditioning on the complete common marked
clock (theta,q,time). Indeed sum_(q<a)q<infinity almost surely, and the
independent scalar Gaussian mark series converge conditionally in L2;
the finite own-state updates preserve conditional independence.

Thus the actual-law approximation interface needed by ESO is available in
every dimension in the explicit local C1(t,x)/C2(v) classical domain, with
the stated compact stopping and receiving conventions. Uniform projected
occupation, positive overlap, signed entropy transport, and the requested
Holder estimate remain unproved.
