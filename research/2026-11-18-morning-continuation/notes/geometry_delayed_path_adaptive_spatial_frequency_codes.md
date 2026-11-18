# Sharp physical delay for path-adaptive spatial Fourier observations (DWC29)

Let one actual original kinetic law run through a buffered strip
\(I=[a,H]\). Observe \(U\) uniformly in \(I\), independently of the
unconditioned path. Put \(\gamma=1+1/\sigma\) and \(s_*=\gamma^{-1}\).
Fix spatial frequencies \(|k_1|\ge1,\ |k_{j+1}|\ge Q|k_j|\)
with \(Q>1\). The schedules below may depend on the actual path at
a time strictly **before** the observation, including its starting
history and all its rough previous dynamics.

For a nonincreasing deterministic sequence of allowed delays \(h_j\)
write \(\mathcal F_{(t-h_j)_+}\) for the information available to
coefficient \(a_j(t)\), with \(|a_j|\le1\). Take jointly measurable
nonanticipating functionals of \((t,\text{path up to }(t-h_j)_+)\),
and analogously any additional randomness from that filtration.
Equivalently for the conditional proof below require that their
restriction to each deterministic \(t\)-interval with a common
upper cutoff \(u\) be jointly measurable in \(t\) and
\(\mathcal F_u\). Put
\(Z_j(t)=\operatorname{Re}(a_j(t)e^{ik_j\cdot X_t})\).

## 1. Conditional decay on the delay scale

SVP29 gives structural \(b>0,C\) such that for a segment starting
at deterministic \(u\), with its past conditioned, and length
\(0<L\le1\),
\[
 L^{-1}\int_u^{u+L}
    |E[e^{i\xi\cdot X_t}\mid\mathcal F_u]|dt
       \le C(1+|\xi|L^\gamma)^{-b}.                                 \tag{1}
\]
Indeed use the independent conditional pair calculation for the
squared spatial mode followed by Cauchy–Schwarz, after the kinetic
rescaling by \(L\) and subtraction of the initial ballistic phase.
Initial moments are unnecessary. The regular conditional future laws
retain the true stable bounds; as usual one can work on their
canonical path realization, or in a filtration admitting such
conditional kernels. The constants in the squared mode estimate
are uniform in the past.

If a bounded factor \(A(t)\) is measurable at least \(h\) before
\(t\), partition \(I\) into deterministic bins with lengths
comparable to \(h\) and at most \(h\), for \(h\) smaller than
\(\min(1,|I|)\). On each bin \([u,u+L]\) the entire time-indexed
factor is measurable with respect to the bin-start history.
Condition on it, apply (1) to the actual future, and sum. Thus
\[
 \left|E[A(U)e^{i\xi\cdot X_U}]\right|
       \le C\|A\|_\infty(1+|\xi|h^\gamma)^{-b}.                    \tag{2}
\]
For larger delays use a fixed smaller one. This estimate bounds the
actual joint weighted observation even when the factor varies
arbitrarily with the past.

## 2. Exponential exclusion and sparse selection from the eligible past

Assume, for fixed \(c>0,\ 0\le a_1<s_*\), that
\[
                    h_j\ge c|k_j|^{-a_1}.                           \tag{3}
\]
For any real \(|u_j|\le u_*\) there are \(u_*,C>0\), independent
of the number or choice of these adapted coefficients, such that
\[
      E\exp\!\left(\sum_{j=1}^N u_j Z_j(U)\right)
                             \le C\exp(C\sum_{j=1}^N u_j^2).         \tag{4}
\]
For \(Q>3\), repeat the finite positive product expansion of WFC29
(blob \(305610801cf2bc4bd93c7c044043d8ee815c8f69\)).
A term with largest index \(n\) has spatial frequency at least
\(c_Q|k_n|\). Its entire coefficient, the product of true past
amplitudes or their conjugates, is measurable at least \(h_n\)
ahead of observation. Estimate (2) supplies decay
\(C |k_n|^{-b(1-a_1\gamma)}\). This is exponential in its largest
index. The sum of all coefficient envelopes for this index is
bounded by \(|u_n|(1+u_*)^{n-1}\). Choose \(u_*\) small enough and
sum. The pointwise bound by the positive product times
\(\exp(C\sum u_j^2)\) proves (4). As before a fixed arithmetic
splitting of the index sequence and Hölder's inequality handle
\(1<Q\le3\).

In fact one may take the **first \(M\) eligible indices of any
prescribed time-and-history selection rule**, padding with zero if
there are fewer. Let \(I_j^M(t)\) mark these indices. Raw membership
of index \(j\) must have its same delay \(h_j\); the truncation at
rank \(M\) uses only earlier memberships, so is still available at
that delay. A time-only selection is always eligible, regardless of
how sparse or complicated its infinite schedule is. Rank-dependent
phases are allowed if they are known at that delay. In the product
proof with a common tilt \(u\), replace \(Z_j\) by \(I_j^M Z_j\).
The positive product bound stays uniform in the upper index \(N\)
while its pointwise quadratic prefactor is at most \(\exp(Cu^2M)\),
because at most \(M\) terms occur. For a ratio \(Q\le3\), apply
Hölder to the finitely many *products* after forming that pointwise
prefactor, or apply the same finite splitting bound to the
subsequences with each count at most \(M\). This yields
\[
 E\exp\!\left(u\sum_{j\ge1} I_j^M(U)Z_j(U)\right)
                              \le C e^{C u^2M},\qquad |u|\le u_* .   \tag{5}
\]
The infinite statement follows by Fatou from partial sums; their
padded count is always bounded by \(M\). Thus the probability of an
absolute selected-rank mean over \(M\) above \(z\in(0,1]\) is at
most \(C\exp[-cM\min(z^2,u_*z)]\). In particular the selected
means tend to zero almost surely on the event of infinitely many
selections. This applies to an unrestricted *time-dependent*
subsequence of a fixed lacunary master, as in the per-cut subsequence
in CFT29, without paying for a menu of schedules. Conditioning this
same joint experiment at entropy \(o(M)\) preserves vanishing mean
absolute signal, by (5) and the entropy variational inequality.

## 3. The critical delay and the scale immediately above it

For the unselected mean under the same hypotheses, condition (3)
can be weakened for \(L^2\) cancellation to
\[
                       |k_n|h_n^\gamma\longrightarrow\infty.       \tag{6}
\]
For \(m<n\) the signed differences and sums of \(k_m,k_n\) have
length at least \(c_Q|k_n|\). Apply (2) to each pair with common
delay \(h_n\). For bounded coefficients the squared mean is bounded
by
\[
 C/N+C N^{-2}\sum_{n=1}^N n(1+|k_n|h_n^\gamma)^{-b},
\]
which tends to zero. If this last decay factor is polynomial in \(n\),
the same polynomial-subsequence argument as WFC29 yields almost-sure
convergence. No uniform exponential bound is asserted from (6) alone.

At \(h_n=c|k_n|^{-s_*}\) an admissible true-past choice already
sustains a nonvanishing mean for the constant stable row. Take on
the buffered observation strip
\[
 a_n(t)=\exp[-ik_n\cdot(X_{t-h_n}+h_n V_{t-h_n})]
\]
for all large \(n\). Its phase removes the genuine previous
ballistic forecast. Conditional on that past the remaining spatial
increment is \(\int_{t-h_n}^t(t-r)dV_r\), whose constant-row stable
characteristic at \(k_n\) is
\(\exp[-c'|k_n|^\sigma h_n^{1+\sigma}]
=\exp[-c' c^{1+\sigma}]>0\). Hence the normalized mean cannot
converge to zero in probability. For arbitrary original predictable
rows a sufficiently small fixed \(c\) still gives a positive
uniform mean, by the true maximal probability bound at this forecast
scale and the elementary estimate for the cosine within a small
fixed phase error. This endpoint example is an adaptive forecast
observation, not an immutable spatial label or a singular ordinary
spacetime law.
