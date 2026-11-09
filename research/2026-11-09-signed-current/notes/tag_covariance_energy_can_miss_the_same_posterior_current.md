# Tag covariance alone can miss the same-posterior current

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: TCM.
Status: **proved frozen-prior diagnostic; no native evolution claim**.

PMN shows that separate coefficient magnitudes can have a large
mark-diagonal observation action even when the binary current is zero.
The same defect persists for a quadratic *tag-contrast* potential.
The example below has a deterministic fine tag, so its zero-copy
binary risk is also zero. Its role is to distinguish tag contrast
from the actual posterior-curvature action. It does not exclude
CSM's curvature-selected experiment.

## 1. One common row and a fine deterministic tag

Work on the velocity circle with normalized Haar measure and the
stable observation semigroup
\[
\widehat{S_\tau f}(n)=e^{-\kappa\tau|n|^\sigma}\widehat f(n),
\qquad 0<\sigma<2,\quad\kappa>0.
\tag{TCM1}
\]
Real increment marks have measure
\(\nu(dw)=|w|^{-1-\sigma}dw\), with translations read periodically.
Choose \(0<\ell<L\), \(m=(\ell+L)/2\), and
\(0<\varepsilon<(L-\ell)/2\). For integers \(N\ge2\), let
\[
n_j=2^j,\quad m_N=2^{2N},\quad
I_N(v)=1_{\{\cos(m_Nv)>0\}},\qquad
J_j=\{n_j^{-1}\le |w|<2n_j^{-1}\},\quad1\le j\le N.
\tag{TCM2}
\]
The immutable tag is the deterministic function \(I_N(V)\) of a
Haar-distributed source velocity. Define one common pointwise row
\[
q_N(v,w)=m+\varepsilon I_N(v)\cos(n_jv)
       \quad(w\in J_j),\qquad q_N=m\quad\hbox{otherwise}.
\tag{TCM3}
\]
It is measurable, increment-even, and lies in \([\ell,L]\).
Dependence on the tag in TCM3 is entirely through the source phase:
this is not a pair of different rows for the two colors.

Write \(u_\tau=S_\tau I_N\), \(P_1=u_\tau\), \(P_0=1-u_\tau\).
For \(w\in J_j\), put \(b_{j,\tau}=S_\tau(I_N\cos(n_j\cdot))\).
The two conditional coefficient means and their difference are
\[
A_{0,w}=m,\qquad A_{1,w}=m+\varepsilon b_{j,\tau}/u_\tau,
\qquad\Delta A_w=\varepsilon b_{j,\tau}/u_\tau.
\tag{TCM4}
\]
These formulas are exact: the color-zero numerator of the
nonconstant coefficient is identically zero.

## 2. Uniform Fourier separation on the active scale interval

Set \(\delta_N=2^{-N\sigma}\). The Fourier series of \(I_N-1/2\)
uses only the odd multiples of \(m_N\), with coefficients bounded
by \(C/k\). Since \(n_j\le2^N\le m_N/2\), the nonleading
frequencies in \(I_N\cos(n_jv)\) have magnitude at least \(m_N/2\).
Consequently, uniformly for \(\delta_N\le\tau\le1\) and \(j\le N\),
\[
u_\tau=\tfrac12+e_\tau,\qquad
b_{j,\tau}=\tfrac12e^{-\kappa\tau n_j^\sigma}\cos(n_jv)
                    +f_{j,\tau},
\tag{TCM5}
\]
\[
\|e_\tau\|_\infty+\|f_{j,\tau}\|_\infty
+\frac{\|\partial_\tau e_\tau\|_\infty+
       \|\partial_\tau f_{j,\tau}\|_\infty}{m_N^\sigma}
+\sum_{k=1}^2m_N^{-k}\|\partial_v^ke_\tau\|_\infty
\le C e^{-c\tau m_N^\sigma}.
\tag{TCM6}
\]
For example the first bound follows by summing
\(\sum_{k\ge1}k^{-1}e^{-c\tau(km_N)^\sigma}\);
time or velocity differentiation only introduces polynomial factors
in \(k\), which are absorbed by reducing \(c\). The constants depend
on \(\sigma,\kappa\), not on \(N,j\). Since
\(\delta_Nm_N^\sigma=2^{N\sigma}\), all errors below vanish
exponentially in this latter quantity.

## 3. The quadratic tag-contrast action grows with the shell count

Fix \(a_0,a_1>0\), \(p=a_0+a_1<1\), and write
\[
R_\tau=P_0^{a_0}P_1^{a_1},\quad
U_\tau=u_\tau(1-u_\tau),\quad E_*=2^{-p}.
\]
Consider the explicitly tag-dependent quadratic functional
\[
V_w(\tau)=\int R_\tau U_\tau|\Delta A_w|^2\,dv .
\tag{TCM7}
\]
It vanishes outside the finite union of the shells. By TCM4--6,
on \(J_j\),
\[
V_w(\tau)=\frac{\varepsilon^2E_*}{8}
                 e^{-2\kappa\tau n_j^\sigma}
                    +O(e^{-c\tau m_N^\sigma}),
\]
\[
-\partial_\tau^{\rm obs}V_w(\tau)
=\frac{\kappa\varepsilon^2E_*}{4}
 n_j^\sigma e^{-2\kappa\tau n_j^\sigma}
                    +O(m_N^\sigma e^{-c\tau m_N^\sigma}).
\tag{TCM8}
\]
The superscript means that the physical mark label is held fixed.
The derivative includes the changes of both \(R_\tau\) and
\(U_\tau\); neither is silently frozen.

Use PMN's probability on physical marks,
\[
d\pi_\tau(w)=Z^{-1}\tau
 \min\{|w|^2/\tau^{2/\sigma},1\}\nu(dw).
\tag{TCM9}
\]
Its shell mass satisfies \(\pi_\tau(J_j)\ge c_\sigma>0\)
whenever \(2^{-j\sigma}\le\tau\le2^{-(j-1)\sigma}\).
Thus
\[
\int_{\delta_N}^1
  \left[-\int\partial_\tau^{\rm obs}V_w\,d\pi_\tau\right]d\tau
\ge c\varepsilon^2E_*N
       -C e^{-c2^{N\sigma}}.
\tag{TCM10}
\]
Meanwhile \(0\le\int V_wd\pi_\tau\le C\varepsilon^2E_*\)
uniformly in \(N\). The moving-mark derivative in PMN4 must
therefore have positive integrated action at least \(cN-C\).
All shell sums are finite. No infinite-label limiting interchange
is used.

## 4. The actual binary current on those scales is negligible

Let \(c_w=\operatorname{Cov}(I_N,q_N\mid O_\tau)\).
For \(w\in J_j\), \(c_w=\varepsilon(1-u_\tau)b_{j,\tau}\);
outside the shells it is zero. In particular \(|c_w|\le C\).
Let \(\bar q_w\) be the conditional total coefficient and retain
any fixed nonnegative deterministic-floor square. The paired
same-posterior current has the form
\[
T_w=2c_w d_w-(\bar q_w+c_0)e_w,\quad
d_w=\tfrac12\delta_w^2u_\tau,\quad
e_w=\tfrac12\sum_\pm
              [u_\tau(v\pm w)-u_\tau(v)]^2 .
\tag{TCM11}
\]
The bounds \(\ell\le\bar q_w\le L\) and TCM6 give
\[
|\delta_w^2u_\tau|
 \le C e^{-c\tau m_N^\sigma}\min(m_N^2|w|^2,1),
\]
\[
e_w\le C e^{-2c\tau m_N^\sigma}
                         \min(m_N^2|w|^2,1).
\tag{TCM12}
\]
Radial integration of the minimum is \(C_\sigma m_N^\sigma\).
Consequently the **full signed current, including its negative
squares and the entire real mark measure**, satisfies
\[
\int_{\delta_N}^1\int\!\int |T_w(\tau,v)|\,\nu(dw)\,dv\,d\tau
\le C e^{-c2^{N\sigma}}\longrightarrow0.
\tag{TCM13}
\]
Thus the large positive action in TCM10 cannot represent a
necessary amount of this actual current. It measures coefficient
contrast that the current posterior has no spatial variation to use.

Finally, \(S_\tau I_N\to I_N\) almost everywhere as \(\tau\downarrow0\).
Dominated convergence gives
\[
\lim_{\tau\downarrow0}\int U_\tau\,dv=0,\qquad
\lim_{\tau\downarrow0}\int R_\tau\,dv=0.
\tag{TCM14}
\]
So the diagnostic is not caused by a nonzero zero-copy label risk.

## 5. Scope

TCM disproves a proposed *generic payment* of positive quadratic
tag-contrast observation energies by a bounded normalized potential
without paying its moving-mark term. It supports using the actual
posterior curvature or increment in a selective functional.

The Haar prior in TCM2 is not asserted to be the time marginal of
the forward equation with row TCM3. No common near-bit classical
profile with a small native transport/collision ledger is supplied.
Therefore a signed physical-time native identity may exclude or
cancel this behavior. TCM is neither a counterexample to the target
Hölder theorem nor a no-go theorem for every current-weighted
potential.

Provenance: PMN, "probability_mark_normalization_retains_critical_label_action.md",
and CSM, "curvature_selected_mark_information_clock.md", in this
research window. The new ingredients are the common-row
fine-bit construction, the tag-contrast calculation, and the
simultaneous same-posterior current estimate TCM13.
