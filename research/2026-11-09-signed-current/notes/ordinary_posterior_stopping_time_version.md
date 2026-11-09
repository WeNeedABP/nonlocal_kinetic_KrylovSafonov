# A single deterministic future trace at arbitrary bounded stopping times

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: OPS.
Status: **written version lemma; independent audit requested**.

This strengthens OPRT's version statement and gives a maximal full-phase
consequence of the existing physical-risk bound. It does not improve that
underlying risk budget, transfer a spatial-only decoder to a singular crossing
measure, or change the actual law.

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

## 3. A maximal full-phase tag guarantee, uniform over stopping times

Fix a horizon \(T<L\) and retain the actual common family and tag. For every
\(a\in(0,1]\),

\[
\mathbb P\!\left(\sup_{0\le t\le T}|I-B_t|\ge a\right)
\le \min\{1,2r(T)/a\},
\qquad
\mathbb E\sup_{0\le t\le T}|I-B_t|^2\le4r(T).
\tag{OPS4}
\]

Here \(r(T)=\mathbb E B_T(1-B_T)\). To prove the estimate, first assume
\(\pi_0=\mathbb P(I=0)>0\). For deterministic \(s<t\), Bayes conditioning
and the reverse posterior identity give, under the conditional law given
\(I=0\),

\[
\mathbb E_0[B_s\mid\mathcal G_t]
=\frac{\mathbb E[(1-I)B_s\mid\mathcal G_t]}{1-B_t}
=\frac{B_t-\mathbb E[B_s^2\mid\mathcal G_t]}{1-B_t}
\le B_t.
\tag{OPS5}
\]

The denominator is positive \(\mathbb P_0\)-almost surely; its zero set has
zero conditional mass. The last inequality is conditional Jensen. Thus,
read on any finite time grid in reverse physical order, \(B\) is a bounded
nonnegative supermartingale under tag zero. Under tag one, the same argument
makes \(1-B\) a nonnegative reverse supermartingale. The finite-grid maximal
inequality therefore gives

\[
\begin{aligned}
\mathbb P(I=0,\max B_t\ge a)&\le a^{-1}\mathbb E[(1-I)B_T]=r(T)/a,\\
\mathbb P(I=1,\max(1-B_t)\ge a)&\le a^{-1}\mathbb E[I(1-B_T)]=r(T)/a.
\end{aligned}
\tag{OPS6}
\]

If a tag has zero mass, omit its conditional law; its contribution is zero.
Exhaust a countable dense grid containing the endpoints. Càdlàg right
continuity identifies its supremum with the path supremum, proving the tail
bound in OPS4. Integrating \(2a\,\mathbb P(\sup|I-B|\ge a)\) over
\(0<a<1\) yields at most \(4r(T)\); explicitly the bound is
\(4r(T)-4r(T)^2\) when \(r(T)>0\), and zero if \(r(T)=0\).

Consequently every fixed actual stopping time \(S\le T\) obeys

\[
\mathbb E|I-b^{\rm fine}(S,Z_S)|^2\le4r(T).
\tag{OPS7}
\]

For a native near-bit law this is \(O(D)\), with no age, mesh, or event-count
factor for a single stopping time. More strongly, on an event of probability
at least \(1-2r(T)/a\), the full-phase posterior stays within \(a\) of the
initial tag throughout the actual path. This statement does not control an
expectation weighted by an unbounded number of selected events, nor an
artificially inserted state outside the actual common law. The usual terminal
extension can be included if its common-family and native risk hypotheses
are supplied; otherwise the stated strict prefix is retained.

## 4. Exact limitation at spatial crossings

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

Version note: the earlier version without the maximal estimate (blob `941f8615e3adf089aa42256e526d6666a0e3a9ef`) is preserved in `../versions/ordinary_posterior_stopping_time_version_v1.md`. Section 3 was added after root independently reconstructed the reverse-supermartingale conditioning formula; the full revised source requires its own review.

Editorial revision: v2 (blob `d444564019610c59260ca6061ac762069427bf51`) is preserved in `../versions/ordinary_posterior_stopping_time_version_v2.md`; the opening scope paragraph was corrected to acknowledge Section 3's maximal consequence of the existing risk bound. Mathematical statements and proofs are unchanged.
