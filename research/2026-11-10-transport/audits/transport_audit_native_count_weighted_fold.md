# Independent audit of native count-weighted folded payment

Date: 2026-11-10 UTC. Auditor: /root/transport_alternative.

**Source audited:**
`notes/native_count_weighted_fold_and_uniform_mixture_fidelity.md`
(CWF), exact Git blob `41e902b8db9f8a77f6255e2abbb16c97e4156c9e`.

**Verdict:** NO_GAP_FOUND in CWF6--16 and the stated uniform-mixture
consequences, under the explicit original CPB/CBRF/CFL inputs and natural
product-start Doob transform. The argument uses the sharp overshoot
\(L^2\) bound and correctly retains all receiving values. Uniform source-age
fidelity is proved for the ordinary/recent mixture, not for the unweighted
recent population alone. No new drift under the changed law is claimed.

## 1. Inputs and count conventions

CPB supplies a stopped raw field \(W\), its folded height
\(H=\min(W,1-W)\), and the increasing continuous predictable clock
\(K\), with
\[
 H=H_0+M^H-K+\int a_jdt,
 \quad dK\ge c\mathcal A_Wdt,
 \quad d|B|\le C\,dK+h_jdt.
\]
All integrals retain the original true exit and its overshooting value.
The exact CPB7 bound, at fixed \(\alpha\) before the classical limit,
is \(EO_j^2\le C_T\alpha^2+o_j(1)\). This is stronger than merely
\(O(\alpha)\), and is indispensable in the first product estimate.
The unweighted clipped curvature and receiving error are the already
checked CBRF/CFL consequences, not consequences of small risk alone.

The product channel \(J(v,dy)=g(v)r(y)dy\) is a marked genuine
subchannel. Its pre-exit intensity is bounded by \(g_{\max}\), so
its stopped and full-continuation counts have every fixed finite moment,
uniformly over the classical index. This can be proved by domination by
a bounded-rate proposal count or by its counting exponential. No original
Poisson-clock or state-independence property is needed.

The stopped count includes a designated jump which causes the true exit.
At such a jump the stopped field takes the actual receiving value. These
two conventions are consistent throughout CWF.

## 2. The count times folded height

The product formula has the exact selected-jump combination
\[
 H_-\,dN+\Delta N\,\Delta H=H_{\rm receiving}\,dN.
\]
Since \(K\) is continuous, there is no omitted cross term with its
variation. The expectation identity is therefore CWF6, with source
\(\int JH_y\), not the incoming height. For either binary tag,
\[
 H_y\le |\operatorname{clip}W_y-I|,
 \qquad -H_T\le O_j.
\]
The first inequality remains true when the raw receiving value is outside
\([0,1]\), where its folded height is negative. Thus
\[
 E\int N_-\,dK
 \le (EN_T^2)^{1/2}(EO_j^2)^{1/2}
       +C_T(h_j+\alpha^2)
       +E\int J|\operatorname{clip}W_y-I|
 \le C_T\alpha+o_j(1).
\]
This verifies the linear, rather than square-root, conclusion in CWF7.
The pointwise CPB inequalities then give CWF8 for raw curvature, raw
variation, and absolute kinetic transport work.

The localization passage is valid with the displayed orientation. Stop
the count and compensators first. The positive receiving upper bound is
integrable, the negative terminal part is dominated by \(N_TO_j\),
and the clock term is nonnegative. Fatou yields the required upper bound
on the full clock. At each fixed classical index the raw field is bounded,
so no undefined signed receiving integral is used before this passage.

## 3. Clipping clocks and affine binary loss

For \(p_0(u)=u^-\) and \(p_1(u)=(u-1)^+\), write the predictable
convex Tanaka decompositions with clocks \(C_0,C_1\). The same product
calculation gives
\[
 E\int N_-dC_k
 =E[N_Tp_k(W_T)]-E\int N_-p_k'(W_-)dB
                         -E\int Jp_k(W_y)dt.
\]
The last term is subtracted and is nonnegative before subtraction. Dropping
it is favorable; there is no need to bound receiving overshoot by a new
unweighted absolute integral. The remaining two terms are bounded by
\(EN_TO_j+E\int N_-d|B|\), proving CWF9.

The exact paired-remainder expansion is
\(\delta_w^2f=\operatorname{clip}'(W)\delta_w^2W+
R_{0,\rm pair}-R_{1,\rm pair}\), with both remainders nonnegative.
The lower even row makes their integrals controlled by the predictable
clipping clocks. Multiplication by the incoming count and CWF8--9 prove
CWF10. The old clipped variation is controlled by
\(d|B|+dC_0+dC_1\), giving CWF11. These remain original-law
compensators when subsequently used as path functionals.

Because \(I\) is binary and \(0\le F\le1\),
\(|F-I|=I+(1-2I)F\). Its count product therefore has no extra convex
clock. Its selected source is exactly \(J|f_y-I|\). CWF5 and the
count-weighted old clipped variation give CWF12 uniformly in the terminal
time. At a live incoming state, the full even-channel identity
\[
 \int K_{\rm even}(v,dy)|f_y-I|
   =2g(v)|f_v-I|+(1-2I)L_{K_{\rm even}}f
\]
then yields CWF13. The generator term is bounded by a structural constant
times \(\mathcal A_f\), and the first term by the count-weighted
phase error. All velocity tails and exiting receivers are included.

## 4. Natural Doob transfer and un-stopped continuation

Use the specified product-start natural transform, with initial normalizer
fixed before the native limit. Its exact density at a deterministic time
contains the factor \(g(V_t)\), and its remaining multiplicative factor
is bounded on the fixed horizon. Consequently the old nonnegative
count-weighted curvature, transport, and variation functionals transfer
linearly. This does not turn the old drift into the new drift.

For \(\eta=rg/a\) and \(\theta=\int\eta f\), binary affinity gives
\[
 g(v)|\theta-I|
   =\frac{g(v)}a\int r(y)g(y)|f_y-I|dy
   \le\frac{g_{\max}}a\int K_{\rm even}(v,dy)|f_y-I|.
\]
Retaining that incoming endpoint factor in the likelihood proves CWF14
from CWF13, with the same incoming count. No independent refresh law has
been substituted for the actual law.

Before the old exit, stopped and full counts coincide. After exit, the
bounded field error multiplied by a full count is bounded by
\(N_T1_{\{\tau\le T\}}\). The bounded whole-path density and the
original fixed count second moment give an upper bound \(C_T\sqrt{e_j}\).
This vanishes in the prescribed fixed-\(\alpha\) classical limit. The
same argument justifies the phase-estimator replacement after exit. The
original exit remains a distinct event rather than being renamed as a cap
or reset stopping rule.

## 5. Uniformity for the specified mixture

For the full natural-law reset count, the exact mixture weight satisfies
\[
 W_\ell=1-\ell+\ell e^{-t/\ell}
                   +a^{-1}\sum_{S\le t}e^{-(t-S)/\ell}
       \le1+N_t/a.
\]
The right side is independent of \(\ell\). Combining unweighted and
count-weighted native estimates proves CWF15--16 with errors uniform over
\(0<\ell\le1/2\). A varying age chosen after the native classical limit
is therefore allowed. The assertion is for
\(\Xi_\ell=(1-\ell)\mu+\ell\nu_\ell\); it does not assert the
same uniform linear bound for \(\nu_\ell\) alone.

For any \(1<p<m\), choose a Hölder exponent slightly above one so that
the required velocity power is still below \(m\). The natural endpoint
moment and a sufficiently high fixed count moment then bound
\(E[W_\ell|V|^p]\) uniformly in \(\ell\). The level-set classifier
can consequently use the uniform linear spatial fidelity and the unchanged
normalized modulus to obtain \(C/z\), on its stated native range.
CBF's correlated ballistic version uses the same uniform moment and
retains the observed birth/age fibers.

The ordinary spatial risk of this mixture is at most its squared loss
under \(\theta\), hence at most its linear fidelity. Conditional Hölder
therefore bounds the ordinary relative velocity flux by
\(C\alpha^{1-1/p}\). The relative first copy score pays this native
defect at \(\rho=\alpha^\beta\) when \(\beta<1-1/p\).
This is not a bound on the common mean-velocity commutator left after
copying.

## 6. Audit scope and continuation point

The new linear count-weighted folded estimate and its mixture consequences
are supported. The audit does not supply an integrable current, a literal
product-source trace, a conditional covariance lower bound, or a new
changed-law semimartingale drift. In particular the common conditional
velocity term and original even-row covariance remain outside CWF's
conclusion.

Exact inputs used in reconstruction: CPB
`9c264371414cff9e6206dfe9c9abb6c36147c00d`, CBRF
`6f50d7b5b3974bedba713b407994f87787f7adf0`, CFL
`78b977763852b4f062973019e640907d09d831bd`, and GSR
`3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4` had all been read and
reconstructed in the preceding independent audits. The receiving
cancellation and moment argument needed from NLI are rederived explicitly
above; no external theorem or unexamined strengthened trace is imported.
