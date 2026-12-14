# Independent audit of the Bellman patch and its full source margin

Date: 24 November 2026 UTC. Auditor: `/root`.
Candidate: **BPH38**, `notes/transfer_bellman_patch_history_with_full_native_source.md`,
exact blob `08c1d0cb5c46b3df78c78badaf64a3bfd22e706d`.
Outcome: **NO_GAP_FOUND in the declared global classical reference-profile construction**.
This is a written reconstruction, not formal verification or a native
Hölder-target result.

I read the complete candidate and CPH38, exact
`b48b983d9b7e14cb3318c50d77a151cad16e30b7`, whose probability proof I
independently reconstructed in `root_audit_controlled_patch_proposal_subsets.md`,
exact `106b81c146b7d5f223fa27aeb916641feb06b87f`.
The RPH/RPF profiles and their exact scopes were also read.

## Control envelopes and smoothing

The admissible predictable acceptance controls are a common set for
every deterministic starting phase. Translating the same control on
the same proposal space translates the endpoint, so each expected
terminal payoff has the Lipschitz constant of the fixed smooth terminal
data. The infimum preserves this bound. Uniform displacement tails and
dynamic concatenation give time continuity without assuming smoothness
of a nonlinear Bellman solution.

The two lower envelopes have sum at most zero because the same constant
reference control is admissible for both signs of the terminal payoff.
They tend uniformly to zero at phase infinity by the common tightness
bound. A countable phase partition and near-minimizing controls prove
the dynamic inequality against every fixed even row in the auxiliary
box. Its distributional consequence has the stated sign.

The kinetic convolution is exact. In the basis `(l_0,l_1)`, the map
`N l_0=l_1`, `N l_1=0` has square zero and
`(I-sN)l(t)=l(t-s)`. Thus a fixed translated/sheared argument converts
each full jump increment into the increment at the shifted time, with
the same mark and row. Its determinant is one. Positive averaging
preserves every linear distributional inequality. A strictly past
smooth mollifier, with a slightly extended past construction, produces
smooth fields even near the desired terminal slice. Its scale is
chosen after the finite patch and spectator geometry, as required.

For each smooth field, taking the infimum over the constant mark rows
then gives the exact `A_(q0) W >= delta J_W` inequality. There is no
uncountable-exception problem at this step: each mollified linear
inequality is pointwise, and at a given point its minimizing even mark
function is one of the permitted fixed functions. The normalization
factor multiplies both the generator and J.

## Cutoffs, powered births, and actual reference budgets

For the smooth convex cutoff, the paired receiving remainder is
nonnegative. The triangle inequality gives
`J_phi(W)<=phi'(W)J_W+B_phi`, while the exact generator gives the same
remainder multiplied by `q0`. Hence `q0>=delta` retains the full
positive-J source, including inactive-source incoming values.

For `v=u^alpha`, use
`J_v<=alpha u^(alpha-1)J_u+B_alpha` and the exact power chain rule.
The stated coefficients satisfy `2 delta_v<=delta` and
`2 delta_v+2 rho_v<=lambda<=q0`; these inequalities prove B3 with
the original full receiving power birth. No energy term has been
substituted for that birth.

CPH's upper hitting estimate is uniform over every auxiliary control,
so taking their infimum does not degrade the initial own-fidelity
bound. All perturbations from smoothing fit into the declared source
cores and target/cone margins. After construction, the two labeled
cohorts evolve under one constant reference law; they are not evolved
under the different envelope-minimizing controls.

Summing the two nonnegative native source inequalities and integrating
the actual reference law bounds the full J and power-birth resources
by the initial deficit, since `v0+v1<=1`. Applying the exact square
chain rule similarly bounds the total native energy by twice that
deficit. The source coefficients, true far cutoffs, and normalization
are retained in those identities. Both displayed optimized exponents
are strictly greater than one for every fixed `0<sigma<2`.

## Limits of the result

The construction supplies a real positive-time, globally classical
profile satisfying the original positive-J reference margin and the
powered full birth margin. It improves on merely prescribing legal
time jets or requiring `A v>=0`.

The claim that these profiles fit an existing finite-stage law interface
is conditional on that interface's declared positive-band and annulus
hypotheses. It does not identify the newly selected law with the
reference law or transfer its current.

The three remaining obligations listed in BPH are essential. The native
logarithmic pair-height geometry has not been constructed; the original
macroscopic cohort birth is absent; and the full current on the evolved
selected prior still needs proof. In particular, the nearly zero heights
on opposite terminal patch cores do not by themselves satisfy the native
pair-height lower bound at a shrinking separation. This audit does not
remove or weaken any of those obligations.
