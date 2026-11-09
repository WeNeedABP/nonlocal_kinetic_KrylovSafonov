# Smooth finite-shell rows do not give uniform overlap across controls

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: STO.

Status: **written auxiliary consequence of the audited RLO construction;
independent audit requested**.

The projected coordinate `A_t^L=X_t+(L-t)V_t` in GCN has a spatial
stable-comparable row after deterministic time change. Its two tag
populations can have different projected rows. This note checks the
precise generic endpoint-overlap premise that such a projection might
suggest. The premise fails even along finite-shell rows smooth in the
departure coordinate. No native common-profile conclusion is drawn.

## 1. Exact statement

Fix `0<sigma<2` and `0<lambda<Lambda`. There are:

- a fixed time `t0>0`;
- one fixed smooth compactly supported probability density `psi` on
  the real line;
- two sequences of time-independent, increment-even rows
  `k_N^0(x,w),k_N^1(x,w)` in `[lambda,Lambda]`, each smooth in `x`
  and differing from a deterministic additive row only on finitely
  many positive-radius mark shells;
- the ordinary finite-interlacing strong Markov processes for those
  rows, both started from `psi(x)dx`;

such that their time-`t0` probability laws `nu_N^0,nu_N^1` satisfy

    overlap(nu_N^0,nu_N^1) ->0,                         (STO1)

where `overlap=1-TV` and `TV=sup_E|nu_N^0(E)-nu_N^1(E)|`.
For each finite `N` the processes have a fixed positive constant
stable core. Their individual positive-time laws have densities; no
uniform lower density or overlap follows as the shell number grows.

The two rows may differ. This is a failure of a bound UNIFORM over
two admissible projected controls, not a failure of a common-kernel
contraction theorem. It does not assert nonuniqueness for any finite
row in the construction.

## 2. Frozen inherited input and the visible marked reset

The input is RLO,
`research/2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`, with audit
`6f1cf3bb35acf7cdc4b44db7360d76c249148915`.
Its finite-shell invariant-measure theorem is itself inherited from
`research/2026-10-28/AUDIT.md`, blob
`f86094a120c644f80c6bcbe84bd4f91f9aacf408`, Section 6.
That Fourier construction is used at its stated version, not re-proved.

RLO supplies `P=2pi`, frequencies `n_j`, and the finite rows

    k_N(x,w)=a_*+e_* sum_(j<=N)
           1_(1/n_j<=|w|<2/n_j) cos(n_j x),
    a_*=(lambda+Lambda)/2, e_*=(Lambda-lambda)/2.        (STO2)

Their smooth invariant circle measures `mu_N` converge weakly to a
singular measure `mu` carried by a Haar-null Borel set `A`. The exact
uniform smooth-test generator convergence is RLO3.

On the line, reserve RLO's finite even increment channel

    J(w)=j0 1_(P<|w|<2P),      q=int J(w)dw>0.           (STO3)

The process includes a flag which flips precisely at these actual
events. The joint finite-N process starts from representatives of
`mu_N` in `[0,P)` and an independent fair flag. RLO constructs its
joint cadlag subsequential limit `(V,e)` and identifies the same
marked compensator `J(w)dw dt`. The limit has pathwise zero ordinary
time occupation outside `B=A+P Z`.

Let `S_N` and `S` be the respective first flag flips, and define

    M_N=floor(V^N_(S_N)/P),     M=floor(V_S/P),
    W^N_t=V^N_(S_N+t)-P M_N,
    W_t=V_(S+t)-P M.                                  (STO4)

The fixed source channel gives `P(S_N>r)=P(S>r)=exp(-qr)`.
Its true post-jump value modulo `P` is Haar, by the first-event
compensation calculation RLO8. In particular

    P(V_S in P Z)=0,
    W^N_0 and W_0 are uniform on [0,P).                 (STO5)

## 3. Why the finite-N post-reset laws converge to the actual limit

This is the only extra path-limit point needed beyond RLO's written
construction. Work on a bounded horizon large enough to contain a
fixed compact interval after `S`, and first restrict to `S` below a
deterministic bound. The omitted probability is uniformly at most
`exp(-q times that bound)`.

Use a Skorokhod representation of the JOINT cadlag convergence of
`(V^N,e^N)` to `(V,e)`. The flag takes values in a discrete two-point
space and has locally finitely many jumps. On a path where its first
flip is inside the retained horizon, a joint J1 time change whose
error is sufficiently small aligns that first visible flip:

    S_N -> S,       V^N_(S_N) -> V_S.                  (STO6)

The post-jump rather than the pre-jump value is used. One elementary
way to see the alignment is that uniform error below half the flag
separation forces the time-changed finite-N flag to equal the limiting
flag, so their first flips occur at corresponding times. The same
joint time change controls the velocity at that flip.

For every fixed `t>0`, `S+t` is a predictable stopping time. The limit's
actual jump compensator is absolutely continuous in time, so it has
no jump there: apply compensation to marks exceeding `1/m` and then
take the countable union. Therefore

    V^N_(S_N+t) -> V_(S+t)                             (STO7)

on the Skorokhod representation at each such `t`, jointly for any
finite collection. The usual fact used here is direct: if cadlag paths
converge in J1 and evaluation times converge to a continuity time of
the limiting path, their values converge.

By (STO5), the integer floor in (STO4) is locally constant at its
limiting argument almost surely. Equations (STO6)--(STO7) consequently
give the finite-dimensional convergence

    (W^N_0,W^N_t) => (W_0,W_t),       t>0.              (STO8)

Remove the bound on `S` using its common exponential tail. This
argument does not pass an occupation indicator of the null set through
weak convergence, and it does not require `S+t` to be independent of
the path.

For finite `N`, the original process is strong Markov by its explicit
finite-proposal construction. At `S_N`, condition on its true receiving
state and use periodicity under the integer recentering in (STO4).
Thus the law of `W^N` is EXACTLY the usual `k_N` Markov law from the
uniform initial distribution on `[0,P)`. No additional future change
of measure appears. At the limiting level, RLO only uses optional
sampling and does not assert a prescribed Markov selection; that
distinction remains intact.

## 4. Two branches, one smooth initial density, and one fixed time

RLO chooses a translation `theta` such that `mu_theta(A)=0`. Apply
the preceding construction also to `k_N(x-theta,w)` and the translated
invariant measures. Take a common subsequence of the two joint path
families; both are tight by RLO5. Their post-reset limits have disjoint
periodic null occupation carriers `B_0,B_1` from RLO4. Fubini supplies
one common full-Lebesgue-measure set of deterministic times `t>0`
for which the two corresponding terminal laws are carried by `B_i`.
Choose one fixed `t0` in that set, for example in `[1,2]`.

Choose a fixed smooth probability density `psi` supported in `(0,P)`.
Tilt both post-reset finite-N laws and both limiting laws by the
bounded TIME-ZERO factor `P psi(W_0)`. For finite `N` this simply
changes the common initial law to `psi(x)dx`, preserving the same
future strong Markov row. The limiting laws retain their respective
carrier assertions by absolute continuity.

Since `psi` is bounded and continuous, (STO8) implies, for every bounded
continuous terminal test `f`,

    E[P psi(W^N_0) f(W^N_(t0))]
       ->E[P psi(W_0) f(W_(t0))].                    (STO9)

Thus the two tilted terminal laws converge weakly to probability
measures `nu^0,nu^1` carried by the disjoint sets `B_0,B_1`.
They are mutually singular. The bounded-continuous-test expression
for total variation of finite regular measures shows

    liminf_N TV(nu_N^0,nu_N^1)
       >=TV(nu^0,nu^1)=1.                             (STO10)

For completeness, choose a bounded continuous test that approximates
the Hahn separation of the two limiting probability measures to any
specified error, use weak convergence in that one test, and then
let the error tend to zero. Since TV is at most one, (STO10) proves
(STO1).

Each finite row has a deterministic additive part dominating a fixed
stable row, plus a finite-rate state-dependent perturbation on the
union of its shells. After its last potential perturbation proposal
before a positive terminal time, a fresh independent additive segment
has positive length almost surely. Conditional on that segment's
start, its stable component has a positive density. Mixing proves the
asserted finite-N density property. Its lower bound can deteriorate
with the finite proposal rate; no uniform value is extracted.

If desired, normalize `t0` to one by the ordinary spatial stable
time/space scaling. Because `t0 in [1,2]`, both initial supports and
elementary moment bounds remain controlled, and the original fixed
ellipticity constants are unchanged.

## 5. What this closes and what it leaves open

The projected-row endpoint premise in GCN5 cannot be recovered merely
by adding any of the following conditions: a bounded smooth common
initial density, uniqueness for each finite approximating row, phase
continuity/smoothness of that row, or positive terminal density for
each individual process. Uniform overlap ACROSS different controls
is the missing assertion, and (STO1) refutes it in this generic class.

The terminal common-kernel example CST must be kept separate. CST
(`stable_diagnostic_common_singular_terminal_kernel.md`, blob
`c728c80f9703dc81d8cc67c0ff11a2c7fb067103`) preserves an initial additive
waiting interval and hence has one common singular dominating output
law for every input. That is a positive common-channel comparison.
STO varies the row between its two populations, exactly as the generic
projected-control proposal permits; it does not contradict CST.

Most importantly, STO does NOT attach the two finite-N populations to
one deterministic near-binary classical kinetic field, one prescribed
common full-phase continuation, or the FPR/CPB native transport and
curvature budgets. The original target is not refuted. Any use of the
spatial projection must retain the additional compatibility imposed
by that native package instead of appealing only to stable bounds on
the projected rows.

Exact related scope source: FTS,
`comm_focal_terminal_spatial_singularity.md`, blob
`cfc07cc3f7c3f9502dc48a2ccc82f1123bc5bc0a`, audit
`59d5f88e120eba33e03904c8e2f66cd0d00fb460`. FTS embeds the limiting
projected obstruction into a genuine focal kinetic endpoint. STO
adds the explicit finite-N smooth-row overlap consequence, with the
post-reset convergence step exposed above.
