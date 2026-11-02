# Whole-graph support, fixed marginals, and the remaining Markov selection gate

Date: 2026-11-02. Author: /root/rank_source.
Status: proved compactness/pasting facts and two explicit calibrations;
primary-source scope check. No phase-Markov realization of the saved
whole-graph limit is claimed. The exact target remains unresolved.

## MSO1. Four assertions that must be kept distinct

For the actual scalar bounded-jump auxiliary law, the following are
different assertions.

1. There is a predictable adapted even stable-comparable jump row.
2. There is a Borel phase-row martingale solution with the same ordinary
   occupation, or the same one-time marginals.
3. There is a phase-Markov law with that occupation or those marginals.
4. There is a Borel-right phase strong-Markov family with that law as an
   entrance law, adequate for MAC/MAF's additive-functional argument.

MRP supplies the first. ROR supplies genuinely Markov finite-interlacing
prelimits, but does not promote their sharp limit to the third or fourth.
ABR now supplies the second in its explicitly stated bounded-jump H6
scope. A feedback control depending on (t,x,v) is not the same as a
Markov STATE process when the corresponding martingale problem may be
nonunique. An individual Markov entrance law is not, by itself, a checked
Borel-right family on the phase state space.

Once a law satisfying the required even lower floor is obtained, ABR5
reconstructs a genuine constant annular marked source on that law.
Thus source marking is not the missing selection step. Its source
cohorts are the new law's own actual cohorts, not copied future laws
from the original adapted realization.

## MSO2. Zero Borel occupation cost is stable under pasting, but not closed

For the saved ordinary graph u(t,x), put

          c(t,x,v)=1_(v!=u(t,x)),
          J(P)=E_P integral_0^T c(t,X_t,V_t)dt.             (MSO1)

This is a bounded nonnegative Borel running cost. The saved whole-graph
law attains cost zero. Conditional future laws after a deterministic
time or stopping time also have zero remaining cost almost surely;
pasting such zero-cost conditional continuations preserves zero cost.
These statements follow directly by conditioning the nonnegative
integral. They do not require continuity of u.

The obstacle to ordinary compact Krylov selection is different: c is
not known lower semicontinuous, and {P:J(P)=0} is not known weakly closed.
Nonemptiness and pasting alone do not supply the compact maximizer sets
used in that selection argument. The set of viable initial phase states
also need only be analytic; it is not known to be a closed Lusin state
set carrying a right family.

Here is an elementary calibration preserving the kinetic relation and
the martingale property, but deliberately NOT the stable dt jump row.
Start X=V=0. At a deterministic t0 let V jump to +1/n or -1/n with equal
probability and then remain constant; set X_t=integral_0^t V_s ds. All
initial laws are identical. Define the single Borel graph

 u(t,x)=0 for t<=t0;
 u(t,x)=x/(t-t0) for t>t0 and x!=0;
 u(t,0)=1 for t>t0.

Each n-law has zero graph cost. The laws converge uniformly in path
probability to X=V=0, whose cost is T-t0. Thus even continuous X,
cadlag bounded-jump martingale V, a fixed initial law, and the kinetic
relation do not make an arbitrary Borel graph constraint weakly closed.
The deterministic jump time violates the admissible dt row; this is a
countertest of the proposed abstract compactness inference, not a
counterexample to the mathematical problem or to a possible stronger
stable-floor theorem.

The primary Costantini--Kurtz selection proof makes its actual use of
compactness explicit: Section 4 maximizes continuous resolvent costs on
the compact solution classes, then iterates those maximizations.
Its hypotheses have not been verified for MSO1's Borel zero-cost class.

Primary source: C. Costantini and T. G. Kurtz, *Markov selection for
constrained martingale problems*, EJP 24 (2019), article 135,
https://arxiv.org/pdf/1901.10770 . The full PDF was opened; see Lemma 2.8,
Section 4 and Theorem 4.9. This note does not use its reflected-process
application as a theorem for the present kinetic graph constraint.

## MSO3. Exact marginal constraints do repair this particular closedness

Let mu_t be the entire deterministic marginal curve of the actual law,
and consider joint path/relaxed-control laws in ABR's row class with

                       Law(Z_t)=mu_t for all t.           (MSO2)

This is a nonempty convex compact class on a finite horizon. The row
action space is compact; bounded characteristics give Aldous tightness
for V, the kinetic relation gives tightness for X, and the initial H6
bound pays uniform compact containment. The martingale-problem closure
uses the jointly continuous controlled generator, with the controls
retained in the limiting state. The uniform dt characteristic bound
rules out fixed deterministic jump times in every limit. Evaluation at
a fixed time is therefore almost surely continuous under the limiting
law, so MSO2 passes to the limit. Equivalently first impose it at a
countable dense time set and then use the weakly continuous marginal
curve.

The whole graph now passes automatically, since its full occupation
measure is fixed. More generally, for an integrable Borel g(t,z), the
time integrals of g pass jointly with finite continuous past tests.
One proof approximates g in L1(dt mu_t) by bounded continuous functions;
the approximation error is the same for every law in the class. This
is also the precise content of Kurtz--Stockbridge (2001), Lemma 3.3.

For a finite deterministic grid, disintegrate the original joint
state/control path segment laws at their left endpoint state and paste
the segments independently conditional on the successive grid states.
The resulting law remains admissible and retains every mu_t, including
times inside a segment, because each unconditioned segment law is
unchanged. Its past and future are conditionally independent given the
phase state at every grid cut. Conditional martingale identities on
each segment and the tower property prove the full pasted martingale
problem. This is a finite-grid Markovization, not an independent
replacement of a marked source future.

Thus the exact-marginal approach has a real compact feasible set and
arbitrarily fine finite-grid Markovizations. The next issue is closure
of their conditional independence. That closure is not automatic.

## MSO4. Fixed marginals do not close the Markov property

The following explicit example isolates that remaining issue.
It is not a kinetic stable martingale example.

Let the compact state space be E={0,1,2} times [0,1]. Write a state as
(j,y), where j is a regime. For n>=1 define the alternating bit

                 r_n(u)=floor(2 n u) mod 2,

with an arbitrary convention at the finitely many endpoints. Let
U be uniform on [0,1], A_n=r_n(U), and let E1,E2 be independent rate-one
exponentials, independent of U. Define

 Z^n_t=(0,A_n)             if t<E1;
 Z^n_t=(1,U)               if E1<=t<E1+E2;
 Z^n_t=(2,A_n)             if t>=E1+E2.                    (MSO3)

Each Z^n is a bounded-rate, time-homogeneous strong Markov chain on E.
From (0,a), wait an exponential time then choose U with density
2 1_(r_n(u)=a). From (1,u), wait an exponential time then move to
(2,r_n(u)). Regime 2 is absorbing. This constructs the entire Borel
strong-Markov family, not merely its entrance law. All jump rates are
at most one, all jumps are bounded, and no deterministic time is a jump
time with positive probability.

The initial law is independent of n, and so is EVERY marginal:

 P(J_t=0)=exp(-t),          Y_t | J_t=0 is fair on {0,1};
 P(J_t=1)=t exp(-t),        Y_t | J_t=1 is uniform on [0,1];
 P(J_t=2)=1-(1+t)exp(-t),   Y_t | J_t=2 is fair on {0,1}.  (MSO4)

By Riemann sums, (A_n,U) converges in law to (A,U), where A is a fair
bit independent of U. The path map in MSO3 is Skorokhod-continuous at
almost every realization of its four input variables, since the two
jump times are distinct and avoid the deterministic endpoint of a
finite horizon. Therefore Z^n converges weakly on cadlag path space to
the process Z defined by MSO3 with A in place of A_n.

This limit is not Markov. On {J_t=1}, the past reveals A, whereas the
current state (1,U) is independent of A. For s>0,

 P(J_(t+s)=2,Y_(t+s)=1 | full past at t)
       =1_(A=1)(1-exp(-s)),

while conditioning only on the present state gives

                  (1/2)(1-exp(-s)).                     (MSO5)

The event J_t=1 has positive probability for every t>0. Thus the Markov
property is genuinely lost. The limiting process has exactly the same
entire marginal curve MSO4 and still has no fixed jump times.

Consequently neither fixed marginals, uniform rate bounds, cadlag
compactness, nor strong Markovity of all approximants proves Markovity
of their limit. A kinetic/stable-specific compactness or selection
argument may still exist, but it must supply an additional ingredient.

## MSO5. What the primary feedback theorem proves

The primary 2001 Kurtz--Stockbridge paper is opened and applied in ABR.
Condition 1.2 is satisfied by the full compact even-row action space.
Corollary 1.12 gives the averaged Borel feedback realization with exact
mu_t. The stationary analogues, Theorems 3.4 and 3.6, likewise give a
stationary relaxed solution with control eta(X_t,dk).

Their proof first constructs stationary Markov chains, then takes weak
limits in a compact embedding. A continuous finite-variation
martingale identifies the limiting control as eta(X_t,dk). That last
identity does not establish conditional independence of past and
future. Accordingly none of those theorem conclusions asserts a
Markov state process or a Borel-right family. Restarting a finite-horizon
occupation problem as a stationary controlled problem does not change
this logical distinction.

The original 1998 *Existence of Markov Controls and Characterization of
Optimal Markov Controls* also has a 1999 erratum correcting a compactness
condition. ABR uses the fully inspected 2001 formulation instead of
assuming the older title means a strong-Markov state realization.

Primary links:
https://www.maths.tcd.ie/EMIS/journals/EJP-ECP/article/download/90/90-179-1-PB.pdf
https://epubs.siam.org/doi/10.1137/S0363012995295516
https://epubs.siam.org/doi/10.1137/S0363012998343033

## MSO6. Entropy selection has a concrete additional premise here

Athreya--Borkar--Gadhiwala distinguish a feedback-control mimic from a
Markov mimic explicitly. Their Theorem 2.4 assumes, in A5, existence of
a Markov solution for the conditional state/time control. Their separate
entropy construction in Section 3 requires a Markov reference path
measure dominating the feasible laws, together with an attainment or
entropy-compactness hypothesis. Those are additional inputs, not
consequences of the weak-star compact row space.

For the whole-graph law there is an elementary obstruction to the usual
additive kinetic reference. At almost every positive deterministic t,
the graph Gamma_t={(x,v):v=u(t,x)} has original marginal probability
one but two-dimensional Lebesgue measure zero. Any reference whose
phase marginal has a Lebesgue density assigns Gamma_t probability zero.
The original path law is therefore not absolutely continuous with
respect to that reference, even at the one-time level. A different
Markov reference carrying the same graph is not ruled out, but its
existence is itself unpaid.

There is also no universal dominating path probability for the entire
even stable-comparable control class. Already constant multiples c nu
have mutually singular path laws for different c: along a geometric
sequence r down to zero, the number of jumps with r<|w|<M0, divided by
nu({r<|w|<M0}), converges almost surely to c T. Chebyshev and
Borel--Cantelli apply because the reciprocals of the diverging Poisson
means are summable along that sequence. Thus the intensity parameter is
pathwise readable from the small jumps. A finite-entropy reference for
one particular feasible class must be proved, not assumed from row
comparability.

Primary source, opened in full and inspected at assumptions A1--A5 and
Section 3: S. Athreya, V. S. Borkar and N. Gadhiwala, *Controlled
Martingale Problems and Their Markov Mimics*,
https://arxiv.org/pdf/2309.00488 . This note invokes no unverified
application of its selection or entropy results.

## MSO7. Precise remaining executable obligations

The strongest unconditional realization now justified here is ABR:
an actual Borel phase-row law with the prescribed graph marginals and
an actual even constant annular source. To activate MAC/MAF, one still
needs one of the following genuinely additional bridges:

- a Borel-right phase-Markov selection retaining zero graph occupation,
  with the Borel-cost/nonclosed-class issue explicitly paid;
- an exact-marginal right-process realization, with conditional
  independence and right-process regularity established beyond weak
  compactness and finite-grid pasting;
- a suitable restricted uniqueness or regular resolvent theorem for the
  averaged kinetic row, verified in the singular graph occupation
  class; or
- an actual-clock argument replacing Revuz uniqueness without assuming
  phase Markovity.

None is declared established. The 2026 potential-theoretic
superposition paper previously checked in the repository still needs
its restricted uniqueness and analytic hypotheses; its jump extension
is not an automatic theorem for this degenerate stable kinetic row.
Even paying the Markov bridge would only activate MAC/MAF's REGULAR
anchored pressure trace. Singular pressure and the remaining signed
source-current obligations would still have to be resolved.
