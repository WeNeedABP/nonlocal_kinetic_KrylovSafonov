# Independent audit of velocity-only reference contact resets

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

**Reviewed source:** `notes/contact_velocity_only_reference_resets.md`, exact
Git blob `b80b8bbe2f291f21f2de8ffc341da42527d64193` (**VCR35-contact**).
The auditor did not author this construction. The underlying full-envelope
regularisation theorem was separately reconstructed in
`challenge_audit_global_envelope_regularisation.md`.

**Verdict: NO_GAP_FOUND in the stated finite-hybrid auxiliary theorem.**
The source retains the original field and full original birth on its newly
declared actual occupation law. Its coupling to a constant reference is an
exact path identity. It does not prove original-law overlap, a uniform
comparison against a changing native field, or the unrestricted target.

## 1. Geometry and the source comparison

At a velocity contact, `G<=U`, `G=U` at the contact, and the velocity
semiconcavity of `U` give

\[
 (\delta_w^2G)_+\leq\min\{q|w|^2,2(1-G)\}.
\]

Splitting the radial integral at a constant multiple of
`sqrt((1-G)/q)` yields `P_G<=C q^beta(1-G)^gamma`, with
`beta=sigma/2`, `gamma=1-beta`. The degenerate value `G=1` follows
directly from the positive-part bound. No source inequality is invoked at
the contact itself.

The selected contact law has

\[
 \int G(u)\,\kappa(du)-G(v)
    =W+\frac q2\int|u-v|^2\,\kappa(du).
\]

In particular its conditional second moment is at most `2/q`; this also
justifies integrability of each of the finitely many resets before any
energy estimate is used. The complete law, including its possible exit
receivers, has mean displacement zero.

Writing each source-even row with paired differences gives

\[
 (L_k-L_\lambda)G
   =\frac12\int\delta_w^2G\,(k-\lambda)\,\nu(dw)
   \leq(\Lambda-\lambda)P_G.
\]

Thus `(V5)` follows with the displayed sign. Negative paired curvature
has not been discarded at a cost: it improves this one-sided comparison.
The original source law is used along every intervening live segment,
not asserted to transfer from an old occupation measure.

## 2. Actual occupation and the finite-mesh estimate

At a fixed classical stage, the small-mark part of `P_G` is uniformly
controlled by the velocity Hessian on a source buffer, the large-mark
part by the global bound, and the remaining finite annulus by uniform
continuity on compact receiving sets. This proves the asserted bounded
uniform continuity on the live source closure, without coefficient
continuity.

After a reset that stays live, the starting point is a genuine contact.
Before the next scheduled reset, velocity displacement equals a constant
stable increment and position displacement is at most `R Delta` until
true exit. The symmetric large/small-jump split gives
`P(sup|J_s-J_0|>eta)<=C Delta eta^(-sigma)`. On its complement one may
compare `P_G` and `G` to their post-reset values. On the bad event the
positive excess in `(V6)` is at most `P_*`, so the bad-event price has
the stated order. Summing expected occupations over intervals contributes
their total length `T`, not the number of resets. Consequently

\[
 e_\Delta\leq T\bigl(\omega_P(a_\Delta)
      +Cq_f^\beta\omega_G(a_\Delta)^\gamma
      +CP_*\Delta\eta^{-\sigma}\bigr)\longrightarrow0.
\]

The mesh is deliberately chosen after the classical stage and `q0`.
Multiplication by `1/q` costs at most `1/q0`; no uniform derivative or
modulus estimate is claimed. The choice `eta=Delta^(1/(2 sigma))` is legal
for every `0<sigma<2`.

Conditioning on any post-reset state, the constant stable kinetic law has
a smooth phase density at every strictly positive elapsed time. Mixtures
retain absolute continuity, and survival only restricts their measures.
There are finitely many exceptional reset instants. This suffices to use
an almost-everywhere original source inequality on the intervening
occupation and avoids evaluating its representative on the singular
contact set. True exits caused by stable jumps or resets are retained.

## 3. Normalised deficit, birth, and reset displacement

For `a=(1-G)/q`, the curvature exponent cancels exactly:

\[
 q^{-1}q^\beta(1-G)^\gamma=a^\gamma,
 \qquad \beta+\gamma=1.
\]

The growth of `q` contributes `-v_q a`. Direct maximisation over
`a>=0` gives

\[
 \sup_a(C_0a^\gamma-v_qa)
  =\beta C_0^{1/\beta}\gamma^{\gamma/\beta}
     v_q^{-\gamma/\beta}.
\]

The source contribution integrates to
`A alpha (1-exp(-l))/(q0 v_q)` and the scalar maximum integrates to
`K T^(1/beta) l^(-gamma/beta)`. At each reset the conditional deficit
drop is `-W/q-(1/2)E|Delta V|^2`. Applying this identity before checking
the sampled receiver for exit is essential and is done in the source.
An initial reset is included in the same calculation.

Stopped Dynkin therefore yields precisely `(V10)`. The terminal quantity
is `(1-G(tau,Z_tau))/q(tau)`, frozen with the actual exit time. Replacing
that denominator by `qf` before the calculation would change the ledger;
the reviewed source does not do so. Since all terminal, birth, and reset
terms are nonnegative, smaller stopped horizons obey the same bound with
the same schedule. The implication `Gamma_k(G)<=4B_G` remains conditional
on the stated native convex-chain meaning of `B_G`.

## 4. The reset feature-square bound

The constant-row chain identity is exact:

\[
 A_\lambda G^2=2G A_\lambda G+\Gamma_\lambda(G).
\]

Because `0<G<=1`, the source and curvature losses are bounded by
`2A alpha` and `2(Lambda-lambda)P_G`. At a reset with conditional gain
`g=W+V_q>=0`,

\[
 E(G_+^2-G_-^2\mid\mathcal F_-)
   =2G_-g+E(|G_+-G_-|^2\mid\mathcal F_-).
\]

Normalising `1-G^2` by `q` gives a negative growth term at least as strong
as `-v_q a`, since `1-G^2>=1-G`; its initial value is at most `2D0/q0`.
The scalar maximum with `2C0`, the doubled mesh error, and dropping the
nonnegative terminal, birth, and mean-gain terms yield `(V11)` exactly.
Thus an expected gain has not been substituted for an unjustified
absolute feature-variation estimate.

## 5. Coupling and native limit order

Let the entire velocity reset displacement be `Delta V_j`, and multiply
it by the indicator that the pre-reset path is live. That indicator is
known before sampling the reset, so the displacement remains conditionally
centred even when its receiver exits. With finitely many resets and the
second-moment observation in section 1, their cumulative sum is a
square-integrable martingale. From `(V10)`,

\[
 E\sum_j|\Delta V_j|^2\leq2(E_\alpha+\mathrm{err}_\Delta),
 \qquad E\sup_{r\leq\tau}|M_r|^2
       \leq8(E_\alpha+\mathrm{err}_\Delta).
\]

Both paths use exactly the same constant stable noise between resets.
Their phase difference up to and including the true exit is therefore

\[
 V_r^\Delta-V_r^{\rm ref}=M_r,\qquad
 X_r^\Delta-X_r^{\rm ref}=\epsilon\int_0^rM_s\,ds.
\]

No position reset or rough-coefficient comparison is hidden in this
identity. The integral is bounded by `T sup|M|`, proving `(V14)` and the
stated buffered-survival comparison. The reference is allowed to keep
evolving; the identity is asserted only up to the hybrid stop.

For `qf=alpha^(r_*)`, `l=c log(1/alpha)`, `r_*>=0`, `c>0`, and
`r_*+c<1`, the two terms in the displayed native estimate tend to zero.
The diagonal mesh may then make its weighted error still smaller.
This proves the finite-experiment statements without constructing an
infinite-reset process. The unscaled height is not controlled by these
estimates unless the actual `qf/alpha` factor is separately controlled.

## 6. Remaining mathematical obligation

The theorem produces a specific constant-reference velocity-reset law
with small original deficit, original birth, reset displacement energy,
and reset feature squares. Path closeness in probability alone cannot
test an arbitrary changing bounded native field. In particular the
stable derivative singularity `t^(-2/sigma)` and the vanishing quadratic
price of sufficiently small jump scales forbid replacing that missing
comparison by a generic second-moment argument. The exact contact
geometry or retained source/birth law must supply the additional
communication step. This audit does not supply that step.
