# Endpoint source tangents require a uniform first-order estimate

Date: 2026-11-17 UTC. Author: `/root/material_time`.
Identifier: **EBD28**, version 2.
Status: complete auxiliary counterexample and primary-source criterion;
independent audit requested. The original full-even stable target remains
unresolved.

## 1. The precise proposed implication is false

Let m be a finite occupation measure on spacetime and V(m,z) its
Alberti--Marchese decomposability bundle. A family of absolutely
continuous curves whose averaged length measure is absolutely
continuous with respect to m has its direction in V(m,z) at almost
every point for the AVERAGED LENGTH MEASURE. This statement does not
put the initial direction of every curve into V(m,z) at almost every
point for the ENDPOINT SOURCE MEASURE.

The distinction persists if the endpoint source is exactly m and every
positive-age descendant measure is absolutely continuous with respect
to m. Here is an elementary example, without any stochastic dynamics.
In R^2 with coordinates (t,x), set

    L=[0,1]x{0},
    m=H^1|L + exp(-t^2-x^2) dt dx.                    (EBD1)

From every source z=(t,x), independently choose u uniformly in [1,2]
and follow

    gamma_(z,u)(a)=(t+a,x+ua),       0<=a<=h.           (EBD2)

The source marginal is exactly m. Descendants from the absolutely
continuous component of m are absolutely continuous. The ordinary-age
occupation from the line component is also absolutely continuous: at
a fixed positive a the map (t,u)->(t+a,au) has Jacobian a. Its density
after integrating 0<a<h is

    d_h(T,X)=int_0^h
       1_{0<=T-a<=1} 1_{1<=X/a<=2} da/a.              (EBD3)

For X>0 this is at most log 2; for X<=0 it is zero almost everywhere.
Thus the unnormalized occupation has a bounded density on a compact
set. Its normalized version is still absolutely continuous, with bound
(log 2)/h. Length occupation has the same property, since the speed is
between sqrt(2) and sqrt(5). Fixed-age endpoints from the line have
density h^(-1) on their image and are also absolutely continuous.
All these measures are absolutely continuous with respect to m.

Nevertheless, on L, locality and the tangent formula for a rectifiable
measure give

    V(m,(t,0))=span((1,0))      for dt-a.e. t in (0,1).

Every outgoing direction (1,u), 1<=u<=2, lies outside that subspace.
The integrated curve currents are normal: their mass is finite and
their boundaries are the finite endpoint difference measures. None of
these facts changes the conclusion.

This example only refutes the proposed geometric inference; it does
not model the kinetic equation.

## 2. The inherited actual-process example is stronger

The repository's SNC source is

    research/2026-10-30-window/
      cutoff_source_equivalence_normal_current_countermodel.md
    blob 863d8fbc9ef67d17ea20fec401d84488979db066.

It constructs one genuine kinetic process with bounded acceleration,
constant-rate independent Gaussian velocity resets, and an absorbing
phase (0,0) between resets. Its explicit bounded control returns every
post-reset phase at x=0 to (0,0) after (1+sqrt(2))|v| time.

With N the reset count and W=2^(-N), define the born phase population
beta=E[(1-W)delta_(X,V)] and source spatial measure nu=E[W delta_X]dt.
The source is (q/2)nu(dt,dx)gamma(v)dv, beta has zero initial data, and
nu is equivalent to the born spatial occupation m. This is equivalence,
not just one-sided domination. Positive time occupation at (X,V)=(0,0)
persists after at least one reset and after any fixed finite number of
resets. On its spacetime line, the bundle direction is (1,0), whereas
the true positive source there injects all Gaussian velocities.

The ordinary descendant occupation is obtained from the actual paths,
so the normal-current and source/occupation comparison claims do not
require an invented continuation law. The SNC text already identifies
the missing endpoint-tangent step explicitly. EBD1--3 give a short
geometric model of that same step; they are not a new counterexample
to the original research target.

SNC has bounded nonzero acceleration and only finite velocity-jump
activity. Its resting velocity atom contradicts the full-row PTC
anti-concentration theorem. Therefore SNC cannot be promoted to a
native counterexample. Any repair of the endpoint argument must use
an additional consequence of the full even stable row and its zero
symmetric-truncation drift.

## 3. What the primary theorems actually say

Primary source checked in full at the relevant statements:

* G. Alberti and A. Marchese, *On the differentiability of Lipschitz
  functions with respect to measures in the Euclidean space*, GAFA 26
  (2016), 1--66, DOI 10.1007/s00039-016-0354-y:
  [author PDF](https://pagine.dm.unipi.it/alberti/ricerca/2013-15/alberti%2Bmarchese-LipschitzDifferentiability.pdf).
  Definition 2.6 uses averaged curve LENGTH. Proposition 2.9 gives
  locality and the rectifiable tangent formula. Theorem 5.5 decomposes
  a normal current into length measures; Theorem 5.10 puts its
  Radon--Nikodym polar directions in the bundle. None is an assertion
  about initial directions sampled by a boundary/source measure.

A recent primary result gives an exact stronger diagnostic:

* A. Arroyo-Rabasa, A. Aussedat and G. Bouchitte, *The Monge--Kantorovich
  tangent bundle to a measure*, arXiv:2609.29401v1, 24 September 2026:
  [primary text](https://arxiv.org/html/2609.29401v1).
  Theorem 4.1 identifies the defect below; Section 5.2 identifies its
  tangent bundle with the decomposability bundle. This is a checked
  external theorem, not a theorem proved independently in this note.

For a finite measure mu and sigma in L^1(mu;R^n), set

    F_h(mu,sigma)
      =sup_{f in C^1, Lip(f)<=1}
        int [ (f(z+h sigma(z))-f(z))/h
                          - grad f(z).sigma(z) ] mu(dz).

The cited theorem is

    lim_(h->0) F_h(mu,sigma)
      =2 int |P_(V(mu,z)^perp) sigma(z)| mu(dz).       (EBD4)

Consequently tangency requires UNIFORM convergence over this
Lipschitz class. For each fixed C^1 test, dominated convergence gives
zero without any tangency hypothesis. Boundedness of F_h is also
automatic and does not suffice.

## 4. A proved source-coupling version of that criterion

The following deduction from EBD4 is useful for an actual reset
coupling. Let Pi_h be a finite positive measure on pairs (z,y), with
first marginal mu. Suppose

    epsilon_h=(1/h) int |y-z-h sigma(z)| Pi_h(dz,dy)
                          ->0.                       (EBD5)

Define the actual endpoint defect

    G_h(Pi_h,sigma)
      =sup_{f in C^1, Lip(f)<=1}
         [int (f(y)-f(z))/h dPi_h
                        -int grad f(z).sigma(z) dmu].

For every admissible f, the difference of its expressions in F_h and
G_h is at most epsilon_h, by the Lipschitz inequality. Taking the two
suprema in both directions proves

    |G_h(Pi_h,sigma)-F_h(mu,sigma)|<=epsilon_h.         (EBD6)

Hence EBD4--6 imply

    G_h(Pi_h,sigma)->0
       iff sigma(z) in V(mu,z) for mu-a.e. z.         (EBD7)

This criterion does not assume endpoint absolute continuity, normal
currents, or a Markov property. Conversely, none of those assumptions
pays G_h->0. The randomized-u family in EBD1--3 has absolutely
continuous endpoints, but does not obey EBD5 with one fixed vector
sigma=(1,u_0). At a fixed u its deterministic-age endpoint from the
line is a translated line, so that endpoint is not absolutely
continuous with respect to m. Those two versions must not be conflated.

A small age jitter gives all the stated properties in one fixed-sigma
coupling. Fix 1<=u<=2, put sigma=(1,u), and independently choose A_h
uniformly in [h,h+h^2]. Set y=z+A_h sigma with source z of law m. The
line-source endpoint is absolutely continuous: the map
(t,A)->(t+A,uA) has determinant u, and its density is 1/(u h^2) on
its thin parallelogram. The absolutely continuous source component
also has absolutely continuous endpoints. Thus the entire endpoint
is absolutely continuous with respect to m. All corresponding finite
curve currents are normal. Moreover

    (1/h) int |y-z-h sigma| dPi_h
        <=h |sigma| m(R^2) ->0.

So EBD5 holds. On the line the normal component of sigma is (0,u),
while the Gaussian component has full tangent bundle. EBD4--6 give
G_h->2u>0. The endpoint density is not uniformly integrable as h->0;
this variant does not contradict MAT28.

For an explicit uniform-test witness on the line, choose sigma=(1,1)
and f_h(t,x)=|x-h^2|, smoothed only near x=h^2 so that the values at
x=0 and x=h and the gradient at x=0 are unchanged. It is 1-Lipschitz
and C^1 after this smoothing. Its integral defect on H^1|L equals

    [(h-h^2)-h^2]/h -(-1)=2-2h.                       (EBD8)

Thus the offending test varies with h. Every fixed smooth test has a
vanishing defect. The distinction is exactly the one that weak
generator identities leave unresolved.

## 5. Relation to MAT28 and the remaining native obligation

MAT28 keeps one actual full-row law and gives an o(1) trace for each
fixed bounded Borel function between a PRE-jump source and its nearby
ordinary descendant. Its many-count version even makes both marginals
converge to the same occupation measure in total variation. It does
not control the increment of tests that vary with the scale.

The normal component of a selected annular kick is of order r. Any
argument that extracts that new direction from a small-annulus source
must resolve its defect at that order. In particular, an endpoint
current argument using EBD6 needs an error o(r) after division by
elapsed age, and a uniform Lipschitz Taylor defect o(r). Unscaled
fixed-Borel convergence supplies neither estimate.

There is a related elementary count limitation. For a centered
bounded mark score b(w/r) of nonzero variance in a selected annulus,
the compensated sum over an interval with mean count c has variance
of order c. After dividing by c its L^2 size is of order c^(-1/2).
Conditional expectation onto any endpoint can only reduce this
bound. A proof that uses only this universal count estimate and then
divides by the kick size r would require

    c^(-1/2)=o(r),  equivalently c r^2->infinity.

But a recent interval has h=c/a_r comparable to c r^sigma. The
condition h->0 implies c r^sigma->0, and for 0<sigma<2,

    c r^2=(c r^sigma)r^(2-sigma)->0.                 (EBD9)

Those two requirements are incompatible. This does NOT prove that
the actual endpoint conditional score is large: it only rules out
paying the scaled trace by that generic Poisson second-moment upper
bound. A structural cancellation or a sharper native conditional
estimate would be necessary.

The next substantive option is therefore a genuinely stable
estimate for the scale-dependent endpoint defect G_h, or a mass-norm
approximation of a fresh source-direction current by ordinary
tangent currents. Merely applying the decomposability-bundle theorem
to the existing descendant currents is not such an estimate.

## Version provenance

Version 1 is preserved exactly at
`../versions/material_endpoint_bundle_and_uniform_taylor_defect_v1.md`,
blob 27683c98772567feca190e2eb6f1380aab3e4019. Receiving-exit's independent
review identified an ambiguous sentence mixing randomized-u endpoint
absolute continuity with a fixed-u first-order coupling. Version 2
separates those statements and gives the explicit narrow age-jitter
construction above. The geometric counterexample, primary theorem,
EBD5--7 deduction, and count scaling are unchanged.
