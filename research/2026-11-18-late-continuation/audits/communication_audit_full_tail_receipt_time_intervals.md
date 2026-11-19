# Independent reconstruction of the full-tail receipt-time interval refinement

Date: 2026-11-18 UTC. Reviewer: /root/communication.
Candidate: ../notes/alternative_full_tail_receipt_time_intervals.md,
RTI31 v1, frozen Git blob 22aada2c303a7074e1aeb9b0e5f94672b5f83172.

**VERDICT: NO_GAP_FOUND in RTI1--RTI18 at their stated scope.**
This is a separate-agent written reconstruction, not formal verification.
The reviewer authored FTL31 and CLR31 and had discussed the logarithmic
waiting problem with the candidate's author. The actual receipt-interval
refinement was first supplied by the candidate's author, then reconstructed
by this reviewer before reading the frozen note. The inherited actual-law
minorant is therefore familiar shared groundwork; the new interval algebra
was independently checked.

## 1. The bound is on the actual retained receipt histories

The full-stage quiet event in FTL is only a compensator lower-bound device.
A retained actual record nevertheless has the predictable pre-tag quiet
history required by its channel, so its original velocity remains between
\(-M\) and \(M\) until receipt. The receiving jump leaves position unchanged.
Thus for its actual elapsed time \(\vartheta\),

\[
 b=X_s+\int_0^\vartheta V_{s+u}\,du-\vartheta c
\]

lies between \(-R-\vartheta(c+M)\) and
\(R-\vartheta(c-M)\). Rearrangement gives precisely RTI2. Both margins
have the same \(b,c\), so their two times lie in one interval. Its width is

\[
 \frac{R-b}{c-M}-\frac{-R-b}{c+M}
 =\frac{2Rc-2bM}{c^2-M^2}.
\]

All denominators are positive because \(c>C_0\ge M\). No conditional
temporal density and no common-filtration jump compensator is used.

## 2. The normalized intercept is a genuine uniform label coordinate

FTL's common measure is constant in \(b\) on its full interval of width
\(h(c-C_0)\). Therefore the coordinate
\(S=(-R-b)/[h(c-C_0)]\) is uniform and independent of the normalized
receiving velocity \(U=(c+M)/D\). This is a statement about the actual
retained common label law. Further constant thinning preserves it.

Substituting \(2R/h=D(1-2z)\), \(c-M=D(U-2z)\), and
\(c-C_0=D(U-1)\) into the interval width gives

\[
 W_z(U,S)=
 \frac{U(1-2z)+2Sz(U-1)}{U(U-2z)}.
\]

This increases in \(S\), equals \(1/U\) at \(S=1\), and satisfies
\(W_z(U,S)-S/U\ge0\). Hence RTI7--RTI9 are valid for every joining over
the retained labels, including singular conditional receipt-time laws.

## 3. The moment and logarithmic computations

Writing
\(A=u(1-2z)/(u-2z)\) gives
\(W=u^{-1}[A+(1-A)S]\), with \(0\le A\le1\).
Direct integration of the uniform \(S\) coordinate yields

\[
 E_S W^q=u^{-q}
 \frac{1-A^{q+1}}{(q+1)(1-A)},
\]

with its continuous value at \(A=1\). The negative \(q\) moment of
\(U\) is

\[
 \sigma(\sigma+1)\int_1^\infty
 (u-1)u^{-2-\sigma-q}\,du
 =\frac{\sigma(\sigma+1)}{(\sigma+q)(\sigma+q+1)}.
\]

The formula holds for every \(q>0\). Integrating the logarithm gives

\[
 E_S[-\log(A+(1-A)S)]
 =1+\frac{A\log A}{1-A},
\]

with endpoint values one and zero. Also
\(E\log U=1/\sigma+1/(\sigma+1)\), proving RTI12--RTI15.

At \(z=1/2\), the explicit envelope is \(S/U\) and its gain is exactly
\(g_{\max}+1\). At \(z\downarrow0\), it tends to \(1/U\), and dominated
convergence is justified by
\(-\log W\le\log U-\log S\). This same domination supplies a finite
positive exponential moment of \(|\log W|\), uniformly in \(z\), for
any exponent below \(\min(1,\sigma)\). That observation permits the
small-exponent expansion in CLR with the improved envelope.

## 4. The right-stage-endpoint moment really follows from a true receipt moment

On the label event \(U\ge4,S\ge1/2\), the lower interval endpoint gives

\[
 T-s\ge hS(U-1)/U\ge3h/8.
\]

Thus on that event \(T\ge(3/8)(s+h)\) when \(s\ge0\).
The event occupies a fixed positive fraction of each complete common
measure. Conditional on \(U\ge L\), its fraction is still at least
\(\tfrac12P(U\ge4)>0\), uniformly in \(L\ge1\). The \(S\) coordinate
remains independent and uniform.

For every \(q>0\), summing over disjoint accepted stages therefore gives

\[
 E_iT_i^q
 \ge c_q\sum_j m_j(t_j+h_j)^q.
\]

This proves the asserted endpoint-moment implication for either margin,
even when stage ratios are unbounded. It depends on retaining the full
intercept interval and on constant additional thinning; arbitrary
intercept-dependent retention would require a new bound.

## 5. Exact surviving scope

Replacing CLR's velocity-only lag envelope by RTI's interval envelope
changes the local logarithmic gain to \(g_{\rm int}\); it leaves the
positive geometric waiting term intact. After a cutoff \(U\ge L\),
the bound \(W\ge S/U\) and independence give the upper gain
\(\log L+g_{\max}+1\), using the conditional tail calculation in CLR.
This verifies RTI17--RTI18.

These facts do not assert a lower bound for the actual lag, a positive
same-clock component, or a resolution of the target. The refinement
improves an actual accepted-record estimate while preserving its genuine
laws, own receipt times, and whole receiving tails.

