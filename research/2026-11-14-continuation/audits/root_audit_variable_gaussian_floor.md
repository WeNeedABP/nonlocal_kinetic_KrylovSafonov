# Root audit: variable Gaussian floor and complete-current countertest

Date: 2026-11-14 UTC. Reviewer: /root.

CANDIDATE_VERSION: VGF v1, `22c153c6e39b0c97a9d71b0b9e8bb8821d1dca40`, [source](../notes/variable_gaussian_floor_exact_current_and_complete_absorption_countertest.md).
REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate root mathematical reconstruction after the /root/repo_setup derivation; no formal verification or external expert certification.
SCOPE_CHECKED_AND_NOT_CHECKED: all displayed auxiliary identities and the frozen-prior countertest; no native covariance closure, signed-prefix counterexample, or target theorem is asserted.
VERDICT: NO_GAP_FOUND in the stated auxiliary scope.

## Most fragile step reconstructed

The physical direction moves (F,D) by (tau w,w). For Q=F/tau-D the Q coordinate is unchanged, so the physical derivative of the countertest posterior U_R(Q,D) is partial_D U_R, not tau^(-1) partial_Q U_R. The Gaussian-floor derivative instead acts at fixed D and gives partial_F u=tau^(-1) partial_Q U_R. This distinction is exactly why the positive Fisher current can dominate the COMPLETE physical action.

The displayed colored densities are correct after the invertible observation change (F,D)->(Q,D): their common Jacobian does not affect U_R. The g-weighted parent has density chi_R/Z_R. Bounded relative first/second derivatives of chi_R pass through the positive mixture, yielding global |partial_D U_R|<=C/R and |partial_D^2 U_R|<=C/R^2. No hidden physical-row regularity is used.

On d=Rr, fixed compact q,r sets, chi(r+y/R) and its q-differentiated mixtures converge uniformly by Gaussian domination. The limit is the posterior between two distinct translates of rho*phi_c. It is nonconstant, because equality of the two normalized translates would make a positive integrable function periodic. A compact set therefore carries positive limiting Fisher mass. With tau R->0, h(F) stays bounded below on that set. This gives the lower bound c/(tau^2 Z_R), with the correct factor from partial_F.

## Exact heat current and signs

For unweighted densities a,b and u=b/(a+b), the identity

    u^2 Delta a+(1-u)^2 Delta b
       = Delta(ab/(a+b))+2(a+b)|grad u|^2

has a positive Fisher sign. Multiplication by h and integration by parts gives the stated additional current, including the h reaction. Since Delta h/h is bounded, that reaction costs C|epsilon epsilon'|R. The positive-floor chain rule is the inherited PRC-L L1 argument, with the explicitly integrable Gaussian derivative added. This does not supply a uniform zero-floor derivative theorem.

## Full physical action, tails and scaling

In the original-generator integrand Psi(v), Q is constant when v changes. Uniform bounds on g,h through order two and the D derivatives of U_R therefore give a global C^2 bound on Psi, uniform in tau<=1 and R>=1. The complete stable generator is bounded using its paired quadratic small-mark remainder and its bounded large-mark integrand. The original parent has mass one. Thus |J|<=C is valid even though its g-weighted mass tends to zero. The full large receiving loss is bounded independently by the original finite large rate and g,h<=1; no natural outgoing rate is split off.

The small receiving form is at most C/(R^2 Z_R), since physical posterior increments are bounded by C|w|/R and the small ground ratio is bounded. The unweighted parent normalization is finite: beta<1 makes exp(<v>^beta-|v|/R) integrable. Young's inequality yields Z_R<=C exp(C R^(beta/(1-beta))). With the written logarithmic R(tau), tau Z_R tends to zero. Consequently the noise current diverges, while the full physical current and full large receiving form remain bounded. The claimed 1/tau risk-normalized lower growth follows from both the upper and lower risk bounds.

## Scope discipline and continuation

The parent family depends on tau and is used only as a frozen-prior test. Its derivative is never included in the actual-law identity VGF1. This distinction is explicit and essential. The construction refutes a generic pointwise structural-risk or physical-form absorption estimate for epsilon=c tau. It does not refute an estimate using the native selected field, fixed future reward, genuine source chronology, or signed prefix cancellation.

The result justifies pursuing a matching stable observation generator only after accounting for which common physical dissipation its cancellation spends.
