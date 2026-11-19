# Independent audit: uniform ball reachability and the separate-own-row gate

Date: 19 November 2026 UTC. Reviewer: `/root/kinetic_mollification`.

CANDIDATE_VERSION: `../notes/challenge_uniform_ball_reachability_and_own_row_gate.md`,
Git blob `e055746f969d4bbf6971a9d7bc8e8f20b76b6935`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: read the complete candidate and
independently reconstructed its two-jump probability, conditional small
martingale, physical/forecast coordinate comparison, and fixed-parameter
source gate. The current static source v2 `a58053936244ec28ab656f8e226518220c6d3d8b`
is my own frozen candidate; its independent audits were read. The complete
same-row source companion `1a8d2f565af07108adc231acdea6e15f523a0f61` and
matching audit `e7e33c614041335970267ab7a6c159581aebb565`, and the complete
sublinear source `95bb324da3eef74d28c36e868023ae8310b75be7`, were read.
The historical support results are credited by the candidate; this audit
checks its self-contained finite-proposal two-jump proof rather than
importing a stronger arbitrary-law support statement from those sources.

SCOPE_CHECKED_AND_NOT_CHECKED: R1--R16 for the actual nonanticipating
finite-proposal laws explicitly assumed in R1. The final strict
parameter inequality is conditional. No Borel-set overlap, common
component between different rows, or quantitative target closure is
inferred.

VERDICT: **NO_GAP_FOUND in this scope.** Mathematical review, not formal
verification.

## 1. Conditioning on the large upper configuration is legal here

The R1 construction is an actual measurable nonanticipating functional
of the independent deterministic lower process and finite proposal
process. They can be placed on one upper-u marked Poisson measure,
with acceptance `xi<=q(t,Z_(t-),w)`. Splitting that DRIVING measure
at r0 gives independent small and large drivers. Once the complete
large configuration is fixed, the small driver keeps its Poisson law;
the actual accepted small coefficient still depends predictably on
its own small-noise past and the fixed large configuration. Revealing
future large proposals does not reveal future small noise.

The conditional compensated small integral is therefore a martingale.
At every bounded symmetric annulus its drift is zero by evenness of q.
Its bracket is at most the integral of `u|w|^2` on the small ball,
which gives exactly R4. No assertion that the residual PATH is
independent of the large marks is made. Only the independent drivers
and the predictable bracket are used.

This argument uses R1's specified strong finite-proposal realization.
It is not silently generalized to an arbitrary externally selected
martingale-problem solution lacking that realization.

## 2. Ideal endpoint geometry and probability powers

The inverse linear equations in R5 give the displayed central marks.
The numerator of w1 lies between 3R and 5R, using
`|x0|+|v0|<=R` and `s2<=3T/4<=1`. The two time windows keep
`s2-s1` between T/3 and T/2. Thus both central marks have size
comparable to R/T. An endpoint perturbation of size delta changes
each mark by at most C delta/T, and delta<=R/8 permits the stated
fixed margins after choosing the harmless ball constants.

The endpoint map has determinant `(s2-s1)^d`. Its preimage volume
is consequently `c delta^(2d)T^(-d)`. Two time integrations contribute
T^2, and the two stable densities on the chosen mark region contribute
`R^(-2d-2sigma)T^(2d+2sigma)`. Their product gives the precise power
`T^(d+2sigma+2)` in R3. The two accepted mark levels contribute ell^2.
The probability of no other large upper proposals is the complete
Poisson factor `exp[-C u T r0^(-sigma)]`. There is no factorial
ambiguity because the two windows are disjoint and ordered.

Conditional Doob, applied to the same large configuration, makes the
small-martingale good event have probability at least one half. Its
velocity error is delta/8 and its position error is at most T delta/8.
Together with the ideal endpoint margins these place the actual
endpoint in the claimed Euclidean phase ball. The positive factor
MULTIPLIES the rare large event; no unconditional error was subtracted.

## 3. The fixed-radius low-set exclusion is in original coordinates

A penalty bound h under
`H=Q diag(I,(1+T^2)I)` gives
`|v-v*|<=sqrt(h/[Q(1+T^2)])` and
`|x-x*|<=sqrt(h/Q)+T sqrt(h/[Q(1+T^2)])`.
Hence both original coordinate differences are at most C sqrt(h/Q).
This remains true although the envelope is written in the moving
forecast chart. Two physical centres in the same delta ball therefore
have contacts separated by at most `2delta+C sqrt(h/Q)` in Euclidean
phase norm. The saved kinetic gauge is bounded by its stated
`1/(1+sigma)` power when this number is small.

The Q and delta choices in R13 make that gauge at most exp(-L).
The exact native cross comparison R10, the strict gamma margin and
the prescribed classical/native order then rule out two heights below
h in that same ball. The argument uses the guarded original receiving
fields; their common bounded guard increases the sum and contributes
only its declared Lipschitz difference. No equation at a receiver is
required.

## 4. Separate own laws and parameter order

The two own rows may differ, but each has the same stable bounds and
its own explicit finite-proposal realization. R3 therefore applies to
each with the SAME target ball and the SAME probability lower bound,
independently of its selector precision. R14 says one entire ball has
no low point for one of the two own envelopes. For that index the
terminal capped field is at least h on the entire ball, because
M>h. This proves R15 without a colour-flip argument, a common measure,
or a factor two.

The source B(e) tends to ST as e decreases with all geometric parameters
fixed. Reachability is uniform in e, although the proposal count used
to construct each positive-e law need not be uniformly bounded. Thus
a STRICT R16 allows e to be fixed sufficiently small before choosing
the final classical approximation; no limiting arbitrary-row law is
needed. All phase/receiving contact compacts fit inside the classical
region at that later index. The target ball may lie outside those
compacts because the globally guarded source handles the plateau
there; no source-domain exit is hidden.

Finally the candidate correctly retains the small-time mismatch
between the certified T power in reachability and the linear true
source. Enlarging h simultaneously changes L and the permitted ball
radius. Removing the proposal factor does not by itself resolve that
remaining numerical comparison.

ISSUES: no material issue found. The new use of envelope neighbourhood
separation is legitimate and strictly weaker than the unavailable
arbitrary-Borel overlap inference.
