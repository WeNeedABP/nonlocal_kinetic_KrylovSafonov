# Quadratic row action gives quantitative same-time overlap

Date: 2026-11-03. Author: /root/communication.
Status: conditional original-law theorem; independent audit requested.

This extends inherited FDG's finite \(L^1(\nu)\) row-difference criterion
to a deterministic pathwise quadratic action. It also gives a quantitative
FULL-PHASE overlap at one common physical time, uniformly over compact
incoming phases and a positive range of remaining durations. The
criterion therefore synchronizes RTC entrances even if their source
times have different conditional laws.

The additional action bound is not implied by the target hypotheses.
The original unrestricted research problem is not resolved here.

## QGS1. Exact characteristics and the extra premise

Put \(\nu(dw)=|w|^{-d-\sigma}dw\), \(0<\sigma<2\).
On an actual incoming history at a stopping time \(S\), let the ORIGINAL
velocity have no continuous martingale part, zero drift relative to
\(\chi(w)=w1_{\{|w|\le1\}}\), and jump compensator
\[
                    k_t(w)\nu(dw)dt,\qquad S<t\le T,
\]
where
\[
 \lambda\le k_t(w)\le\Lambda,\qquad k_t(w)=k_t(-w).
                                                               \tag{QGS1}
\]
The row may depend on the whole retained past, including an initial tag.
No Markov assumption or receiving symmetry is imposed.
The actual position satisfies \(X_t=X_S+\int_S^tV_rdr\).

Fix one deterministic \(a_0>0\), for example \(a_0\in[\lambda,\Lambda]\).
The additional assumption is the PATHWISE bound
\[
 \boxed{\quad
 \mathcal A_{S,T}:=\int_S^T\!\int
              |k_t(w)-a_0|^2\nu(dw)dt\le B
 \quad\text{almost surely},
 \quad}                                             \tag{QGS2}
\]
with one deterministic finite \(B\). It is enough that this bound
holds under each actual conditional incoming-history law under study.
It is not replaced below by a bound on \(E\mathcal A_{S,T}\).

The extension beyond finite total-rate differences is nonempty. For
example, take \(\sigma/2<\gamma\le\sigma\) and
\(k_t(w)=a_0+c_t\min(|w|^\gamma,1)\), with an arbitrary bounded
predictable scalar \(c_t\) small enough to retain QGS1. Its quadratic
small-mark integral is finite because \(2\gamma>\sigma\), while
its absolute row difference is infinite whenever \(c_t\ne0\).
No regularity of \(c_t\) in the retained state or history is required.

For the quantitative endpoint result, assume
\[
 T-S\in[t_*,T_*],\quad t_*>0,\qquad
 (X_S,V_S)\in K
                                                               \tag{QGS3}
\]
almost surely, where \(K\subset\mathbb R^{2d}\) is one fixed compact
set. The incoming times may differ between experiments, but \(T\)
is the SAME physical terminal time.

## QGS2. An infinite-activity likelihood with controlled moments

Write
\[
 Y_t(w)=a_0/k_t(w),\qquad H_t(w)=Y_t(w)-1.
\]
The ratio is bounded above and bounded away from zero, and
\[
 \int_S^T\!\int H_t(w)^2 k_t(w)\nu(dw)dt
       \le B/\lambda.                               \tag{QGS4}
\]
Let \(N(dt,dw)\) be the actual velocity jump measure. The compensated
integral \(M=\int H(N-k\nu dt)\) is square-integrable on the interval.
Its stochastic exponential \(L=\mathcal E(M)\), started at \(L_S=1\),
has the exact logarithm
\[
 \log L_t
 =\int_S^t\!\int\log Y_r(w)(N-k\nu dr)
  +\int_S^t\!\int[\log Y_r(w)-Y_r(w)+1]k_r(w)\nu(dw)dr.
                                                               \tag{QGS5}
\]
Both terms are finite: on the fixed compact positive range of \(Y\),
\(|\log Y|^2+|\log Y-Y+1|\le C|Y-1|^2\).
Thus \(0<L_t<\infty\) on this finite interval. Absolute summability
of \(\log Y\) over individual jumps is not assumed.

For any \(p>1\), the jump formula for \(L^p\) has drift
\[
 L_{t-}^p c_p(t)dt,\qquad
 c_p(t)=\int[Y_t^p-1-p(Y_t-1)]k_t\,d\nu.
\]
The scalar Taylor remainder is nonnegative and at most
\(C_p(Y-1)^2\). Hence \(\int_S^T c_p(t)dt\le C_pB\).
After localization,
\(e^{-\int_S^tc_p}L_t^p\) is a positive local martingale.
Its supermartingale inequality gives
\[
 E_P[L_t^p\mid\mathcal F_S]\le e^{C_pB}.
                                                               \tag{QGS6}
\]
The resulting uniform integrability removes the localizations,
proves that \(L\) is a true martingale, and gives
\[
 E_P[L_T\mid\mathcal F_S]=1.
\]
For \(p=2\), the Taylor remainder is exactly \((Y-1)^2\), so the
particularly useful bound is
\[
 \boxed{\quad E_P[L_T^2\mid\mathcal F_S]\le e^{B/\lambda}.\quad}
                                                               \tag{QGS7}
\]
Define \(Q\) by \(dQ=L_TdP\). Strict positivity gives equivalence
on the finite horizon. The entire incoming-history distribution,
not just its phase marginal, is unchanged.

## QGS3. The actual drift correction is finite and cancels

The jump product formula, tested first on finite annuli, identifies
the \(Q\)-compensator as
\[
                      Y_tk_t\,\nu(dw)dt=a_0\nu(dw)dt.
\]
This can also be read directly from the product of \(L\) with a
compensated jump-count test; the cross jump cancels precisely the
added \((Y-1)k\) compensator.

The small-mark drift correction is absolutely integrable:
\[
 \begin{split}
 &\int_S^T\!\int_{|w|\le1}
       |w|\,|a_0-k_t(w)|\,\nu(dw)dt\\
 &\quad\le
 \left[(T-S)\int_{|w|\le1}|w|^2\nu(dw)\right]^{1/2}
                    \mathcal A_{S,T}^{1/2}<\infty.
 \end{split}                                        \tag{QGS8}
\]
The last stable integral is finite because \(\sigma<2\).
At almost every time, the integrand vector
\(w(a_0-k_t(w))\) is odd, so its integral is exactly zero.
Thus the changed velocity still has zero canonical drift and no
continuous martingale part.

Under \(Q\), \(V_t-V_S\) therefore has the deterministic stable
characteristics \(a_0\nu\), relative to the full retained filtration.
The bounded exponential test and its deterministic characteristic
exponent show directly that its increments are independent of the
incoming history and of the past. Iteration gives the additive
stable process; no Markov selection or strong-solution uniqueness
is inserted.

The reverse density \(R=L^{-1}\) has relative jump ratio \(Y^{-1}\)
under \(Q\), and
\[
 \int_S^T\!\int(Y^{-1}-1)^2 a_0\,d\nu dt
                        =\mathcal A_{S,T}/a_0\le B/a_0.
\]
The same argument gives reverse conditional \(p\)-moment bounds.
In particular
\[
 E_Q[R_T^2\mid\mathcal F_S]\le e^{B/a_0}.             \tag{QGS9}
\]
These bounds apply to the ORIGINAL laws by a change-of-measure
identity; no original future is replaced in the final conclusion.

## QGS4. A uniform positive additive full-phase component

For a remaining duration \(\tau\in[t_*,T_*]\), the additive
endpoint increment has characteristic function
\[
 \exp\!\left[-c_{d,\sigma}a_0
              \int_0^\tau|\eta+r\xi|^\sigma dr\right].
                                                               \tag{QGS10}
\]
Compactness on the unit sphere of \((\tau\xi,\eta)\) gives
\[
 \int_0^\tau|\eta+r\xi|^\sigma dr
      \ge c\tau(|\eta|^\sigma+\tau^\sigma|\xi|^\sigma).
\]
Indeed the integral on \([0,1]\) can vanish only if both vectors
vanish. Fourier integrability yields a continuous full-phase
density, uniformly bounded for the stated duration range.

Its strict positive compact lower component can be seen without
a rough-coefficient heat-kernel theorem. Split from \(a_0\nu\)
a fixed finite even Gaussian-mark source
\(\lambda_G\gamma_d(w)dw\); choose \(\lambda_G>0\) small so this
is at most half the stable row.
Require exactly one such mark in each of
\([\tau/8,\tau/4]\) and \([5\tau/8,3\tau/4]\), and no others.
This event has uniformly positive probability for
\(\tau\in[t_*,T_*]\).

Conditionally on its times \(r_1,r_2\), the two independent Gaussian
marks produce
\[
 (\Delta X,\Delta V)
   =((\tau-r_1)w_1+(\tau-r_2)w_2,\ w_1+w_2).
\]
The determinant of this map is \((r_2-r_1)^d\).
Its singular values are bounded above and away from zero uniformly
over the two time windows and the duration range. Its Gaussian
density has a common positive lower bound on every fixed compact
phase ball.

The independent residual additive phase increment stays in one
fixed compact ball with probability at least one half, uniformly
over \(\tau\le T_*\), by the stable upper maximal estimate.
Convolution with that residual, followed by the bounded shift
\((X_S+\tau V_S,V_S)\) for \((X_S,V_S)\in K\), proves:
for any fixed bounded phase ball \(D\) of positive volume there
is \(m_0>0\), depending only on the stated data, such that every
additive endpoint density satisfies
\[
                         q_i(z)\ge m_0,\qquad z\in D.
                                                               \tag{QGS11}
\]
Mixing over incoming histories and remaining durations preserves
the same lower bound. Put \(m_{\rm ref}=m_0|D|>0\);
necessarily \(m_{\rm ref}\le1\).

## QGS5. Quantitative overlap of the ORIGINAL endpoint laws

Take any two original experiments satisfying QGS1--3 with the same
parameters, and flatten each only for the proof above.
Let \(P_i^T\) and \(Q_i^T\) be their original and additive
FULL-PHASE endpoint laws at the common physical \(T\).
They are equivalent, and the additive densities are strictly
positive. Thus the original endpoint laws have densities \(p_i\),
positive almost everywhere; this is not a uniform pointwise
lower-density assertion.

Conditional expectation and Jensen applied to the forward
likelihood give
\[
 \int\frac{q_i(z)^2}{p_i(z)}dz
   =E_{P_i^T}\!\left[
         E_{P_i}[L_T\mid (X_T,V_T)]^2\right]
   \le E_{P_i}L_T^2
   \le e^{B/\lambda}.                               \tag{QGS12}
\]
Let \(\rho_{\rm ref}=m_01_D\), which is below both \(q_i\).
Since \(1/\min(p_0,p_1)\le1/p_0+1/p_1\), Cauchy--Schwarz yields
\[
 \begin{split}
 m_{\rm ref}^2
 &\le\left(\int_D\min(p_0,p_1)\right)
         \left(\int_D\frac{\rho_{\rm ref}^2}{\min(p_0,p_1)}\right)\\
 &\le2e^{B/\lambda}\int_D\min(p_0,p_1).
 \end{split}
\]
Consequently
\[
 \boxed{\quad
 \|P_0^T\wedge P_1^T\|
       \ge \frac12m_{\rm ref}^2e^{-B/\lambda}>0.
 \quad}                                             \tag{QGS13}
\]
This is a genuine common physical-time, full-phase component of
the ORIGINAL laws. The component itself may depend on the two
laws. No fixed pointwise Lebesgue minorant for every original row
is asserted.

Projection gives the same lower overlap for their spatial
endpoint laws. If the hypotheses hold uniformly at every terminal
time in a fixed interval, integration gives a time-position
occupation overlap bound as well.

## QGS6. Exact restart and RTC synchronization scope

The argument is valid after an actual stopping history, including
a true source POSThistory, provided QGS2 holds on that actual
remaining future with one deterministic \(B\), and QGS3 supplies
a compact incoming phase and a remaining duration bounded below.
It also applies to mixtures of such histories. The likelihood
preserves their entire initial distribution.

In particular two retained RTC source entrances can occur at
different physical times. If both occur before \(T-t_*\), their
incoming phases lie in one compact set, and their ORIGINAL
postsource futures satisfy the uniform action budget, QGS13
synchronizes their final laws at \(T\). It does not first identify
their conditional source-clock laws. The calendar time and the
actual remaining future are retained throughout.

This is the concrete sufficient condition missing from the
unrestricted RTC application. Uniform ellipticity and increment
evenness alone allow
\(\int|k_t-a_0|^2d\nu=\infty\), especially through persistent
small-scale modulation. They do not supply QGS2. The SRS and STS
calibrations are consistent with that distinction.

A mere bound on \(E\mathcal A_{S,T}\) has not been substituted for
the pathwise budget: the exponential moment proof above uses
\(\mathcal A_{S,T}\le B\) before expectation. Finite action almost
surely or a uniform conditional expected remaining action are
separate weaker hypotheses and require separate arguments.
No BMO or reverse-Hölder extension is asserted here.

## Exact inherited comparison

FDG, ../2026-10-28-window/reset_trace_finite_difference_girsanov_overlap.md,
58483b2c8a38aed7e6c931d1e51c304f8ab0a0f3, was read completely.
It proves qualitative actual occupation overlap under a deterministic
finite \(L^1(\nu)\) row-difference bound, including its drift and
initial-history conventions. Because the row difference is bounded,
that premise implies QGS2. QGS allows square-integrable differences
that need not be integrable and adds the quantitative full-phase
same-time/restart conclusion.

RTC, alternative_reset_time_coarea_minorant.md,
02c6a364cb7de2cd241869dbb33a5e6c15329d2e, and its audit
7d5d57cbb91f35da53a5884b23554a9c03c9acb6, supply only the
entrance geometry; they do not supply the new quadratic action.
