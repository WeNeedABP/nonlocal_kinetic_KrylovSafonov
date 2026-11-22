# Independent audit: stationary one-dimensional nonlocal kinetic Hölder theorem

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `notes/challenge_stationary_one_dimensional_nonlocal_holder.md`,
exact Git blob `944059f472d6a660d6e550d4764b6629761d7a34`.
Review mode: complete independent reconstruction by a separate agent,
including direct primary-source inspection. This is a written mathematical
audit, not formal verification.

**Verdict: NO_GAP_FOUND for the declared stationary d=1 solution class.**
The restriction to one spatial dimension and stationarity is essential.
The unrestricted time-dependent target has not been proved by this note.

## 1. External theorem and its precise interface

I independently opened the published primary text
<https://msp.org/apde/2016/9-3/apde-v9-n3-p08-s.pdf> and the readable primary
version <https://arxiv.org/html/1412.3790v1>. Section 2, assumptions A1--A4,
and Theorem 7.1 were inspected. That theorem covers the two stable parabolic
extremal inequalities with zero drift for every fixed positive order below2.
The candidate's pointwise comparability gives its annular upper and full-
annulus lower assumptions; evenness annihilates the odd annular moment.
Fixed-order normalization and structural constants are harmless.

Dividing the STATIONARY equation by v on a positive-velocity rectangle
really gives a parabolic equation in the variable x, with no extra drift.
For negative velocity, use -x as parabolic time and divide by |v|.
This supplies a structural open patch around the nonzero-velocity anchor.
For a time-dependent kinetic solution, the same division leaves the extra
time derivative. The candidate correctly declines that inference.

## 2. Original-row process and tube estimate

At a fixed epsilon, k_epsilon=lambda on small marks and equals k elsewhere.
It is represented by an additive stable baseline plus an accepted subset
of a finite Poisson proposal process. Source dependence may be merely Borel;
the finite interlacing construction needs no coefficient derivative or
continuity. Before defining the unrestricted process one may extend the
row by lambda outside the declared stopped source box; this has no effect
before its actual exit.

For the conditional maximal estimate, exclude marks larger than b/4 and
apply the second-moment martingale estimate to the smaller marks. Evenness
removes the annular compensator, and their quadratic rate is bounded by
C Lambda b^(2-sigma). This gives T4 uniformly in epsilon and at stopping
times, including stopping times in the independently marked filtration.

The finite receiving channel used for T5 is dominated by the original
jump density: while enabled, its possible mark displacement is strictly
less than 2 eta. Its total rate Q is constant while enabled. A block
starting within eta/4 of its centre stays within 3eta/8 of that centre
before a pre-jump excursion of size eta/8; it is therefore enabled.
The centre moves at most eta/8. Subtracting the probability of such an
excursion and of an earlier marked jump gives the claimed pre-jump floor.
After a receiving reset into the eta/8 terminal-centre interval, T4 gives
the required remaining increment bound. First-jump compensation on the
first half-block supplies at least Qa/8 success probability. Iteration
uses only these conditional original-law estimates.

No estimate under a law conditioned to suppress the marked channel is
used. Such conditioning would alter the compensator and would require a
different argument; the candidate avoids that error. Integrating velocity
on the successful tube gives T6 pathwise.

## 3. Fixed-scale oscillation reduction

The parabolic estimate can first be applied with the provisional source
bound at most1; choose epsilon_* below1 after fixing its patch radius.
Thus the later small-source choice does not enter circularly into the
construction of the tube probability p.

For the displayed centre path, its linear part integrates to v+1 and
its sine part integrates to x-v. Therefore its total integral is x+1,
and its actual kinetic endpoint is exactly (-1,1). For the stated small
rho, both the centre velocity and integrated position have fixed margins
inside |v|<2, |x|<3. The source tube and a containing stopped rectangle
therefore fit strictly inside Q4.

The original stationary equation has generator -v partial_x+L_k and drift
-h. Smooth Dynkin consequently gives the lower bound in T9 with the
displayed sign. All jump-exit receivers and spatial exit values remain
nonnegative. On the compact pre-exit region, the generator change below
epsilon is bounded by C epsilon^(2-sigma) sup|f_vv|. This tends to zero
at EACH fixed classical stage. Its constant need not be uniform in the
solution, because the resulting estimate is obtained after this limit.

Taking epsilon_*<=p/16 makes p/4-2epsilon_*>=p/8. Hence either u or1-u
has a uniform positive lower bound throughout Q_rho, giving the stated
fixed oscillation decrement.

## 4. Full tails and the scale induction

Clipping receiving values outside |v|=4 changes no source used in the
patch or tube proof. Their distance to those receivers is bounded below
by |v'|-2. The stable integral in T10 thus pays the entire modification,
including all distant receivers. Nonsmoothness of the clipped function
far from the source is irrelevant to its classical generator there.

The nesting calculation in T13 is valid. If physical velocity
(R_j/4)r is outside R_j and first fits an earlier radius R_l, then
R_l/R_j<=r/(4 eta_0). Its enclosing value interval has length
A R_l^b and contains the current interval of length A R_j^b.
Its distance from the smaller interval is at most the difference of
those lengths. If no earlier velocity radius contains the receiver, the
initial interval already covers every velocity in the relevant spatial
strip and gives the same bound. All current physical x values lie in
each earlier spatial strip, so no unproved spatial-tail bound is used.

The tail integrand in T11 tends to zero as b decreases to zero and is
dominated by an integrable power for b<sigma/2. These exponent choices
are made after the patch/tube constants. The kinetic rescaling multiplies
the original source by (R_j/4)^sigma/(A R_j^b), which is uniformly small
because b<sigma and A is chosen structurally. The rescaled output Q_rho
is exactly the next original box of radius R_j rho/4=R_(j+1).
Nested intervals of the requested next length exist since that length
is at least the newly obtained oscillation and at most the preceding
length. This proves the complete induction, not merely a one-scale bound.

## 5. Uniform treatment of the zero-velocity line

For two phases separated by r=|v-w|+|x-y|^(1/(1+sigma)), if the larger
velocity magnitude is at most C0 r, a common zero-centred velocity box
of radius Cr contains both. The preceding estimate directly applies.

Otherwise the two velocities have the same sign and magnitude comparable
to V. Scaling by V in velocity and V^(1+sigma) in x converts their source
neighborhood to a fixed nonzero-velocity parabolic rectangle. The local
zero-velocity oscillation bound, after subtraction of an interval endpoint,
normalizes the function by A V^b. The normalized exterior growth
C(1+|v'|^b) has finite stable tail because b<sigma, so it can be clipped
outside a fixed enlarged ball at structural source cost. The normalized
original source is bounded by the same structural quantities.

The parabolic theorem therefore gives a positive normalized Hölder
exponent theta. One may take theta to be a Euclidean exponent after
reducing the theorem's intrinsic exponent if necessary. The normalized
coordinate differences are at most C r/V, and b can be decreased to
theta without harming any earlier choice. This gives
A V^b(r/V)^theta<=A r^b. Velocities bounded away from zero are handled
directly on fixed parabolic rectangles. Finally the stated conversion
to Euclidean exponent b/(1+sigma) is valid for separations at most1.

## 6. Bounded exterior data and a.e. sources

The velocity cutoff in Section7 is supported strictly inside the original
classical velocity region. Its modified exterior values are continuous in
the local source variables. On |v|<=5/8, all changed receivers stay a
fixed positive distance away, so the equation changes by at most a
structural multiple of ||u||_infinity. The smaller region still contains
the target half-rectangle with a fixed margin; the initial scales and
direct parabolic rectangles above can be reduced structurally to fit.

The extremal collision expressions of the cutoff function are continuous
on compact source subsets: local classical second derivatives dominate
small marks and bounded compact receiving support controls the rest.
The material derivative is continuous too. Thus a.e. extremal inequalities
extend pointwise. The stated interpolation of the maximizing/minimizing
even rows realizes those inequalities with a Borel comparable row and
a uniformly bounded source. This changes no previously used source law,
because the restricted proof starts its process construction only after
that selector has been fixed. Fubini gives the required stationary
extremal inequalities even when the original row depended on time.

## 7. Conclusion and limits of the verdict

The candidate proves a structural Euclidean interior Hölder estimate for
stationary d=1 classical solutions with arbitrary measurable increment-
even stable-comparable rows. No small contrast, receiver symmetry,
factorization or source continuity has been inserted. Its classical,
tail, exponent and source conventions are accounted for above.

This audit does not establish any reduction of the unrestricted problem
to stationary profiles, any time-dependent nonzero-velocity patch, or
any higher-dimensional replacement of x as a scalar parabolic time.
Those remain separate mathematical obligations. Later edits require a
version-matched review; the present verdict applies to the exact hash
listed at the start.
