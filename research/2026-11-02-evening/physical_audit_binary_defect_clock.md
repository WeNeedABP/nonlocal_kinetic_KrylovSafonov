# Independent audit of the actual binary-defect clock

Date: 2 November 2026. Reviewer: `/root/physical_response`.
CANDIDATE_VERSION: `covariance_binary_defect_clock_representation.md`, BQC1--7,
Git blob `524284a912dfcebb358b3c0db9a0af5ae3272e8f`.
REVIEW_MODE_AND_ACTUAL_PROVENANCE: full separate-worker reconstruction of the
reverse filtration, physical-right clock, weighted bracket convention, and
source continuation. The reviewer is the author of the underlying BEM note;
this audit independently checks the new BQC construction.
VERDICT: NO_GAP_FOUND in the explicit auxiliary scope.

## Filtration and endpoint reconstruction

For a cadlag phase path, its strictly future segment determines its value at
the current time by right continuity. Therefore the raw future sigma-field
is the join of strictly later future sigma-fields. The corresponding
conditional expectations converge in L2 from the physical right, proving
the stated right continuity of `H(t)` and preserving each deterministic
state-posterior value.

The bounded reverse martingale has regulated paths by the upcrossing
inequality. Its physical-right version is forward adapted because the
forward filtration is explicitly right-continuous. No forward
semimartingale property is needed or asserted.

After reversal, the raw filtration is left-continuous. Taking its right hull
has left limit equal to the raw filtration: for `s<r` the right hull at s is
contained in the raw filtration at r, and the raw left join is already the
raw filtration at r. Thus the reverse martingale has value `Bbar_(T-r)-` and
left value `B_(T-r)` at deterministic r. At reverse zero the extra jump from
the ACTUAL `B_T` to `Bbar_(T-)` is necessary. Its conditional mean is zero
given `G_T`, so the extension is a genuine bounded martingale.

## Clock and physical postphase convention

For `Q_t=[Y]_T-[Y]_((T-t)-)`, the forward jump is the square of the full
physical posterior jump, including the terminal information jump. The
absence of a reverse jump at T gives `Q_0=0`; no initial defect atom remains.
The prefix-partition proof of adaptation is valid at every continuity point
of `H`, and forward right continuity of the filtration extends it to all
other times. The actual terminal jump is then added explicitly.

BEM's uniform L2 bound of deterministic realized bracket sums gives both
`E Q_T=L` and `E Q_T^2<=10L` after convergence. It also supplies the uniform
integrability needed for the weighted-measure limit.

The phase test `phi(T-r,Z_(T-r))` is left-continuous in reverse time, with
right limits, and is reverse adapted. It is thus predictable. A reverse
left partition sample converges at each posterior jump to the PHYSICAL
POSTphase test, even when that jump and a velocity jump are simultaneous.
The reverse initial jump uses `phi(T,Z_T)`, already measurable before that
jump. These facts give the weighted realized-bracket limit in BQC4.1 and
identify BEM's unique measure as `E delta_(t,Z_t) dQ_t`. They do not select
an arbitrary Borel value of `b` at a source birth.

## Conditional risk identity

The reverse square-martingale identity from `(T-t)-` to T has initial
sigma-field `G_t`, initial value `B_t`, final value `B_0`, and bracket
increment `Q_t`. Hence

    E[(B_0-B_t)^2 | G_t]=E[Q_t | G_t].

The initial projection error `I-B_0` is orthogonal to the full `G_0`.
Expanding its sum with `B_0-B_t` conditionally on `G_t` yields precisely
the risk formula in BQC5, including the nonzero initial-risk term. In
particular the inequality `E[Q_t|Z_t]<=b_t(1-b_t)<=1/4` has the correct
direction. It is a bound for POSTbirth occupation, not domination of the
birth measure by ordinary time occupation.

## Legal born-path source

For a fixed level u, the capped hitting time of the increasing adapted
cadlag Q is a stopping time. The reached flag is measurable there, including
when the cap at T is unreached. Stieltjes inverse-level integration assigns
the full level interval of a clock jump to its actual postphase.

Sampling one independent exponential level produces one actual stopping
rule. Multiplication by `exp(E)` cancels the sampling density exactly,
and the reached indicator leaves expected weight `E Q_T=L`. The weight is
known at that stopping time and is integrable. EPM can therefore be applied
first with bounded truncations and then by monotone/dominated convergence.
The D-weighted birth law is absolutely continuous with respect to the
unweighted birth law of this SAME rule, so its conditional future kernel
is already defined everywhere needed for the source formula.

The resulting risk Duhamel formula follows directly by testing the actual
clock with `1_(s<=t) f(Z_t)`. It is not based on uniqueness of an unspecified
Borel inhomogeneous equation. True terminal atoms and born values at `s=t`
are retained.

## Scope not upgraded

This gives a canonical actual clock and legal actual continuation for the
binary information defect. It does not prove any positive lower bound on
that defect, identify all clock jumps with velocity jumps, or supply an
ordinary-time source density. The common-law/EPM hypotheses and the forward
right-continuous filtration qualification remain essential.

