# Independent audit of the ballistic-clock reset overlap

Date: 2026-10-27. Reviewer: /root/viscosity_approximation.
Reviewed source: ballistic_clock_reset_overlap_20261027a.md,
frozen Git blob 58b81b51391337b127ff98431cd152e40c6b69bc.
Verdict: NO_GAP_FOUND in the asserted finite-cutoff coupling and its
explicitly nonuniform overlap lower bound. This is written mathematical
reconstruction, not formal verification or a proof of the full target.

## BCA1. Exact marginal laws despite the anticipative pair coupling

For each reset time \(S=s\), the constructed initial pair has each
marginal density exactly \(\rho\). Therefore each individual initial
velocity is independent of \(S\). Taking the subsequent reset-clock
interarrival times independent of this construction makes each
individual initial velocity independent of its entire reset clock.
The additive noise, residual proposals, and their marks are independent
of the conditional initial pair and clock.

Thus the individual processes have the intended initial law and
unconditioned noises. The pair need not be coadapted, and the proof
correctly makes no such assertion. The success event may depend jointly
on the two initial velocities and \(S\); it does not alter either
unconditioned marginal law.

One may fix common proposal/noise streams for the entire construction,
rather than switch them at coalescence. Once the phase states agree,
the same kernel gives identical acceptance decisions and all future
paths agree automatically.

## BCA2. The reset split and the exact meeting

At \(|v|\leq R\), the chosen compact destination density \(H\) is
dominated by the full lower stable jump density with a fixed rate
\(\kappa>0\). All its increments are bounded away from zero.
Removing it leaves a nonnegative finite large-jump remainder; its
lack of evenness causes no missing drift because this finite piece
is implemented with its uncompensated jump generator. The sum of
the reset and remainder generators is precisely the original even
finite-jump generator.

On the event of no residual proposal before \(S\), the synchronized
additive small-jump noise cancels in the velocity difference. Hence

\[
 X_S^0-X_S^1=x_0-x_1-S(V_0^0-V_0^1)=0
\]

on the matched initial component. The common destination reset then
also makes the velocities equal. Both coordinates, not only a shear
coordinate, agree at the same physical time.

The final source distinguishes the exact constant small-jump
coefficient \(a_0\in[\lambda_0,\Lambda_0]\) from the global lower
bound \(\lambda_0\). This correction is necessary for literal CSO
application: after removing the testing channel,
\(a_0=\lambda\) but \(\lambda_0=\lambda/2\). Its variance estimate
uses \(a_0\), whereas reset domination uses \(\lambda_0\).

## BCA3. Probability and post-meeting occupation

Conditional on \(S=s\in[s_0,s_1]\), the matched initial event has
probability at least \(m_0\). The additive-noise confinement event,
which depends only on noise up to \(S\), has probability at least
\(3/4\), uniformly in the cutoff. The independent absence of residual
proposals has probability \(e^{-Q_\epsilon s}\). Integrating the
exponential reset clock proves the displayed lower bound
\((3/4)m_0(e^{-\kappa s_0}-e^{-\kappa s_1})
e^{-Q_\epsilon s_1}\).

The pre-meeting positions and the post-reset velocities lie in fixed
compact sets. The stopping domain can be chosen to contain them with
fixed margins. After \(S\), future increments of the common noise
streams are independent of the entire success record up to \(S\);
the original even-kernel maximal estimate supplies the stated
conditional survival probability for a fixed additional \(\delta\).

On this event the shared post-meeting occupation is genuinely a
positive measure dominated by both marginal occupation measures.
The resulting common mass lower bound is \((\delta/2)p_\epsilon\),
up to the stated fixed discount factor.

The lower bound degenerates as \(\exp(-C\epsilon^{-\sigma})\).
No cutoff-uniform positive lower bound follows. That limitation is
explicitly retained in BCR4, so this auxiliary coupling does not close
CSO or the exact Holder target.

