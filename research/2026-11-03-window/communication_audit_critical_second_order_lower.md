# Independent audit of the attained second-order lower boundary

Date: 3 November 2026. Auditor: `/root/communication`.
Verdict: **NO_GAP_FOUND in the exact proper-class scope.**

Read completely: BCL,
`alternative_critical_second_order_boundary_lower.md`,
`e9da7534758895ceb81801f6cb2f98a58fd83df1`.
This final target changes only the title of the earlier
`33915a0cbcb6b506ba8f8aef2b3fae567de64410` version, expressly
avoiding an optimal-upper-threshold implication. Its proof is unchanged.
The complete KRL and CKL constructions are the auditor's preceding
notes and were independently reviewed by the alternative agent.

Let \(\ell=|\log(1-\theta)|\), \(u=\log L\), and
\[
 F_D(L)=u^2/(2\ell)-u\log u/\ell-Du.
\]
For every fixed \(D\ge0\), choosing the onset sufficiently
large makes \(F_D'>0\), \(F_D'\le C_\ell\log L/L\), and
\(|A_D''|/A_D\le C_\ell(\log L)^2/L^2\), with constants
independent of \(D\). BCL's cutoff integral extends the
logarithm smoothly, is constant below half that onset, and
agrees exactly with \(F_D\) above it. Its transition derivative
is bounded by \(C_\ell\log L_D/L_D^2\). Thus all relative
derivative bounds remain uniform, and the envelope is globally
positive and nondecreasing.

This extension removes a possible circular constant dependence.
Integration by parts bounds the signed radial primitive by
twice its endpoint envelope, because the envelope's total
variation equals its endpoint difference. Fixed cutoff
contributions are bounded by the same envelope by monotonicity.
The near/middle radius estimates, transport and compact-bump
tail estimates use only the uniform relative derivatives and
\(A_D'/A_D\le\sigma/2\). The fixed bump amplitude can be
chosen independently of \(D\), since at a fixed larger radius
the envelope is smaller. Hence KRL's complete residual constant
is uniform in \(D\) after the permitted core choice.

For \(L'=aL+1-a\), \(a=1-\theta\), exact expansion gives
\[
 \log[A_D(L)/A_D(L')]
     =\log L-\log\log L-D\ell-\ell/2-1+o(1).
\]
The shifted-log error is \(O((\log L+D)/L)\), and the remaining
Taylor error is \(O(1/\log L)\). Shrinking the core after
fixing \(D\) bounds these errors uniformly, so the ratio is at
most \(C_\ell e^{-D\ell}L/\log L\).

The final logarithmic annulus interval has length comparable to
\(L/\log L\). The uniform derivative bound keeps the envelope
within a fixed factor of its endpoint there, and the absolute
sine has uniformly positive average. Thus the positive response
constant is also independent of \(D\). The complete position,
velocity-regularization, translation and TRUE departure errors
retain KRL's exponentially small powers of the kinetic radius.
They can be made less than half the leading response on the
fixed core. No departure or bump response is omitted.

Consequently \(|G|/J\le C e^{-D\ell}\), with \(C\) independent
of \(D\). Choosing \(D\) first to fit the prescribed contrast,
then choosing its sufficiently small fixed core, is therefore
lawful. The resulting exact row, actual forcing and smooth
profile retain all original classical and exterior conventions.
The action majorant \(C\rho_0^{-a\sigma}\) and the joint
kinetic-density calculation are unchanged, so the same
restart-uniform Kato power holds in every dimension.

At separation \(\delta_r=r^{1+\sigma}\), substituting
\(\log L_r=T_r-\log(1+\sigma)+o(1)\) gives
\[
 \log A_D(L_r)
  ={T_r^2\over2\ell}-{T_r\log T_r\over\ell}+O_D(T_r).
\]
The retained negative linear remainder is correct. Fixed
budget/data normalization changes neither of the displayed
leading coefficients. Thus the lower construction attains
\(\beta_0=1/\ell\) with a finite linear remainder.

This is an attained lower boundary, not a matching optimal
second-order upper theorem. In particular, it does not decide
the critical lower-order modulus or resolve the unrestricted
authoritative positive-exponent problem.
