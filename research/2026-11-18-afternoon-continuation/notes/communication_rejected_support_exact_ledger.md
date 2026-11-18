# Accepted support cancellation and the exact ledger for rejected records

**RSC30 v3, 18 November 2026.** Auxiliary identities and a conditional amplification criterion, with an automatic bound on normalized unmatched support tails. The cancellation of the large support terms on accepted records is exact. Rejection and continuation do not, by themselves, give a geometric decrease of the remaining support cost. No unrestricted estimate is claimed.

## 1. Fixed original experiments and support notation

Use MAP29's exact sharp anchors `U(0,z_i)=i`, original own-law martingales, and opposite-anchor support functions

\[
 \begin{split}
 B_0(t,z)&=B_\alpha(z-\bar z_1(t)),\\
 B_1(t,z)&=B_\alpha(z-\bar z_0(t)).
 \end{split}
\]

Its deterministic comparison gives

\[
                   -U(t,z)\le B_0(t,z)-1+C_0\alpha t,
              U(t,z)-1\le B_1(t,z)-1+C_0\alpha t.                \tag{1}
\]

Here `B_alpha>=exp(-c alpha)`, equals one at the exact initial contact, and has the stated stable-integrable positive growth. Work at one fixed structural tuple and exponent, retaining the actual full receiving tails. Each original margin is stopped at its own honest `tau_i<=H` with the usual localization and uniform integrability. Its complete stopped law is `P_i`, of mass one.

Choose accepted submeasures `mu_i<=P_i`, of the same mass `m`, and let `nu_i=P_i-mu_i` be their genuine unmatched remainders. Let `pi` be any joining of the two accepted submeasures. No adaptedness of this output joining is required.

## 2. Exact cancellation

Write `Delta U=U(t_1,z_1)-U(t_0,z_0)` on the pair space. Optional sampling gives the **identity**

\[
 \boxed{\displaystyle
 m-\int\Delta U\,d\pi
       =\int (U-1)\,d\nu_1-\int U\,d\nu_0.}                    \tag{2}
\]

Indeed `int U dP_0=0` and `int U dP_1=1`. Therefore

\[
 \int\Delta U\,d\pi
       =1-\int U\,d\nu_1+\int U\,d\nu_0,
\]

and `nu_1` has mass `1-m`. Combining (2) with (1),

\[
 m-\int\Delta U\,d\pi
 \le \sum_{i=0}^1\int [B_i-1+C_0\alpha t]\,d\nu_i.             \tag{3}
\]

Thus the supports of the **accepted** records do not appear at all in the right side. This is sharper than inserting the full original expectations of the support growth. Since `B_i-1` can be negative in the smoothed core, its sign must not be silently discarded in an asserted identity; replacing it by its positive part gives a valid upper bound.

If the joining retains the complete label `(x-tc,c)` and its lag is at most `h<1/A`, the genuine temporal comparison from ASH29 section 1 gives

\[
 m\,[1-(Ah)^{\alpha/\sigma}]
 \le \sum_{i=0}^1\int [B_i-1+C_0\alpha t]\,d\nu_i.             \tag{4}
\]

The profile itself, rather than a new joint process, supplies this comparison. Constants may depend on the fixed order and ellipticity tuple. There is no small-order restriction in the cancellation algebra. Unlike the uncanceled pointwise slack bound, (4) does not require `|c|>=4`: no lower bound for an accepted support is used after (2), and the free-characteristic temporal estimate is uniform in its base velocity.

### Conditional closure criterion

Consider sharp exponents tending to zero. If such experiments have `m>=m_*>0`, a fixed `h<1/A`, and

\[
 \sum_i\int [\alpha^{-1}(B_i-1)_++C_0t]\,d\nu_i
                               \longrightarrow0,                \tag{5}
\]

then division of (4) by `alpha` gives a contradiction. The left side tends to at least `m_* log(1/(Ah))/sigma>0`.

In fact, for the original compact sharp anchors and `H<=1`, the normalized positive support excesses are uniformly integrable automatically, as the following direct estimate shows. Thus it is enough that the actual unmatched masses tend to zero.

### Automatic unmatched-tail estimate

If an unmatched submeasure `nu_i` of the true stopped law has mass `0<delta<=1`, then, for `0<alpha<=alpha_0<sigma/2`,

\[
 \frac1\alpha\int(B_i-1)_+\,d\nu_i
       \le C\delta^{1-\alpha/\sigma}
                         [1+\log(1/\delta)].                    \tag{5a}
\]

The constant depends only on the fixed tuple and the chosen exponent ceiling. In particular the right side is at most `C delta^(1/2)[1+log(1/delta)]`, which tends to zero independently of `alpha`.

To prove this, write `R` for the largest opposite-anchor kinetic gauge of the actual path through `H`. Since the anchors are bounded, `H<=1`, and `X_t=x_i+int_0^t V_s ds`,

\[
 R\le C[1+\sup_{t\le H}|V_t-v_i|].
\]

The original conditional maximal estimate therefore gives

\[
             P_i\{R>C e^u\}\le C_1H e^{-\sigma u},\qquad u\ge0.
\]

On its bounded core `alpha^{-1}(B_i-1)_+<=C`; outside it `B_i=R^alpha`. The layer-cake formula, applied to the unmatched submeasure and dominated by the **original whole-path** tail, bounds the normalized expectation by a structural multiple of

\[
 \delta+\int_0^\infty e^{\alpha u}
                         \min(\delta,C_1H e^{-\sigma u})\,du.
\]

If `C_1H<=delta`, integrate the exponential tail directly. Otherwise split at `u_*=(1/sigma)log(C_1H/delta)`. On the first part use `int_0^{u_*}e^{alpha u}du<=u_*e^{alpha u_*}`; the second part is `delta e^{alpha u_*}/(sigma-alpha)`. Since `H<=1`, these are bounded as in (5a). This also covers an unmatched Radon–Nikodym weight rather than an event, because its tail mass is bounded both by `delta` and by the original tail. No conditioning changes the true velocity estimate.

For fixed `delta`, passage `alpha->0` in (5a) gives the sharper scale `C delta[1+log(1/delta)]`. Consequently one can also obtain a contradiction from a sufficiently small fixed unmatched mass, after comparing the explicit structural constants against the left side of (4); convergence of that mass to zero is a clean sufficient criterion, not a necessary one.

This criterion is a proved implication. The required decay of the actual unmatched mass has not been obtained for the unrestricted original class.

## 3. Sequential rejection must retain the actual active population

One may implement an accepted submeasure by a coin at its own record, whose retention probability is its Radon–Nikodym density relative to that own stopped law. If that coin rejects, the original path can be continued. This is legitimate without any common filtration for the two colors. It does **not** make the rejected path a fresh copy starting from its old bit.

Here is the exact finite-stage ledger. On margin `i`, let

\[
                     0\le\tau_{i,1}\le\cdots\le\tau_{i,N}\le H
\]

be honest successive stopping times, with independent retention coins revealed at their corresponding times. Let `A_{i,k}` be acceptance at stage `k` and no earlier acceptance, and `S_{i,N}` survival through all `N` rejections. Stop a rejected survivor at its final fallback `tau_{i,N}`. The resulting final stopped time `T_i` equals `tau_{i,k}` on `A_{i,k}` and the fallback otherwise. It is an honest bounded stopping time. Consequently

\[
 \sum_{k=1}^N E_i[1_{A_{i,k}}U(\tau_{i,k},Z_{\tau_{i,k}})]
       +E_i[1_{S_{i,N}}U(\tau_{i,N},Z_{\tau_{i,N}})] = i.        \tag{6}
\]

All these are unnormalized subpopulation expectations. They include the posterior field value carried by every rejection. If the accepted measures at each stage can be paired with equal masses between the two colors, add their pairings. This is one subcoupling of the two final stopped marginals. Equations (2)–(4) apply to this sum with the final unmatched survivor laws, with no factor equal to the number of stages.

If the cumulative accepted masses differ between colors at a stage, only their equal common part may be paired; the excess stays in the appropriate active population. It cannot be discarded and later called a balanced fresh source. The algorithm has to retain those unnormalized masses when defining the next pair of record laws.

For any smooth support test with integrable original generator, the corresponding stopped Dynkin ledger is

\[
 \sum_{k=1}^N E_i[1_{A_{i,k}}B_i(\tau_{i,k},Z_{\tau_{i,k}})]
 +E_i[1_{S_{i,N}}B_i(\tau_{i,N},Z_{\tau_{i,N}})]
 =B_i(0,z_i)+E_i\int_0^{T_i}(\partial_t+\mathcal L_i)B_i(t,Z_t)\,dt.
                                                                  \tag{7}
\]

The right side is the **active** original physical-time drift integral up to the final stop. Conditional laws after rejection preserve the original future characteristics, but their initial distributions and field expectations have changed. Applying an unconditional one-shot common-component lower bound repeatedly would require a new uniform bound for these actual selected histories.

## 4. Two precise limits of a proposed geometric retry

First, a one-shot overlap statement for two unconditional record laws says nothing quantitative about overlap of their arbitrary rejected subpopulations. Even on a finite label set, two probabilities can have a common component of mass `m` while their two remainders have disjoint supports. They can stay disjoint under an identity continuation. This elementary calibration concerns the logical implication, not the original kinetic kernel.

Second, using the existing short-window lower supply alone does not produce arbitrarily many efficient retries in a bounded clock. Suppose a particular construction only guarantees a matched probability at least `c h^(1+delta)` on an interval of duration `h`, with `delta>0`, uniformly for its admissible entering histories. Splitting a bounded duration `H` into `N` equal windows would yield at best the guaranteed cumulative scale `N c(H/N)^(1+delta)=cH^(1+delta)N^(-delta)` from those guarantees. Replacing these by a fixed success probability per retry is unjustified. This does not upper-bound the actual optimal success probability; it identifies the missing estimate in that proposed use of the known lower bounds.

Nor can one simply let the final physical horizon grow without checking (5): `C_0 t` and the opposite-anchor support may grow on the rejected survivors, while the temporal comparison on accepted pairs needs their **absolute** lag to remain below `1/A`. A common fixed normalized lag in larger and larger kinetic boxes does not retain that absolute-clock condition.

## 5. Next action and source versions

The useful unresolved target is now concrete: construct an adaptive first-acceptance experiment, within a bounded physical horizon, whose actual unmatched mass tends to zero while a positive accepted mass retains an absolute lag below `1/A`. Estimate (5a) then supplies (5). A valid proof can use conditional accepted-label overlap, a genuinely favorable stopped Lyapunov drift, or another direct estimate on the final rejected support excess. The exact cancellation permits this improvement; it does not supply it.

Source inputs inspected: MAP29 blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`; ASH29 blob `4cb588b3b00b872aac4c22cea02941683ebfabaa` and audit `80966dfc690c4407777ee4ef92d834b16dd43209`; QFS29 `reviewer_polynomial_window_phase_synchronization_and_curvature.md`, blob `a522a2a85312dba59349b899a6bde9d53052db0c`; JMR29 `receiver_joint_filtration_mark_labels_and_synchronous_countercalibration.md`, blob `d35738a16a981bd243918d5b6fe188ba0ae44d38`. All are in `research/2026-11-18-morning-continuation/`. The cancellation idea was requested by `/root`; the exact identities and finite-stage bookkeeping were written and self-checked by `/root/communication`. Independent review is requested.

## Reconstruction provenance

The initial local v2 had Git blob hash `b00441103dde72f3b191a6ae6093d440e54640bb`. The executor became unavailable before that file was uploaded. This v3 was reconstructed from the complete tool-call history and checked equation by equation. It preserves the mathematical statements and proofs but is not claimed to recover the original v2 bytes; several mathematical spacing escapes and the preceding scope sentence were normalized. The original local v2 hash remains recorded for recovery if the executor returns. This reconstructed version is the one supplied for review and publication.
