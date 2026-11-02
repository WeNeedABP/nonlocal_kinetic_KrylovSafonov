# An explicit phase-L2 sufficient condition for pair polarity

Date: 2026-11-02. Author: `/root/lower_activity`.
Status: conditional auxiliary theorem. The phase-L2 hypothesis below
is NOT established for the unrestricted research target.

## PLC1. Statement

Let `(X,V)` and `(X',V')` be independent actual kinetic laws in
dimension d, with `X'=V`, respectively `Xprime'=Vprime`, and drift-free
increment-even velocity jump rows satisfying the stable upper bound
`Lambda |w|^(-d-sigma)`, `0<sigma<2`. Full-history dependence is
allowed; no lower bound or common field is needed for this lemma.
Write `D=X-X'`, `Y=V-V'`.

Fix `0<a<b` and `h0>0`. Suppose their one-time phase laws have
Lebesgue densities p_t and p'_t for almost every t in `[a,b+h0]`,
and

    Q=integral_a^(b+h0) ||p_t||_2 ||p'_t||_2 dt < infinity. (PLC1)

Then, for every sufficiently small epsilon,

    P(exists t in [a,b]:
       |Y_t|<epsilon, |D_t|<epsilon^(1+sigma))
       <= C Q epsilon^(d(2+sigma)-sigma).          (PLC2)

Increasing the strict inequalities to fixed constant multiples
only changes C. Since `d(2+sigma)-sigma>0`, the pair cannot meet in
full phase on `[a,b]`. The same argument excludes a sequence of
times in this interval at which both phase differences approach
zero, including a joint zero left limit.

For identical laws in d=1 the hypothesis is
`integral ||p_t||_2^2 dt<infinity` and the power in PLC2 is exactly 2.

## PLC2. Conditional stay estimate uses only the upper row

In the product filtration, the relative velocity has the sum of
the two reflected rows, still even and bounded by twice the stable
upper row. For any stopping time tau, splitting at mark size r
gives

    P(sup_(0<=u<=h)|Y_(tau+u)-Y_tau|>r | F_tau)
                      <= C h r^(-sigma).          (PLC3)

Indeed the expected count of marks larger than a fixed fraction of
r is at most `C h r^(-sigma)`. The remaining compensated martingale
has conditional second moment at most `C h r^(2-sigma)`, and the
conditional Doob inequality pays its maximum. Evenness removes the
truncated drift. This proof does not require any velocity moment,
any Markov property, or independence after the stopping time.

Choose a fixed small c>0 so that with `h=c epsilon^sigma`, the
probability in PLC3 at r=epsilon is at most one half. If at tau

    |Y_tau|<=epsilon, |D_tau|<=epsilon^(1+sigma),

then on the complementary event, throughout the next h units of time,

    |Y_(tau+u)|<=2epsilon,
    |D_(tau+u)|<=(1+2c)epsilon^(1+sigma).

Thus the conditional expected occupation of this enlarged kinetic
ball during `[tau,tau+h]` is at least h/2.

## PLC3. Occupation upper bound and the stopping argument

Let tau be the first entrance after a into the open ball in PLC2;
use tau=infinity if it is not entered by b. The first entrance is
a stopping time, and right continuity puts its landing point in
the corresponding closed ball. Multiplying the preceding
conditional occupation estimate by `1_(tau<=b)` gives

    (h/2)P(tau<=b)
       <= E integral_a^(b+h) 1_(enlarged kinetic ball)(D_t,Y_t)dt.

For almost every deterministic t, independence gives the relative
phase density

    c_t(z)=integral p_t(w)p'_t(w-z)dw
                <=||p_t||_2 ||p'_t||_2.

The enlarged ball has phase volume
`C epsilon^(d(1+sigma))epsilon^d`.
Consequently the last expected occupation is at most
`C Q epsilon^(d(2+sigma))`. Division by
`h=c epsilon^sigma` proves PLC2.

This is a stopping/occupation argument for the actual pair law.
It neither replaces the relative compensator by a current-state
projection nor assumes that a post-hit remainder is independent.

## PLC4. Exact limitation

This sufficient condition is compatible with the factorization
obstruction and the L2 projection calculation in
`lower_activity_independent_pair_feedback_scope.md`. It supplies
an alternative precise premise that would yield all-contrast pair
polarity. The research has not proved PLC1 uniformly, or even its
unrestricted qualitative version on each buffered interval.
Fixed-terminal singular phase laws and the existing source-overlap
obstructions prohibit silently importing such a phase-density
claim. Pair polarity itself would also leave the arbitrary Borel
source-to-crossing-trace and final Holder obligations to be proved.

## PLC5. A buffered density obstruction for the single HPH law

The residence argument also applies to one kinetic law near its
phase origin. Independence is used only for the occupation upper
bound in PLC3. If a one-dimensional phase law has densities f_t
and `integral_a^(b+h0) ||f_t||_p dt=Q_p<infinity`, Holder's inequality
instead gives

    P(enter the epsilon kinetic ball during [a,b])
       <= C Q_p epsilon^((2+sigma)(1-1/p)-sigma).  (PLC4)

Thus a finite such norm excludes a phase-origin hit whenever
`p>1+sigma/2`. The assertion includes p=infinity with the usual
convention. No stable lower bound is needed for this implication.

Apply this to the actual high-contrast law constructed in HPH.
Its nonzero source and right continuity make its first origin hit
strictly positive, and HPH proves a positive probability of a finite
hit. Consequently some deterministic `0<a<b<infinity` has positive
probability of a hit during [a,b]. For every `h0>0` and every
`p>1+sigma/2`, that law cannot have BOTH almost-everywhere phase
densities on `[a,b+h0]` and a finite L1-in-time Lp-in-phase norm.
This is a positive-time density-integrability obstruction, not the
automatic singularity at the initial point source. It is still
compatible with the requested backward Holder estimate.
