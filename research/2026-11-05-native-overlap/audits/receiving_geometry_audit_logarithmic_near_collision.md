# Independent audit of the logarithmic near-collision budget

Date: 2026-11-05. Auditor: `/root/receiving_geometry`.

CANDIDATE_VERSION: `notes/root_logarithmic_near_collision_budget.md`,
Git blob `328b3ae71a3e28ce788c4cd4611d394df500bdce`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate worker reconstruction of the
written argument. This is not formal verification or an external expert review.

VERDICT: **NO_GAP_FOUND in the stated conditional auxiliary lemma.**
The source proves an ordinary-time logarithmic collision budget under its
actual NET/RTP path hypotheses. It proves no contact projection overlap.

## Scope and checked source interfaces

The audit read the complete candidate, NET
`a2df8ab8a4492258f59e4dff574ade80b5dc83b0`, RTP
`4a656ef93b518a429a7f19045ce1d8b5c58e53ec`, its amended audit
`4c259472ea588e9df82e57f0f37122d318580cd4`, CFE and its matching audit.
STF1 was checked directly against
`same_time_sharp_failure_profiles_20261027a.md`, blob
`13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43`: at a common receiver velocity,
the exact gauge is indeed `|X_1-X_0|^(1/(1+sigma))`.

The full sharp-family construction is an input here, not freshly re-proved.
The candidate explicitly assumes the selected NET/RTP ledger and the common
native seminorm error `kappa_j=o(alpha_j)`. These assumptions are retained.

## Reconstructed receiving estimate

At an active source, write `v` for its velocity and `u` for the common
receiver. The exact identity is

    h(u)=delta^2_(u-v) h(v)+2h(v)-h(2v-u).

Since `h>=0` and `h(v)<=D`, replacing the difference by its positive part
gives `h(u)<= (delta^2_(u-v)h)_+ +2D`. The fixed choice
`R_*>R+V_*` places every such mark inside the retained finite-radius
curvature integral. There the stable density is at least
`R_*^(-d-sigma)`. Integrating in `u`, then over the actual active-input
distribution, therefore gives the source's displayed fiber estimate.
Its left side is independent of the active velocity because its spatial
fiber is common. This is why the relaxed selection causes no additional
receiver-identity problem.

Discarding the nonnegative terminal `D(H)` in RTP yields exactly the
admissible bound (LNC1). No positive far receiving tail is passed, and no
row is differentiated or replaced.

## Reconstructed logarithmic passage

The complementary deficits give

    1-alpha_j(h_0+h_1)
      =W_j(X_1,u)-W_j(X_0,u)-alpha_j(B_j(X_0,u)+B_j(X_1,u)).

The last term is nonpositive, so the sharp same-time modulus applies in
the stated direction. For `delta_j<=1`, its excess seminorm factor costs
at most `kappa_j/alpha_j`; for `delta_j>1`, nonnegativity gives the required
zero lower bound. Thus integrating over one common velocity ball proves
(LNC2) with the correct factor `|B_R|`.

The most fragile limit is `delta_j->0` while `alpha_j->0` at an arbitrary
relative rate. Put `L_j=(1/(1+sigma)) log(1/delta_j)`. For all nonnegative
`x`, `1-exp(-x)>=c min(x,1)`. Hence

    F_(alpha_j)(delta_j)>=c min(L_j,1/alpha_j)->infinity.

This covers all rates, including `alpha_j L_j` tending to zero, a positive
number, or infinity. For a positive limiting distance the ordinary
exponential difference quotient converges to the stated logarithm.
Nonnegativity then permits Fatou after uniform convergence of the bounded
speed positions. A liminf of the bounds is valid along that same convergent
subsequence: `integral liminf F_j<=liminf integral F_j<=liminf B_j`.

Markov's inequality applied to the resulting nonnegative logarithm gives
(LNC4). At zero distance the limiting integrand is infinite, so equality
of positions can occur only on a null set of ordinary time under a finite
budget.

## Limitations retained

An isolated transverse crossing has integrable logarithmic cost. The result
therefore does not evaluate a receiving bound on a crossing trace, exclude
isolated crossings, yield a continuous endpoint selection, or establish
finite-height overlap. The source correctly leaves the negative curvature
and envelope-height terms in (LNC1); its logarithmic additive-source bound
alone does not make the whole receiver budget logarithmic.

NEXT TEST: derive the nonnegative minimum-defect measure for the merged
barrier class and select fixed natural-scale time blocks with bounded
defect. The same receiving calculation can then be applied to excess over
the actual global minima, while retaining those minima in the sharp
two-color comparison.
