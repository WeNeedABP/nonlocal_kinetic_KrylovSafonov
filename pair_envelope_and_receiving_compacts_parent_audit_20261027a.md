# Parent reconstruction of the receiving-set and pair-envelope interfaces

Date: 2026-10-27. Reviewer: `/root`.
Verdict: **NO_MATERIAL_GAP_FOUND in the auxiliary statements below**.
This is a separate written reconstruction after shared discussion of the
buffer idea; it is not formal verification or a full-target verdict.

## Frozen sources and scope

- TRC, `two_sided_approximation_receiving_compacts_20261027a.md`,
  blob `2d24c74775559c122ae5a6a56065a4d7b00a1d0d`.
- VCB, `pair_envelope_viscosity_characteristic_buffer_20261027a.md`,
  blob `3c8a492517eef127b7e3f14539b0da44920cbb48`.
- BPE, `buffered_pair_envelope_parabolic_20261027a.md`,
  blob `48b7bb1090ac068801d65b11144560f5bb9f058e`.

ELC's exact marginal construction was separately reviewed in
`stationary_plateau_and_joint_coupling_audit_20261027a.md`. The substantive
TVA construction was independently reviewed in the two saved TVA audits.
This review reconstructs the new receiving-set, envelope, clipping,
characteristic-localization and source-theorem interfaces. It does not
repeat the entire global classical existence proof in TVA.

## 1. Independently specified equation and approximation regions

TRC only enlarges the phase cutoff and the compact set on which the
ordered smooth barriers approximate the bounded continuous input.
The source cutoff may remain equal to one on the original good equation
neighborhood. Outside that neighborhood TVA's residual corrections
already absorb the full barrier residuals. No extra equation for the
input is being used on the enlarged approximation set.

Thus global comparison still gives convergence on the prescribed
receiving compact, while the exact source bound is asserted only on the
fixed equation neighborhood. Exhaustion of receiving velocities followed
by a finite-radius/tail split gives the claimed weighted exterior
convergence. The uniform whole-space bound is essential to the split;
local convergence alone would not suffice. Both time endpoints lie in
TVA's larger construction interval, as required.

## 2. The classical envelope inequality

At an active interior spatial maximizer, stationarity has the signs

\[
 D_xu_1=D_xP+\alpha B D_x\psi,\qquad
 D_yu_2=-D_yP-\alpha B D_y\psi.
\]

The exact ELC marginal identity therefore gives, for the frozen winning
pair and its joint kernel,

\[
 \partial_tg-L_Jg
 =L_JP-(v\cdot D_x+u\cdot D_y)P
  +\alpha B\{L_J\psi-(\partial_t+v\cdot D_x+u\cdot D_y)\psi\}
  +h_1-h_2.
\]

The upper test patched to the floored envelope is above this fixed-pair
competitor at every receiving velocity. Its joint generator is therefore
at least the competitor's generator. At a contact from the past, the
test's left time derivative is at most the competitor's derivative,
which has the favorable sign for the upper inequality. The full
centered-generator marginal identity is used; finite radial cutoffs of
the joint and marginal integrals are not identified.

At the floor, the constant branch is a global spatial minimum, so the
patched generator is nonnegative and the upper test's left time
derivative is nonpositive. The floor is therefore an admissible branch.
This proves only one parabolic inequality, which is all that BPE uses.

## 3. Passage from viscosity inputs

For fixed bounded clipped inputs, TRC gives local uniform convergence
on every required receiving compact and a common whole-space bound.
The maximum over a fixed compact spatial set is continuous under this
uniform convergence. At a bounded receiving state, a boundary pair is
below the floor by a fixed gap for all sufficiently good approximants.
There is no need for a sharp global seminorm of the approximants.

The nonlocal comparison with the fixed winning pair follows from the
envelope definition even at large receiving velocities. The approximant
envelopes have one global upper bound and the common lower floor. Their
patched Pucci evaluations therefore pass by first fixing a splitting
radius, using local convergence, and then paying the uniformly bounded
far tail. If separation is stated only for limiting active winners,
compactness gives half that separation for nearby approximant winners;
the convenient conditions of separated relative velocity or a nonzero
fixed time lag make this immediate.

For polynomial-growth inputs, the same nondecreasing 1-Lipschitz scalar
clipping preserves a nonnegative pair-cost comparison. The clipping is
inactive on larger receiving balls, and the altered tail is bounded by
\(C R^{\alpha-\sigma}\). After the fixed-clipping TVA passage, the
clipped envelopes themselves lie in the common interval
\([-\alpha B/2,0]\). This pays the second tail passage when clipping is
removed. The two limits are in the correct order.

## 4. Fixed lag and transported cutoff

For a fixed lag, the symmetric kinetic gauge contains the necessary
term \(x-y-\tau(v+u)/2\). Its common transport derivative is
\((v-u)\cdot D_Y P\). At unit normalized separation its local jets are
\(O(\alpha)\), uniformly in the normalized lag. The large-jump bound
uses \(\alpha<\sigma\); a possible zero at lag zero has only an
integrable logarithmic singularity in the relative receiving velocity.
Scaling restores \(C\alpha\rho^{\alpha-\sigma}\).

For \(\psi=\psi_0(x-(t-t_0)v,y-(t-t_0)u)\), differentiation cancels
the common transport exactly. At fixed physical winning positions,

\[
 |\delta_h^2\psi|\le
 \min\{\|D^2\psi_0\|_\infty |t-t_0|^2|h|^2,
                 4\|\psi_0\|_\infty\}.
\]

Splitting the stable integral at \(|h|=r_x/|t-t_0|\) gives
\(C|t-t_0|^\sigma r_x^{-\sigma}\), with value zero when \(t=t_0\).
All active spatial winners on a bounded time/velocity cylinder lie in
one fixed compact set. One can first use that fixed compact for the
TVA proof, then exhaust spatial compacts. Locally the envelopes eventually
agree, and their common bounded floor interval pays the exterior tail.
This also explains why no moving-domain jump term has been omitted.
For a local original equation the stated spatial margin remains needed.

## 5. Ordinary parabolic theorem and normalization

I inspected the primary source H. Chang Lara and G. Davila,
*Regularity for solutions of non local parabolic equations*,
arXiv:1109.3247v2, introduction, class (2.3), and Theorem 4.1:
<https://arxiv.org/pdf/1109.3247>.
The source defines its increment as half the full second difference.
Consequently its integral convention matches ELC's
\(L_J=(1/2)\int\delta_h^2 u\,J(h)\,dh\).
The enlarged source ellipticity constant in current BPE is harmless.
There was no actual factor-of-two defect after reading that definition.

The negative envelope is globally nonnegative, has the required lower
extremal supersolution inequality, and has continuous weighted tails.
Theorem 4.1's earlier/later cylinder arrangement gives BPE's scaled
superlevel estimate. One may take the source's lower order bound to be
\(\sigma/2\) at the fixed order under study. A contact at the ancient
time cap is approached using cylinders ending at negative times;
continuity, rather than a fictitious future extension, supplies the limit.

## 6. Exact limitation

The envelope controls the existence of spatial winners at many earlier
pair velocities. It does not keep their physical positions fixed.
The characteristic buffer improves its accumulated source to
\(C\alpha B T^{1+\sigma}r_x^{-\sigma}\). A direct far-velocity connection
of two unit-separated spatial windows has only the scale
\(T^{1+\sigma}r_x^{2d}\). The quotient loses
\(r_x^{-(2d+\sigma)}\); shortening time does not remove it.
No transfer between the original two sharp-contact fibres, critical
density theorem, or full kinetic Holder estimate follows from these
auxiliary inequalities alone.
