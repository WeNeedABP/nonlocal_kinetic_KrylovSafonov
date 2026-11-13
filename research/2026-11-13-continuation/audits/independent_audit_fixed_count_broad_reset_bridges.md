# Independent audit of FBR v4: fixed-count broad reset bridges

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Verdict: **NO_GAP_FOUND in the scoped auxiliary construction and
native-interface extension of FBR v4.** No communication theorem or
resolution of docs/research/TARGET.md is certified.

## Exact source binding and review scope

Audited source:

- notes/fixed_count_broad_reset_bridges_and_linear_native_scale.md,
  FBR version 4,
  Git blob fb706172f8e690db0cceef2cbcd6800dd7ba76ef.

The source was fetched as a complete immutable Git blob. Earlier review
began with v2 fe36a21cefe96b1a363052d2fd05dd04d885339f. During review the
author clarified the classical-cutoff future-J identity in v3 and adopted
the same-field two-tilt receiving argument in v4. The present verdict is
bound to v4, including those clarifications; it does not silently read
a classical Hamiltonian density into the limiting field.

Exact supporting texts reconstructed:

- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- NGB v2 2c07b3240b5265ba83bfe59e03f373e114d57ef8.
- NKT v1 67572740022fb34a27c07e033f4f4d6797876b72.
- HPA v1 51a5fcb9f517c62ea3155d1cd1c2315f6646427c.
- HPT v1 58c0ca3bff86cb10b14414d3a658d63b5d6dd98f.
- CLR 904587d099a0406943af82a1ac6e2aa88ba6ee34.

The audit checks the actual broad-channel reservation, fixed-count
conditioning, generator and canonical drift, the unchanged old source,
own-law adjoint/Bellman fields, same-k versus k+1 receiving work, and
the final-old-count kinetic-variation transfer. It does not supply any
spatial overlap or signed-current estimate absent from FBR.

## 1. Broad receiving lower bound and disjoint reservation

After removing the entire old even marked channel and allowing every
original-even control in the chosen margin, FBR explicitly retains a
positive original-even lower core. This is a construction premise and
is satisfied by making the original marker prefactor epsilon small
before selecting the initial cohort. Scaling g does not change the
natural ratio g(v')/g(v) or the normalized eta.

For m=d+sigma,

    g(v')/g(v)=<v>^m/<v'>^m,
    |v'-v|<=2<v><v'>.

Therefore

    [g(v')/g(v)] |v'-v|^(-m)
       >=2^(-m)<v'>^(-2m).

This proves a uniform receiving lower bound by a structural multiple
of eta(v')dv', even for arbitrarily large incoming velocity. No incoming
velocity cutoff is hidden in FBR1.

The elementary dilation inequality is also correct:

    eta_R(v')=R^(-d)eta(v'/R)
                  <=R^(2m-d)eta(v')
                  =R^(d+2sigma)eta(v').

Hence a_R=c1 R^(-d-2sigma) reserves the broad product mechanism
a_R eta_R below a fixed fraction of the UNUSED core. Its disjointness
from the full old even channel is explicit and essential. The old
product source, the old reflected half, every residual small mark, and
all receiving tails remain present.

## 2. Exact count conditioning

For the independent marked broad clock K, the count probability

    p_(n,R)=exp(-a_R T_b)(a_R T_b)^n/n!

is positive and independent of the original-even control. The control
can respond predictably to the count, but does not change that designated
clock's deterministic rate. Conditional on initial source data the clock
has the same Poisson law. Thus conditioning on K_(T_b)=n leaves the
initial tagged product cohort, its observed birth fibers, and the two
color masses unchanged.

At a prefix elapsed time c, the conditional-event density is

    h(c,k)=P(Pois(a_R(T_b-c))=n-k)/p_(n,R).

It is zero for k>n and bounded above by 1/p_(n,R). On the bridge support
and before H_0<T_b it is positive. The bounded-density comparison for
nonnegative functionals is exactly the conditional-expectation identity;
it does not require the event and the payoff to be independent.

The h ratio at a broad jump is

    h(c,k+1)/h(c,k)=(n-k)/[a_R(T_b-c)],

which gives lambda_k(c)=(n-k)/(T_b-c). All old source and residual jumps
leave k unchanged and have h ratio one. Their compensators really are
unchanged, not merely estimated by old compensators. The upper bound
lambda_k<=n/(T_b-H_0) is uniform over the entire reward/current prefix.
No singular bridge-end intensity enters the displayed estimates.

## 3. Generator, count receivers, and canonical drift

The exact vector generator is

    (T+L_Qb)F_k
      -a_R(Pi_R F_k-F_k)
      +lambda_k(Pi_R F_(k+1)-F_k).

The subtraction is a SAME-k old physical mechanism. The reinstated
actual bridge mark has receiver k+1. This distinction is retained in
the source and energy calculations.

Changing a finite uncompensated velocity channel by
(lambda_k-a_R)eta_R(v+w)dw changes its small-mark canonical drift by

    (lambda_k-a_R)int_(|w|<=1) w eta_R(v+w)dw.

Thus FBR8 has the correct sign and is absolutely convergent. One must
not change only the compensated jump measure and retain the old drift.
The finite-channel formula already contains this correction exactly.

The conditioned law can be constructed by its bounded terminal-event
density, or directly by the unchanged residual Poisson mechanisms and
the finite-state bridge clock. This construction preserves the pure-jump
filtration needed for the limiting semimartingale argument. It does not
rely on an unproved martingale problem for a new rough infinite-activity
row.

## 4. Own classical adjoint and native linear estimates

The transfer constant 1/p_(n,R) is fixed when n,R are fixed. Therefore
the original controlled sharp-decoder reward and counted old-source
functionals retain power one in alpha.

The harmonic field must be the bridge's OWN conditional reward value.
FBR constructs it this way. At fixed j,n,R its backward equations form a
finite system. The added/reset operators are bounded on every required
C_b^ell space: x derivatives commute with the eta_R integral and
incoming-v derivatives of that integral vanish. The bounded smooth
rates before H_0 permit the NLA Duhamel construction. The probability
representation gives range 0<=U<=A(t).

The observed original birth S is retained. More explicitly the field is
U^S(t,x,v,k), with c=t-S in the bridge rates; all estimates can be read
fiberwise in S and integrated without dividing by individual fiber mass.

Before reward, U_t=E_bridge[Y|F_t], so binary affinity and the full
martingale-square identity apply. The full bridge square includes
U(t,x,v',k+1)-U(t,x,v,k), not a same-k substitution.

The old source has constant rate a, receiver eta, and unchanged count
coordinate k. Its actual source is m_(c,i,k)(dx)eta(dv). Hence NLA/HPA/HPT
apply to this own field and this genuine source. The integrated age-kernel
bound is uniform in source age; the pointwise bound still loses 1/h.
The sharp theta_j ignores k, so the fine classifier budget transfers with
a fixed constant C_(n,R). No sharp modulus is assigned to U or F.

## 5. Original-even Bellman controls on the bridge

The b-dependent part of the generator is exactly

    L_b^g F_k=(1/2)int b D_g F_k nu.

Neither the bridge rate nor p_(n,R) changes with b. Thus the same
finite-annulus Hamiltonian and control verification apply componentwise.
The full physical row is not truncated.

At fixed cutoffs, the finite-state reset terms are bounded classical
perturbations. For cutoff-independent continuity, equal k states use the
same bridge clock and the same receiver. A matched bridge reset makes
the two velocities equal and leaves their position difference unchanged.
The residual old large-jump mismatch is handled before its first unmatched
jump, exactly as in NGB; no heavy unmatched jump is inserted into an L2
difference estimate. The small-jump radial coupling and canonical drift
remain those of the positive residual plus the copied original-even control.

The resulting limits therefore retain the exact D_g work and the FULL
bridge bracket along the unchanged bridge baseline. The control-cutoff
limit is continuous, but no classical equation for it is asserted.

The old entire even-channel tilt is disjoint from the broad mechanism.
Under that tilt the broad count probability is still p_(n,R), so the
normalizing ratio between the conditioned laws is exactly one. The usual
old-channel likelihood is valid on the bridge.

## 6. Classical future potentials and passage at true receivers

NGB's identity is, at each classical Bellman cutoff ell,

    V_ell-U=E_baseline,future int J_ell.

It is not a claim that the limiting F has an instantaneous J density.
FBR v4 now states this scope explicitly.

At old-source receivers the count stays k. At broad receivers it becomes
k+1. For V_ell-U, optional conditioning and Tonelli bound the old receiving
sum by the counted future-J_ell budget. The broad receiving sum is bounded
by n times the total J_ell budget, because the prescribed bridge count is
at most n.

At each actual receiving state V_ell converges locally uniformly to F.
Every path has a finite old-source count on the fixed horizon, with an
integrable final count, and at most n broad marks. All fields lie in [0,1].
Thus dominated convergence at receiving sums, or Fatou at nonnegative
receiver integrals, passes these inequalities to F without identifying
a new limiting Hamiltonian density.

For the REMOVED same-k broad term, eta_R<=R^(d+2sigma)eta permits comparison
to the paid OLD eta receiving error. Together with the incoming error this
gives FBR15. This is the correct proof: that removed same-k term is not an
actual broad bridge jump.

For the actual broad term, compensation retains the k+1 receiving value.
The harmonic receiving sum equals a final-count reward error and is
bounded by n E|Y-I|; the Bellman gap uses the preceding future-potential
argument. This proves FBR16 at its specified pre-reward scope.

## 7. The same fields under a final-old-count tilt

This was the substantive clarification supplied during the review.
A baseline future-potential identity cannot simply be read as an identity
under a different law. FBR v4 uses two fixed tilts instead.

Choose 1<gamma<gamma' with both old entire even-channel perturbations
strictly inside the original control margin. Strict-margin Bellman Dynkin
and controlled native reward fidelity give

    E[(gamma')^(N_H^ev) int J_ell] <=C_(n,R)d_j+o_ell(1),
    E[(gamma')^(N_H^ev)|Y-I|] <=C_(n,R)d_j.

These are genuine exponential final-count bounds, from the exact likelihood
whose compensating factor is structurally bounded; they are stronger than
merely knowing a first count moment.

For any stopping time R before H, bounded old-even intensity gives

    E[gamma^(N_H^ev)|F_R] <= C gamma^(N_R^ev).

Apply this to a nonnegative F_R-measurable baseline harmonic error or
baseline classical Bellman gap. Conditional on the POSTjump filtration,
the baseline identities then move |Y-I| or int_R^H J_ell inside the
expectation. Summing old births costs at most N_H^ev; summing broad births
costs at most n. The elementary inequality

    (1+N_H^ev)gamma^(N_H^ev)
                           <=C_(gamma,gamma')(gamma')^(N_H^ev)

absorbs these factors. The same reasoning pays incoming errors, by
conditioning at their deterministic time and integrating.

Therefore the SAME receiver work in FBR15--16 is paid under the fixed
gamma-tilted bridge. Neither U nor F is refitted. The same receiving-sum
limit passes this statement to F.

## 8. Limiting kinetic variation and its exact scope

The old paired part of the scalar physical generator is bounded by the
paid integral of |D_gF|. FBR15--16 pay its two finite count corrections.
Hence its absolute integral is finite along the same law.

The bounded supermartingale F plus accrued reward has a predictable
increasing compensator A. Its expected total mass is linearly small.
The field is continuous in time/phase at each k and physical/count jumps
before H_0 are totally inaccessible; thus A is continuous. The constructed
filtration is pure jump. The full compensated physical jump integral has
the same jumps as its martingale part, so NKT's identification applies.

Symmetric physical small-mark cutoffs retain the old paired generator.
Broad marks have finite total count and absolutely continuous receivers;
their possibly small nonzero velocity jumps are eventually included as
the cutoff decreases. Their finite generator terms converge by domination.
The remainder after these actual symmetric sums is therefore continuous
and of finite variation, with expected variation C_(n,R)d_j on the
PRE-REWARD strip.

Under the fixed gamma tilt, the SAME baseline compensator A has the drift
correction L_b_gamma^g F. Taking expectation at the FULL reward endpoint,
where F(H)=0, gives

    E_gamma A_H
      =E F(S)-E_gamma Y+E_gamma int L_b_gamma^g F
      <=C_(n,R)d_j.

The bounded field and paid drift justify localization/UI as in NKT.
The two-tilt receiver estimates pay the full baseline generator under
this changed law. Its exact likelihood then yields the final-old-count
variation bound FBR19. The resulting recent weighting costs d_j/h.
No instantaneous source trace or classical transport derivative of F
follows from this path-variation statement.

## 9. Preserved limitations

All constants may depend very badly on the FIXED n,R. In particular

    log(1/p_(n,R))
      =a_R T_b-n log(a_R T_b)+log(n!).

No alpha-dependent reset choice can use a uniform linear native budget
without explicitly comparing this cost to its intended amplification.
The bridge is not a positive-overlap theorem, and its count coordinate
must remain in any observed current formula. The source, physical square,
copy current and common velocity flux still need their own signed
estimates.

The scoped auxiliary result and its corrected same-field transfer are
supported by the reconstructed arguments above. The unrestricted
mathematical target remains open.
