# An L2 spatial test has infinite path integral: no positive terminal weight repairs the occupation

Date: 2026-10-29. Author: `/root/coupling`; composition suggested in
discussion with `/root`. Status: complete auxiliary countertest;
independent audit requested.

This strengthens the SCC/PCK clock diagnostics. At one fixed order
strictly below two, an admissible scalar kinetic law admits a fixed
spacetime L2 function whose path integral is infinite with positive
probability. Consequently NO strictly positive bounded full-path
weight can give an L2 spatial occupation on the indicated patch.
This rejects a general positive-reweighting premise, not the
conditional weighted rank theorem PCC1 or the classical Holder target.

## NPW1. Exact inputs

The following sources were read in full for this composition:

- NSH, `root_near_two_stable_superharmonic_hitting.md`,
  `b4e632ad4d44aa79df0b848454f879555fac5855`;
- HSP, `coupling_harmonic_sign_and_strict_concave_profile.md`,
  `a339148d39f3ab6fa692fca6f2f86d726425fbe6`;
- OCE, `coupling_origin_clock_explosion_cutoff.md`,
  `ed96e8b17678d4240d2f3aaf8c3507948005dcd3`;
- EAR, `binary_exact_coefficient_axis_repair.md`,
  `193aa435ced23002ff839a5eb5f6b88a41834c1e`;
- PCK, `root_product_stable_clock_countertest.md`,
  `d46f609cccc8f5a9d765dbf68a9d2db7ea0aa23b`.

NSA and its exact coefficient are unchanged; the only new analytic
choice is a larger superharmonic power. The previous independent NSH
audit, `coupling_audit_near_two_superharmonic_hitting.md`, blob
`c0165a639461de16e9b5c780be168127aaf825fe`, checked the original power
3/8. The extension to 2/3 is verified explicitly next.

## NPW2. NSH admits every fixed concave power below kappa

Keep gamma=11/4 and kappa=gamma-2=3/4. Fix ANY theta in (0,1) and set
eta=theta kappa. HSP already constructs the positive angular profile

    K=H^theta(1+delta psi),

where psi is supported near the unique negative zero of H', and
delta>0 is sufficiently small depending on theta. It proves

    a_0 K''+(z/3)(eta K-zK')<=-c(1+|z|)^(eta-2),
    K''(0)<0,
    K^(j)=D_z^j[C_H^theta |z|^eta+D'_pm |z|^(eta-3)]
                                  +O(|z|^(eta-4-j)), j<=2. (NPW2.1)

These formulas and signs were not restricted to theta=1/2 in HSP.
The compact perturbation is disjoint from zero, so

    K''(0)=theta(theta-1)H(0)^(theta-2)H'(0)^2<0.

Here are all the places where NSH uses its numerical power:

1. The full stable power integral and the receiving-tail estimate
   require 0<eta<sigma and eta<1. For each fixed theta in (0,1)
   these inequalities hold uniformly once sigma is sufficiently
   close to two. The remainder K-C_H^theta |z|^eta is integrable,
   with its tail and two derivatives of order |z|^(eta-3-j).
   Therefore NSH3.2 is unchanged with eta in place of q.

2. The leading tail expression has limiting upper value

       eta(eta-1)+theta kappa(1-kappa)
                         =-theta(1-theta)kappa^2<0.  (NPW2.2)

   The multiplier |z|^(sigma-2)<=1, coefficient convergence on
   distant tails, and the full receiving error
   O(R^-3+(2-sigma)R^(-1-eta)) remain exactly as in NSH4.
   Hence a strict tail margin survives. On compact angles away
   from zero, the local strict inequality transfers by the same
   coefficient/operator convergence. Near zero, K''(0)<0 and the
   uniform positive coefficient lower bound handle the boundary
   layer; no convergence of a_sigma through z=0 is assumed.

3. The phase tail correction is still

       O(|x|^(3/(1+sigma)) |v|^(eta-3)).

   Since sigma<2, its spatial derivative tends to zero on x=0,
   v!=0. Thus the same C1_x, C2_v regularity and homogeneous
   derivative bounds hold off the phase origin. On the axis the
   full row is C_H^theta |v|^eta, with strictly negative stable
   generator when sigma is close enough to two.

4. NSH6--7 use only eta>0, eta<sigma, comparison F comparable to
   R^eta, and A F<=-c R^(eta-sigma). Their compact cutoffs, full
   receiving overshoot bound, finite exit-time estimate, and
   predictable annular-count exclusion of an accumulation-time
   jump are therefore unchanged. In particular the exact
   finite-horizon conditional hitting estimate becomes

       P(tau_0<tau_L, tau_0<=h | F_0)
         >=1-F(Z_0)/L
                  -C F(Z_0)L^((sigma-eta)/eta)/h,   (NPW2.3)

   at any actual stopping base, on {0<F(Z_0)<L}.

It follows that for each fixed theta in (0,1), after moving sigma
sufficiently close to two, the EXACT NSA coefficient has a positive
homogeneous F of degree eta with all OCE hypotheses and the actual
origin-hitting conclusion. The threshold in sigma may depend on
theta. This statement does not assert a threshold uniform as
theta tends to one.

For the rest of this note fix

    theta=8/9,    eta=2/3.

The strict leading margin (NPW2.2) is exactly -1/18. Choose ONE
sigma<2 in the intersection of the sufficiently-near-two ranges
needed here and in NSA/EAR/PCK. All subsequent laws and functions
use this fixed order and its unchanged exact scalar coefficient a.

## NPW3. A fixed L2 test explodes after each actual origin hit

Put p=1+sigma and b=9/20. Then

    2b=9/10<1,
    p b-(sigma-eta)=67/60-11sigma/20>=1/60>0.        (NPW3.1)

Let J be an open time interval within the available horizon, and
let delta>0. Choose a nonnegative smooth spatial cutoff zeta_delta,
supported in (-delta,delta) and equal to one near zero. Define

    g_J(t,x)=1_J(t) zeta_delta(x)|x|^(-b),           (NPW3.2)

with value infinity at x=0. It represents an ordinary nonnegative
L2(J times (-delta,delta)) function, because 2b<1. Its value on the
Lebesgue-null axis is irrelevant to this L2 membership.

Suppose the actual path hits Z_tau=(0,0) at a stopping time strictly
inside J. By right continuity, on each such path there is a positive
post-hit interval on which R(Z_t)<r_0, where r_0<1 is chosen so that
|x|<=r_0^p lies in {zeta_delta=1}. Shrink that random interval, if
necessary, so it remains inside J. On it

    g_J(t,X_t)=|X_t|^(-b)
       >=R(Z_t)^(-p b)>=R(Z_t)^(-(sigma-eta)).      (NPW3.3)

OCE, applied after the actual stopping time tau with the degree-2/3
function from NPW2, says that the last clock is infinite over EVERY
positive post-hit interval. The random length causes no problem:
the simultaneous conclusion for all positive lengths follows from
the countable rational lengths and monotonicity. Consequently

    int_J g_J(t,X_t)dt=infinity                      (NPW3.4)

on the event of an interior origin hit. No lower marginal density
or self-density identification is used in this step.

## NPW4. Every positive terminal weight fails on a patch with a hit

Let E be an event of positive probability on which the origin is
hit strictly inside J. Let W be ANY full-path measurable random
variable with 0<W<=1 almost surely. It can depend on the entire
future and on additional retained initial information. Define its
weighted spatial occupation

    nu^W(B)=E[W int 1_B(t,X_t)dt].                   (NPW4.1)

Suppose its restriction to D=J times (-delta,delta) had a density
f_W in L2(D). For bounded truncations g_N=min(g_J,N), Tonelli and
Cauchy--Schwarz give

    E[W int_D g_N(t,X_t)dt]
       =int_D f_W g_N dt dx
       <=||f_W||_2 ||g_J||_2<infinity,             (NPW4.2)

uniformly in N. Monotone convergence would give the same finite
bound with g_J. But (NPW3.4) holds on E and W>0 there almost surely,
so that expectation is infinite. This contradiction proves

    nu^W|_D does not have an L2 density
                for EVERY such strictly positive weight W. (NPW4.3)

No compensator is assigned to W P. The dynamics and OCE are used
only under the original law; the last step is a positive integral
identity. The conclusion also holds for any integrable nonnegative
W which is positive almost surely on E, provided nu^W is finite.

## NPW5. Every prescribed interior time interval for the PCK law

Fix a finite horizon T. PCK supplies a law for the exact a with a
literal product initial probability and the lower marginal measure

    P_t>=c exp(-Ct) q(x,v)dx dv,    0<=t<=T,         (NPW5.1)

where q is strictly positive. The product law and coefficient can
be fixed independently of T; existence is asserted separately on
each prescribed finite horizon, as in PCK's audited quantifiers.

For any given nonempty open J compactly contained in (0,T), choose
a deterministic s in J and h>0 so that [s,s+2h] is contained in J.
By (NPW5.1), Z_s has positive probability of lying in every small
phase neighborhood. Choose the outer level L and then the inner
starting neighborhood in (NPW2.3) so that its lower bound is, say,
at least 1/2 for a hit by s+h. Restrict only on this initial-past
event at time s. The conditional actual characteristics remain
unchanged, and the estimate gives a positive-probability origin
hit in [s,s+h], strictly inside J. If the state is already the
origin at s, the desired interior hit is immediate.

Thus (NPW4.3) holds for this law on EVERY D=J times (-delta,delta)
with J compactly contained in (0,T), nonempty, and delta>0. For
each proposed D the argument supplies its own positive hit event;
it does not condition the law on that future event.

## NPW6. A smooth product-start version needs no singular initial density

There is also a useful separate version with a smooth product initial
probability and all polynomial INITIAL moments. Choose

    pi_0(x,v)=rho_0(x) r_epsilon(v),
    r_epsilon(v)=c_epsilon exp[-sqrt(1+(v/epsilon)^2)],

where rho_0 is a nonnegative smooth compact probability density
supported sufficiently near x=0. Both factors are smooth; r_epsilon
is strictly positive, has bounded relative first and second
derivatives for fixed epsilon>0, and decays faster than the stable
tail. Therefore it is a legitimate finite receiving profile from
bounded departure velocities. All polynomial initial phase moments
are finite.

EAR4 supplies an actual conservative law with the same exact a from
this initial probability on each prescribed finite horizon. Choose
rho_0 and epsilon so that pi_0 gives positive mass to the starting
neighborhood in (NPW2.3), with h<T/3. The estimate gives a positive
probability of hitting the origin before T/3. The hit is strictly
after zero almost surely: the smooth initial law has no atom at the
origin, and right continuity from a nonzero initial phase prevents
an immediate hit.

By increasing a sequence of events {1/n<tau_0<T/3}, there is some
deterministic a_0>0 for which that event still has positive mass.
Use J=(a_0,T/2), reducing a_0 if necessary. NPW3--4 give the same
failure of every positive terminal L2 reweighting on
J times (-delta,delta). This version proves existence of at least
one interior time patch; it does not infer (NPW5.1) for the smooth
initial law or the every-prescribed-J conclusion without a separate
restart-support argument.

FRA applies after this exact-law existence step and gives an
absolutely continuous phase and spatial occupation with finite
entropy. Thus even ordinary occupation absolute continuity and a
smooth independent receiving start do not repair the rejected L2
reweighting premise.

## NPW7. Scope for the main investigation

PCC1 says that a spatially readable nontrivial immutable tag would
exclude a positive L2 reweighting. NPW proves that the existence of
such a reweighting cannot instead be deduced from the generic
actual-law, product-start, smooth-start, moment, or density premises:
it can fail even for these explicit scalar examples with no tag.

The coefficient lies in the already audited full-time scalar CWH
proper class, by `coupling_stationary_solution_scope_erratum.md`,
blob `3957aace241e51f04f69f648c1aee1c87fd33373`. No stationary-unknown
theorem is being substituted. There is no bounded classical
counterexample, no immutable spatial tag, and no small-energy sharp
family here. ECR/PER separately identify energy/classical-field
rigidity that these laws do not violate. The unrestricted exact
Holder target remains unresolved.
