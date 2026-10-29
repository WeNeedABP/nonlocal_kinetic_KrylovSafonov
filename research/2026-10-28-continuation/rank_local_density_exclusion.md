# A sharp failure law cannot have a dual-density patch anywhere

Date: 2026-10-28. Author: `/root/rank_trace`.
Status: auxiliary candidate; independent audit requested.
Dependencies: RCD2--3, frozen `rank_cross_tag_density_criterion.md`, Git blob
`90033a4b303c54c1bbe57402d87ad03a014d4812`; the actual full stable compensator;
the Borel inverse theorem checked in RLD5 below.

## RLD1. Local statement

Let X be real, continuous, and adapted, let V be cadlag and adapted, and let
X'=V pathwise. On an open time interval I assume the actual velocity jump
compensator has a predictable density satisfying

    lambda |w|^(-1-sigma)<=K_t(w)<=Lambda |w|^(-1-sigma),
    0<sigma<2, 0<lambda<=Lambda.

Let I_tag be an initially measurable binary tag of positive probabilities,
and suppose I_tag=chi(t,X_t), dt tensor P-a.e., for a Borel binary chi.
Assume both tagged spatial laws have full support in R at almost every
deterministic time. Then there is NO nonempty open spacetime rectangle

    O=(a,b) times U,   closure(a,b) inside I,

on which both tagged spatial occupation measures have densities satisfying

    rho_0 in L^q_loc(O),   rho_1 in L^p_loc(O),
    1<=p,q<=infinity, 1/p+1/q=1.                    (RLD1.1)

In particular, the WHOLE spatial occupation cannot have a locally L2 density
on ANY such open rectangle. The conclusion does not merely assert failure
of a global density bound. The law need not be Markov, V need not have any
finite moment, and neither velocity martingality nor evenness is used in
this local implication. The inherited stable law and full-support theorem
meet the stated stochastic premises.

The theorem is conditional as a route to the original Holder target: the
existence of even one dual-density patch is not proved for its failure law.

## RLD2. No positive-probability coincidence with a past-known cadlag path

Fix deterministic t0<t1. Suppose W is a random cadlag path on [t0,t1],
measurable as a path-valued random variable with respect to F_t0. Then

    P(V_t=W_t for every t in [t0,t1])=0.            (RLD2.1)

To see this, let D_W(t)=1_{Delta W_t!=0}, t0<t<t1. The map (t,W) to
Delta W_t is Borel on the usual cadlag path space. Since the entire W
path is known at t0, D_W is predictable after t0: the sigma field
F_t0 tensor Borel((t0,t1)) is contained in the predictable sigma field
on that time interval. For each path its support is countable.

For epsilon>0 count actual jumps in epsilon<|w|<1. Their intensity has a
finite deterministic upper bound. Compensation with predictable D_W gives

    E sum_(t0<t<t1) D_W(t) 1_{epsilon<|Delta V_t|<1}
       =E integral_(t0,t1) D_W(t)
                    integral_(epsilon<|w|<1) K_t(w)dw dt =0.

The same argument for |w|>=1, whose intensity is finite, and a countable
sequence epsilon decreasing to zero shows that V has no jump at any jump
time of W, almost surely. On the coincidence event in (RLD2.1), V would
therefore have NO jump in (t0,t1).

That no-jump event has probability zero. Indeed, the intensity of jumps in
epsilon<|w|<1 is at least

    c_epsilon=lambda integral_(epsilon<|w|<1)
                                      |w|^(-1-sigma)dw ->infinity.

If S_epsilon(t) is the probability of no such jump since t0, the counting
compensator identity applied to its survival indicator gives

    S_epsilon'(t)=-E[1_{no previous such jump} a_epsilon(t)]
                    <=-c_epsilon S_epsilon(t)

for almost every t. Thus S_epsilon(t1)<=exp(-c_epsilon(t1-t0)); pass
epsilon to zero. This proves (RLD2.1). The event on which coincidence is
asserted may be arbitrarily future-measurable; it is never used as a change
of law. This is why the lemma can be used on a staying event below.

## RLD3. Local cross-CDF constancy on every staying event

Suppose (RLD1.1) holds. Choose a compact time interval J inside (a,b) and
a compact spatial interval K with K inside U. Put

    E={I_tag=0, X_t in K for every t in J}.

For reference paths use exactly RCD's fixed weight

    W_B=1_{I_tag=1}1_{sup_J |V|<=B}.

Its position and current measures have local densities r_B,j_B on O,
with 0<=r_B<=rho_1 and |j_B|<=B r_B. They need not have densities outside
O. Their FULL cumulative function H_B(t,x)=E[W_B 1_{X_t<=x}] still has
the pathwise smoothed derivative identity of RCD2. At x in K and for small
mollification radius, the derivative only reads the reference measures
inside a slightly larger compact interval contained in U.

Localize the observed path also by sup_J |V|<=C. RCD3's argument gives

    E[1_E 1_{sup_J |V|<=C} TV_J H_(B,r)(t,X_t)]
      <=integral_(J times K) rho_0
           [|j_B*phi_r-j_B|+C|r_B*phi_r-r_B|] ->0.

Segregation gives rho_0 r_B=rho_0 j_B=0 on O. The duality proof and both
endpoint cases are exactly those in RCD3 and require no bounds outside O.
At almost every t, mu_B(t) has no atom at any x in U, so the CDF convergence
holds at every observed x in K. The bounded convergence, two-time variation
argument, exhaustion in C, and monotone limit in B prove

    H_1(t,X_t)=M_E, dt-a.e. t in J, almost surely on E, (RLD3.1)

where H_1(t,x)=P(I_tag=1,X_t<=x). Nothing has been conditioned on E.

For almost every deterministic t, the tag-1 law is nonatomic on U and has
full support there. Hence H_1(t,.) is continuous and strictly increasing
on U, even if it has atoms outside U. Its inverse on H_1(t,U) uniquely
recovers every point of U. Assign a fixed default outside that rank range;
the inverse is Borel by the ordinary rational-sublevel-set construction.

## RLD4. Measurable path reconstruction on the staying event

Assume for contradiction P(E)>0. By Fubini, choose t0 in the interior of J
which is a good time for (RLD3.1), density, and support. Choose a later
deterministic t1 still in J, also good. Let G be a countable dense set of
good times in [t0,t1] including both endpoints. Then on E,

    m=H_1(t0,X_t0),
    X_q=Q_{1,U}(q,m),      all q in G.               (RLD4.1)

Here m is F_t0-measurable on the whole probability space; the equality
with M_E is needed only on E. Each right-hand side in (RLD4.1) is therefore
F_t0-measurable without revealing E.

Here is an explicit Borel reconstruction that avoids selecting a path only
after observing E. Let D_c be the Borel subset of D([t0,t1]) consisting of
cadlag paths w with w(t1)=w(t1-). Define

    T:R times D_c -> R^G,
    T(x0,w)_q=x0+integral_(t0,q) w_s ds.             (RLD4.2)

This map is Borel and injective. Borel measurability follows from Riemann
sum approximations to each integral. If two images agree at the dense
set G, their continuous indefinite integrals agree everywhere; right
derivatives recover w before t1, and the imposed terminal continuity
recovers w(t1). The domain is standard Borel, as is R^G. The checked
Lusin--Souslin theorem therefore makes T's image Borel and its inverse
Borel. Apply this inverse to the F_t0-measurable vector in (RLD4.1) when
it belongs to the image, and use the zero path otherwise. This constructs
an F_t0-measurable cadlag reference path W.

The actual V has no jump at the fixed time t1, by its diffuse jump
compensator. Outside a null set, (X_t0,V|_[t0,t1]) belongs to the domain
of T. On E, (RLD4.1) makes its image equal to the prescribed vector.
Injectivity therefore gives V=W on [t0,t1] on E. The coincidence lemma
RLD2 forces P(E)=0, a contradiction.

Finally some such staying event necessarily has positive probability.
Choose a deterministic a0 in (a,b) where the tag-0 law has full support,
and choose compact intervals K0 inside the interior of K inside U.
The event {I_tag=0,X_a0 in K0} has positive probability. By continuity
of X, on this event there is a path-dependent positive right neighborhood
of a0 on which X stays in K. A countable sequence of deterministic lengths
decreasing to zero therefore gives a fixed length h>0, with
[a0,a0+h] inside (a,b), for which

    P(I_tag=0, X_t in K for every t in [a0,a0+h])>0.

Take that interval as J. It contradicts the zero staying probability just
proved, and completes RLD1.

## RLD5. External measurability theorem and exact interface

Checked primary authored source: Jesse Peterson, *Notes on operator algebras*,
April 27, 2020, Theorem 3.9.11, printed p.61 (PDF p.61):
https://math.vanderbilt.edu/peters10/teaching/spring2020/OperatorAlgebras.pdf

The theorem says an injective Borel map between standard Borel spaces has
Borel image and Borel inverse on that image. The full theorem and proof were
opened on 28 October 2026. We use it only for (RLD4.2). The standard Borel
spaces are a Borel subset of the usual Polish cadlag path space, its product
with R, and the countable product R^G. The terminal-continuity restriction
is essential to injectivity: a terminal jump cannot be recovered from an
indefinite time integral. The actual law has no such fixed-time jump.

## RLD6. Consequence for the research frontier

For a one-dimensional LSP failure law, any open spacetime rectangle must
fail the dual tagged mass-density condition. In particular an open patch
of ordinary-coordinate L2 mass density would already rule out the entire
failure law, regardless of singular behavior elsewhere. Full current
integrability, global spatial density estimates, and velocity moments are
not necessary for this implication.

No such patch is constructed here. The inherited pair negative-Sobolev
estimates and fractional rank bounds remain below this density threshold.
Finite transverse pair crossings do not provide a conditional crossing-time
density. A next concrete test is whether the actual stable source and the
solution-selected logarithmic separation force one dual-density patch,
without assuming an open uniformly elliptic covariance region.
