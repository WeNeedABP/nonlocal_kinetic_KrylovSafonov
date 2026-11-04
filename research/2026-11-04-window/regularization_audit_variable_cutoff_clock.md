# Independent audit of the variable-cutoff clock lower bound

Date: 2026-11-04. Auditor: `/root/kinetic_regularization`.
Audited source: `root_variable_cutoff_clock_lower_bound.md` (VTC), frozen blob `36e4ffa10b6b7dc966b6a4eec66f70217578a97e`, as read in full in this audit.
Verdict: **NO_GAP_FOUND in the stated scope.** This is a deletion-clock obstruction, not a lower bound on native decoder loss.

## Radial calculation and normalization

Writing `kappa=2-sigma` and `omega_d=|S^(d-1)|`, direct polar integration gives

\[
 \operatorname{tr}A_t\le {u\omega_d\over2\kappa}r_t^\kappa,
 \qquad q_t\ge {\ell\omega_d\over\sigma}r_t^{-\sigma}.
\]

Their quotient is exactly the coefficient in VTC1:

\[
 \operatorname{tr}A_t\le {u\sigma\over2\ell\kappa}r_t^2q_t.
\]

The argument is pointwise on the supplied predictable history. Removing additional inner marks can only decrease the retained covariance and increase the removed rate. With `r_t<=r_max` and the PATHWISE premise `integral tr A_t dt>=a_0 S^2`, integration gives

\[
 Q\ge {2\ell\kappa a_0\over u\sigma}
                {S^2\over r_{\max}^2}
   ={2\ell\kappa a_0\over u\sigma}\varepsilon^{-2}.
\]

Thus the exact displayed constant and quadratic power check. The distinction between pathwise and expected integrated covariance is necessary and is correctly retained. If `r_max` is only an upper bound on the actual retained marks, the conclusion uses that stated upper bound; it is not a claim that an unused larger cap is the true maximum jump.

## Survival conclusion without an independence shortcut

The stated no-deleted-jump mass bound also follows directly from compensators, so it does not require conditioning on a future adaptive rate path. Let `D_t` count the deleted jumps and let its predictable rate be `q_t`, before its first jump. With `Q_t=integral_0^t q_s ds`,

\[
 M_t=e^{Q_t}1_{\{D_t=0\}}
\]

is a nonnegative local martingale after the standard rate localization: its differential is `-e^(Q_t)1_(D_(t-)=0)[dD_t-q_tdt]`. Hence `E M_t<=1`. If `Q_T>=c epsilon^(-2)` on the retained no-deleted-jump histories, then

\[
 P(D_T=0)\le e^{-c\varepsilon^{-2}}E M_T
                                  \le e^{-c\varepsilon^{-2}}.
\]

The same argument with the stopping times of `Q_t` handles an unbounded accumulated rate. It does not assert the generally invalid identity `P(D_T=0)=E exp(-Q_T)` under the original unconditioned adaptive law. VTC instead refers to the corresponding retained-path weighting, which is the appropriate literal-construction formulation.

The upper potential used in ODS is at least the actual removed rate, so replacing it by a time-dependent cutoff schedule cannot improve this exponent within the same pathwise covariance/maxjump premises. The source correctly leaves open cancellation, tail preservation, and a different observable. There is no conclusion that actual deficits must realize the exponential upper bound.
