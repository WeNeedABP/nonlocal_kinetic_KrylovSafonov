# The actual Doob law retains a small native label drift and bracket

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NDT31**, version 1.
Status: complete proposed auxiliary transfer lemma; independent audit
requested. It does not supply the remaining signed coefficient estimate.

This transfers the native clipped-label semimartingale estimates onto
DBC31's **actual** common Doob law. The new velocity row is asymmetric.
The proof retains its complete compensated drift correction; it does
not import the original even-row drift formula onto the changed law.

## 1. Exact original and changed laws

Fix the classical stage, positive alpha, theta, and finite strip.
Let \(P\) be the original common CPB law, stopped at its true box exit
\(\tau_j\). Its immutable bit is \(I\). Let

\[
 f_t=\operatorname{clip}_{[0,1]}
       W_j(t\wedge\tau_j,Z_{t\wedge\tau_j})
       =f_0+M_t^P+B_t^P.
 \tag{NDT1}
\]

The literal receiving value is retained. CPB11 gives, with
\(\varepsilon_j=C_H\alpha+o_j(1)\),

\[
 \mathbb E_P|f_0-I|+
 \sup_{t\le H}\mathbb E_P|f_t-I|+
 \mathbb E_P\operatorname{TV}(B^P;[0,H])+
 \mathbb E_P[M^P]_H\le C\varepsilon_j.
 \tag{NDT2}
\]

Constants can be absorbed into \(\varepsilon_j\) below. The clipped
drift is continuous predictable; all its clipping/Tanaka compensators
are included. There is no continuous martingale part. Consequently

\[
 [M^P]_H=\sum_{t\le H}(\Delta f_t)^2,\qquad
 \mathbb E_P\sum(\Delta f)^2
  =\mathbb E_P\int_0^{H\wedge\tau_j}\int
                     q(\delta_w f)^2\nu(dw)dt
  \le\varepsilon_j .
 \tag{NDT3}
\]

Use DBC31's source-absorbed common positive exponential \(h\), its
literal positive stopped receiver, and its bounded density

\[
 {d\mathbb Q\over dP}=D_H,\qquad
 D_t={h_t\over m_0}e^{-C_t}\le {1\over m_0},\qquad
 m_0=\mathbb E_P h_0\ge e^{-C_H\theta-o_j(1)}.
 \tag{NDT4}
\]

The actual receiving multiplier is \(s=h'/h\), so under \(\mathbb Q\)
the pre-exit jump density is \(q^h=q s\). DBC31 proves

\[
 K_{\mathbb Q}:=\mathbb E_{\mathbb Q}\int_0^{H\wedge\tau_j}
          \int q\,\Psi(s)\nu(dw)dt
       \le-\log m_0,\qquad \Psi(s)=s\log s-s+1.
 \tag{NDT5}
\]

There is no claim that \(q^h\) is even or uniformly bounded. Every
expectation below is on this explicit changed law.

## 2. Both reference and actual jump squares are small

The nonnegative **original-reference occupation functional** in NDT3
transfers by the bounded likelihood:

\[
 A_{\rm ref}:=\mathbb E_{\mathbb Q}
       \int q(\delta_wf)^2\nu(dw)dt
          \le{\varepsilon_j\over m_0}.
 \tag{NDT6}
\]

Separately, the pathwise jump sum also transfers:

\[
 A_{\rm act}:=\mathbb E_{\mathbb Q}\sum(\Delta f)^2
          \le{\varepsilon_j\over m_0}.
\]

Under the actual new compensator, this equals

\[
 A_{\rm act}=\mathbb E_{\mathbb Q}
       \int q s(\delta_wf)^2\nu(dw)dt.
 \tag{NDT7}
\]

These are two distinct justified bounds. NDT6 does not pretend that
\(q\) is the new row, and NDT7 is not inferred by dropping \(s\).

## 3. The complete new drift correction

Changing the jump compensator gives the actual semimartingale drift

\[
 B_t^{\mathbb Q}=B_t^P+
  \int_0^{t\wedge\tau_j}\int q(s-1)\delta_wf\,\nu(dw)ds.
 \tag{NDT8}
\]

The increment is the **full first difference** \(\delta_wf\).
Writing only its second-order Taylor remainder would omit the new
small-mark velocity drift. At each fixed classical localization the
full expression is legitimate: \(h\) is positive and locally
Lipschitz, so \(s-1=O(|w|)\), while the clipped smooth field also has
\(\delta_wf=O(|w|)\). The global estimate below removes those
localizations without a uniform classical derivative bound.

For every \(s>0\),

\[
 { (s-1)^2\over s+1}
 \le2(\sqrt s-1)^2\le2\Psi(s).
 \tag{NDT9}
\]

The second inequality follows, for \(a=\sqrt s\), from
\(\Psi(s)-(a-1)^2=2a(a\log a-a+1)\ge0\).
Cauchy--Schwarz on the entire actual time/source/mark measure gives

\[
\begin{split}
 &\mathbb E_{\mathbb Q}\int
       \left|\int q(s-1)\delta_wf\,\nu(dw)\right|dt\\
 &\quad\le
 \left[\mathbb E_{\mathbb Q}\int q{(s-1)^2\over s+1}\nu\,dt\right]^{1/2}
 \left[\mathbb E_{\mathbb Q}\int q(s+1)(\delta_wf)^2\nu\,dt\right]^{1/2}\\
 &\quad\le 2\sqrt{K_{\mathbb Q}\varepsilon_j/m_0}.
\end{split}
 \tag{NDT10}
\]

Thus NDT8 has integrable total variation, and

\[
 \boxed{\quad
 \mathbb E_{\mathbb Q}\operatorname{TV}(B^{\mathbb Q})
 \le{\varepsilon_j\over m_0}
          +2\sqrt{K_{\mathbb Q}\varepsilon_j/m_0}.
 \quad}                                                     \tag{NDT11}
\]

The actual \(\mathbb Q\)-martingale has no continuous part and the
same pathwise jump squares. Therefore

\[
 \boxed{\qquad
 \mathbb E_{\mathbb Q}[M^{\mathbb Q}]_H
                    \le{\varepsilon_j\over m_0}.
 \qquad}                                                   \tag{NDT12}
\]

For fixed theta after \(j\to\infty\), the new drift variation is
\(O_H(\alpha/m_0+\sqrt{\theta\alpha/m_0})\), and the actual bracket
is \(O_H(\alpha/m_0)\). Both tend to zero. The calculation is an
actual-law drift statement, not merely a comparison of one-time errors.

## 4. Maximal fidelity and a cheap genuine own-error stop

Because \(0\le f\le1\), the original decomposition also yields

\[
 \mathbb E_P\sup_{t\le H}|f_t-I|^2\le C\varepsilon_j.
 \tag{NDT13}
\]

One direct proof is to bound the supremum by the initial error,
the martingale supremum, and the drift variation. Use Doob's
\(L^2\) inequality for the martingale. In the drift term use
\(\min(1,\operatorname{TV}B)^2\le\operatorname{TV}B\); the bounded
range of \(f-I\) permits this truncation. The initial squared error
is bounded by its absolute error.

The pathwise bound transfers under NDT4. For the genuine stopping time

\[
 \sigma_g=\inf\{t:|f_t-I|\ge g\},\qquad 0<g<1,
\]

including the initial-time convention if already outside the band,

\[
 \mathbb Q(\sigma_g\le H)
       \le {C\varepsilon_j\over m_0 g^2}.
 \tag{NDT14}
\]

This pays the **actual** receiving mass of an unweighted Brier
population under \(\mathbb Q\), including a jump overshoot; its
derivatives are at most one. For \(g=\alpha^\eta\), \(0<\eta<1/2\),
the cost vanishes after the mandated fixed-alpha classical limit.
On every surviving source the immutable bit and the clipped
classical field differ pointwise by at most \(g\).

The stop has no relation to an auxiliary output or horizon. It may
be used in addition to the box stop. Simultaneous exits are charged
only once. A different risk with unbounded receiving derivatives
would require its own receiver argument.

## 5. The separately paid material transport remains available

CPB2/9 also give, on the original law,

\[
 \mathbb E_P\int_0^{H\wedge\tau_j}
       (|T W_j|+|L_qW_j|)dt\le C_H\alpha+o_j(1).
\]

Since this is a nonnegative original path functional, the bounded
density proves directly

\[
 \mathbb E_{\mathbb Q}\int_0^{H\wedge\tau_j}
       (|T W_j|+|L_qW_j|)dt
               \le{C_H\alpha+o_j(1)\over m_0}.
 \tag{NDT15}
\]

The second term is deliberately labeled with the **original** row
\(q\). For the actual new drift of the clipped field one uses
NDT8--12, not an asserted evenness of \(q^h\). Before clipping,
\(T W_j\) is the original classical material derivative; no
derivative of the ancient continuous limit is introduced.

## Sources and scope

- CPB v2, research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  blob 9c264371414cff9e6206dfe9c9abb6c36147c00d, completely reread at
  this use point; especially CPB2 and CPB9--11.
- DBC31 v1, root_bounded_common_doob_law_and_forward_entropy.md,
  blob c0d1bd246570511502885160fdc1ba1c81bde8e1, completely read;
  independently audited at 48076fef6b1af61a1f5e0c1b47930e051668c79c.

The new content is the simultaneous use of the transferred pathwise
and reference jump squares in NDT10. No conditional-in-birth estimate
or comparison with a constant-coefficient stable law is inferred.
The next use is a moving-posterior weak identity on this actual common
law, retaining its signed coefficient covariance.

