# Independent audit of the recent-base transport entropy identity

Date: 2026-10-30. Auditor: `/root/fixed_cutoff`.
Frozen final source: `scalar_recent_base_transport_entropy_identity.md`,
`f7feeb2443fc758a98eab3fa57169c9739912b00`.
Verdict: **NO_GAP_FOUND at the exact regularized-identity and conditional
linear-spatial-comparison scope.** The required renormalization or common
spatial evolution is not proved by this source.

The complete RTE source was reconstructed. RCD1--4 and the complete RSE
source were reread, and CVR's saved exact actual-kernel/retained-past scope
was checked. Their cited frozen hashes agree with the local source files.

## RTEA1. Actual age endpoints and the local flux premise

For each actual birth continuation, the chain rule for a smooth base
test contains only partial_t phi+V.grad_x phi, since velocity jumps do
not move X. Integrating over age gives the outgoing endpoint minus the
birth endpoint. This is precisely the distributional equation with
right side (lambda0-lambda_delta)/delta. The outgoing aged source is
positive and retains its actual physical time and position.

The phase domination delta C_delta<=beta pays the cohort's local
absolute velocity flux by that of beta. The source explicitly assumes
the relevant local flux integrability; it does not use a globally finite
stable first moment or define an unpriced principal-value spatial flux.
Any killed or localized subsystem must retain its extra boundary/source
measures. The stated open-strip equations have no silently dropped
initial population or endpoint trace.

## RTEA2. Same smoothing, background, and entropy algebra

Convolving all densities, currents and sources with the same compact
base kernel preserves both continuity equations on the smaller strip.
The equal added eta rho(x) backgrounds are time independent and assigned
zero flux. They change neither right side. For delta<=1 they also preserve
n<=m/delta, because the same domination holds for the added backgrounds.

For E=n log(n/m)-n+m the derivatives in (n,m) are log r and 1-r.
Substitution into the two continuity equations gives exactly

    partial_t E+div[K log r+(1-r)J]
       =(K-rJ).grad log r
          +log r (lambda0_epsilon-lambda_delta_epsilon)/delta
          +(1-r)lambda_epsilon.

The sign of the current term and both source terms were independently
recomputed. Spatial integration against chi contributes PLUS
grad chi.[K log r+(1-r)J] on the right. Both time traces remain on the
left, and a time-dependent cutoff adds (partial_t chi)E. Positivity of
the aged source does not make its product with minus log r favorable.

All manipulations occur with fixed positive smoothing and background,
where the functions are smooth and bounded on compact substrips. No
unproved zero-smoothing chain rule is embedded in the identity.

## RTEA3. Global graph scope and the linear comparison premise

If the entire unregularized population is monokinetic, J=b m and K=b n
before smoothing. The regularized commutator is nevertheless the exact
expression RTE4.1. The background carries zero flux; it cannot be treated
as an additional b-transported population. Restricting PSH's singular
component does not automatically retain a normal continuity equation,
so the source correctly limits this discussion to a global monokinetic
population or a separately verified subsystem.

During audit one small statement omission was repaired: the spatial
evolution in RTE5 now explicitly is positive LINEAR and order preserving.
Order preservation alone would not justify S(A m)=A S(m). With linearity
stated, the calculation is exact:

    S_(s,t)lambda0_s<=A S_(s,t)m_s<=A m_t.

The second inequality uses the nonnegative source in the SAME
variation-of-constants formula. The actual birth at time s must use
that same spatial operator, as separately assumed. Averaging over
s=t-h gives n_delta,t<=A m_t, including source-window restrictions.
Its normalization gives entropy at most log(A M/L); consistency of the
mass bound ensures A M/L>=1.

A common kinetic row or a CVR source-disintegrated continuation does not
provide this spatial evolution: hidden histories and receiving velocities
remain part of the actual kernels. The frozen source retains that gap.

## RTEA4. Remaining mathematical obligation

The exact identity isolates the physical transport commutator, its
logarithmic source factors, and its genuine boundary/time traces. An
actual stable-law estimate must pay these before a limiting recent-base
entropy bound follows. Alternatively, a common positive linear spatial
comparison for the actual population AND cohorts would close RSE's
uniform-integrability gate. Neither premise is inferred from formal
monokinetic current cancellation in the reviewed source.
