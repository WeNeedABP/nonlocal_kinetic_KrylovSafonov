# Audit of balanced reference and residual clocks

Date: 22 November 2026. Auditor: `/root/contact_envelope`.
Identifier: **BPC35-contact-audit**.
Verdict: **NO_GAP_FOUND in the declared finite-stage scope**.

Reviewed in full `../notes/challenge_balanced_poisson_reference_and_residual_clocks.md`,
exact blob **038b9f7952ebe8b1b53e1b37a46bd066b410c758**. The auditor
authored HSC/PFC, independently audited RNA/PRR/SBV, and discussed the
matched-clock implementation before this written reconstruction. Those
antecedents are disclosed; the exact current source and its new terminal
cycle accounting were checked independently.

## 1. Strict reserve and action choice

With `K=(Y+L_c)F` and `R=eta0 P-MN`, direct expansion gives

    K+R=YF+(c+eta0)P-(c+M)N.

The two strict inequalities in B2 therefore leave at least eta times
BOTH P and N relative to the original source. The finite action error
is one-sided and adds e. This proves B4. The upper widening of M is
essential; the earlier equality M=Lambda-c would not pay N in this way.

The selected residual row is fixed at the physical birth, before both
the physical noise and the fresh exponential length. It is held through
the later auxiliary piece. The proof compares both pieces to this same
birth value; it does not silently minimize again at the physical endpoint.

## 2. Actual duration and splitting estimate

Each completed physical piece of length Delta has a residual piece of
that same length. The only possibly shortened residual piece is the
terminal one. A final clipped physical piece has no subsequent residual
piece. Hence `U_aux<=t_terminal` and `U_total<=2T` hold pathwise, including
all true exit marks. There are finitely many physical observations before
T, so the finite concatenation exists without a negative-drift stopping
argument or an assumed rough-coefficient martingale problem.

Conditional on a live birth and its fresh length s, the two held rows
give the common upper stable maximal estimate over duration at most 2s.
The source functions and their birth values are compared only while the
actual phase is live. Calendar and position displacement is at most
`(1+V0)s`; a virtual continuation after an exit is used solely for a
velocity-displacement probability.

For s<=a, the bad-displacement contribution is bounded by a constant
times `B_stage s^2 r^(-sigma)`. The fresh exponential second moment is
2h^2. For s>a, its bounded source integral is bounded by
`C B_stage s`, whose expectation is
`C B_stage(a+h)exp(-a/h)`. Multiplying by at most `1+T/h` expected
live births reconstructs the two error terms in B8, including the
necessary `(1+a/h)` factor. The good contribution uses the actual
duration at most 2T. The same reasoning applies to |YF|, W, K and the
held finite residual action. Thus first choosing r,a, then decreasing h,
is a valid fixed-stage procedure; no native error is divided by h.

## 3. Largest gap and the single unfinished cycle

For all Poisson gap beginnings before T, the next full gap is independent
of the past. Counting a gap larger than r therefore gives
`P(L_h>r)<=min(1,(1+T/h)exp(-r/h))`. Integrating this tail gives exactly
`E L_h<=h[1+log(1+T/h)]`. This includes the full gap straddling T.

There is at most one unfinished cycle. If it ends during its physical
piece, comparison with the two complete birth generators misses at
most two terms, each bounded by `B_stage Delta`. If it ends during
the residual piece, only one such term is missing. Its scheduled Delta
is bounded by L_h. All completed scheduled physical gaps plus that
last full gap have sum at most T+L_h. These facts give B10--B11 with a
vanishing, single terminal-cycle source debit.

The actual receiving F remains on the left side of B11. Only bounded
legal-source generator values at the preceding birth price the missing
cycle duration. No terminal height is replaced by a bounded value.
Dynkin is legitimate because the total time is deterministically bounded,
the live derivatives and complete first tail moments are bounded at the
fixed stage, and all receiving values have the declared sub-sigma growth.
The nonnegative terminal/bounded-survivor passage needs no F-squared
uniform integrability.

## 4. Full curvature and absolute material action

Combining the signed identity B11 with the upper bound on S_j gives
B12 with the correct sign of the nonnegative birth curvature. The actual
integral of W is at most twice `sum Delta_j W_j` plus the vanishing
splitting error; incomplete pieces only reduce a nonnegative time integral.
This yields B13 with coefficient eta/2 and source budget H0+CT+epsilon.
The finite library error and all mesh errors can be made this small in
the declared order.

The bound `(S_j)_+<=C+e` and the same signed identity also pay the
negative part in B14. At each birth

    |YF|<=|S_j|+|L_cF|+|L_(a_I)F|
         <=(S_j)_-+C+e+(c+M)W_j.

Applying B8 to |YF| on BOTH actual pieces gives B16. In particular the
absolute material action at a paused source is paid as a function on
that actual occupation; the proof does not pretend that the paused
process has material drift. The same estimates pay the absolute
generator of the mode that really is running.

## 5. Original exponential resources, low order variant and common law

The exponential chain rule has the nonnegative full receiving bracket
in B17. Integrating it and using the already paid absolute actual height
drift gives B18. The initial deficit is at most a H0. The factor 4
comparison with squared feature increments, the actual lower row bound,
and the paired expansion then give all terms in B19, with no deletion
of small marks or actual terminal receivers.

For sigma<1, SBV's uncompensated first-increment library has the same
strict reserve algebra. Its truncated-total-jump maximal estimate gives
the same B7. Every later clock and splitting step remains unchanged.
Compensation of the full absolute jump sum plus the material action
gives the stated variation and strong maximal-height first moments.
This does not extend the asymmetric first-increment convention to
sigma>=1.

The complementary-height/common-policy passage has the usual honest
old-own-height exit rule. A change in the minimizing index cannot occur
inside the live own guard. The stored row and elapsed interval are
ordinary current control records, and the policy never reads the next
physical clock length. Thus PFC's physical observations and forecasts
apply literally to this law; TAR/OLC use its own full terminal-height
budget. There is no transfer from a different occupation.

## 6. Scope

The substantive implementation gain is a PATHWISE operational clock at
most 2T, full original source budget H0+CT up to controlled errors, and
the full native operational resources with exact constant-reference
physical intervals. The widened-Pucci reserve itself is correctly
credited to the archive. The note does not deduce a uniform density,
phase overlap, graph-return premise or forecast porosity from these
resources. That remaining communication question is not resolved by
this audit.
