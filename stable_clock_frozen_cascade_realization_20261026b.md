# Finite frozen cascades occur inside the actual stable clock

Date: 2026-10-26. Author: `/root/clock_hessian`.
Status: complete conditional-clock realization lemma, pending independent
audit. It does not prove an original-PDE counterexample or rule out a
uniformly positive-probability favorable-clock theorem.

The finite two-population cascade
`small_clock_remainder_two_population_obstruction_20261026b.md`, frozen
`3afbef2aa833cadad2df1843696c75984ec7eb17`, supplied by
`/root/clock_hessian/general_prior_passive`, is an input to the final
application below. The realization lemma is independent of its particular
Riesz-product construction. The older deterministic-clock construction
NKO is `noise_clock_krylov_obstruction_20261026.md`, frozen
`a11e03aabbe8119973e7d500b12ec22d6553d79f`; the actual clock lift is GCL.

## SFR1. Exact class of finite skeletons

Fix a finite physical horizon T and finitely many distinct event ages
`0<r_1<...<r_m<T`, with positive Brownian clock sizes q_j. Between events
use `dX=-V dr`; at event j use the frozen linear map

    V_j=V_(j-)+c_j(X_j,V_(j-)) sqrt(q_j) G_j,
    G_j independent standard normal.                         (SFR1.1)

All c_j take values in one fixed interval `[ell,L]`, are globally
Lipschitz in phase, and may have different finite Lipschitz constants.
The number of events and their Lipschitz constants need not be uniform
over a sequence of skeletons. Starting laws may be any fixed finite
collection with finite second moments.

Choose disjoint positive-width physical intervals J_j around r_j. Define
a deterministic coefficient c(r,x,v) which equals c_j(x,v) throughout
J_j, and equals a fixed admissible constant elsewhere. It is Borel in
r, globally Lipschitz in phase with a finite skeleton-dependent constant,
and remains between ell and L. Thus

    T_(r,x,v)(b)=c(r,x,v)b                              (SFR1.2)

is one q-independent odd bi-Lipschitz tail map at each original prestate.
Its pushforward of the symmetric stable Levy measure is the genuine
increment-even kernel

    K(r,x,v,v+w)=c(r,x,v)^sigma j(w),
    j(w)=c_sigma |w|^(-1-sigma),  sigma=2alpha in (0,2).  (SFR1.3)

It has fixed stable upper/lower constants depending only on ell,L,sigma.
No operational-time coefficient is inserted into the original generator:
the coefficient is an ordinary deterministic physical-time/phase function.
The scalar monotone tail-matching map for this kernel is precisely (SFR1.2).

## SFR2. A positive-probability stable-clock cylinder with every small jump retained

Let the actual subordinator clock have Levy measure
`nu(dq)=c_alpha q^(-1-alpha)dq`, with alpha in (0,1). Choose compact size
intervals Q_j around q_j and a cutoff kappa below every lower endpoint.
Require the following clock event G:

* exactly one atom lies in each rectangle J_j times Q_j;
* there are no other atoms with q>=kappa in [0,T];
* the sum of ALL clock sizes q<kappa in [0,T] is at most epsilon.

All these restrictions concern only the q-clock, not Brownian marks.
The two size regions are independent Poisson restrictions. The small
clock sum has expectation

    T integral_0^kappa q nu(dq)
       =T c_alpha kappa^(1-alpha)/(1-alpha).            (SFR2.1)

Choose kappa small enough that this is at most epsilon/2. Markov's
inequality then gives the explicit positive lower bound

    P(G)>= (1/2) exp[-T nu([kappa,infinity))]
                         product_j [|J_j| nu(Q_j)] >0.  (SFR2.2)

The exponential already includes the selected boxes: the Poisson
probability of one atom in each disjoint box and zero elsewhere in the
finite-intensity region is exactly that expression without the factor
1/2. The event leaves INFINITELY MANY microscopic clock intervals in
place; their total size, rather than their number, is controlled.

Neither the lower bound nor the actual event probability is asserted
uniform in the number or complexity of skeleton events. In particular,
shrinking kappa can make the displayed probability extremely small.

## SFR3. Conditional stability against the retained microscopic clock

Condition on a clock in G. Write r'_j,q'_j for its selected atoms and
couple their Brownian endpoints to the skeleton using the SAME G_j:
`B_(q'_j)=sqrt(q'_j)G_j`. Use independent Brownian marks at every other
clock atom. Conditional on this deterministic clock, these are precisely
the Gaussian innovations of the actual linear-map GCL representation.

Let Z' be the resulting FULL process, and Z the finite skeleton.
At selected atoms use c_j for both processes; the chosen J_j lie inside
the corresponding physical coefficient plateaus. The accumulated velocity
contribution from all nonselected atoms is a square-integrable martingale
M_small with

    E[ sup_(r<=T)|M_small(r)|^2 | clock]
                            <=4 L^2 epsilon.           (SFR3.1)

The estimate follows first for finitely many omitted atoms by orthogonality
and Doob, then in L2 from their summable total q. No deletion of those
atoms from Z' has occurred. Their transport contribution is bounded in
L2 by `T^2` times this supremum bound.

Suppose every J_j has radius at most delta_t and every Q_j has radius
at most delta_q, with `delta_q<min_j q_j/2`. The finite selected-jump
comparison yields

    E[ |X'_(r'_m)-X_(r_m)|^2
                  +|V'_(r'_m-)-V_(r_m-)|^2 | clock]
                    <= C_skel (epsilon+delta_t^2+delta_q^2).         (SFR3.2)

The analogous estimate holds immediately after the last selected mark.
Here C_skel is finite and depends on the finite skeleton, its Lipschitz
constants, sizes, horizon, and initial second moments, but not on the
number, positions, or individual sizes of retained microscopic atoms.

For completeness, the finite induction proving (SFR3.2) is as follows.
At a selected event, the difference in its velocity mark is

    [c_j(Z'_pre)-c_j(Z_pre)] sqrt(q_j) G_j
       +c_j(Z'_pre)[sqrt(q'_j)-sqrt(q_j)]G_j.

Conditional on both prehistories, its second moment is bounded by a
finite multiple of `q_j Lip(c_j)^2 |Z'_pre-Z_pre|^2+delta_q^2/q_j`.
Before and after that event, deterministic transport propagates a phase
error by a bounded linear map. Moving its age from r_j to r'_j adds
a position error bounded by delta_t times the jump magnitude; the
finite skeleton has uniformly bounded second moments. Finally insert
M_small and its transport integral, using (SFR3.1) and the square
inequality. Induction over the FINITE selected event count gives a
finite C_skel. This proof never multiplies a density lower bound over
the microscopic intervals and does not assume coefficient regularity
uniform in skeleton complexity.

Thus, for each fixed finite skeleton and any prescribed endpoint weak
accuracy, first choose epsilon and box widths sufficiently small, then
choose kappa by SFR2. Every clock in the resulting positive-probability
event has that accuracy, with all microscopic intervals retained.

## SFR4. Transferring a strict spatial classification margin

Suppose two skeleton populations, under ONE coefficient field, have
initial states z_0,z_1 and a bounded smooth spatial statistic Z_N, such
that at the final selected physical age

    P_0(Z_N(X)<=-b_N)>=1-e_N,
    P_1(Z_N(X)>= b_N)>=1-e_N,
    b_N>0.                                             (SFR4.1)

Choose the parameters in SFR3 so that its mean-square spatial error is
at most `e_N b_N^2/(4 ||Z'_N||_infinity^2)`. Chebyshev gives, uniformly
for clocks in G_N,

    P_0(Z_N(X')<=-b_N/2 | clock)>=1-2e_N,
    P_1(Z_N(X')>= b_N/2 | clock)>=1-2e_N.               (SFR4.2)

The phase laws therefore have common mass at most 4e_N: for
`A_N={x:Z_N(x)<0}`, split any common submeasure over A_N and its
complement, bounded respectively by population 1 and population 0.
This is a genuine two-population overlap statement, not just a large
density on a small set for one population.

If the last selected interval is an observed inserted Brownian interval,
position is exactly constant throughout it. Hence the same overlap
bound holds at every interpolation time and for its normalized late
operational-time occupation, even though velocity continues to diffuse.
Both populations are conditioned on the SAME clock, hence observed at
the SAME physical age r'_m.

The deterministic color `f_N(x,v)=1_(Z_N(x)>=0)` classifies these two
conditional populations with squared deficit at most 2e_N each.
Within this final interval its true endpoint heat-martingale color is
exactly f_N(X), since the color is independent of velocity. Thus
`zeta_s=f_N(Z_s)` there: retaining the instantaneous-color projection
error does not by itself restore the missing overlap. A smooth
transition confined to `|Z_N|<b_N/2` gives the same classification bounds.

This last statement concerns the FINAL observed interval only. It does
not supply a classical bounded-source kinetic solution with those colors,
nor control the original occupation energy or the physical evolution
and disclosure seams leading to that interval.

## SFR5. Consequence and limitation for the few-large-interval proposal

First shift that finite skeleton right by a fixed positive physical
age, so its first event occurs strictly after zero as required by SFR1.
Both starting velocities are zero, so the initial pure transport changes
neither starting state. Choose T beyond the final event.

The finite frozen two-branch cascade has two macroscopic sizes equal to
one, separated by a physical transport interval of length one; all its
other q sizes can have any prescribed small total. Its two endpoint
spatial laws satisfy (SFR4.1) with e_N tending to zero. Apply SFR1--4 to
each finite cascade, allowing a still smaller microscopic residual.
The actual stable-clock process then has positive-probability clock
events with two selected q sizes near one, a fixed positive physical
separation, arbitrarily small total remaining q, and conditional
two-population phase/noise-occupation overlap tending to zero.

Therefore a bound uniform almost surely on a coarse clock event specified
ONLY by those two macroscopic sizes/separation and small remaining total
cannot prove the desired observability. The original kernel remains
increment-even with fixed stable bounds and a q-independent canonical
tail map throughout this statement.

The probabilities of the adverse G_N can tend to zero. Nothing here
excludes a coefficient-uniform favorable set of clocks with a fixed
positive probability, an estimate averaged over the full stable-clock
law, or an observability statement that uses the original solution's
small energy AND its bounded physical source. Those are precisely the
additional inputs absent from this conditional-clock counterprobe.

Provenance: the parent proposed the conditional few-block test. The
child derived the finite Gaussian lower comparison. After reading NKO,
the author proposed frozen-linear Euler approximation and the actual
stable-clock cylinder realization. The child reconstructed the Euler
step and supplied the two-branch Riesz-product separation application.
