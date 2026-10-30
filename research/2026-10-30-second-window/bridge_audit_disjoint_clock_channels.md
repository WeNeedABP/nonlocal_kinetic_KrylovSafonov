# Audit of disjoint actual birth and probe channels

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Audited file: `clock_disjoint_birth_probe_channels.md`, Git blob
`0232fe7c171b01ec675076e2812631088fec4909`.
Verdict: **NO GAP FOUND in its clock-cutoff, transverse-source, exact Palm,
and optional birth-interpolation scope**, conditional on the stated
singular-carrier hypothesis. It does not prove the remaining signed
spatial-current or terminal-trace bound.

## 1. Clock cutoff and moment reduction

The removed q band has finite deterministic intensity. The process
`exp(t lambda_big)1_(no removed atom through t)` is a bounded likelihood
martingale on the fixed horizon, conditionally on the initial sigma
field, by SLC's Poisson independent-band property. Under its changed
law the remaining marked compensator keeps the same endpoint kernel.
This also follows by the finite-band product/Girsanov identity with
zero acceptance on the removed band. The new law is absolutely
continuous, as claimed, and need not be equivalent. Initial tag masses
are unchanged, so an exact immutable path label remains nontrivial.

Because the cutoff is in q, it preserves Q comparable to q and the
bounded positive Gaussian endpoint tilt at every retained atom. Its
physical jump kernel is an even subkernel of the original one. The
second-moment rate is bounded by `C integral_0^qmax q nu(dq)` and the
symmetric drift is zero. After the stated bounded initial restriction,
velocity is a true square-integrable martingale.

The exponential increment bound uses evenness before integrating small
marks. The cumulant is bounded by a constant times
`|eta|² q exp(C |eta|² qmax)`, whose q integral is finite. The stopped
exponential formula and Fatou give the claimed conditional upper bound;
using 2 eta supplies uniform integrability if needed. Convexity then
makes the exponential of each scalar velocity martingale a positive
submartingale. Doob's L2 inequality and finitely many sign vectors give
all the stated maximal exponential moments. The transport identity
passes these bounds to position on a fixed horizon. No physical-increment
cutoff or lost Gaussian lower tilt has been inserted.

## 2. Actual sources, normalized full rank, and escape

Independent flags preserve the marked compensator. A and B are disjoint
even if their q bands overlap. At an A atom, the product rule for
`(2-W)phi(X,V)` has its source at the receiving state, with weight W_-/2;
this gives DBP7 exactly. Its base measure is equivalent to the old base
occupation because W is strictly positive on the finite horizon. Its
mass is at most one by telescoping the birth weights. Conditional rows
for the old and recent populations need not be identical, and the note
does not assert that they are.

The compact positive A band puts Q in one fixed positive compact
interval. Its Gaussian comparison gives a positive uniform endpoint
density on the chosen bounded increment ball, and a finite upper
bound everywhere. The acceptance set contains the radius R_0/8 ball
centered at (R_0/2)n, because delta<R_0/4. For bounded incoming velocity,
the weighted affine moment matrix over this ball has a positive
uniform minimum over unit affine coefficients and bounded centers.
Dividing by an acceptance probability at most one preserves this
lower bound, as do the actual history and q mixtures. This verifies
the normalized full-rank source claim.

The receiving velocity gap is a source-a.e. assertion obtained by
compensating the old occupation hyperplane constraint. The fixed
transverse gap, bounded receiving velocity and continuity of n,b on
the compact carrier give a fixed short-age good event on which the
weighted future cannot occupy that carrier. The stable upper bound
makes its bad probability O(age), conditionally on the receiving
history. Domination `h n_h<=mu` permits use of the old occupation-a.e.
hyperplane statement on these weighted future histories. Integrating
against the exponential age density gives DBP15, with the long-age
exponential tail. No claim at every hitting time is used.

## 3. Probe Palm identities and a first-current extension

At a B probe neither the whole weight nor the recent weight has a birth
jump. Their values through its open filled interval are precisely their
predictable prevalues; physical discount also stays fixed because
physical time does not advance there. For a base test f(t,X_t,I), X is
continuous and I is initially measurable, so the integrand is predictable.
The marked compensation formula therefore gives DBP17 with the exact
constant `c_B=pi_B integral_(I_B)q nu(dq)`. No independence of preweights
from their previous history is required. The same argument retains the
cap and carrier escape after restriction to B operational intervals.

For completeness, the source's added first-current identity DBP20 is also
valid for bounded Borel base tests. In each frozen bridge,

    E[M_l | permitted incoming history,q]=V_pre,

because its normalized dilation is a centered martingale. Hence, for
either predictable preweight A in DBP16,

    E sum_(B probes) integral_0^q A_r M_l f(r,X_r,I) dl
           =c_B E integral_0^T A_t V_t f(t,X_t,I)dt.     (DBPA1)

On the fixed B band, the conditional first absolute moment is at most
`|V_pre|+C sqrt(q)`. The clock-cutoff moments and the cap pay integrability
at every fixed h. Signed-integrable extensions follow by truncation.
This identity integrates over the full bridge velocity. It does not
identify an observation-weighted local current, and physical V cannot
be substituted for M inside a nonlinear phase test.

## 4. Birth interpolation and remaining edges

The optional interpolation conditions on a BASE A atom before endpoint
acceptance, as required by corrected EWB. Its new recent weight is the
actual progressive endpoint projection, between zero and one, multiplied
by W_pre/(2h). The added whole weight is W_pre/2. The cap persists because
the old recent weight is at most (1-W_pre)/h and the added one is at most
W_pre/(2h). Both incoming and receiving endpoint masses are retained.

The EWB covariance-invariant perspective energy scales linearly with
W_pre/(2h), giving DBP19 and then the finite-base-channel bound
`lambda_A T/(e h)`. Its b=1 whole-population counterpart has zero added
current, though its ordinary diffusion remains. The nontransverse left
source cannot be substituted for the transverse right receiver. The
physical death term still acts through d tau on the clock range.

Disjoint flags remove the explicit same-atom birth/probe contribution;
they do not remove the spatial trace at a terminal probe's left edge.
The raw current energy also need not retain its O(1/h) size after a
relative-power factor is inserted. The note correctly states both
remaining obligations.
