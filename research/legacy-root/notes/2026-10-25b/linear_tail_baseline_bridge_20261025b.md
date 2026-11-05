# A linear small-clock baseline makes the tail coupling an actual approximation

Date: 2026-10-25. Authors: `/root` (baseline repair) and `/root/rank_spread`
(derivation and proof).
Status: complete auxiliary candidate, author checked; separate review requested.
Dependencies: TTC1--6 in `tail_transport_coupling_20261025b.md`.
This removes the actual-process/vanishing-regularization restriction of the
pure finite-clock cutoff. It does not prove projected occupation or Holder.

## LTB1. Construction

Keep scalar velocity, 0<sigma<2, lambda,Lambda, the tail maps T_i, and
the constants l,L,c_sigma from TTC. Fix a>0 and set b=lambda^(1/sigma),
so l<=b<=L. At a common Gaussian-subordinator event of clock size q use

    T_i^(a,q)(z)=b z              for 0<q<a,
    T_i^(a,q)(z)=T_i(z)          for q>=a.           (LTB1.1)

The small-clock part is an additive N-dimensional Levy process with measure

    c_sigma integral_0^a q^(-1-sigma/2) Normal(0,b^2 q I_N)dq.

It is well defined since its small-jump second moment and large-jump rate
are finite. The q>=a clock has finite state-independent rate
2c_sigma a^(-sigma/2)/sigma. Interlace the additive baseline with those
finitely many state-dependent simultaneous updates, using frozen pre-jump
tail maps at each event. The resulting kinetic process exists explicitly
for arbitrary Borel state rules; X_i'=V_i between velocity jumps.

On every bounded time interval the baseline is cadlag and bounded pathwise,
there are finitely many large-clock events, and every update is finite.
Thus the process is nonexplosive. Its velocity increments have no added
drift: every baseline and every finite-event mark is centered by symmetry
under bounded symmetric truncation. No raw measurable infinite-activity
martingale problem is invoked.

## LTB2. Uniform full stable bounds for each marginal

Let j(r)=|r|^(-1-sigma) and j_a be the Gaussian mixture restricted to
q>=a. Put k=(1+sigma)/2 and define

    F_sigma(z)=Gamma(k)^(-1) integral_0^z u^(k-1)e^(-u)du.

TTC1.3 gives exactly

    j_a(r)/j(r)=F_sigma(r^2/(2a)).

The marginal kernel of LTB1 is

    Ktilde_i^a(w)
       =K_i(w)F_sigma((T_i^(-1)(w))^2/(2a))
          +b^sigma |w|^(-1-sigma)
                 [1-F_sigma(w^2/(2b^2a))].         (LTB2.1)

Consequently Ktilde is measurable and increment-even. Its upper bound is

    Ktilde_i^a(w)<= (Lambda+lambda)|w|^(-1-sigma)
                    <=2Lambda |w|^(-1-sigma).

For |w|<=b sqrt(a), the baseline term is at least
lambda[1-F_sigma(1/2)]|w|^(-1-sigma). For |w|>=b sqrt(a), TTC1.1 gives
|T_i^(-1)(w)|>=|w|/Lambda^(1/sigma), so the first term is at least

    lambda F_sigma((lambda/Lambda)^(2/sigma)/2)
                                      |w|^(-1-sigma).

Hence the full lower bound holds with

    lambda_tilde=lambda min{1-F_sigma(1/2),
                       F_sigma((lambda/Lambda)^(2/sigma)/2)}>0. (LTB2.2)

Both bounds are uniform in a and the state. The approximating marginal has
possibly changed structural ellipticity constants; it is not asserted to
have exactly the original constants lambda,Lambda.

## LTB3. Consistency on the original classical test functions

For bounded C2 velocity tests with bounded second derivative, only q<a
differs from the original target generator. Evenness gives

    |(Ltilde_i^a-L_i)phi|
       <=C_sigma (b^2+L^2)a^(1-sigma/2)
                                      ||phi''||_infinity. (LTB3.1)

This follows by applying the centered second-difference estimate separately
to the linear map and the original tail map, using E G^2=1 and integrating
q^(-sigma/2) on (0,a). No comparison of coefficients at two nearby states
is used.

For a bounded classical test whose velocity derivatives are only locally
continuous, restrict base velocities to a compact interior set. Choose a
fixed velocity neighborhood on which the second derivative is bounded. The
centered small-jump estimate holds while |b sqrt(q)G| and |T_i(sqrt(q)G)|
stay in that neighborhood. On the complement use the bounded exterior
test norm and the Gaussian tail, since |T_i(z)|<=L|z|. Integration again
gives a quantity tending to zero uniformly over the compact set as a->0.
The same argument is uniform over compact time/position sets where the
classical second derivatives are uniformly continuous and bounded.

Thus these actual approximants can be tested directly against the original
classical equation. Their existence does not require an identification of
a limiting raw measurable martingale problem. A further occupation or
oscillation estimate would still be needed to finish the target proof.

## LTB4. Fixed-a essential-source absolute continuity

For one coordinate the additive baseline characteristic exponent is

    psi_a(eta)=c_sigma integral_0^a
          [1-exp(-b^2 q eta^2/2)]q^(-1-sigma/2)dq.

Comparison with the full Gaussian subordination integral gives

    psi_a(eta)>=c_(sigma,b)|eta|^sigma-C_sigma a^(-sigma/2). (LTB4.1)

The joint characteristic function of the additive kinetic increment
(integral_0^t V_r dr,V_t), with the deterministic initial shift removed,
is exp[-integral_0^t psi_a(eta+r xi)dr]. Rescaling r=t u and using
finite-dimensional norm equivalence gives

    integral_0^t |eta+r xi|^sigma dr
       >=c_sigma[t|eta|^sigma+t^(1+sigma)|xi|^sigma]. (LTB4.2)

For completeness, after rescaling it suffices to minimize
integral_0^1|A+uB|^sigma du on |A|^sigma+|B|^sigma=1. The continuous
function has a strictly positive minimum: zero integral would make the
affine function zero identically, contrary to the normalization.

Equations LTB4.1--2 imply integrability of the characteristic function
against every polynomial in (xi,eta), for every fixed a>0,t>0. Fourier
inversion therefore supplies a bounded smooth additive kinetic density.
The identical argument works for the N-coordinate baseline.

At a fixed deterministic positive physical time t, condition on the last
q>=a event before t and on the history up to that event. There are finitely
many such events, none exactly at t almost surely. The remaining positive
time interval has an independent additive baseline increment, and hence a
kinetic density. Integrating this conditional density proves absolute
continuity of each actual approximant's time-t law from any initial law.
The density bounds need not be uniform in a or in the last waiting time.
Fubini then gives spacetime occupation absolute continuity.

Stopping or killing at a comparison-domain exit only restricts these
nonnegative occupation measures, so it preserves absolute continuity.
Consequently null sets in an essential solution/source norm carry zero
occupation for every fixed-a approximant. This is a qualitative
admissibility fact, not the uniform projected occupation modulus sought
in the main research problem.

## LTB5. All inverse powers and rank storage now hold without Na smoothing

At every q, each frozen map in LTB1 has derivative between the same l,L.
The TTC heat-martingale argument therefore applies scale by scale, including
q<a. For any beta>0 and sufficiently large N as in TTC4,

    Ltilde_joint^a R_epsilon^(-beta)
       <=-c_beta N^(sigma/2)R_epsilon^(-beta-sigma) (LTB5.1)

holds for every epsilon>0, with constants independent of a. Actual bounded-
test Dynkin, Jensen, and monotone convergence now give

    E |PV_t|^(-beta)<=C_(beta,N) t^(-beta/sigma),
       t>0,                                        (LTB5.2)

for each fixed-a process, uniformly in a and its initial joint law.
There is no positive no-jump atom in this model. The stronger dimension
condition TTC5 gives the same arbitrary-beta rank-crossing storage and
common-stopping estimate with the unregularized denominator |PV|^(beta+1)
after epsilon->0. Thus the old cutoff/regularization order restriction is
specific to the pure finite-clock model and has been removed here.

No independence is required for LTB5. The simultaneous-jump structure,
including the common Gaussian clock and coordinatewise monotone maps, is
essential; this statement is not transferred to the independent-copy law.

## LTB6. Conditional iid survives the baseline repair

If the original coefficient rule is identical across coordinates and uses
only that coordinate's state, and initial states are iid, condition on the
entire common subordinator clock (all event times and q sizes). On bounded
time intervals sum_(q<a)q is finite almost surely because sigma/2<1.
The additive small-clock coordinate series have independent Gaussian marks
and converge conditionally in L2, with the usual compensated symmetric
interpretation when absolute summability fails. They therefore give
independent identically distributed coordinate baseline paths conditional
on the clock. The finitely many q>=a updates use the same own-state rule
and independent coordinate marks. Conditional iid of the complete paths
follows by interlacing.

TTC6's mollified-density Jensen inequality consequently holds for these
actual baseline-regularized processes:

    integral m_delta(t,x)^N dx
       <=E integral product_i rho_delta(x-X_i(t))dx. (LTB6.1)

The common clock is independent of the Gaussian coordinate marks and of the
initial iid states. Arbitrary full-state coefficients or common killing
need not preserve this property. Identical own-path killing can be included
using a cemetery state.

## LTB7. Scope of the repaired interface

We now have actual finite-perturbation-of-additive approximants, uniform full
stable bounds, qualitative source absolute continuity, uniform classical-test
consistency, arbitrary inverse-spread powers for their simultaneous coupling,
and conditional-iid Jensen. These solve construction and admissibility
obligations for this route. The central projected spatial occupation or
same-kernel oscillation estimate is still unproved. Neither qualitative
absolute continuity nor high velocity inverse moments alone supply it.
