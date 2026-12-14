# Independent audit of the complete relative gray clock

Date: 23 November 2026. Reviewer: `/root`.
Subject: **RGC37**, `../notes/repair_relative_gray_clock_with_retained_decision_reserve.md`, exact Git blob **a2f0a7e6c755c3016a639dc9f61ec1aa20dafbeb**.

**Verdict: NO_GAP_FOUND at the stated auxiliary-current scope.** This is a written reconstruction, not formal verification. The current retains a linear `R/H` debit and does not close the target. Source feasibility and the exact source-completion identity are premises, as stated in RGC37/ACK37; this review checks the new relative estimate from those premises.

## Exact inputs checked

The reviewer read the full subject and the complete NFR35 (`458d6c63c06528355ea2416674d9b95c0b6781ea`), RFC35 (`524d3a50674e1c80bc045485cf6184657991ed2b`), CFC35 (`9b4d41fb047eb8281481c3d0de39505b6f4ad87a`), and PGC35 (`d51f6af0382a6a33828fdc439d07c9addbe04fd8`) proofs. The actual-law/observer interface is RTO35 (`b892602da21bb595d11a16dc13a3cc885e57455c`), previously read with its audit; its relevant covariance, current and independence sections were checked again. The source completion is the explicit ACK37 formula, not an assumed passive evolution of exponential features.

## Reconstruction

1. **Joint comparison.** NFR's finite-increment bound is `D_joint >= (1-epsilon_R)D_theta`, with exactly `epsilon_R=exp(5B/2)/(R-cosh(B/2))`. Both shifted source and receiver heights belong to the same interval of width B. Adding the source linear decision increment gives R4. The common offset cancels from the comparison constant. No intermediate receiver is clipped or replaced.

2. **Euler identity and variable row.** After averaging the source heights at fixed output, the old decision has zero first decision derivative. Thus the constant-row frozen-height current equals its nonnegative decision Bregman current P. For a variable row bounded by b, its D_theta contribution is at most bP, because D_theta is pointwise nonnegative. This gives `(a-epsilon_R b)P+J_frozen(r)`. The same Euler identity is never applied to the variable-row linear term.

3. **Gaussian paired lower bound.** For `e=L_t w`, the exact Gaussian ratio gives

   `K(y-z-e)+K(y-z+e) >= 2 exp(-|Gamma^(-1/2)e|^2/2)K(y-z)`.

   The frozen-source loss is a square, hence nonnegative. Changing the output variable before pairing is legitimate since the source row depends on the source and mark, not on the output. Source-increment evenness permits this paired expression. Multiplication by `0<=r<=b-a` yields a negative debit bounded by the source-averaged square times `C(b-a)kappa^sigma`. Its integral is exactly the nonnegative Jensen gap `Nhat-Uhat`. The radial integral is finite at zero because sigma<2 and at infinity because sigma>0. This step keeps all stable receiving tails and uses no false uniform Gaussian likelihood ratio.

4. **Observer payment.** R9 implies `epsilon_R b<=a/4`; since b>=a it also implies `kappa_R a>=3a/4`, which is stronger than the needed a/2. A future covariance with intensity a/2 has copy current at most `(a/2)P`. Hence the completed physical current minus this actual copy retains at least `(a/4)P`, together with the stated relative debit. The intensity is fixed before constructing the source-feasible law and is independent of R.

5. **Association.** For fixed source fields and actual prior, `Nhat-Uhat` is nonnegative and nondecreasing under positive covariance addition. `kappa^sigma=||Gamma^(-1/2)L_t||^sigma` is nonincreasing. The covariance is a sum of independent positive Poisson contributions, so the RFC association argument applies with the correct opposite-monotonicity sign. Boundedness of the gap and CFC's inverse moments justify truncation limits. The prior may depend on the observer distribution; it must remain independent of the realized covariance. RTO supplies exactly that distinction.

6. **Inverse age and source completion.** CFC's two separated time intervals give `E kappa^sigma <= C/(T-t)` at the fixed intensity a/2. The material/source completion contributes nonnegative terms because the shifted source is at most `-eta-delta J_i` and its height derivatives are nonpositive. The identity `F+R Ehat=E(Nhat-Uhat)` is exact, including the common shift and the fixed gray baseline.

7. **PGC debit.** Complementarity gives `E_beta=1-exp(-B D/H)`. At a globally inactive cap the actual source plus curvature is nonpositive, so the two-source bound for D costs one copy of C+eta, not two. Thus `E D_t<=d_0+int(C+eta)`. The common deterministic buffer adds `(1+ell)u`. Applying `1-exp(-x)<=x` gives precisely an `R/H` error with a bounded unscaled budget. There is no valid cancellation of this factor in the present argument.

## Integrability and scope

On a closed positive-age band, fixed classical-stage fields and bounded old tests admit the full paired stable current. The covariance inverse moments control Gaussian derivatives in expectation. Positive Bregman terms may be exhausted monotonically or passed by Fatou; no separately divergent uncompensated linear small-mark integral is required. These are the finite-stage RTO conventions stated in the subject. A uniform bound on every classical derivative is not asserted or needed for the constants in the inequality.

The result is a useful complete lower bound with an explicitly available reserve. It supplies neither a domination of the critical gray debit by a paid stopped clock nor a sublinear-in-R estimate. The conditional closing criterion SLC37 therefore remains conditional.
