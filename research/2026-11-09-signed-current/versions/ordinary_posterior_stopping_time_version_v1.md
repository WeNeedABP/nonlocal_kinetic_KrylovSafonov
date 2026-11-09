# A single deterministic future trace at arbitrary bounded stopping times

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: OPS.
Status: **written version lemma; independent audit requested**.

This strengthens only the version statement in OPRT. It does not transfer a
spatial-only decoder to a singular crossing measure, change the actual law,
or create a new quantitative native estimate.

## 1. Statement

Use the exact common-family hypotheses, ordinary posterior \(b\), and càdlàg
adapted posterior modification \(B\) of OPRT. Fix one deterministic sequence
\(\varepsilon_n\downarrow0\), and use OPRT's Borel future averages

\[
b^{\varepsilon}(t,z)=\varepsilon^{-1}\int_0^\varepsilon
Q_{t,t+a}b(t+a,\cdot)(z)da
\]

on \(t+\varepsilon<L\), extended by zero on the remaining terminal layer.
Define the Borel \([0,1]\)-valued function

\[
b^{\rm fine}(t,z)=\limsup_{n\to\infty}b^{\varepsilon_n}(t,z),
\qquad t<L.
\tag{OPS1}
\]

For **every fixed bounded stopping time** \(S\le T<L\),

\[
b^{\varepsilon_n}(S,Z_S)\longrightarrow B_S
\quad\text{almost surely and in }L^p\text{ for every finite }p,
\tag{OPS2}
\]

so \(b^{\rm fine}(S,Z_S)=B_S\) almost surely. The same deterministic state
function is used for every such stopping time. The null set in OPS2 may
depend on the stopping time. This note does not need the optional section
theorem or assert its all-stopping-times simultaneous upgrade.

In particular the function agrees with OPRT's canonical receiving trace on
ordinary occupation and on every finite-cutoff actual receiving measure.
At a fixed actual hitting/crossing time it provides a full-phase posterior
trace, provided that time is an ordinary stopping time for the actual common
family.

## 2. Conditional dominated convergence is enough

For all sufficiently large \(n\), OPRT13 gives

\[
b^{\varepsilon_n}(S,Z_S)
=\mathbb E[A_n\mid\mathcal F_S],\qquad
A_n=\varepsilon_n^{-1}\int_0^{\varepsilon_n}B_{S+a}da.
\tag{OPS3}
\]

The use of \(B\) inside the time average is legitimate because the original
phase score and its modification agree for Lebesgue-almost every time on
almost every actual path. It is not an assertion of their equality at a
general random time before the averaging step.

Càdlàg right continuity gives \(A_n\to B_S\) almost surely, and both values
are bounded by one. Since \(B_S\) is \(\mathcal F_S\)-measurable, conditional
dominated convergence proves OPS2. An explicit proof is to set
\(D_N=\sup_{n\ge N}|A_n-B_S|\). Then \(0\le D_N\le1\), \(D_N\downarrow0\),
and

\[
\sup_{n\ge N}|\mathbb E[A_n\mid\mathcal F_S]-B_S|
\le\mathbb E[D_N\mid\mathcal F_S]\downarrow0
\quad\text{almost surely}.
\]

The final monotone limit follows by conditional monotone convergence applied
to \(1-D_N\). Ordinary dominated convergence gives every finite \(L^p\)
claim. This proves an almost-sure limit for the fixed deterministic sequence,
which is stronger than merely choosing a subsequence in a receiver measure.

At deterministic times OPS2 gives the ordinary posterior version. At the
countable collection of actual cutoff jumps, it gives OPRT18 directly.
Compensation then identifies \(b^{\rm fine}\) with the earlier receiving
limit on every cutoff measure; ordinary occupation follows by Fubini.
Different deterministic sequences produce the same version on these actual
measures and at each fixed stopping time, though no value is fixed at states
not encountered by the corresponding actual stopping laws.

## 3. Exact limitation at spatial crossings

OPS concerns \((S,X_S,V_S)\), retaining the actual velocity. An ordinary-time
estimate saying \(b(t,X_t,V_t)\) is close to a spatial score \(c(t,X_t)\)
does not automatically remain true when weighted by a singular hitting-time
or crossing measure. OPS supplies the trace of the full-state posterior
there, but does not prove that two different crossing velocities share one
spatial-only trace at the same \((t,x)\). That is a separate receiving or
geometric transfer problem. In particular no earlier rank, coarea, or
current-color reselection gate is declared closed by this version lemma.

Exact dependency: OPRT version 2,
`ordinary_posterior_cadlag_receiving_trace.md`, blob
`a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`, especially its deterministic
right-continuity construction and stopping-time time-average identity.
