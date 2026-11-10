# Independent audit of the capped broad-source native ledger

Date: 2026-11-10 UTC. Auditor: /root/transport_alternative.

**Source audited:**
`notes/capped_broad_source_acceleration_preserves_full_native_curvature.md`
(CAC), exact Git blob `f851e6d090107fb650ffa65b4e550c12bd28c709`.

**Verdict:** NO_GAP_FOUND in the stated auxiliary capped-change-of-law and
native-ledger conclusions. The scalar trace in CAC12 is valid for a
spatial-only independent copy with a uniform first noise moment. That copy
scope is made explicit below; a ballistic broad-velocity copy has an
additional moment factor. Neither the full native package nor this audit
supplies spatial uniform integrability or closes the target.

## 1. Inputs and exact law scope

Read CAC and FCD in full, and reconstructed the scaling against FGT/RLB.
FCD's frozen source is
`notes/fixed_clock_dilated_source_and_fast_weight_diffusion.md`,
blob `f6bc228d23bce4e0fa99d8f04cefd983bed4ee21`.
The original CPB field and CBRF/CFL clipping ledgers were previously read in
full for the independent CFL audit; their full jump and true-exit scope is
retained here. CAC5 is an explicit input, not deduced from a small posterior
risk. In particular both the first-order drift variation and the separate
absolute centered curvature must be available on the original law.

Fix a finite physical horizon. There are three different laws: original,
product-start ground-state transformed, and count-capped accelerated. The
last law is Markov only after adjoining its count if necessary. No identity
of their ordinary phase posteriors is used. The field, immutable tag,
original first exit, and actual receiving values are the same path
observables under the equivalent finite-horizon changes.

The audit reconstructs CAC2--12. Preservation of the Brownian weak limit is
conditional on FCD's stated limit theorem; the additional cap argument
needed for that preservation is checked directly in Section 2.

## 2. True stopped likelihood and cap memory

The pre-acceleration marked intensity is
\(a_R=a_*R^{-\sigma}\), the desired intensity is
\(\lambda_R=a_*R^2\), and
\(c_R=R^{2+\sigma}\). Under the base transformed law, the density
stopped at the actual \(K_R\)-th event is
\[
 L_t=c_R^{N_{t\wedge S_{K_R}}}
       e^{-a_R(c_R-1)(t\wedge S_{K_R})}.
\]
This is the standard compensated counting exponential, with predictable
multiplier \(c_R\) before the cap and one afterward. It is bounded by
\(A_R=c_R^{K_R}\); hence localization gives a true mean-one martingale.
The new compensator is \(\lambda_R\) before the cap and \(a_R\)
after it. Counting all marked events, including original-origin events,
is necessary and is done by CAC. The postcap dynamics retain the counter
memory rather than incorrectly reusing a phase-only generator.

Capped and unrestricted accelerated laws coincide until the cap. The
chance to reach it by \(T\) is therefore the Poisson tail at mean
\(\lambda_RT\), bounded by \(e^{-c_TR^2}\) for
\(K_R=\lceil2\lambda_RT\rceil\). Their restrictions to the no-cap
event are identical, and both cap-event masses equal that tail. Thus their
total-variation distance in the supremum-over-events convention is at most
that mass. This is a full path-law statement, so it transfers any bounded
path-space weak-limit test; it does not compare different postcap paths.

The preceding ground-state density has the exact initial normalizer
\(R^{-\sigma}a_0(R)\), with \(a_0(R)\ge a_0(1)>0\), and a
uniform upper bound from the lower potential. Multiplying it by \(L_T\)
proves CAC4 for every nonnegative measurable functional by monotone
convergence. No second moment of clipped curvature is being presumed.

## 3. Mixed field curvature and the true exit

Under the original law, use the actual stopped clipped field
\(F=f(t\wedge\tau,Z_{t\wedge\tau})\). Its predictable variation
and its full jump covariation are well defined from CPB/CBRF. Before the
exit, the ground-state change adds the predictable drift
\[
 \Gamma_q(g_R,f)/g_R(V_{t-}).
\]
This is the predictable covariation of the field martingale with the
ground-state density divided by its incoming density. It remains valid
for the clipped field by its bounded semimartingale decomposition and
square-integrable jump integrands; no fictitious classical derivative of
the clipping corner is taken.

The integral is stopped with the predictable pre-exit indicator, and its
mark integrand includes the true receiving value even when that jump causes
the exit. Subsequent motion of the un-stopped phase is not substituted for
the stopped field. Since the finite path laws are equivalent, these path
and stopping conventions do not change under the likelihood.

Scaling \(g_R(v)=R^{-\sigma}g(v/R)\) gives, uniformly in the state,
\[
 \Gamma_q g_R\le C R^{-3\sigma}.
\]
The two powers from amplitude and one from the stable mark measure are
all present. At a deterministic predictable time, the endpoint factor
\(g_R(V_t)\) in the product-start density cancels the denominator in
the added drift. Cauchy--Schwarz on the original path/time/mark measure
then gives
\[
 E^{g_R}\int\frac{|\Gamma_q(g_R,f)|}{g_R}
 \le \frac{C_T}{R^{-\sigma}a_0(R)}
       (C_TR^{-3\sigma})^{1/2}(CD)^{1/2}
 \le C_TR^{-\sigma/2}\sqrt D.
\]
This verifies CAC7, including the sign-independent full large-mark cross
drift. Applying the bounded cap density afterward multiplies this bound
by \(A_R\), as used in CAC11.

For the transformed jump bracket, cancellation instead leaves the receiving
factor \(g_R(v+w)\). Its bound by \(\|g_R\|_\infty\) cancels
the scale of the initial normalizer, proving CAC8. The capped physical row
is at most \(c_R\) times the full transformed row at every augmented
state. Thus the actual full capped bracket is at most
\(C_TA_Rc_RD\). None of these estimates discards the exit jump or
truncates an overshoot to the spatial or velocity boundary.

## 4. Dilated receiver and accelerated finite drift

The even channel
\[
 K_R(v,y)=g_R(v)[r_R(y)+r_R(2v-y)]
\]
is uniformly dominated by the original full row after choosing the fixed
amplitude once. Both sides scale by \(R^{-d-\sigma}\). Its exact
binary affine deficit identity is the scaled CFL identity, and its full
centered second difference is paid by the original \(\mathcal A_f\).
It follows that
\[
 E^{\rm old}\int g_R(V_t)\int r_R(y)|f(t,X_t,y)-I|\,dy\,dt
       \le CD
\]
before the true exit. The postexit contribution is paid separately by
the original exit event.

The transformed receiver is
\(\eta_R=r_Rg_R/(a_*R^{-\sigma})\). Hence
\(g_R(y)/(a_*R^{-\sigma})\le C\), but the incoming endpoint
normalizer is still \(R^{-\sigma}a_0(R)\). The receiving cancellation
therefore loses exactly \(R^\sigma\):
\[
 E^{g_R}\int|m_R-I|\le C_TR^\sigma D,
 \qquad E^{\rm cap}\int|m_R-I|\le C_TA_RR^\sigma D.
\]
The ordinary phase field agrees with the stopped field only before exit;
the difference is bounded by the already transferred exit probability.
That error is absorbed by the displayed bound for \(R\ge1\).

While the cap is active, the additional finite-channel drift is precisely
\((c_R-1)a_R(m_R-f)\), stopped at the original exit. Bounding its
absolute value by the spatial estimator error plus phase fidelity gives
\(C_TA_RR^{2+\sigma}D=C_TA_Rc_RD\). Adding old variation and the
cross drift from Section 3 verifies CAC11. The cap stop and the original
exit remain two different stopping events throughout this calculation.

## 5. Trace scope and exact scale obstruction

CAC12 uses the spatial-only independent observation
\(O=X+e^{-z}W\), where the fixed noise satisfies \(E|W|<\infty\).
This intended convention was confirmed by the author during the audit.
With unchanged native spatial modulus exponent \(\alpha/(1+\sigma)\)
and estimator error \(C A_RR^\sigma\alpha\), the nearest-level-set
argument gives
\[
 r(O)\le C A_RR^\sigma/z+Ce^{-3z/4}
\]
in its stated native order and range. A ballistic observation with
\(V=RU\) has \(E|\tau V|=O(R\tau)\); the corresponding direct
Markov bound carries \(CR e^{-3z/4}\) instead. CAC12 is not being
assigned to that different observation without this extra factor.

The coefficient \(A_RR^\sigma\) in the first term cannot be dropped.
Choosing acceleration slowly in \(\alpha\) can preserve native errors,
but does not make the fidelity-to-modulus ratio uniform in \(R\).
At noise \(r=R^{-k}\), one has only \(z=k\log R\), and the
certified upper bound does not tend to zero. This is a limitation of the
proved estimates, not a lower bound on the actual risk.

## 6. Use-point

CAC legitimately strengthens the changed-law native package: it preserves
absolute clipped curvature, actual jump bracket, actual drift variation,
true exits, and a specified spatial estimator, all with explicit amplified
constants. It does not solve the microscopic trace gate through weak
Brownian convergence. Any use of that limit for a varying native decoder
must still supply a strong convergence or same-law trace argument.
