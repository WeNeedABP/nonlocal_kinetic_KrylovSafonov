# Additive reference profiles in the quadratic-action overlap criterion

Date: 2026-11-03. Author: /root/communication, following /root's
reference-profile observation.
Status: extension of frozen QGS; independent audit requested.

Read QGS at
communication_quadratic_row_action_overlap.md,
ad1d802c1564d3093962dcb832ca5fdcb73622fd,
with its independent audit
d6eea779d2403c6f0941be6a7fa7831aee1cc220.
The original note is unchanged.

## QAR1. The reference may be chosen at the incoming history

Retain QGS's exact original characteristics, compact incoming phase,
common physical terminal time \(T\), and remaining duration range
\([t_*,T_*]\). At the actual incoming history \(\mathcal F_S\), choose
a jointly measurable reference profile
\[
 a_{\rm ref}(\omega,t,w),\qquad
 \lambda_{\rm ref}\le a_{\rm ref}\le\Lambda_{\rm ref},\qquad
 a_{\rm ref}(t,w)=a_{\rm ref}(t,-w).
\]
The ENTIRE future profile as a function of \((t,w)\) must be
\(\mathcal F_S\)-measurable. After conditioning on that history it
is deterministic. Different histories and the two experiments
may choose different such profiles.

Assume the deterministic pathwise bound
\[
 \int_S^T\!\int|k_t(w)-a_{\rm ref}(t,w)|^2\nu(dw)dt\le B.
                                                               \tag{QAR1}
\]
It is not legal to set \(a_{\rm ref}\) equal to a realized future
row that was not known at \(S\). Conditional means or other
history-chosen forecasts are allowed as reference profiles, but
QAR1 for them remains a separate premise.

## QAR2. Likelihood and drift calculations are unchanged

Put \(Y=a_{\rm ref}/k\). Its compact positive range and
\[
 \int(Y-1)^2k\,d\nu dt\le B/\lambda
\]
give the compensated logarithmic likelihood and true conditional
martingale exactly as in QGS2. In particular
\[
 E_P[L_T\mid\mathcal F_S]=1,\qquad
 E_P[L_T^2\mid\mathcal F_S]\le e^{B/\lambda}.          \tag{QAR2}
\]
The reverse square moment is at most
\(e^{B/\lambda_{\rm ref}}\).

The small-mark drift correction is absolutely bounded by
\[
 \left[T_*\int_{|w|\le1}|w|^2\nu(dw)\right]^{1/2}\sqrt B.
\]
Evenness of both rows then makes its vector integral zero.
Under the proof measure \(Q=L_TP\), the conditional compensator
is \(a_{\rm ref}(t,w)\nu(dw)dt\), with zero drift and no continuous
martingale part. Conditional on the incoming history, this is an
additive process with independent, possibly nonstationary,
increments. No state regularity of the reference is needed.

## QAR3. The additive compact component is uniform over all references

The conditional full-phase characteristic exponent is
\[
 \int_S^T\!\int
 \{\cos[(\eta+(T-t)\xi)\cdot w]-1\}
                         a_{\rm ref}(t,w)\nu(dw)dt.
\]
Its real part is at most
\[
 -c\lambda_{\rm ref}
       \int_0^{T-S}|\eta+r\xi|^\sigma dr.
\]
The finite-dimensional norm inequality in QGS4 therefore gives
an integrable Fourier bound uniformly over all reference profiles
and all permitted durations. The conditional endpoint has a
continuous density with a uniform upper bound.

For the lower component, split the SAME fixed finite Gaussian-mark
source below \(\lambda_{\rm ref}\nu/2\) from every reference.
Conditionally on the incoming history, its clock and Gaussian
marks are independent of the remaining additive process.
Exactly one mark in each of QGS's two separated time windows
gives the same uniformly nonsingular Gaussian phase map.
The residual maximal estimate uses only
\(\Lambda_{\rm ref}\nu\).
Consequently every conditional reference endpoint density
dominates \(m_0 1_D\) on the same compact phase ball \(D\), with
one \(m_0>0\) depending only on the stated bounds, duration range,
and incoming compact set.

Mixing over history-dependent choices of the reference preserves
this lower component. There is no need for the two reference
profiles themselves to coincide.

## QAR4. Original same-calendar-time overlap and its limitation

The conditional likelihood preserves the incoming-history law.
Thus QGS's endpoint Jensen and Cauchy argument applies verbatim:
with \(m_{\rm ref}=m_0|D|\),
\[
 \boxed{\qquad
 \|P_0^T\wedge P_1^T\|
       \ge\frac12m_{\rm ref}^2e^{-B/\lambda}.
 \qquad}                                             \tag{QAR3}
\]
This is full-phase overlap at the common physical \(T\).
It remains valid after different true source times, provided
their actual remaining durations and incoming phases satisfy
the common bounds and their original future rows satisfy QAR1.

The estimate concerns the original endpoint laws. The auxiliary
additive processes identify a common reference component for
the proof; they do not replace the actual POSTfutures. No
uniform pointwise lower bound for the original densities is
asserted.

This formulation removes irrelevant deterministic time/mark
dependence from the action criterion: every row profile already
known at the incoming history has zero action relative to itself.
It does not remove unknown feedback on the future physical
history. The target permits that feedback with no quadratic
forecast-error bound, so QAR1 is still an additional hypothesis.
