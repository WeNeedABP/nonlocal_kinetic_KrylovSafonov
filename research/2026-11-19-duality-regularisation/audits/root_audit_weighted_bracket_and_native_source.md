# Independent audit of weighted coherent brackets and native source cancellation

Date: 2026-11-19. Reviewer: root.
Exact source: notes/challenge_weighted_once_paid_bracket_and_native_source.md, blob cf5a8f8ad5cd56fa31327550d699433977397490.
Status: NO_GAP_FOUND for W1--W11 in the declared native source scope. No target closure.

The reviewer independently derived these formulas before reading the frozen source, then checked its complete statement and proof against the characteristic theorem56f9d01231e3a51fda00c6efa620b396ecaf9e06 and the terminal-face refinement4756a47cfd8b93f1f3f12bdfa210636a7d77efc6.

## 1. Weighted bracket

For fixed deterministic target tau, included physical times belong to [(tau-R)_+,tau]. The current weight psi(t)=exp(-gamma t) is at most exp(gamma R)psi(tau). The relevant operational bracket is a sub-bracket of the coherent terminal martingale on that entire physical window.

Conditional L2 projection, followed by averaging the complete clock, bounds its expected bracket by the original root increment. The honest deterministic-time estimate bounds that increment by E[A(tau)-A((tau-R)_+)]+2c_0 R. Applying the source estimate only after averaging is essential.

The change (u,r) to (u,tau=t(u)+r) has Jacobian one at fixed u. Each positive source atom at s is counted for tau in [s,min(H,s+R)], and the integral of exp(-gamma tau) on that interval is at most R exp(-gamma s). This proves

    Q^psi <= C exp(gamma R) R [K_A^psi+2c_0/gamma].

The current clock weight is not replaced by physical dt. The only deterministic physical-time integral introduced here is the target integral after the exact characteristic change of variables.

## 2. Actual native mass cancellation

Let G=g_0+g_1 on the SAME original law. Integrating d(psi G) gives exactly

    K_A^psi=psi(H)EG(H)-EG(0)
                 +(gamma+c_0)int_0^H psi(t)EG(t)dt.

The hypotheses G<=1+delta_sep and EG(0)>=1-delta_birth yield

    K_A^psi <= delta_birth+delta_sep
          +(c_0/gamma)(1+delta_sep)(1-exp(-gamma H)).

The unit initial mass cancels the endpoint and gamma terms. This argument would not be valid if one combined masses from differently normalized populations without the stated common two-feature sum bound. The source correctly retains this assumption and all real residual/exit corrections.

At gamma=1/(2R), this gives Q^psi<=C[R delta+c_0 R^2]. Combining with the independently checked terminal trace formula gives E_trace<=C R sqrt(delta+c_0 R). The terminal tail is at most M_0 R exp(-T/(2R))/4. Half the SAME weighted coarse face remains favorable.

## 3. Scope and remaining work

The source costs are now local in R despite the true terminal horizon H=T+R. This is a genuine improvement on substituting the unweighted c_0H bound. The exact mirror history remains on the adverse side. Neither this calculation nor summability of that history establishes a strict comparison with the actual receiver-height coarse component. The original fine/exit errors and classical-first native order must still be verified in any application. Written review is not formal verification.
