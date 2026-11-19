# Independent audit of the logarithmic folded stop and original-law current

Date: 18 November 2026 UTC. Auditor: `/root/alternative`.
Candidate: SFC31 v2,
`notes/root_stopped_fold_original_law_brier_current.md`,
blob `fd11b574902e2ad5e14f024ed8f0aa09d5845363`.
I first reconstructed v1 (`24bd3f7d59611b6ee95cb570e597268a128a5a6a`)
and then checked the complete v1--v2 diff; the only mathematical prose
change is the clipping clarification discussed in Section 5 below.

**Verdict: NO_GAP_FOUND in the stated stopped-law reduction, fine-face
theorem, exact original-law current, and bounded calibration estimates.**
The sign premise SFC20 remains unproved. This audit does not promote
that premise to a theorem or establish the unrestricted target.

## 1. Inputs checked and scope

I read the complete candidate and the complete NDT31 and NPT31 sources
at blobs `d1c353c52cdd3d31b3d178b70bc654b97038c5ce` and
`63dad1856cec0e5bc8ef8281d73c9754c26355cf`.
The CPB/DBC stopped nonnegative barrier, exact TKH observer, and PBS
paired Brier formula were previously read at the precise frozen
versions listed in SFC31. Their established interfaces are retained.
The key point of this audit is the new use of the original barrier
itself, rather than a changed probability, to remove the error-band
and fine-scale obstruction.

## 2. The stopping estimate is on the actual receiving event

The globally nonnegative, source-absorbed F is a supermartingale after
freezing at its literal true-box receiver. Hence for its first passage
above alpha L, optional sampling and Fatou give

\[
 \alpha L\,P(\zeta_L\le H)
 \le E F_{H\wedge\zeta_L}\le E F_0
 \le C_H\alpha+o_j(1).
\]

No bound on the overshoot is required, and the receiving value is not
replaced in the process by alpha L. The first-passage event at time
zero is included. NDT's original bounded-label maximal estimate
separately gives the O(alpha) branch-exit probability. Counting the
first of box, cap, and branch exits once proves SFC6 in the prescribed
fixed-alpha, fixed-L classical limit.

The branch stop is necessary: the fold can be small before and after
a jump between the two colors. Its inclusion makes the following
one-sided raw bounds valid at every live source:

\[
 W\le\alpha L\quad(I=0),\qquad
 W\ge1-\alpha L\quad(I=1).
\]

Negative color-zero overshoots and positive color-one overshoots do
not hurt these inequalities. Clipping then gives the deterministic
live fidelity bound |clip W-I|<=alpha L. No two-sided raw band has
been inferred from the cap.

## 3. The separation and arbitrary polynomial floor are consistent

For opposite live sources the exact sharp normalization gives

\[
 d^\alpha\ge
 \frac{1-2\alpha L-2\delta_j}{1+C_s\alpha}.
\]

After the classical passage, alpha L<=1/8 implies
`log(1-2 alpha L)>=-4 alpha L`; thus the separation is at least
exp(-4L-C_s). A factor one half is available at sufficiently large
finite j, with alpha and L fixed.

The future-chart central-noise calculation is also direct. If both
standardized noises have norm at most R, equality of outputs implies

\[
 |\Delta v|\le C r^{1/\sigma}R,\qquad
 |\Delta x|\le C r^{1+1/\sigma}R.
\]

For R>=1 the inherited kinetic distance is therefore bounded by
`C r^(1/sigma) R`. Disjoint central supports have zero Brier risk;
adding back the two tails costs at most their total mass because both
Brier partial derivatives lie in [0,1].

With SFC15, separation is a fixed constant times alpha^(K_*/4),
whereas the central-output diameter is a fixed constant times
alpha^(K_*/2). Their ratio tends to zero for every fixed K_*>0.
The observer error is consequently
`C exp(-c alpha^(-K_*/2))`, while actual stopping mass is only
`O(1/log(1/alpha))+O(alpha)`. The fine error beats every fixed power
of r_f. This does not turn the stopping mass into a payment for an
arbitrary singular age weight; the candidate explicitly retains that
limitation.

At the coarse face, compact original entrance, positive color masses,
and the positive observer density give a fixed overlap. Removing the
initially stopped mass costs at most SFC6 and preserves that overlap.

## 4. Original-law current and finite receiving secants

The populations now use the original common even row q and no carried
h. The exact future-chart observer removes precisely its tempered
reference row m_r. Thus each observed A_i is at least
ell=lambda/2-a. Translation and even-mark pairing turn the integrated
first term of SFC18 into a quantity at least ell D_r; no quarter of
this square has already been spent.

The physical live-population equation includes the whole pre-removal
jump generator and then subtracts the real receiving measure at the
first stop. The Brier chain rule gives

\[
 dE=J_q\,dt-d\mathcal R_{\rm rec},\qquad
 0\le d\mathcal R_{\rm rec}\le dD_{\rm rec}.
\]

At an atom, this uses the finite monotone Brier secant, not a tangent
evaluated at a fictitious sender or threshold. At continuous receiving
times the derivative has the same bound. Finite mark annuli and a
positive age floor justify the algebra first; the stated relative
kernel derivative bounds justify the paired full-mark limit.

The law has not been changed, so there is neither a Girsanov
first-difference correction nor an entropy-clock receiver. Conversely,
the unweighted Brier current has no separate h-compensator reserve.
All horizons use the same real stop, which is needed when integrating
over T. The sign in SFC20 is still a genuine additional obligation:
the established faces and receiver bound would force a negative
order-one integrated current if no contradiction were available.

## 5. Clipped calibration and its precise interpretation

Replace the immutable bit by f=clip W only in the calibrated covariance.
The remainder is bounded by the source expectation of |I-f| times the
even second difference of the posterior. TKH gives the latter mark
integral at most C/r. The live band therefore proves SFC21.

Under the original even row, the complete convolved-population time
variation is at most C log(T/r_f)+D_rec: the physical transport cancels
in the future chart before norms are taken. The BV quotient estimate
from NPT then pays the moving-posterior calibration by alpha L times
this variation, giving O(alpha log(1/alpha)^2). Genuine finite exit
secants remain covered by their own actual receiving mass.

Version 2 explicitly addresses one interpretive caution for a later
product identity. The formula for the
material derivative of a clipping is initially a distributional
Lebesgue-a.e. formula. It should be passed to the actual source law by
the inherited smooth-clipping/Tanaka argument and its paid CPB convex
remainders, not by an unsupported claim that the occupation charges no
nondifferentiability levels. That justified passage is already
available in the stated input and is now expressly required in SFC.
The stopped-law, fine-face, current,
and calibration conclusions above do not require discarding any such
remainder or asserting absolute continuity of the occupation.

The new reduction therefore removes two real technical costs while
leaving the signed coefficient-covariance comparison exactly open.
