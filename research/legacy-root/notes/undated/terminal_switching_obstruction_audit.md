# Whole review of terminal concentration under autonomous switching

Reviewer: proof-route worker, 2026-10-24. **NO_GAP_FOUND** for TSO1–TSO6
in `terminal_switching_obstruction.md`, frozen
`44aa7ea406c04b6763482bdf9d09fa409de79981`.

The reviewer read the whole candidate, the complete TFR1–TFR4 source
`ab8a4f110f7ba2dcc190547be73a2bc157da5ce5` and its audit, N10a–N10c
in `source_checks.md` at `0431ed1fe2049231618fa32c3eb9c891c7ec61e6`,
the complete FT1–FT2 source
`1adc77b7c3f27f9bce7f4ffe81a709b7b60e4b2d`, and the complete relevant
N10 focusing audit. The earlier microscopic concentration proof is
used with its already audited scope; this review reconstructs every
new transfer interface and the exact finite-shell properties needed.

Provenance: the reviewer authored the APO/APOD phase-clock and occupation
dependencies underlying TFR1, but did not write TFR or TSO. Root
proposed the TSO transfer and the counterexample worker wrote it.
The review is shared-context and separate-worker, not blind or formal
verification. No proof source was edited in this review.

## Scope

The result refutes terminal SPATIAL uniform integrability over the
stated custom-cutoff family with an unbounded finite number of
autonomous time pieces, in d=1 and for strict lambda<Lambda. It uses
the same bounded compact initial density, fixed T=3/4 and one fixed
killing box. It does not refute integrated occupation UTA, prove a
uniform-in-cutoff time-freezing rate, or construct a backward Holder
counterexample. Those distinctions are retained throughout TSO.

## N10 supplies exactly the required finite-shell law

The microscopic N10 coefficient is a constant level plus a finite
annular cosine sum. Its physical transformation
`c_N b_N(x+(T-t)v,(T-t)w)` preserves one constant level below the
positive radius `1/(T n_max)`. Its shell perturbation may be signed;
the proof correctly does not treat it as a nonnegative perturbation
of lambda. The entire coefficient, including its small constant,
remains between the original lambda,Lambda.

For fixed N, cosine base derivatives are bounded by the finite
frequencies times `1+T`. The physical annular measures are bounded
by a constant times T^sigma n_j^sigma and are all outside the same
positive small radius. This proves TSO2.2 with a finite L_N independent
of the subsequently chosen delta and uniform through the focusing
time. Moving shell endpoints depend on time, not on the two compared
base states. The prescribed constant value at T also satisfies this
base Lipschitz bound.

The audited N10 endpoint identity uses the closed shear
Y=X+(T-t)V and its deterministic stable clock; its factor c_N aligns
the selected microscopic times to the SAME physical T. FT1 supplies
concentration from Haar initial data, and the independent uniform X0
ensures the folded initial shear is Haar. Thus the terminal sets A_N
and fixed initial mixture in TSO2.3 are the actual N10 consequence,
not a stationary or purely formal density substitution.

## Small-jump replacement and the first mismatch

For fixed N and delta<r_N, the two truncated-small-jump velocity
baselines have exact drift zero and brackets at most
C Lambda T delta^(2-sigma). The Borel dyadic a0 baseline is constructed
by positive bounded time change; its lack of continuity does not
alter these characteristic bounds. Independent small drivers between
the finitely many common physical proposal times produce the stated
coupling, with measurable conditional restarts.

Before the first different acceptance, every large accepted increment
agrees, so the velocity difference equals the difference of the two
small-jump martingales. The canonical finite-annulus drift corrections
vanish by evenness. Stopping the SMALL martingales at that time does
not include the differing large jump. There is no simultaneous small
jump at a finite independent proposal instant. Doob therefore proves
TSO3.3 exactly as stated; the corresponding difference identity is
used only before the mismatch.

The mismatch compensator is the absolute difference of the two
acceptance coefficients integrated over |w|>=delta. The constant part
has NO state-dependent difference, so TSO2.2 bounds this rate by
L_N(|Delta X|+|Delta V|), independently of delta. Exact transport,
the stopped martingale maximum and Cauchy–Schwarz give
C_N delta^(1-sigma/2). On the event of no mismatch, the entire path
difference is the small-martingale difference and its time integral.
On the other event only its probability is charged. This proves
uniform-in-time convergence in probability for each fixed N, without
claiming total variation or a uniform-in-N rate.

## Exact identification with the TFR custom law

Both laws to be identified are already explicit semimartingale
constructions with known predictable characteristics. Thus the
likelihood argument does not need to infer characteristics from an
unverified analytic core for a rough martingale problem.

At fixed delta the large-jump intensity has finite uniformly bounded
total rate. The ratio a0/b_N lies in [lambda/(2Lambda),1]. Its
compensated jump-product exponential is a positive local martingale
bounded on the whole observation horizon by exp(C_delta T), because
each product factor is at most one. Localization and bounded
convergence make it a true mean-one martingale, also conditionally
on every deterministic initial state.

Under the tilted law all jump sizes have coefficient a0(v). The small
compensator is unchanged; the possible canonical drift change is
an integral over delta<=|w|<1 of an odd integrand and is zero. No
first moment at infinity is needed. Inverse time change gives
deterministic stable jump characteristics and zero drift and continuous
covariance. The exponential-test Levy characterization therefore
identifies the operational velocity as the symmetric stable Levy
process. Physical time is its uniquely recovered positive additive
clock and X its time integral. This proves uniqueness of the baseline
path law within the actual class used here.

The likelihood is strictly positive and is a measurable functional
of that coordinate path and the fixed coefficient. Since the tilted
baseline law is unique, weighting it by the reciprocal likelihood
uniquely recovers the original law. In particular the coupled custom
law of TSO3 equals the actual TFR2 law. No likelihood between distinct
infinite small-jump measures has been taken, and no uniformity as
delta decreases is asserted for this finite-rate identification.

## Compact receiving sets, killing and fixed-cutoff freezing

The uniform small-jump bracket and the integrable p-th tail moment for
0<p<min(1,sigma) give the stated maximal moment bound. Subadditivity
for p<=1 handles the finite large-jump sum; exact transport handles X.
One fixed large R therefore makes the original exit probability from
D_(R-1) at most 1/16 for every N and contains the common initial box.

Inner regularity gives compact F_N contained in A_N with mass at
least 7/16. Outer regularity and compactness give a finite open
interval union U_N of the stated vanishing volume, with a strictly
positive distance from F_N to its complement. Intersecting the original
concentration event with no inner-box exit leaves at least 3/8.
Choosing delta after this F_N and its positive margin makes the uniform
path error smaller than both the receiving-set margin and the unit
box margin, except with probability 1/16. Hence the custom law has
the stated 5/16 lower bound with survival in the fixed larger box.

Only NOW is time freezing applied, at this fixed N and delta. TFR3's
stopped-path total variation coupling retains both exit value and exit
flag, including an exit-triggering proposal. Thus the killed terminal
event is transferred with error at most 1/16 by a sufficiently fine
finite time averaging. Pointwise convergence for every deterministic
initial state extends to the fixed initial mixture by bounded
convergence. The averaged original coefficients are autonomous on
each finite time piece, remain even and between lambda,Lambda, and
keep the same custom baseline a0 below the chosen cutoff.

The final probability is at least 1/4 on open sets of vanishing
spatial volume. The sequence of choices is N, then receiving-set
margin and delta_N, then the time-freezing index. No exchange of
limits or uniform approximation rate is used. An asserted terminal
bound uniform in all deterministic initial states would survive
averaging against the common initial density, so the mixture also
refutes that stronger assertion.

The complete candidate passes in its exact scope. Terminal
concentration can occur in shrinking physical-time layers; neither
the construction nor this review establishes a positive-duration
spacetime concentration event. UTA and the unrestricted target remain
unresolved.
