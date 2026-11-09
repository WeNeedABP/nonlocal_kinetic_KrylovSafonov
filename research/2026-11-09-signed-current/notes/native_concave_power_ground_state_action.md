# Concave powers pay the exact ground-state jump action

Date: 2026-11-09 UTC. Author: /root/native_regularization.
Abbreviation: NPG.

Status: **written auxiliary theorem; independent audit requested**.
This strengthens NRH on the same actual law. It pays the receiver ratio of
the stated positive height transform; it does not pay a change to a
constant stable row.

## 1. Exact semimartingale setting

Use NRH, [native relative folded height](native_relative_folded_height_exponential_clock.md),
blob 7ba22c6e64b07a5dc6cb1b6db5f0f2ba3de0e714. On a fixed horizon its
corrected folded height satisfies

\[
G_t\ge\alpha>0,\quad EG_0\le C_0\alpha,\quad
dG_t=dM_t-dK_t+a_tdt,\quad a_t\le bG_t,                     \tag{NPG1}
\]

where \(K\) is continuous increasing, \(M\) is a local martingale,
and \(G_t=G(t,Z_t)\) is the actual continuous-field evaluation. All
phase jumps are the true velocity jumps with compensator
\(q(t,Z_{t-},w)\nu(dw)dt\); hence their exact height ratio is

\[
r(t,z,w)=G(t,z+(0,w))/G(t,z)>0.                            \tag{NPG2}
\]

In the FPR application \(G=H+B\alpha Q\) and all receivers are retained.
The local martingale \(M\) may have a continuous part even though the
phase velocity has no continuous martingale part. This possibility is
retained below.

## 2. Exact concave-power loss

Fix \(0<p<1\), and put

\[
c_p(r)=1+p(r-1)-r^p\ge0.
\]

Itô's formula for \(G^p\), localized on finite height and finite time
intervals, gives

\[
d(G_t^p)
=dM_t^{(p)}
+\frac{p a_t}{G_{t-}}G_{t-}^pdt-G_{t-}^p\,d\mathcal D_t^{(p)},
                                                                    \tag{NPG3}
\]

where the continuous increasing clock is

\[
\begin{aligned}
d\mathcal D_t^{(p)}
={}&p\,\frac{dK_t}{G_{t-}}
+\int c_p(r(t,Z_{t-},w))q(t,Z_{t-},w)\nu(dw)dt\\
&+\frac{p(1-p)}2\,
       \frac{d[M]^c_t}{G_{t-}^{\,2}} .
\end{aligned}                                                     \tag{NPG4}
\]

The jump term is the compensator of the exact nonnegative concavity
remainder

\[
G_{t-}^p+pG_{t-}^{p-1}\Delta G_t-G_t^p
=G_{t-}^p c_p(G_t/G_{t-}).
\]

Thus it contains the actual POST ratio. No old-state or independent-copy
receiver has been substituted. The continuous bracket has the coefficient
dictated by the second derivative \(p(p-1)G^{p-2}\).

For clarity on integrability, apply the formula first with finite annuli
and bounded height stopping. On any such localization the concavity
remainder is bounded by a constant times the squared small jumps, and
large receiving jumps are integrable by the polynomial growth/moment
bounds in NRH. Compensation gives the displayed predictable clock.
Monotone convergence handles its nonnegative terms. The positive
integrating-factor estimate below also prevents their limiting clock
from being infinite on a set of positive probability.

Since \(p a_t/G_t\le pb\), the exact product calculation proves that

\[
\exp(\mathcal D_t^{(p)}-pbt)G_t^p
\quad\hbox{is a nonnegative local supermartingale}.         \tag{NPG5}
\]

As in NRH, localization and conditional Fatou make it a supermartingale.
Concavity and NPG1 imply \(EG_0^p\le(EG_0)^p\le C_0^p\alpha^p\), and
the endpoint is at least \(\alpha^p\). Therefore

\[
\boxed{\qquad
E\exp(\mathcal D_T^{(p)})\le e^{pbT}C_0^p.
\qquad}                                                    \tag{NPG6}
\]

The same bound with \(T\) on the right holds at every actual stopping
time \(S\le T\). Conditional stopped versions retain the factor
\(G_S^p\), exactly as in NRH12.

## 3. The square root gives a literal Hellinger action

For \(p=1/2\),

\[
c_{1/2}(r)=\tfrac12(\sqrt r-1)^2.
\]

Consequently NPG6 reads

\[
\boxed{
E\exp\!\left[
\frac12\int_0^T\frac{dK_t}{G_{t-}}
+\frac12\int_0^T\!\int q(t,Z_{t-},w)
       (\sqrt{r(t,Z_{t-},w)}-1)^2\nu(dw)dt
+\frac18\int_0^T\frac{d[M]^c_t}{G_{t-}^2}
\right]\le e^{bT/2}\sqrt{C_0}.
}                                                           \tag{NPG7}
\]

The middle term is exactly one half of

\[
\int_0^T\!\int
\left(\sqrt{q(t,Z_{t-},w)r(t,Z_{t-},w)}
       -\sqrt{q(t,Z_{t-},w)}\right)^2\nu(dw)dt.             \tag{NPG8}
\]

Thus there is an exponentially integrable jump-intensity action for the
specific receiver-ratio row \(q^G=q\,G'/G\). This conclusion does not
come from a false pointwise comparison of jump squares with absolute
centered curvature; the concave-power compensator is essential.

For example a positive function \(1+\epsilon\sin v\) has zero centered
second difference at \(v=0\) for every mark but has nonzero first-difference
jump energy there. NPG retains that energy through its exact jump
concavity term, rather than trying to bound it pointwise by the centered
curvature alone.

More generally the action for the power ratio \(r^p\) obeys

\[
(r^{p/2}-1)^2=2c_{p/2}(r)-c_p(r)\le2c_{p/2}(r).            \tag{NPG9}
\]

Taking expectations in the \(p/2\) version of NPG6 and using
\(E\mathcal D\le\log E e^{\mathcal D}\) gives

\[
E\int_0^T\!\int q(r^{p/2}-1)^2\nu(dw)dt
\le p[bT+\log C_0].                                      \tag{NPG10}
\]

Here \(C_0\ge1\) follows from \(G_0\ge\alpha\). This is an expected
same-law action bound, not a deterministic pathwise action premise for
a different conditional point-process experiment.

## 4. What the corresponding height transform actually is

If NPG1 holds from every birth of the common Markov family, as in the NRH
application, its transition kernels define a SUB-Markov transform

\[
Q^G_{s,t}f(z)=
e^{-b(t-s)}G(s,z)^{-1}
Q_{s,t}[G(t,\cdot)f](z).                                  \tag{NPG11}
\]

The supermartingale property gives \(Q^G_{s,t}1\le1\);
the Chapman--Kolmogorov identity follows by cancelling the intermediate
height factors. Missing mass is genuine killing. It must not be silently
renormalized at each time. On an alive finite prefix its density relative
to the original history is

\[
e^{-bt}G_t/G_0.
\]

At an actual surviving jump this density changes by the exact factor
\(r=G'/G\), so the alive jump compensator is \(q^G=q r\,\nu\,dt\).
This can be checked first on finite annuli using the original compensation
formula. The bound NPG7 makes the full local Hellinger integral finite.
The usual compensated-coordinate drift also changes; on a finite annulus
its increment is

\[
\int w\,1_{\{|w|\le1\}}q(t,z,w)[r(t,z,w)-1]\nu(dw).
                                                                    \tag{NPG12}
\]

One cannot retain zero symmetric drift by discarding this term.
After localizing in phase and height, the full small-mark integral is
absolutely finite by Cauchy--Schwarz:

\[
\int_{|w|\le1}|w|q|r-1|\,d\nu
\le
\left(\int q(\sqrt r-1)^2d\nu\right)^{1/2}
\left(\int_{|w|\le1}|w|^2q(\sqrt r+1)^2d\nu\right)^{1/2}.
\]

The second factor is locally finite by the actual continuous positive
height and the stable upper bound; integrate in time and use NPG7 for
the first factor. This gives a legitimate localized characteristic
formula, without a fictitious evenness claim.

The transform retains a positive alive mass for the prescribed initial
mixture:

\[
E[e^{-bT}G_T/G_0]
\ge e^{-bT}E[\alpha/G_0]
\ge e^{-bT}/C_0.                                           \tag{NPG13}
\]

The last inequality is Jensen's inequality for the positive \(G_0\).
This says that the sub-Markov transform is not entirely killed. It
supplies no spatial communication event.

The power transform obtained from \(G^p\) has alive density
\(e^{-pbt}(G_t/G_0)^p\), jump ratio \(r^p\), and additional killing
from the concave-power terms in NPG4. Its alive mass is at least
\(e^{-pbT}C_0^{-p}\), by the same argument. These are exact unnormalized
transforms; no terminally normalized probability law is identified with
them.

### 4.1. Bounded native errors DO transfer to a fixed power transform

The following refinement was independently supplied by root after the
first version. Put \(X_t=e^{-bt}G_t/G_0\). It is a nonnegative
supermartingale with \(X_0=1\). For any bounded actual stopping time
\(S\le T\), \(EX_S\le1\). If \(0\le W_S\le1\) is measurable at that
stopping time, the power-transform alive density gives exactly

\[
E^{G^p}[W_S;\ {\rm alive\ at}\ S]=E[X_S^pW_S]
\le (EX_S)^p
     (E W_S^{1/(1-p)})^{1-p}
\le (EW_S)^{1-p}.                                         \tag{NPG14}
\]

This is Hölder's inequality, with the actual unnormalized density
retained. It is stronger than estimating that density pointwise by a
power of \(1/\alpha\).

In particular OPS's original full-phase estimator gives

\[
E^{G^p}[|I-b^{\rm fine}(S,Z_S)|^2;\ {\rm alive\ at}\ S]
\le (4D)^{1-p}.                                          \tag{NPG15}
\]

The optimal posterior for the transformed alive population can only
improve this estimator's risk. At a deterministic time the same
argument transfers any bounded live-field fidelity estimate.
Conditioning the resulting finite measure on survival divides by
its alive mass, whose structural lower bound was proved above.

The original tag masses also stay positive on the alive measure.
If \(\pi_i=P(I=i)>0\), then \(E[G_0/\alpha\mid I=i]\le C_0/\pi_i\).
The proof of NPG13 conditional on the initial tag gives the lower bound
\[
P^{G^p}(I=i,\ {\rm alive\ at}\ T)
\ge e^{-pbT}C_0^{-p}\pi_i^{\,1+p}.                         \tag{NPG16}
\]

A moment version is equally direct: if \(E|Z_S|^\gamma\le C_\gamma\)
under the original law, then
\[
E^{G^p}[|Z_S|^{\gamma(1-p)};\ {\rm alive\ at}\ S]
\le C_\gamma^{\,1-p}.                                   \tag{NPG17}
\]
Thus a fixed \(p<1\) preserves bounded-label purity and a positive
moment, at weaker exponents, on the actual alive measure.

This does not erase killing from a full conservative-posterior ledger.
A single tag-blind cemetery state can itself lose information. Also,
conditioning a killed population on survival to a later terminal time
changes its future transition rule. NPG14--17 concern the exact alive
finite measures; they do not silently apply OPRT to a newly normalized
survival-conditioned family.

## 5. Scope relative to the research bottleneck

The action NPG8 is specific to multiplication by the actual positive
height ratio. In general:

- \(q^G(w)\ne q^G(-w)\);
- the upper and lower stable comparability constants for \(q^G\) need not
  be structural, since receiving height ratios can be large or small;
- the transform has killing and a changed truncation drift;
- for \(0<p<1\), bounded native errors transfer with the precise weaker
  exponent in NPG14--17; at \(p=1\), small \(L^1\) error alone does not
  provide the same conclusion.

In particular NPG is not a Kato action bound relative to a constant
stable row. FRC's exact frozen FPR calibration shows why: tiny folded
curvature can create order-one coefficient contrast while \(G'/G\)
stays close to one. A height transform close to the original row does
not remove that contrast.

The usable new conclusion is a genuine exponentially integrable
receiver-ratio action and its exact sub-Markov meaning, with all
compensators retained. A further comparison theorem would have to use
this transformed row and its killing/drift as they are, or prove
additional quantitative bounds. Neither uniform overlap nor the full
signed-current estimate is established here.

Version note: the preceding source (blob
34b5b7d15ba6bee28282644cef2bbfa30447c176) is preserved in
../versions/native_concave_power_ground_state_action_v1.md.
Section 4.1 records root's power-purity refinement; the exact clocks
and transform formulas in Sections 1--4 are unchanged.

