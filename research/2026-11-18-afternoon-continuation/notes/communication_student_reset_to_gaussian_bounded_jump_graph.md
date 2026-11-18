# SGB30 — The actual Student-reset graph reaches the Gaussian bounded-jump class

**18 November 2026, version 1. Status: exact zero-event law interface.**
This is a short completion of the CWG/NRS/RGL-to-BJM interface.
It preserves the fixed Borel spatial graph on actual paths and the
incoming birth-record/color law. It does not transfer a quantitative
prelimit fidelity estimate and does not prove no segregation.

Sources read in full: CWG27 v2
`365eddd66c37b4ff1eb362b1ef2024ded4e13b89`; NRS27
`583ed9a90d7b500a2c45f8335e213ff59512fdad` and its audit
`35e369ff7e94de1c1519fc24af17962988b0190a`; RGL27 v2
`b3b40494fff2b22ac458bd0d1bffb3608d5ab0ff`; BJM27
`ef7387f8e54ccb1b71fe94b36a4abe59a202f754`, with recorded audit
`49307803ef82551377d9e97f8dab860a615c86c7`.

## 1. Input at a genuine reset

Take one actual NRS reset-Palm future, with incoming record
\(\mathcal R=(S,X_S,I,\text{incoming history})\), keeping its actual
probability law. Conditional on that record, the fresh velocity is
independent with density
\[
 \eta(v)=g(v)^2/Z_2,\qquad
 g(v)=c\langle v\rangle^{-D-\sigma}.
\]
The complete future natural row is
\[
 q_t(w)\frac{g(V_{t-}+w)}{g(V_{t-})}|w|^{-D-\sigma}dw,
 \quad \lambda\le q_t(w)=q_t(-w)\le\Lambda .
\]
The row can retain the actual incoming history. The original fixed
Borel graph \(I=\theta(t,PX_t)\) holds at almost every later physical
time on almost every such future. No common Markov selection is assumed.

Fix a finite elapsed horizon \(H\) lying in the retained graph strip.

## 2. Three explicit changes, in their legal order

First use RGL's true positive reciprocal martingale. This gives an
equivalent original even-row law with independent initial velocity
\[
 r(v)=g(v)/Z_1 .
\]
Its likelihood has conditional expectation one on every incoming
record, because the initial eta-to-r tilt integrates to one separately
on that record. The incoming record law and both color masses are
therefore unchanged.

Next choose any fixed centered nondegenerate Gaussian density
\(\gamma(v)\), and multiply by the **initial** likelihood
\[
 R_0=\gamma(V_0)/r(V_0).
 \tag{1}
\]
This is a bounded strictly positive random variable, with conditional
mean one given \(\mathcal R\). It is measurable at the genuine birth.
Consequently it leaves all future original-row martingale identities
unchanged, retains the incoming record law, and makes \(V_0\) exactly
Gaussian and independent of \(\mathcal R\). The two path laws are
equivalent, although a bounded inverse likelihood is not asserted.

Finally mark all original jumps with \(|w|>1\), whose predictable rate
\(\lambda_>(t)\) is bounded by a structural constant. Multiply by
\[
 L_H=\exp\!\left(\int_0^H\lambda_>(s)ds\right)
                  \mathbf1_{\{N_>(H)=0\}} .             \tag{2}
\]
The finite-channel exponential is a bounded nonnegative martingale,
with initial value one, also conditional on the complete initial record
and velocity. It removes exactly those large marks. The resulting
law is absolutely continuous with respect to the preceding one;
equivalence is not claimed.

Since every change is absolutely continuous on the SAME finite
path space, the fixed zero occupation event
\(I\ne\theta(S+t,PX_t)\) is still null. The source record and initial
Gaussian remain unchanged by (2).

## 3. Exact resulting class

The resulting actual paths satisfy
\[
 X_t=X_0+\int_0^tV_sds,
\]
and the complete retained velocity generator is
\[
 L_q^{\,b}\varphi(v)
 =\int_{|w|\le1}
 [\varphi(v+w)-\varphi(v)-w\cdot\nabla\varphi(v)]
                      q_t(w)|w|^{-D-\sigma}dw .
 \tag{3}
\]
There is zero full velocity drift. The row is the original one on
all retained marks; it has not been replaced by a constant or made
independent of history.

Thus \(V\) is a square-integrable martingale from an independent
Gaussian initial velocity, and
\[
 \lambda c_{D,\sigma}I
 \le\frac{d\langle V\rangle_t}{dt}
 \le\Lambda c_{D,\sigma}I.
\]
BJM's exponential maximal bounds and its actual constant annular
increment channel apply directly. Its Gaussian posterior covariance
floor and affine-current formulas therefore have their stated input
class without requiring that the NRS natural ground itself be Gaussian.

For reference, conditional on the incoming record, the exact kinetic
moment identity is
\[
 X_t-X_0=tV_0+\int_0^t(t-s)\,dM_s,\qquad M_t=V_t-V_0,
\]
and hence
\[
 \operatorname{Cov}(X_t\mid\mathcal R)
 =t^2\operatorname{Cov}_\gamma(V_0)
   +E\!\left[\int_0^t(t-s)^2\,d\langle M\rangle_s
                         \,\middle|\,\mathcal R\right].
 \tag{4}
\]
The cross term vanishes by the martingale property conditional on
the initial velocity. This is an ordinary conditional covariance
identity, not a density or conditional-at-exact-position statement.

## 4. Concrete remaining theorem

It would suffice to exclude two positive colors that, throughout
a common positive physical-time strip, are a fixed Borel function
of current projected position under actual laws of the class (3)
from these genuine product births.

Neither (4), an open-set reachability argument, nor small path
errors supplies that theorem. The true annular reset is an increment
channel; it is not a fresh absolute Gaussian velocity at later times.
No Borel graph is passed to a ballistic or Brownian weak limit here.
All changes above are made only AFTER the exact graph has been
established. Their likelihoods are not a uniform prelimit error bound.
