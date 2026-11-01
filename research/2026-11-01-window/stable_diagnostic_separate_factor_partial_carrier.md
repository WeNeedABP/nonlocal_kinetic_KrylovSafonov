# A partial carrier theorem when both the carrier and graph factor separately

Date: 2026-11-01. Author: `/root/stable_diagnostic`.
Status: complete auxiliary candidate; independent audit requested.
This localizes SFG's chronological argument to a proper base carrier.
It does not cover an arbitrary jointly Borel spacetime carrier.

## SPC1. Exact statement

Use the real-valued kinetic path X'=V and the actual jump assumptions
of SFG1: V is cadlag, X is absolutely continuous, finite annular
compensators have deterministic finite local upper bounds, and
K_t(w)>=lambda |w|^(-1-sigma) on 0<|w|<R_*.

Let E be a Borel subset of I times R and b:I times R->R be finite
valued. Suppose there exist Borel factor maps A:I->H, B:R->J into
separable metric spaces and a continuous finite-valued map
Phi=(Phi_E,Phi_b):H times J->R^2 such that, for the GIVEN versions,

    (1_E(t,x),b(t,x))=Phi(A(t),B(x)).                 (SPC1)

The factors for the two components can originally be different:
finite products of their spaces and maps produce SPC1. Assume only
the partial graph identity

    1_E(t,X_t)[V_t-b(t,X_t)]=0
                            for dt dP-almost every (t,omega). (SPC2)

Then, for every compact I0 inside I,

    E int_(I0) 1_E(t,X_t)1_(|V_t|>0)dt=0.            (SPC3)

If one additionally knows E int_(I0)1_(V_t=0)dt=0 for this SAME
actual law, then its entire base occupation of E is zero. This
last zero-speed condition is a separate input, not a consequence
of the drift-free wording: SFG itself did not impose zero drift.

Examples of the admitted carrier class include any finite Boolean
combination of rectangles T_i times N_i with Borel T_i,N_i. Their
indicators are polynomials in finitely many Borel 0/1 time and
space factors. The graph can independently be any SFG separately
factorized graph. In particular neither the carrier's time factors
nor its space factors need a modulus, bounded variation, or open
representatives.

## SPC2. Deterministic exceptional sets and compensation

Apply SFG2 to A and B, obtaining fixed Borel null sets T0 and N0
outside which those maps are approximately continuous. On compact
time intervals, all annular jumps avoid T0. The pathwise area
formula and predictable compensation also exclude any annular
jump with X_tau in N0 and |V_(tau-)|>c, for every rational c>0.
These are exactly the same-law statements as SFG3; no Palm source
or new phase-only Markov selection is introduced.

Fix c>0 and a finite annulus D_c contained in
0<|w|<min(c/2,R_*). Suppose a jump tau satisfies

    (tau,X_tau) in E, |V_(tau-)|>c, Delta V_tau in D_c.

The good-set exclusions hold almost surely. The pre- and postvelocities
are nonzero with the same sign. Hence X is locally bi-Lipschitz
across tau, and the SFG4 argument transfers approximate continuity
of B to B(X_t). Combining it with that of A and continuity of Phi
shows approximate continuity at tau of BOTH

    t->1_E(t,X_t),       t->b(t,X_t).                 (SPC4)

The first has value one at tau. Because it is an indicator, its
approximate continuity means that the time set
{t:(t,X_t) in E} has density one on both half neighborhoods of tau.
The second has approximate limit b(tau,X_tau).

On that density-one carrier set, SPC2 holds outside a pathwise
time-null exceptional set. Intersecting the relevant density-one
sets therefore makes V approximately continuous at tau with the
same limit. This contradicts its distinct cadlag jump limits.
Thus there are almost surely no such jumps.

## SPC3. The occupation consequence

The process 1_E(t,X_t)1_(|V_(t-)|>c) is predictable: X is continuous,
V_- is predictable, and E is deterministic Borel. Compensation of
the excluded jumps gives

    0 >= lambda int_(D_c)|w|^(-1-sigma)dw
                 E int_(I0)1_E(t,X_t)1_(|V_(t-)|>c)dt.

The annular prefactor is positive, so this nonnegative occupation
vanishes. Exhaust c down to zero and replace V_- by V off its
countable pathwise jump set. This proves SPC3.

For the inherited fixed microscopic-cutoff laws, TBI gives phase
densities at every deterministic positive time. Their velocity
occupation therefore gives zero mass to {v=0}, so the full E
exclusion follows for those fixed-cutoff laws. Passing this latter
assertion to a rough infinite-cutoff limit requires a SAME-LAW
velocity no-atom or concentration estimate; weak convergence alone
does not preserve absence of atoms. No such limit is silently used.

## SPC4. Relationship to PCR/TGI and the open general carrier

PCR/TGI return supplies high-probability return to an arbitrary
Borel carrier after a shrinking, selected-jump experiment. Its
ordinary Borel convergence has no rate compared with the selected
jump amplitude r. It does not state that a given jump time has
carrier density one on both time sides.

SPC1 supplies exactly that missing local premise through the carrier
indicator itself, so this theorem requires no additional return-rate
estimate. Dropping SPC1 for the carrier would leave only approximate
continuity of b(t,X_t), while SPC2 would hold on an uncontrolled
subset of the nearby times. Then a jump could leave that subset,
and the contradiction in SPC2 would fail. The extension is therefore
a proper-class result, not an arbitrary Borel carrier solution.

The next direct task is to verify a structural zero-speed occupation
bound for the actual inherited limiting law and combine it with SPC3.
After that, genuinely arbitrary carrier geometry still needs a new
argument beyond ordinary return in probability.

## SPC5. The zero-speed premise is now paid for the actual pure-jump class

The subsequently proved and independently audited DSE theorem in
`stable_diagnostic_disjoint_velocity_excursions.md` gives zero
occupation of every fixed velocity point under an actual even
pure-jump law with zero canonical drift, no continuous martingale,
uniform stable upper bound, and the local stable lower floor used
above. It uses no Markov selection, initial moment, or limiting
endpoint-density argument. Its hypotheses are additional to SFG's
broader jump assumptions but are exactly retained in the actual
target pure-jump construction.

Combining DSE2 at zero with SPC3 therefore yields the complete
proper-class conclusion

    E int_(I0)1_E(t,X_t)dt=0                           (SPC5)

for those actual laws and the carrier/graph factorizations in SPC1.
Countable unions of such carriers are also excluded, by countable
subadditivity, provided each partial graph relation and factorization
is supplied. This includes countable unions of Borel rectangles for
the carrier with one fixed separately factorized graph. The general
jointly Borel carrier problem remains outside the theorem.
