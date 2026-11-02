# Independent audit of the old-denominator Gaussian obstruction

Date: 2026-11-02. Auditor: `/root/lower_activity`.
Source: `stable_diagnostic_gaussian_old_addition_obstruction.md`,
blob `f4f16621ab510714f131efdacff0de400804a56f`, GOA1--5,
read in full on this date. Verdict: **NO_GAP_FOUND**.

At variance one the old/recent ratio is exactly
exp(-2a^2)[exp(-au)+exp(2au)]+exp(-10a^2). The relative score is
-a times its two-state posterior mean, up to the exponentially
small middle atom. On |u|<=a/4 the denominator correction and middle
atom are uniformly exponentially small; outside it the Gaussian
recent mass pays the uniformly bounded 2a score. Rescaling y=au
therefore gives the stated transition-layer integral. Its translated
square-score profile has endpoint values 1 and 4, so its signed
integral is 3b=log(1+delta). The positive Fisher asymptotic follows.

At variance 1+z/a, the right/left old log likelihood ratio is exactly
3a(u+z/2)/(1+z/a). The threshold therefore tends to u=-z/2.
The old entropy derivative decomposition is exact. Its positive
remainder is bounded by delta n and tends to zero pointwise, while
the negative term tends to -log(1+delta) times the right posterior
probability. This gives the Phi(z/2) limit and the claimed stable
heat-loss integral after q=z/a. The old entropy defect always lies
between -N log(1+delta) and zero, which supplies the needed bounded
convergence on each compact positive z interval.

The cap-dependent replacement also checks. Gaussian score Jensen
gives Fisher(n)<=N A_e and Fisher(m)<=M A_e. Together with n<=K m
these imply J_psi(m,n)<=4 K M A_e. Likewise d<=delta m gives
integral m|partial_e(d/m)|^2<=4delta^2 M A_e. In fact these bounds
need only the observed caps and common Gaussian convolution, not
an extra unspoken latent cap.

Writing c=d/m and r=n/m, the changed-old Fisher density is

    m/(1+c+r) [partial r-r partial c/(1+c)]^2.

Its coefficient difference is bounded by delta times the old Fisher;
the cross term is bounded by
C sqrt(J_psi K integral m|partial c|^2); its square is bounded by
C K integral m|partial c|^2. This proves GOA5. Integrating along
additional common heat and using the entropy-defect interval width
at most delta N gives the stated min(q A_e,1) heat estimate.

The full auxiliary inverse-Gram moment then pays the ACTUAL old
perturbation delta=O(ell), K=1/h at cost C M/h. The static example
therefore refutes a cap-free old-addition Fisher claim while leaving
that explicit actual cap payment intact. Tensoring with the fixed
rational velocity observation does not change its spatial example.
No actual kinetic continuation, strict current gain, or target
counterexample is inferred.
