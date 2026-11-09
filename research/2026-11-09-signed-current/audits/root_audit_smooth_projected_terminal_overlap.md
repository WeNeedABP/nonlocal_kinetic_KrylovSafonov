# Root audit of the smooth projected-control overlap obstruction

Date: 2026-11-09 UTC. Auditor: `/root`.

Frozen source: `notes/smooth_rows_do_not_give_uniform_terminal_overlap.md`,
Git blob `6477dda19c893a9588353ae1c56801d02188d3b2` (STO).
Root read this complete source, the full RLO source
`26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`, and its frozen audit
`6f1cf3bb35acf7cdc4b44db7360d76c249148915`.

Verdict: **CHECKED as a consequence conditional on the cited finite-shell
invariant-measure theorem and the audited RLO construction.** The older
Fourier invariant-measure theorem is an explicit inherited input, not
newly re-proved in this review. The result concerns two potentially
different projected controls. It does not supply a counterexample to
the kinetic target or defeat common-kernel contraction.

## New passage after the visible first reset

RLO constructs joint cadlag paths consisting of the real process and
a finite-rate two-state flag, with the actual reset mark retained in the
limit. This joint construction is essential. Under joint J1 convergence,
a time change with uniform error smaller than half the flag separation
aligns the first flip, provided it lies inside the retained horizon.
The same time change controls the real coordinate at that flip, giving
convergence of its true post-jump value. The common exponential tail of
the first flip removes the finite-horizon restriction.

For each fixed positive t, `S+t` is predictable: times `S+t-1/n` for
large n announce it. The full real jump compensator is absolutely
continuous in physical time, so no nonzero jump occurs there. Applying
this first to marks larger than 1/m and then taking a countable union
is sufficient. Evaluation at these convergent continuity times is
therefore valid in J1. This argument does not regard the time as
independent of the process.

The post-reset value modulo the period is Haar by the actual first-event
compensation identity. It has zero probability of an integer boundary,
so the integer recentering is continuous at its almost-sure limiting
argument. The joint convergence of recentered initial and terminal
values follows. For each finite N, strong Markov plus periodicity
identifies that recentered post-reset process exactly with the ordinary
finite-shell law from uniform initial position. No Markov selection is
claimed for the limiting law.

## Two controls and a common smooth source

The translated RLO construction supplies a second null occupation
carrier disjoint from the first. A common subsequence preserves both
path limits. Fubini gives a common full-measure set of deterministic
times carrying both terminal laws, so one time in [1,2] can be fixed
before the terminal overlap limit.

Multiplication by the bounded continuous initial factor `P psi(W_0)`
changes the finite-N laws to the same fixed smooth compact initial
density and preserves their future rows. The limiting carrier property
survives this absolutely continuous change. The joint initial/terminal
weak convergence pays the factor without any discontinuous carrier test.

Finally, total variation of regular finite measures is lower
semicontinuous under joint weak convergence: approximate the limiting
Hahn separator by one bounded continuous test, pass that test, and then
remove the approximation error. Mutually singular limiting probabilities
therefore force finite-N overlap to tend to zero.

Each finite row has only finitely many state-dependent shells and a
literal additive stable component. Conditioning on the last independent
finite-rate proposal before the terminal time leaves a positive-length
fresh additive segment. This verifies the individual density assertion;
its constant is not uniform in the growing proposal rate.

## Scope retained

Smoothness of each finite row, uniqueness of its finite-interlacing
construction, a common smooth initial density and separate positive-time
densities do not imply uniform terminal overlap across different rows.
STO does not attach the two populations to a common near-binary classical
kinetic field or to the FPR/CPB native ledger. The projected-coordinate
shortcut must retain those additional compatibility conditions.

The exact target remains unresolved.
