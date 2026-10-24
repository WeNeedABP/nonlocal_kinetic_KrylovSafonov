# Review of the finite-label physical-time flux budget

CANDIDATE_VERSION: complete FLF1–FLF5 in `finite_label_flux.md`, frozen Git blob `fed3e4d50ee960f635f5acbc844901ab57a3c132`.

PROVENANCE: `/root/theorem_interface` read and reconstructed the complete candidate on 2026-10-24. Root authored it after sharing the binary-label entropy observation. The reviewer had independently reviewed the related posterior-variance calculation in LBI and had discussed the obstruction to summing independent-bit entropy costs. This is a separate-worker written reconstruction with that discussion disclosed, not a blinded review, formal verification, or external certification.

VERDICT: **NO_GAP_FOUND** for the precise un-killed, deterministic-start, globally defined finite-perturbation class in FLF1, with `d=1`, `1<sigma<2`, and fixed positive Gaussian parameter `c`. The uniform bound concerns the ordinary-entropy flux of a two-point velocity convolution. It does not give continuous velocity smoothing, a projected occupation estimate, or the original Hölder theorem.

## Scope correction before the final freeze

The reviewer first read `ec3b8269ffb675c2917bc06a6851033e55795efb`. Its statement did not explicitly restrict the initial law, whereas the last cutoff-removal paragraph invoked finite first phase moments. The reviewer requested the intended deterministic initial phase point be stated. The final version adds exactly that condition. For each such start, the full stable baseline plus bounded even remainder has finite first velocity and position moments on every finite horizon when `sigma>1`. The displayed budgets do not depend on the values of those moments; they are used only to remove cutoffs for the individual process. This is a scope repair, not an additional conclusion for arbitrary initial laws with infinite moments.

## Reconstructed identities and bounds

For the two label subdensities, the negative conditional entropy is

    R = integral sum_i p_i log(p_i/p),   -log 2 <= R <= 0.

Its differential with respect to each subdensity is `log b_i`: the mass terms in differentiating the joint entropy and the marginal entropy cancel. In the physical equation the static shift `eta=i*a` contributes `i*a*partial_x p_i`. Integration by parts therefore gives `integral q partial_x log p = -I`, exactly the sign in FLF2.1. A common diffusion contributes minus its conditional Fisher information, so the negative vertical part of the Gaussian transport commutator contributes `+c E_v`. This verifies FLF2.2 without replacing a signed integral by a positive-weight bound.

The original collision differentiates this same functional through its forward equation. Transferring the generator to the logarithmic test gives the expected difference between the current posterior log loss and its value after an outgoing observation shift. The coefficient remains evaluated at the original hidden state. Hence FLF3.1 has the stated sign and does not incorrectly treat the observed coefficient as independent of the label.

For a finite label, all moments of the posterior log loss are bounded uniformly: at each observation the sum is `sum_i b_i |log b_i|^j`, which is bounded for two probabilities in `[0,1]`. To shift the log loss, keep the label as part of the observation. Conditional on that unchanged label, the original prior is merely convolved with the same phase Gaussian. Gaussian translation has likelihood-ratio second moment `exp(kappa_h u^2)`, where `kappa_h=3/(ch)`; passing through the observation channel can only decrease that moment. Averaging over the unchanged label preserves the bound for the joint law. Cauchy–Schwarz with the fourth log-loss moment then proves the displayed shifted second-moment estimate. This argument also applies to the noisy sign label, which is generated independently from the original sign, because the conditional hidden prior may change but the Gaussian observation channel does not.

For small increments, evenness permits a centered second difference. Holding the original state and original/noisy labels fixed, the difference can be transferred to the independent Gaussian density. Taylor's formula contributes `w^2`; the second Gaussian score has L2 norm `sqrt(2) kappa_h`; and the shifted log-loss L2 bound stays structural for `|w|<=sqrt(h)`. The result is `C Lambda w^2/h`. For larger increments, the shifted loss is nonnegative and can be discarded from the upper bound, leaving at most `Lambda log 2`. Integrating these two bounds against the stable measure gives `C Lambda h^(-sigma/2)`. Its auxiliary-time integral is finite for every `sigma<2`. This is an upper bound on the combined collision expression, not an absolute integrability assertion for its negative part.

Under common auxiliary smoothing, `-partial_h R=E_B`. The vertical Schur complement of the stated matrix is `c/18`, so the entire positive physical contribution `c integral E_v dh` is at most `18 log 2` at each physical time. No lower bound for an unrelated posterior coefficient is used.

For the noisy sign, write `c_delta=1-2 delta`. The posterior mean of its numerical value is `c_delta U`, while its covariance with the original transport label is `c_delta(a^2-U^2)`. The Bernoulli entropy curvature at that posterior mean is `1/(a^2-c_delta^2 U^2)`. Multiplying by the extra derivative factor `c_delta` therefore gives exactly

    A_delta(U) = c_delta^2(a^2-U^2)/(a^2-c_delta^2 U^2).

Thus the regularized signed transport contribution is `-integral p A_delta U_x`. For positive Gaussian convolutions both original probabilities are strictly positive, so `|U|<a`, `0<=A_delta<=1`, and `A_delta` tends to one. The Gaussian score identity bounds `integral p|U_x|` by `C_(epsilon,c) a` on any fixed auxiliary rectangle `h>=epsilon`. Dominated convergence passes the signed term as `delta` tends to zero. It is not necessary, and is not claimed, that this dominating bound be uniform as `epsilon` tends to zero or as `a` tends to infinity.

For each positive label regularization, the entropy derivatives are bounded on its admissible cone. The characteristic L1 chain rule, finite first phase moments, and ordinary spatial cutoffs justify the physical identity. Integrating over the physical and auxiliary rectangle, the physical entropy endpoints cost at most `log 2`, the vertical term costs at most `18 T log 2`, and the positive collision contribution is integrable. The nonnegative `M_h` dissipation can be discarded. Taking the label limit at fixed `epsilon` proves precisely FLF1.1, with constants independent of the microscopic cutoff and shift amplitude.

## Limitations checked

Finite sums of translates do not regularize a singular velocity measure. The separate Gaussian negative-diffusion entropy term for the marginal density has not thereby been controlled. The flux proved here is the ordinary-entropy defect for this finite label, not the Bessel flux of GP4.

The final independent-bit observation is also correct. Finite total binary Shannon entropy implies summability of the probabilities of the minority outcomes. After centering by the deterministic majority sequence, Borel–Cantelli leaves only finitely many minority bits almost surely; whenever the numerical series is defined, the resulting possible sums form a countable set. A continuous independent-bit series therefore cannot be obtained by an unweighted finite sum of the entropy budgets in FLF1.1. The unresolved amplitude-sensitive estimate is explicitly retained.
