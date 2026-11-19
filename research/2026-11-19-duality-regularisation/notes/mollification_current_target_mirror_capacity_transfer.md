# Current-target mirror replacement from only the actual jump capacity

Date: 2026-11-19. Author: kinetic-mollification workstream.
Status: auxiliary same-history theorem. This concerns a CURRENT-target
conditional root; it is not an unproved replacement of a coherent
future-target feature.

## 1. Exact law and capacity

Use the original marked process, original current Stein bridge, and
strictly future scalar stable clock of index \(a=\sigma/2\in(0,1)\).
The future clock is independent of the completed current mark and its
incoming past. Actual source rows, source-box stops, and post-jump
overshoots are retained.

For bounded original features \(0\leq g_i\leq1\), write at a current
physical mark \((t,q)\)
\[
 B_i^-=\sqrt{g_i(t,Z_{t-})},\quad
 B_i^+=\sqrt{g_i(t,Z_t)},\quad
 h_i(s)={\mathbb E}[B_i^+\mid {\cal F}^{\rm current}_s,
                                      \text{complete clock}].
                                                               \tag{C1}
\]
The terminal target is the ACTUAL post-current feature at time \(t\).
It is not \(g_i(t+r,Z_{t+r})\). Because it uses only current and past
physical randomness, adding the independent strictly future clock
does not change this conditional current-target martingale.

Let the original incoming population at each physical time have mass
at most \(M\). Let \(\psi(t)\geq0\) be a deterministic time weight on
\([0,T]\), and put
\[
 T_{\rm eff}=\int_0^T\psi(t)\,dt,\qquad A=M T_{\rm eff}.
\]
At fixed \(t,q\), let \(C(t,q)\) be the actual expected sum of squared
root jumps, including the incoming population and the original
bounded current-mark row factors. Assume
\[
 0\leq C(t,q)\leq C_0M,\qquad
 K=\int_0^T\psi(t)\int_0^\infty C(t,q)\nu(dq)\,dt<\infty,
       \qquad \nu(dq)=c_aq^{-1-a}dq.                         \tag{C2}
\]
A structural \(C_0\) allows any fixed finite number of features and
the bounded original mark-rate convention. In the saved native
construction \(K\) can be paid by the original reverse jump capacity.
Only its first moment is used here.

If \(A=0\) or \(K=0\), all corresponding comparison errors below are
zero. Remaining formulas use the continuous zero conventions.

## 2. Literal mirror weight and future averaging

Write \(\Gamma_{t,r}\) for the strictly future heat Gramian without
an amplitude factor, and
\(\ell_0(t,r)=\|D_r^T\Gamma_{t,r}^{-1}D_r\|\).
For heat covariance \(b[\Gamma+q(1-s)D_rD_r^T]\), the literal
actual-covariance mirror weight is
\[
 k_b(t,q,s,r)=\frac1{2b}
       \frac{q\ell_0(t,r)}{1+q(1-s)\ell_0(t,r)},\qquad b>0.
                                                               \tag{C3}
\]
The full fraction integral is
\[
             \int_0^1 k_b\,ds
                 =\frac1{2b}\log(1+q\ell_0(t,r)).             \tag{C4}
\]
All current sizes and both fraction endpoints remain present.

The inverse-Gramian proof in
`mollification_full_phase_actual_clock_history_risk.md`,
blob `f6fc988984a0e66f1d371c4c5d73feb1272dadf9\),
gives \(\ell_0\stackrel{\rm law}=r^{-1/a}L\) with
\({\mathbb E}L<\infty\). Jensen consequently gives
\[
 {\mathbb E}_{\rm future}\log(1+q\ell_0(t,r))
                     \leq\log(1+Cq r^{-1/a}).                \tag{C5}
\]
It is legitimate to use this bound with the CURRENT jump capacity:
that capacity and its incoming data do not depend on the strictly
future clock. No future-conditioned source inequality is invoked.

Conditional Jensen in (C1) gives, at each fraction,
\[
 {\mathbb E}\sum_i|h_i(s)-B_i^-|^2
                 \leq {\mathbb E}\sum_i|B_i^+-B_i^-|^2.
\]
Keeping the nonnegative clock-measurable weight, using future
independence, and then integrating fractions gives the actual
weighted squared-root comparison
\[
 {\cal D}_2(r)
 \leq\frac{C}{b}
    \int_0^\infty F(q)\log(1+Cq r^{-1/a})\,\nu(dq),
 \quad
 F(q)=\int_0^T\psi(t)C(t,q)\,dt.                              \tag{C6}
\]
Here \(0\leq F\leq C_0A\) and \(\int F\,d\nu=K\).

## 3. A logarithmic tail rearrangement using only K

For \(A,K>0\), choose
\[
                    q_0=(C A/K)^{1/a},
\]
with a fixed structural constant. Below \(q_0\), bound the logarithm
by its value at \(q_0\) and use the total mass \(K\).
Above \(q_0\), use
\[
 \log(1+Dq)\leq\log(1+Dq_0)+\log(q/q_0),\qquad q\geq q_0.
\]
Since \(F\leq C_0A\),
\[
 \begin{split}
 \int F(q)\log(1+Dq)\,\nu(dq)
 &\leq K\log(1+Dq_0)
       +C A\int_{q_0}^\infty\log(q/q_0)q^{-1-a}\,dq\\
 &\leq C_aK\{1+\log(1+Dq_0)\}.
 \end{split}
\]
The tail integral is exactly \(q_0^{-a}/a^2\).
With \(D=Cr^{-1/a}\), this proves
\[
          {\cal D}_2(r)
            \leq \frac{C}{b}K
                           \log\!\left(e+\frac A{rK}\right). \tag{C7}
\]
No higher moment of the positive source, jump capacity, or total
stable clock is used.

## 4. Whole-lag L1 comparison

The exact Palm and inverse-Gramian calculation gives the total
weighted incoming mass
\[
                     {\cal M}(r)\leq\frac{CA}{br}.            \tag{C8}
\]
Apply Cauchy--Schwarz in this SAME marked/fraction measure and use
\(|h_i^2-(B_i^-)^2|\leq2|h_i-B_i^-|\). Thus
\[
 {\cal D}_1(r)
 \leq\frac{C}{b}
       \sqrt{\frac{AK}{r}
                    \log\!\left(e+\frac A{rK}\right)}.       \tag{C9}
\]
Integration over \(0<r<R\) yields
\[
 \boxed{\displaystyle
 \int_0^R{\cal D}_1(r)\,dr
 \leq\frac{C}{b}
       \sqrt{ARK}\,
          \sqrt{\log\!\left(e+\frac A{RK}\right)}.}           \tag{C10}
\]
For a proof, put \(r=Ru\), bound
\(\log(e+A/(RKu))\) by
\(\log(e+A/(RK))+\log(1/u)\), and use the integrability of
\(u^{-1/2}\sqrt{\log(1/u)}\). The estimate includes the complete
small-lag range, with no current-mark truncation.

Any common observation channel contracts this population L1 error.
Thus (C10) also compares the observed squared-current-target
populations with the observed literal pre-current-feature populations.

## 5. Risk-log comparison must be summed by bands

Brier and squared-Brier perspectives have bounded first variations.
Their risk errors are therefore bounded by the same population L1
error. The mass-sensitive entropy perspective
\(\Phi(R,M)=R\log(eM/R)\), \(0\leq R\leq M/4\), has its usual
concave logarithmic continuity modulus. Its derivative in the mass
variable is \(R/M\leq1/4\), so changes in feature mass are paid as well.

One MUST NOT apply finite-measure Jensen over the whole lag range:
the reference mass (C8) has the infinite measure \(dr/r\).
Instead use dyadic bands \(h<r<2h\). Each band has total weighted
mass at most \(CA/b\), and (C9) gives population error at most
\[
       \frac{C}{b}\sqrt{AhK}
                       \sqrt{\log(e+A/(hK))}.
\]
Apply the entropy continuity modulus on that finite band, with the
trivial mass bound if necessary, then sum. The result is
\[
 \boxed{\displaystyle
 {\cal D}_{\log}(0,R)
 \leq \frac{C}{b}\sqrt{ARK}\,
           \left[\log\!\left(e+\frac A{RK}\right)\right]^{3/2}.}
                                                               \tag{C11}
\]
For explicit scale accounting, put \(x=hK/A\). When \(x\leq1\), the
band bound is at most
\((CA/b)\sqrt{x}\log(e+1/x)^{3/2}\), which sums geometrically.
If \(RK/A>1\), the finitely many bands with \(x>1\) contribute
at most \((CA/b)C\log(e+RK/A)\), bounded by
\((C/b)\sqrt{ARK}\); the remaining bands are already covered.
This proves C11 in both parameter regimes.

## 6. Scope and use

The theorem improves the generic source-only mirror replacement for
a CURRENT-target feature by using its actual jump capacity directly.
There is no polylogarithmic loss from a supremum of future inverse
Gramians, no higher source moment, and no unrecorded dependence on a
future source window.

It does not compare a coherent feature targeted at physical \(t+r\)
to the current-target feature. That is a separate chronological
replacement with its own source price. A rectangle whose characteristic
target is \(t+r\) cannot use C10--11 alone to change that target.

The estimates retain every original \(q\), the actual pre/post jump,
and the exact amplitude factor \(1/b\). The deterministic time weight
\(\psi\) can be used to record a true finite physical-time carrier;
it does not turn operational time into physical time by notation.
