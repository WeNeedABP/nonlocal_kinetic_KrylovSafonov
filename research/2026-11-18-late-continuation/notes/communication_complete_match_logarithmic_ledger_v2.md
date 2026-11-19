# Complete matches, sharp-profile integrability, and the exact waiting cost

**CLR31 v2, 18 November 2026.** Author: /root/communication.
Status: auxiliary results and a conditional sharp-profile contradiction;
written proof, independent review requested. The numerical sign needed
for the unrestricted target is not established.

This note uses GLR31 v1, Git blob
8de2b9001d96e8e82d6328403cdba1079d772ecd, GTM31 v1,
a9c07831a18d79e9a32f6da072f7a46202b77465, and FTL31 v1,
cdfb1cfe575b51a297e2842734fbb6f6020c8980, in this window's notes
directory. All three have separate written reviews.
The inherited sharp-profile inputs are MRP,
24bf43568433987c8b6f000bae1ca60d227d8b25, its audit
15450747f135539d2ae4b766654532b2c57a0183, and STE,
a1de247bcedcfc1a67087f94cacc7252ab3a76b2, in
research/legacy-root/notes/2026-10-27a/.
Their statements and proofs were read at those versions.

## 1. The genuine full-tail geometric protocol

Use GLR31's deterministic physical stages

\[
 t_j=2^jt_0,\qquad [t_j,2t_j],
\]

and its common Galilean chart. Replace its one-shell common minorant
by FTL31's full-tail minorant on the selected compact. Retain a
constant fraction of that minorant when an exact smaller mass is
needed in the balanced survivor recursion.

The same proof gives actual survivor masses and moments

\[
 \delta_j+\eta S_j\le C\theta^j,\qquad
 0<\theta<1,\qquad \beta=-\log_2\theta>0.                 \tag{1}
\]

Let \(m_j=\delta_j-\delta_{j+1}\). These are the masses of disjoint
actual acceptance events; they sum to one in the infinite protocol.
The accepted position before its true mark is bounded by

\[
 |X_T-x_*-Tv_*|\le Q_Rt_j^{1+1/\sigma},                  \tag{2}
\]

and the receiving relative velocity has scale \(t_j^{1/\sigma}\).
FTL31's normalized variable \(U\) has the same distribution at
every stage:

\[
 \rho_\sigma(du)=
 \sigma(\sigma+1)(u-1)u^{-2-\sigma}{\bf1}_{\{u>1\}}du.
                                                               \tag{3}
\]

More precisely, for a fixed \(z\in(0,1/2]\) and fixed \(D_R\),
the absolute receiving relative velocity is
\(D_Rt_j^{1/\sigma}(U-z)\). Optional use of both signs does
not change (3). The actual lag has the envelope

\[
 \Delta_j\le t_j r_z(U),\qquad
 r_z(u)=\min\{1,(u-z)^{-1}\}.                             \tag{4}
\]

No independence of the actual receipt times is claimed. The joint
distribution of the *stage index and the variable in this envelope*
is exactly \(m_j\rho_\sigma(du)\), because each stage uses a
constant thinning of its explicit common label measure.

## 2. Passing unbounded sharp profiles through complete matching

For a fixed small exponent \(\alpha\), suppose \(U_\alpha\)
is the reflected sharp ancient profile and the given original
global laws make \(U_\alpha(t,X_t,V_t)\) a true martingale
on every finite deterministic time interval. The initial values
at the two exact anchors are zero and one.

STE gives, with one fixed constant \(C_s\),

\[
 |U_\alpha(z)-U_\alpha(z')|
       \le (1+C_s\alpha)d(z,z')^\alpha.                  \tag{5}
\]

In the common Galilean chart, a time \(t\in[t_j,2t_j]\)
and a phase obeying (2) with relative velocity of size
\(D_Rt_j^{1/\sigma}(u-z)\) satisfy

\[
 |U_\alpha(t,X_t,V_t)|
 \le C\,t_j^{\alpha/\sigma}(1+u^\alpha).                 \tag{6}
\]

Here and below constants are uniform for \(\alpha\) in a fixed
sufficiently small interval, and may depend on \(t_0\) and the
fixed normalized initial configuration. To see (6), compare to the
zero anchor in (5). The symmetric spatial term is
\(X_t-x_*-t(V_t+v_*)/2\), whose absolute value is at most
\(Ct_j^{1+1/\sigma}(1+u)\). The velocity term is bounded by
\(Ct_j^{1/\sigma}(1+u)\), and the time term by
\(Ct_j^{1/\sigma}\). This proves the estimate after raising
the gauge to \(\alpha\).

For \(\alpha<\sigma\), (3) has a finite \(\alpha\) moment.
Consequently (1) and (6) imply

\[
 \sum_{j\ge0}\int |U_\alpha(T_i,Z^i_{T_i})|\,d\pi_j
 \le C\sum_{j\ge0}\theta^j t_j^{\alpha/\sigma}<\infty
                    \quad\hbox{if }\alpha/\sigma<\beta. \tag{7}
\]

The actual unmatched fallback at \(H=t_N\) is also controlled.
Choose the exponent \(r\) in GLR31 with \(\alpha<r\). Its
nonnegative moment \(\Psi\) bounds the normalized velocity
to power \(r\) and the normalized position to power \(r\).
The same global sharp comparison therefore gives

\[
 \begin{split}
 \sum_i\int |U_\alpha(H,z)|\,d\nu_i^{(N)}
 &\le C H^{\alpha/\sigma}
       [\delta_N+\delta_N^{1-\alpha/r}S_N^{\alpha/r}]\\
 &\le C(2^{\alpha/\sigma}\theta)^N.
 \end{split}                                             \tag{8}
\]

The first inequality is Holder's inequality for an unnormalized
positive measure; zero mass causes no difficulty. Constants absorb
the fixed initial scale.

For each finite \(N\), honest bounded stopping and the original
martingale identity give the accepted-plus-fallback mean. The
fallback tends to zero by (8), and the accepted series converges
absolutely by (7). Thus the infinite first-acceptance laws preserve
the exact two initial means:

\[
 \int U_\alpha\,dP_0^\infty=0,\qquad
 \int U_\alpha\,dP_1^\infty=1.                            \tag{9}
\]

This fills the unbounded-profile integrability caveat in GTM31
for this particular protocol and the stated small exponent range.
It does not infer uniform integrability from almost-sure finiteness
of a stopping time alone.

### Availability of one global original realization

MRP is stated for each finite \(T\). For this use its proof
extends to one law on all finite times as follows. At fixed
\(\alpha\), take its laws for \(T=n\), retain their relaxed
control measures, and extend each law beyond \(n\) by any
admissible conservative stable continuation. On every fixed
interval \([0,k]\), the original maximal estimates, compact
containment, and control compactness in MRP3--4 are uniform in
\(n\ge k\). A diagonal tight subsequence on the locally cadlag
path/control space has one limit law. Each smooth test martingale
and the exact \(U_\alpha\) martingale pass on \([0,k]\) by
the same local uniform-integrability argument in MRP3--5. Taking
integer \(k\) proves the claims for every finite time. The
initial label and exact stable bounds are retained. This requires
no uniqueness or consistency of the originally chosen finite-time
laws. The spatial reflection used in MAP29 changes the transport
to \(X'=V\).

## 3. The exact logarithmic certificate

The accepted output pair has the same complete characteristic label,
so its spacetime gauge is exactly \(\Delta^{1/\sigma}\).
Combining (5) and (9), with \(q=\alpha/\sigma\), gives

\[
 1\le(1+C_s\alpha)\int\Delta^q\,d\pi^\infty
       \le A^q\int\Delta^q\,d\pi^\infty,\qquad
                         A=e^{\sigma C_s}.               \tag{10}
\]

The complete full-tail envelope from (3)--(4) yields

\[
 \int\Delta^q\,d\pi^\infty
 \le t_0^q\mathcal B_{\sigma,z}(q)
             \sum_{j\ge0}m_j2^{jq},                     \tag{11}
\]

where \(\mathcal B\) is FTL31 (12). Let \(J\) have probabilities
\(m_j\). The envelope's logarithmic expectation is exactly

\[
 \boxed{\quad
 L_{\rm env}
 =\log t_0-g_{\sigma,z}
              +(\log2)\sum_{j\ge1}\delta_j .
 \quad}                                                   \tag{12}
\]

Indeed \(EJ=\sum_{j\ge1}\delta_j\), and
\(E\log r_z(U)=-g_{\sigma,z}\). Formula (12) concerns the
explicit dominating envelope, not an asserted equality for the
actual lag. In particular

\[
                  \int\log\Delta\,d\pi^\infty
                            \le L_{\rm env}.             \tag{13}
\]

The left side is allowed to be minus infinity. The envelope itself
has exponential moments of its absolute logarithm for some
structural positive exponent: (1) controls the positive stage
part and (3) controls the negative tail part. Thus (11)'s right
side has the expansion, uniformly over the original admissible
laws,

\[
 1+qL_{\rm env}+O(q^2) \qquad (q\downarrow0).             \tag{14}
\]

If one can establish, uniformly along sharp exponents tending
to zero,

\[
                       \log A+L_{\rm env}\le-\kappa<0,    \tag{15}
\]

then (10)--(14) give a contradiction for small enough exponent.
This is a fully justified conditional closure criterion; all
own clocks and the whole receiving tail have been retained.

### A directly usable survivor bound

Write the mass/moment recurrences as

\[
 \delta_{j+1}\le(1-p)\delta_j+(p/R)S_j,\qquad
 S_{j+1}\le aS_j+C_1\delta_j,
 \quad R>C_1/(1-a).                                    \tag{16}
\]

Summing the two inequalities, using (1), gives

\[
 \sum_{j\ge0}\delta_j
 \le
 \frac{p^{-1}+S_0/[R(1-a)]}
      {1-C_1/[R(1-a)]}.                                 \tag{17}
\]

For detail, the first recurrence gives
\(\sum\delta\le1/p+(\sum S)/R\); the second gives
\(\sum S\le(S_0+C_1\sum\delta)/(1-a)\). Solving these two
scalar inequalities proves (17). Inserting (17) minus one into
(12) gives an explicit sufficient numerical condition for (15).
It is sharper than summing only the coarser geometric upper
bound in (1), but its sign has not been shown for every tuple.

Conversely this chosen protocol has \(m_j\le p\delta_j\), so
\(\delta_j\ge(1-p)^j\) and

\[
 L_{\rm env}\ge
       \log t_0-g_{\sigma,z}
                       +(\log2)\frac{1-p}{p}.            \tag{18}
\]

If the right side of (18) plus \(\log A\) is nonnegative,
Jensen's inequality shows that the *envelope certificate* in
(11) cannot be less than \(A^{-q}\) for any positive
\(q\) for which it is finite. This is not a lower bound
on the actual lag, and it does not exclude a better output
joining or a sharper lag estimate.

## 4. Changing deterministic stage lengths and receiving cutoffs

The waiting cost is not an artifact of the doubling schedule.
Here is a precise version for a wider class of the same certificates.

Take deterministic ages \(t_j>0\) and durations

\[
 h_j=k_jt_j,\qquad t_{j+1}=(1+k_j)t_j,\qquad k_j>0.        \tag{19}
\]

At stage \(j\), select equal original populations from the
fixed normalized compact

\[
 |X_{t_j}-x_*-t_jv_*|\le R_x t_j^{1+1/\sigma},\qquad
 |V_{t_j}-v_*|\le M_v t_j^{1/\sigma},                    \tag{20}
\]

where \(R_x>0\). Choose any quiet-event failure allowance
\(0<\chi_j<1\), using threshold
\((C_*h_j/\chi_j)^{1/\sigma}\) in (1) of FTL31.
Let \(n_s=1\) or \(2\) according as one or both signs are used.
The unthinned full-tail offer per selected unit mass is exactly

\[
 p_0(k,\chi)=
 \frac{n_s(1-\chi)\lambda}
      {2^\sigma\sigma(\sigma+1)}
 \,k\left[M_v+(C_*k/\chi)^{1/\sigma}+R_x/k\right]^{-\sigma}.
                                                               \tag{21}
\]

One may further restrict the normalized receiving variable to
\(U\ge L\ge1\) and then use a constant additional thinning.
The retained tail fraction is

\[
 S_\sigma(L)=
  (\sigma+1)L^{-\sigma}-\sigma L^{-\sigma-1}.             \tag{22}
\]

Thus any such accepted stage mass satisfies

\[
 m_j\le p_j\delta_j,\qquad
 p_j=p_0(k_j,\chi_j)S_\sigma(L_j).                        \tag{23}
\]

Its normalized logarithmic lag gain is at most

\[
 g_j\le
 \mathbb E[\log U\mid U\ge L_j]
 \le \log L_j+g_{\max},\qquad
          g_{\max}=\frac1\sigma+\frac1{\sigma+1}.         \tag{24}
\]

For the last inequality, integrate the survival function (22):
the conditional excess over \(\log L\) is

\[
 \frac{(\sigma+1)/\sigma-\sigma/[(\sigma+1)L]}
      {\sigma+1-\sigma/L},
\]

which is decreasing for \(L\ge1\) and equals \(g_{\max}\) at one.
Allowing additional retention depending on \(U\) does not improve
this tradeoff at fixed retained mass: among weights between zero and
one with that mass, retaining the largest \(U\) maximizes its
integral of \(\log U\). This follows directly by subtracting the
threshold weight and multiplying by \(\log U-\log L\).

Assume this modified protocol actually matches total mass one and
has a finite positive moment of its deterministic right-stage endpoint
\(t_{J+1}\). Also assume that its offer bounds are uniformly below
one, as ensured by \(P_*<1\) in (27). These hypotheses are explicit;
no new recurrence proving them for arbitrary (19) is being claimed.
They justify the survivor telescoping identity

\[
 L_{\rm env}
 =\log t_0+
   \sum_{j\ge0}\delta_{j+1}\log(1+k_j)
   +\sum_{j\ge0}m_j(\log k_j-g_j).                      \tag{25}
\]

It follows either by summing the possible stage indices, or by first
using a fallback at \(t_N\) and then noting
\(\delta_N\log t_N\to0\). The finite moment makes this last step
valid. Positive logarithms of the stage duration are bounded by those
of its right endpoint. For small \(k\), the mass bound
\(m_j\le C_A\lambda\delta_j k_j^{1+\sigma}\), together with
\(k^\sigma\log(1/k)\le C_\sigma\), bounds the negative duration
terms by a constant times \(\sum\delta_j k_j\) on \(k_j\le1\).
This sum is finite because \(\delta_j\le\delta_{j+1}/(1-P_*)\)
and \(k\le2\log(1+k)\). The receiver-cutoff terms obey the same
bound, since \(S_\sigma(L)\log L\) is uniformly bounded; for
\(k_j\ge1\) use \(p_0\le P_*\) and the finite logarithmic-age
budget. Thus the sums in (25) are well-defined. The bounds below also
control these terms directly in their stated high-contrast regime.

From (23), \(\delta_{j+1}\ge m_j(1-p_j)/p_j\) whenever
\(m_j>0\). Therefore

\[
 L_{\rm env}\ge
 \log t_0-g_{\max}
 +\inf_{k>0,\ 0<\chi<1,\ L\ge1}
 \left\{\frac{1-p}{p}\log(1+k)+\log k-\log L\right\},
 \quad p=p_0(k,\chi)S_\sigma(L),                         \tag{26}
\]

provided \(p<1\). This is an exact numerical obstruction
for these envelope certificates, rather than an assertion about
the optimal physical coupling.

### A uniform high-contrast lower bound for (26)

The full-tail calculation itself gives, independently of the
compact velocity radius and of \(\chi\),

\[
 p_0(k,\chi)\le C_A\lambda k^{1+\sigma},\qquad
 C_A=\frac{n_s}{2^\sigma\sigma(\sigma+1)R_x^\sigma},
\]
\[
 p_0(k,\chi)\le
 P_*=\frac{n_s\lambda}
           {2^{\sigma+2}\sigma(\sigma+1)C_*}.            \tag{27}
\]

The second inequality uses \(\chi(1-\chi)\le1/4\). Suppose
\(P_*<1\) and put

\[
 a_*=\frac{1-P_*}{2(\sigma+1)C_A\lambda},\qquad
 b_*=\frac{(1-P_*)\log2}{(\sigma+1)P_*}.                 \tag{28}
\]

If \(\sigma a_*\ge1\) and \(\sigma b_*\ge1\), then the infimum
in (26) is at least \(\min(a_*,b_*)\).

Indeed, for \(0<k\le1\), use
\(\log(1+k)\ge k/2\), (22), and (27). The expression in braces
is at least

\[
              a_*(L/k)^\sigma-\log(L/k)\ge a_*,
\]

because \(L/k\ge1\) and the displayed function is increasing
on that interval under the stated condition. For \(k\ge1\),
drop the nonnegative \(\log k\) and use \(\log(1+k)\ge\log2\).
The same expression is at least

\[
                       b_*L^\sigma-\log L\ge b_* .
\]

At a fixed upper intensity and fixed normalized compact,
\(a_*\) and \(b_*\) grow as \(\lambda^{-1}\) when the
lower intensity decreases. In particular whenever

\[
 \log(A t_0)-g_{\max}+\min(a_*,b_*)\ge0,                 \tag{29}
\]

no change of deterministic stage ratios, quiet thresholds, or
receiving-tail cutoffs within this class makes its lag-envelope
certificate contradict the sharp normalization.

This obstruction is deliberately narrow. It does not upper-bound
the common mass available in the full original record laws, which
can exceed the explicit minorant. It does not exclude a better
pairing inside a label, a smaller actual lag than (4), an adaptive
return-time protocol, a field-dependent native source balance, or
a genuine same-clock overlap argument. It shows exactly why the
new conditional tail gain cannot simply be repeated with its
waiting cost omitted.

## 5. Remaining mathematical action

There are now two distinct, concrete possibilities: improve the
actual accepted lag below this geometric envelope, or use the
sharp field/native deficit to pay waiting more favorably than
the unconditional surviving-mass ledger. A qualitative claim
that small exponents or many retries alone eliminate the waiting
term is insufficient; equations (12), (25), and (29) retain it.
The all-order target remains unresolved.

## Version and refinement record

Version 1 remains preserved at communication_complete_match_logarithmic_ledger.md,
blob 794a3c983baa85e13552cd3e61f5c0104e62ee7e. This version makes the
right-stage-endpoint moment and logarithmic integrability premises in
section 4 explicit, following the independent reviewer
/root/alternative. Equations (11)--(29) deliberately concern the
coarse velocity-only envelope (4). The reviewer has separately
improved it using the intercept coordinate in RTI31,
alternative_full_tail_receipt_time_intervals.md, blob
22aada2c303a7074e1aeb9b0e5f94672b5f83172. That sharper envelope has an
additional conditional logarithmic gain. The numerical obstructions
here do not claim to cover that improvement without revising the
corresponding gain bound.

