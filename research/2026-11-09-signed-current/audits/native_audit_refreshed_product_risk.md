# Audit: refreshed product risk and its remaining transport action

Date: 2026-11-09 UTC. Reviewer: native_regularization.
Source: notes/refreshed_product_risk_relative_collision_and_transport_ledger.md.
Source blob: **5aacd0b9148bc27869f1a364911f2effb49a4aeb**.
Verdict: **NO_GAP_FOUND in the stated auxiliary ledger and native-face scope**.

This is a written reconstruction, not formal verification. The original
Hölder target remains open. The source explicitly leaves the combined
transport action RPT11 unpaid; this audit does not infer a bound on it.

## 1. Full-tail multiplier and legal actual source equation

For \(m=d+\sigma\), the source uses
\(\kappa(v)=\kappa_0\langle v\rangle^{-m}\), a natural receiver of the
same tail order, and a distinct fast observation Student. This
distinction is essential and is correctly maintained.

I checked the actual subkernel domination from the elementary
three-point inequality
\[
 \langle v\rangle^{-m}\langle v'\rangle^{-m}
 \le C\langle v-v'\rangle^{-m}.
\]
It permits a sufficiently small fixed \(\kappa_0\), with every
receiver retained. A further fixed reduction to reserve several
channels changes only the marking decomposition, not the actual law.

The centered second-difference bound is relative for the NATURAL
tail:
\[
 \int|\delta_w^2\langle v\rangle^{-m}|\,\nu(dw)
 \le C\langle v\rangle^{-m}.
\]
For \(|w|\le\langle v\rangle/2\), Taylor's formula gives the
relative \(w^2/\langle v\rangle^2\) bound, whose integral is
\(O(\langle v\rangle^{-\sigma})\) times the original multiplier.
For the remaining receiving integral, split its new velocity at a
fixed fraction of \(\langle v\rangle\). On the inner portion the
jump density is at most \(C\langle v\rangle^{-m}\), while the
multiplier is integrable. On the outer portion the multiplier
is at most \(C\langle v\rangle^{-m}\), and the remaining jump
mass is finite and uniformly bounded. The original-state term
has the same bound. This proves RPT4 uniformly for the original
even \(q\le\Lambda\), without differentiating \(q\).

Because \(m>1\), \(|v|\kappa(v)\) is bounded in every allowed
dimension and order. Testing the actual cohort equation by
\(\kappa(v)\psi(s,x)\) therefore legitimately gives
\[
 \partial_c m_i=-\operatorname{div}_xF_i+g_i,\qquad
 |g_i|\le C m_i,
\]
with \(F_i\) a finite vector measure. This requires no first
moment of the actual law or the natural product receiver.
The relative signed-measure estimate is obtained before any
phase convolution, so it remains valid afterward.

## 2. Both derivatives and the complete perspective identity

I reconstructed RPT10 separately:

- The physical-age derivative is
  \(-\operatorname{div}_x(F_i r_b*C_\tau)+(g_i r_b)*C_\tau\).
  It is globally \(L^1\) on a positive-copy strip because
  \(F_i\) has finite variation and \(\nabla_x k_\tau\in L^1\).
- The copy derivative is
  \(N_i*j_\tau+A_0L_\nu Q_i\).
  ASC's signed-kernel identity and the FAST observation Student
  give \(j_\tau\in L^1\) for all \(0<\sigma<2\).
  No absolute first moment of the genuine stable noise is used.

The observed birth coordinate remains a nondifferentiated
parameter. The bounded first variation of the homogeneous
perspective risk is \((i-u_Q)^2\). Subtracting these two legal
derivatives produces precisely
\[
 (\partial_\tau-\partial_c)R_Q
  =\mathcal T_Q+A_0D_\nu(Q)-\mathcal L_{u_Q}((g r_b)*C_\tau).
\]
The signs in RPT11--12 are correct.

The natural receiver's absolute centered-difference bound gives,
uniformly on finite symmetric mark annuli,
\(|L_\nu^{\varepsilon,R}Q_i|\le C Q_i\). Pairing with the
current bounded squared loss gives the exact nonnegative
Dirichlet action. Monotone convergence for that action and
dominated convergence for the signed centered generator prove
\[
 0\le D_\nu(Q)\le C R_Q.
\]
Likewise \(|g_i|\le Cm_i\) proves the other relative
production bound by testing each color against its OWN
current nonnegative loss. Hence RPT14 is justified with no
copy-floor factor.

Formally, removing the common output transport yields
\(-\mathcal L_{u_Q}(M_c[T,J]C_\tau)\), with exactly the
sign in RPT15. The source correctly treats this as the
combined RPT11 action at low orders. It does not assert an
absolutely integrable separate \(v'\)-flux for the natural
receiver. The proof of RPT12--14 does not require that
separated flux or an unproved cancellation of its tails.

## 3. Receiving-prior identity and the native fine face

Weighting the old cohort by deterministic \(\kappa(v)\)
preserves its ordinary posterior \(b\). Conditional on \((s,x)\)
under this weighted prior, the mean of \(b\) is the refreshed
product posterior \(\beta_c\). Therefore the law of total
variance gives RPT16 exactly.

For the actual source receiving energy, the source velocity
and the fresh receiver are conditionally independent given
\((s,x)\). Expanding
\[
 b^{\rm tr}(x,v')-b(x,v)
 =[b^{\rm tr}(x,v')-\beta_c(x)]
   +[\beta_c(x)-b(x,v)]
\]
kills the cross term. This proves RPT17 with the stated true
receiving version. Neither its measure nor its coefficient is
replaced by an unweighted phase prior.

Restricting the actual full-row cohort energy to this genuine
channel gives \(\int D_J(c)\,dc\le D\). Also
\[
 r(M_c\kappa)
 \le\|\kappa\|_\infty r(M_c)
 \le4\|\kappa\|_\infty D.
\]
Together these give exactly the factor
\(4\|\kappa\|_\infty L_0D+D\) in RPT18.

The posterior of \(N_L=m_i r_b\) is spatial, so the independent
pure vertical fine observation leaves its risk unchanged.
Weak convergence of the actual state, bounded continuity of
\(\kappa\), the fixed product refresh, and \(C_\tau\to V_H\)
give the asserted convergence against bounded continuous
estimators. Taking the infimum over such approximations
yields the required limsup RPT19. No lower semicontinuity
or arbitrary weak-convergence continuity of Bayes risk
has been used.

## 4. Coarse face, constant choices, and remaining obligation

I also read DCA's complete source statement. Its per-color
lower bound holds on the SAME observed birth-time strip,
rather than merely after uncolored time integration. The
original birth receiver is independent of the tag and
incoming spatial variable. Thus the factor
\(\int r_0\kappa>0\) in RPT20 is fixed and common to both
colors. The new natural receiver retains a fixed positive
mass on a compact velocity set. DCA's compact-output
positive-copy argument therefore gives the stated coarse
floor.

Positive-copy \(L^1\) translation continuity, together with
actual source right continuity and bounded \(\kappa\),
justifies the coarse total-variation limit. Every endpoint
remains before the actual cap; the original native true-exit
allowance stays in \(D\). No extra stopping or killing has
been inserted.

The source's conclusion is appropriately narrow: its
refreshed risk has paid native fine and structural coarse
faces, and every physical collision/reference-copy collision
term is relatively bounded by that OWN risk. The remaining
action is exactly RPT11. Color-dependent spatial fluxes
\(F_i\) have not been replaced by a common velocity, and the
natural receiver's positive density does not bound their
action on a fine spatially copied posterior.

## Provenance and dependencies checked

- RPT source, blob 5aacd0b9148bc27869f1a364911f2effb49a4aeb,
  read in full.
- DCA source, blob e84ea6dec7d61ccef9a2b2b6c5cadbf5b229b646,
  reread in full for the observed-birth coarse and native-face
  hypotheses.
- ASC, blob 3507c1c689110942907dffb21754f356616a8fe1:
  authored and previously reconstructed by this reviewer;
  its already reviewed all-order signed-kernel result is
  explicitly used, not newly independent evidence.
- The perspective/source conditional-variance steps and the
  relative full-tail collision bounds above were reconstructed
  directly for this audit.

While the source was being written, this reviewer independently
considered a related reflected-kernel three-point bound.
That observation was shared with the author before this audit;
the reflected extension is not used by RPT or needed for this
verdict.

