# Audit of the full-activity Fourier-measure martingale problem

Date: 2026-11-16 UTC. Reviewer: /root.

**CANDIDATE_VERSION:** FMP v1,
`../notes/fourier_measure_full_activity_martingale_problem.md`,
Git blob `f61c863c3375a4b1fafcf8c65dceda872340ddc6`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE:** separate-worker mathematical
reconstruction of the complete written candidate. The reviewer did not
derive the Duhamel contraction or the existence argument. The author sent
the candidate and a short mechanism description; this was not a blinded
review. The reviewer also read FMR, CFR, AFC, CFE and their relevant written
audits, and checked the primary probability references specified below.
No formal proof assistant or numerical test was used.

**VERDICT:** NO_GAP_FOUND in FMP-A, FMP-B and the stated interfaces of
their proper-class corollaries. The older Fourier estimates remain
inherited mathematical inputs with their separately recorded audits.

## Scope checked and not checked

The explicit Borel subprobability Fourier kernel and bounded complex
multiplier are essential. Full physical activity, arbitrary Borel time and
mark dependence, unbounded frequency support and absence of frequency
moments are included. Every original row is pointwise continuous in phase
state, though no uniform modulus is assumed. The theorem does not cover an
arbitrary merely measurable state row.

The fixed-envelope corollary retains time-independent routing after the
physical mark is recorded. General timewise Fourier routing obtains only
the inherited power nonconcentration conclusion here. Neither an
all-contrast spatial-density theorem nor the unrestricted Holder target is
established by this audit. The full-activity convergence is qualitative for
each fixed row and start; it is not uniform over a varying class.

## 1. Construction and compactness

The finite-cutoff construction retains a complete stable small-jump
baseline and replaces only the finite-rate outer proposal channel. Above
each positive cutoff the intensity is finite, including its full large
tail. Evenness cancels the compensation drift on every finite annulus.
No first moment of all large jumps is needed.

For the maximal bound FMP6, split at R/2, count the large accepted marks,
and compensate the smaller ones. Their second-moment rate is bounded by
`C(a0+epsilon)R^(2-sigma)`. Conditional Doob and the large-mark intensity
give exactly `C(a0+epsilon)hR^(-sigma)`, also after bounded stopping times.
The construction's compensation has zero drift by original evenness.

This supplies compact containment and the velocity stopping-time modulus.
Position is the time integral of velocity; on compact-containment events
its modulus follows from the displayed FMP estimate. Arbitrary initial
probability distributions are reduced to compact initial sets by tightness
of that one distribution, without a moment assumption.

The author source V. N. Kolokoltsov, *Markov Processes, Semigroups and
Generators*, final draft published March 2011, was opened and checked at
Section 4.8: Theorems 4.8.1--4.8.2 and Proposition 4.8.2, printed
pp. 202--206. These supply the compactness and stochastic-continuity
implications used here. Source:
https://warwick.ac.uk/fac/sci/statistics/staff/academic-research/kolokoltsov/books/markhead.pdf

## 2. Borel time dependence in the limiting equation

This interface is valid because continuity is needed in the STATE at the
same time, not jointly in time and state. For each fixed (r,w), dominated
convergence against the finite frequency measure makes q(r,.,w)
continuous. The uniform second-difference majorant then makes A_r phi
continuous in state. Its bound is uniform in physical time.

On a Skorokhod representation, phase states converge at almost every
physical time along each path. At each of those times A_r phi is continuous,
so dominated convergence applies to the integral with that exact r.
The uniform small-mark generator error FMP5 is paid before this passage.
There is no replacement of q(r,.) by q(r_n,.).

The cutoff martingales on compact tests are uniformly bounded on finite
time intervals. Their identities therefore pass against bounded continuous
past-cylinder tests at deterministic times, using the absence of fixed-time
jumps. The monotone-class extension is legitimate. Also, J1 convergence
gives a pathwise uniform velocity bound on each finite horizon and
almost-everywhere convergence, so the velocity integrals converge uniformly.
The limit retains the exact kinetic position identity.

## 3. Most fragile step reconstructed: the actual outgoing-frequency resolvent

For fixed terminal (t,k,eta), put eta_r=eta+(t-r)k and
`E_r=exp(-a0 integral_r^t |eta_u|^sigma du)`. Then

    partial_r E_r=a0 |eta_r|^sigma E_r,
    partial_r exp(i[k.x+eta_r.v])=-i(k.v)exp(i[k.x+eta_r.v]).

The second term cancels transport and the first cancels the full baseline
stable symbol. The only remaining physical symbol is
`1-cos(eta_r.w)` at the OUTGOING eta_r. Multiplying by the real Fourier
representation of the original coefficient produces the two receiving
phase frequencies `(k+xi,eta_r+zeta)` and `(k-xi,eta_r-zeta)`, each with
factor one half. This gives FMP9--11 with the displayed minus sign.

The subprobability mass and |b|<=1 imply, on the same complete mark space,

    |T F(t;k,eta)|
      <=||F||_infinity integral_0^t E_r |eta_r|^sigma dr
      =||F||_infinity (1-E_0)/a0.

Thus the operator norm is at most 1/a0, uniformly in all frequencies,
horizons, physical activity and Fourier complexity. The crucial small
quantity is the specified Fourier total-variation reserve epsilon/a0<1;
it is not inferred from pointwise ellipticity of an arbitrary row.

The use of a bounded exponential test is justified by first stopping on a
fixed compact phase region and then sending its TEST cutoff to infinity.
Only tails reaching the remote velocity cutoff remain, with intensity
O(R^(-sigma)). After that step the combined generator is bounded by
epsilon E_r |eta_r|^sigma. Sending the stopping compact to infinity is
therefore dominated. Separate unbounded transport derivatives are never
integrated against an unjustified velocity moment.

## 4. Uniqueness, restart, and the full expansion

Every conservative cadlag martingale solution satisfies the same bounded
frequency-time equation. The difference of two solutions is annihilated
by the strict contraction epsilon T. This proves one-time uniqueness for
every initial distribution and deterministic start time.

The finite-dimensional induction is sound: reweight by the same bounded
nonnegative function of the past, normalize when its mass is positive,
and restart at the last deterministic time. The restarted initial
distributions match, so one-time uniqueness matches the next weighted
marginals. Zero reweighting mass is harmless. This identifies the whole
cadlag path law.

Borel dependence follows from the explicitly Borel cutoff constructions
and their pointwise weak limits. For stopping-time restart, use bounded
optional sampling on a countable test family and disintegrate the future;
the unique law at the resulting actual time/state identifies that future.
The standard one-time uniqueness implication was also checked in the same
primary source at Section 4.10, Theorem 4.10.1 and Proposition 4.10.1,
printed pp. 210--212. The time-inhomogeneous use here is justified by
retaining time as a deterministic state coordinate, as in the candidate's
explicit restart argument. No time-continuity hypothesis is inserted.

Iterating the equation leaves the remainder `(-epsilon T)^(K+1)Phi`.
The actual positive evolution gives |Phi|<=M for signed initial data, so
the stated remainder is exactly bounded by `M(epsilon/a0)^(K+1)`.
It does not require an additional geometric denominator. The positive-word
majorant is obtained only after the actual law has been identified.

## 5. Corollary interfaces

For each cutoff, Gamma multiplied by 1_(|w|>delta) has a common finite
physical support. FMR's finite-activity theorem applies with constants
independent of delta. The new path convergence gives convergence of each
fixed-frequency characteristic function at each deterministic time.
Fatou passes the time-integrated bounds. For signed initial data one can
integrate the bounded pointwise-in-start convergence against its positive
and negative parts. The small-ball supremum is obtained afterward from
the limiting law's own Fourier transform; it is not passed through weak
convergence.

For the time-independent envelope Gamma_w, every continuous label is
recorded with the physical mark. Its routing is the same on the true and
reference sides and adds no latent-input likelihood. The affine phase
sums in FMP18 therefore obey the exact CFR convex-cell calculation.
Finiteness of the label alphabet was not used in its conditional-volume
or likelihood estimates. Tonelli covers the positive integrals. Every
selected frequency vector is finite almost surely; no moment is hidden.

The full block bound and density identification consequently follow with
the same small-contrast restrictions as CFR/AFC. This is a checked
extension of those interfaces, not a new independent review of all their
earlier dependencies. All cited historical sources are preserved unchanged.

## Conclusion

No revision was requested for FMP v1. It removes the earlier individual
state-Lipschitz premise for the explicit bounded Fourier-measure class,
including full physical activity. General measurable rows and the
unrestricted fixed-contrast Holder target remain open.
