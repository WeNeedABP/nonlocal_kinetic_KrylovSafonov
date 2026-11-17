# Threshold averaging and continuous gray exits — unfinished preservation checkpoint

**Status: WORKING / UNPROVED. No theorem or target resolution is claimed.**

This checkpoint records reasoning already in progress when the fixed research
window expired. It was written for preservation only at the observed clock
2026-11-17 18:38:43 UTC or shortly afterward. The run began at 08:04:46 UTC and
had the fixed deadline 18:04:46 UTC. The parent reported a clock discontinuity
between its observations at 15:21:28 and 18:30:54 UTC; that interval must not be
reported as measured active execution. No new mathematical investigation was
undertaken in writing this checkpoint.

## 1. Exact continuation point and law provenance

The unrestricted original target remains unresolved. The immediate remaining
gate is the small-jump/continuous receiving debit in SGC27 v2:

- `audit_pressure_gaussian_joint_cutoff_clock_and_small_gray_gate.md`, blob
  `c7d805706ca3e8d5ef6f011b11ea43845c3a13bf`.
- Its independent audit is
  `../audits/joint_current_audit_gaussian_joint_cutoff_small_gray_gate.md`, blob
  `ef29976b6fa6469beb5770bddde8d2b2cb05a188`.

SGC retains an actual original increment-even row and a finite Gaussian clock
for every structural tuple, but its positive-power receiving-debit premise
SGC10 is unproved. Large killed-jump receiving gain cancels the corresponding
sink exactly, leaving a risk-proportional sender clock; true small gray
overshoots and nonjump removals remain.

For threshold averaging use the **actual CPB folded law**, whose row lies in
`[lambda/2, Lambda+lambda/2]` and whose own transport/fold occupation is paid:

`research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
v2 blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`.

Its matching audit is
`research/2026-11-09-signed-current/audits/receiving_trace_audit_classical_prelimit_bridge.md`,
blob `790be0c49ec3f659b2bcf76c9f001b2d94eb2b86`.

Do **not** transplant CPB's separate absolute transport/fold budget to the
different GEC selector with the original bounds `[lambda,Lambda]`. GEC supplies
its stated approximate martingale/Tanaka estimates, not that separate budget.
The wider CPB bounds are permitted here because SGC needs a finite clock rather
than GEC's special exponent less than one.

## 2. Intended threshold construction

Keep one full CPB path, up to its original box/horizon stop, independent of a
declared auxiliary threshold `a` uniformly distributed on `[delta,2 delta]`.
For immutable color `i`, put `h_0=W_j` and `h_1=1-W_j`, and stop at the first
time `h_i >= a`. This is a tag-dependent stopping rule on the same physical law.
Use first own-error hitting, not an unexamined replacement by first hitting of
`min(W_j,1-W_j)`: the latter can skip the gray band and is not monotone in the
same way. Initial wrong/high values, direct good-component flips, original box
exits, and terminal faces must be recorded separately.

Let `M_t=sup_{s<=t} h_i(s)`. The intended level-disintegration identities are:

\[
 \int_\delta^{2\delta} F_a(\tau_a,Z_{\tau_a},i)
 1_{\{\text{continuous first passage}\}}\,da
 =\int 1_{\{\delta<M_t<2\delta\}}
 F_{M_t}(t,Z_t,i)\,dM_t^c,
\]

and the jump counterpart is a sum over actual jumps of

\[
 \int_{M_{t-}\vee\delta}^{h_i(t)\wedge2\delta}
 F_a(t,Z_t,i)\,da
\]

when the upper endpoint exceeds the lower. Initial levels, unattained
pre-jump suprema, endpoint conventions, box stops, and exceptional levels need
a precise measure-theoretic statement before either display is used as a lemma.
The receiving weight `F_a` is the actual posterior square for that threshold
branch, including atom secants. It cannot be replaced by a posterior of an
averaged prior. The normalized branch average has the factor `1/delta`.

Jump level averaging gives a **first difference**, schematically
`min(delta, |Delta W_j|)`. The record-selection event destroys the elementary
odd cancellation. No bound of this object by CPB's second-difference fold
quantity has been proved. This is a separate and still essential small-jump
obligation even if the continuous part below is established.

## 3. Proposed continuous-part route, not yet proved or audited

For `sigma<1`, the original even stable-type velocity has finite variation on
compact time intervals; fixed-j smooth composition suggests directly that the
continuous record increase is bounded by `|T W_j| dt`. This was not frozen as a
standalone audited lemma before the window ended.

For `sigma>=1`, the intended route has two substantial missing lemmas.

### A. Excluding continuous first hits at regular velocity levels

Near a level `a` where `|grad_v W_j|>0`, write the inside distance
`d=a-h_i>0`. The candidate barrier is the exterior-zero negative power
`d^(-p) 1_{d>0}`, with a local chart cutoff and small `0<p<1`.

The proposed flat calculation is that the extremal even-row operator on
`s_+^(-p)` at `s=1` has a negative contribution bounded below uniformly as
`p -> 0` from marks crossing the boundary, whereas the positive contribution
is `O(p)`. After a regular chart change, this should give a leading negative
term of order `d^(-p-sigma)`. The transport term is of order
`p |T d| d^(-p-1)`, lower order for `sigma>1`, and potentially absorbable by
choosing `p` sufficiently small for `sigma=1`.

To turn this into a theorem one must supply all of the following:

1. The exact uniform flat extremal integral and its small-p domination,
   including the receiving singular surface and full tails.
2. A uniform regular-chart error estimate for merely classical fixed-j
   profiles, with coarea/control of the receiving singularity and chart cutoff.
3. A valid bounded cap `min(d^(-p), epsilon^(-p))` and smooth approximation in
   the actual martingale problem. Only receiving values decrease before the
   layer stop, but this argument still requires a rigorous domain justification.
4. Optional stopping which distinguishes a jump directly to the exterior from
   entry into the inside epsilon layer, and respects true overshoots.
5. Countable space-time localization and conditioning at entrance times without
   assuming Markov uniqueness.

The anticipated layer estimate is `P(reach inside epsilon layer) <= C epsilon^p`
from a fixed interior point. It would exclude continuous first hitting at a
regular velocity level. This conclusion is **not established in the repository**
by this checkpoint.

### B. Critical record variation for a smooth function of a jump path

The original row upper bound suggests finite p-variation of the actual velocity
for some `sigma<p<2`, using conditional oscillation exit estimates and dyadic
oscillation counts. A proof should establish this for the actual possibly
history-dependent row, not cite an unrelated Levy process conclusion.

For a cadlag finite-p-variation velocity and `X'=V`, the proposed pathwise lemma
is that the continuous running-maximum measure of `h_i(t,X_t,V_t)`, restricted
to the critical set `grad_v h_i=0`, is dominated by `|T h_i|dt` (at worst a
fixed universal constant). The intended proof covers compact subsets of the
critical set avoiding jump times by small intervals and uses a Taylor estimate

\[
 \operatorname{osc}_I h_i
 \le \int_I |T h_i|\,dt
 +C_j\big((\operatorname{osc}_I V)^2
           +|I|\operatorname{osc}_I V\big).
\]

Then `sum (osc_I V)^2 <= (max osc_I V)^(2-p) Var_p(V)` tends to zero.
Unresolved details include the exact regularity required for this Taylor
estimate, constructing suitable disjoint interval covers near a compact
critical set, relating record variation to local oscillations with cadlag
endpoints, and passing to an inequality of measures with arbitrary nonnegative
receiving weights. If fixed-j smoothing is used, it must rebuild the CPB law;
one may not transfer an occupation identity from a different row.

Combining A, Fubini over levels, and B would give the hoped-for weighted
continuous-exit domination by

\[
 \delta^{-1}\,\mathbb E\int
 1_{\{\delta<h_i<2\delta,\ \text{record}\}}
 F_{h_i(t)}(t,Z_t,i)\,|T W_j(t,Z_t)|\,dt.
\]

This remains a **candidate**. A pure-jump martingale or conditionally symmetric
jump representation alone does not establish it. In particular, absence of a
continuous martingale part does not by itself rule out creeping or continuous
first passage. Nonlinear composition and state-dependent kernels must be
handled explicitly.

## 4. What even the proposed result would and would not achieve

With only `0<=F<=1`, CPB would bound the last display by `C alpha/delta`.
For the existing choice `delta=alpha log log(1/alpha)`, this is only inverse
logarithmic. It does **not** provide the positive alpha-power required in SGC10.
The actual receiving posterior must supply an additional estimate, or a
different argument must pay this remaining term. No full closure follows from
the proposed threshold lemma. Small-jump first-difference record payments also
remain unresolved separately.

The next executable action after a newly authorized research window is to
prove or refute Lemma A with all caps and localizations, then independently
audit it before using Lemma B or the weighted continuous-exit display. An
alternative immediate action is to test whether the record-selected small-jump
first difference can be controlled with a receiving weight on the same CPB law.

## 5. Source checks already opened; no external files to recover

These primary sources were viewed through search tools. Their scope must not
be silently extended to the current state-dependent problem:

- Bertoin and Yor, *Local times for functions with finite variation: two
  versions of Stieltjes change of variables formula* (2013),
  <https://arxiv.org/pdf/1307.1288>. Its finite-variation crossing/occupation
  formulas may help formalize level averaging; it does not prove Lemmas A/B.
- Lochowski, Obloj, Promel, and Siorpaes, *Local times and Tanaka-Meyer formulae
  for cadlag paths*, author manuscript
  <https://people.maths.ox.ac.uk/obloj/local_times_cadlag.pdf>.
- Winkel, *Right inverses of nonsymmetric Levy processes* (2002),
  <https://www.stats.ox.ac.uk/~winkel/winkel2b.pdf>. Statements specific to Levy
  processes do not automatically apply to the present controlled row.

No numerical computation or standalone external artifact was produced for
this unfinished branch. The mathematical sketch previously existing only in
agent conversation is now recorded above. All completed child-owned notes and
audits are under this continuation directory; a separate hash inventory is
being saved beside this checkpoint. Publication and shared navigation remain
the parent agent's responsibility.
