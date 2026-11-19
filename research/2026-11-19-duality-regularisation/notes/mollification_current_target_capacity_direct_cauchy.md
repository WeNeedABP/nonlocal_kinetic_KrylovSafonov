# Direct current-capacity transfer: removal of the extra logarithm

Date: 2026-11-19. Author: kinetic-mollification workstream.
The direct Cauchy improvement was proposed by the adjoint-duality
workstream and independently reconstructed here.

This is a separate sharpening of
`mollification_current_target_mirror_capacity_transfer.md`,
blob `fb3c03d3a34b956635e25dc33abc327007fb1076\).
All its C1--C5 assumptions, original-law conventions, actual jump
capacity \(K\), time weight \(\psi\), and \(A=M T_{\rm eff}\) are retained.
In particular the target is the literal POST-current feature, and
the strictly future clock is independent of the current bridge.
No coherent future-target replacement is asserted.

## 1. Put Cauchy before the mark integration

At each fixed incoming time \(t\), mark \(q\), and fraction \(s\),
conditional Jensen and population Cauchy--Schwarz give
\[
 {\mathbb E}_{\rm incoming,current}
       \sum_i|h_i(s)^2-g_i(t,Z_{t-})|
                         \leq C\sqrt{M C(t,q)}.              \tag{S1}
\]
The right side is independent of \(s\) and of the strictly future
clock. It is the actual current-jump capacity \(C(t,q)\), including
the true post-jump overshoot.

Integrate the literal mirror weight over \(s\) and average the future
clock. Its integral is \((2b)^{-1}\log(1+q\ell_0(t,r))\);
future Jensen gives \(\log(1+Dq)\), where \(D=C r^{-1/a}\).
Then Cauchy in the deterministic time measure yields
\[
 {\cal D}_1(r)
 \leq\frac{C}{b}\sqrt A
              \int_0^\infty\sqrt{F(q)}
                               \log(1+Dq)\,\nu(dq),          \tag{S2}
\]
where \(F(q)=\int\psi(t)C(t,q)\,dt\) and \(\int F\,d\nu=K\).
Stationarity of the future clock makes the same \(D\) valid at every
incoming time.

The full stable integral satisfies
\[
 \int_0^\infty\log(1+Dq)^2\,\nu(dq)
       =C_aD^a,\qquad
 C_a=c_a\int_0^\infty u^{-1-a}\log(1+u)^2\,du<\infty.         \tag{S3}
\]
At zero the integrand has order \(u^{1-a}\); at infinity it has
order \(u^{-1-a}\log^2u\). Both endpoints are retained.
Cauchy in \(q\), followed by \(D^a=C/r\), therefore gives
\[
             \boxed{{\cal D}_1(r)
                    \leq\frac{C}{b}\sqrt{\frac{AK}{r}}.}     \tag{S4}
\]
Consequently
\[
             \boxed{\int_0^R{\cal D}_1(r)\,dr
                    \leq\frac{C}{b}\sqrt{ARK}.}              \tag{S5}
\]
The logarithm in the previous C10 was an artifact of first estimating
the globally weighted squared-root error. It is unnecessary for L1.

## 2. Risk-log replacement

On a dyadic lag band \(h<r<2h\), the true carrier mass is at most
\(CA/b\) and the population error is at most \(C\sqrt{AhK}/b\).
Apply the mass-sensitive logarithmic continuity modulus on that
FINITE band, with the trivial mass cap if necessary. Writing
\(x=hK/A\), the resulting risk-log error is bounded by
\[
 \frac{CA}{b}
 \begin{cases}
   \sqrt x\,\log(e+1/x),&0<x\leq1,\\
   1,&x>1.
 \end{cases}
\]
Sum dyadic bands. The small-\(x\) terms form a geometric series with
the displayed logarithmic factor. If \(RK/A>1\), the number of
large-\(x\) bands is \(O(\log(e+RK/A))\), bounded by
\(C\sqrt{RK/A}\). Thus
\[
 \boxed{\displaystyle
 {\cal D}_{\log}(0,R)
      \leq\frac{C}{b}\sqrt{ARK}
                 \log\!\left(e+\frac A{RK}\right).}          \tag{S6}
\]
Both Brier and squared-Brier perspectives are covered.
The feature-mass difference is included via
\(\partial_M[R\log(eM/R)]=R/M\leq1/4\).

As in the original theorem, no finite-measure Jensen inequality is
applied over the infinite reference measure \(dr/r\). The dyadic
argument is essential.

## 3. Scope

This sharpening uses only the first moment of the actual current
capacity. It does not need its density bound \(F\leq C A\), higher
source moments, a maximal future-Gramian event, or truncation of
large marks. The actual source law and independent future clock
remain unchanged.

The chronological boundary is unchanged: the feature in S1 is
conditional expectation of the post-CURRENT feature. A future
terminal target \(t+r\) has a separate source evolution and cannot
be inserted into this proof without paying that evolution.
