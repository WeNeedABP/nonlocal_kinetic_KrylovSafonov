# Independent audit of the transverse Maxwell local-time ledger

Date: 2026-11-18 UTC. Reviewer: `/root/communication`.
Verdict: **NO_GAP_FOUND at the stated local actual-law scope**.

Frozen source: `notes/alternative_transverse_maxwell_local_time_current.md`,
TML31 v1, Git blob `889fbf3c14eae758de7e1bac0e8015cf7807983a`.
I read its complete argument, with the original JMA31 v1 branch
source `c498c6c2fa2d7911d3fba414973ed4e188447731` and SMF31 v2
`9a9f6cdb777bab068a06433387de8bbd9e3ad9cb`. The latter two notes
were reconstructed in this same run; the present audit independently
checks the stochastic interface and occupation steps.

## Actual law, Tanaka sign and source normalization

The local law is assumed to exist before the calculation. Its center
diffusion is sqrt(2)a and its physical comparison velocity is the
selected TRUE proximal branch. The compact first exit is an honest
stopping time and its literal endpoint is retained.

For phi=U_a-U_b the quadratic variation is 2a^2 phi_c^2 dt.
Transversality near phi=0 makes its zero set have zero ordinary-time
measure. Therefore an adapted choice on the tie set changes neither
the dt drift nor the stochastic integral. Applying the stated Tanaka
normalization to (U_a+U_b-|phi|)/2 gives the singular sink
-dL^0(phi)/2. The ordinary selected-branch drift is exactly
H_selected+a^2(U_cc)_selected. The singular Hessian has not been
counted again in that regular branch derivative.

At a true minimizing branch, the original source and full negative
receiving-tail argument give TML5. Taking expectations yields TML6
with the factor 1/2 in front of the local time and lambda/2 in front
of the positive receiving integral. Nonnegative endpoint height and
the increasing-power Lyapunov estimate have the required signs.
No opposite branch's source is charged when it is not selected.

## Distributional cofactor and its actual-path definition

Differentiating a smooth two-branch minimum in phase distributions
gives U_xx=(U_xx)_selected-delta_0(phi)phi_x^2. Thus the singular
part of 1-delta U_xx is the positive interface measure written in
TML7. The note correctly defines its pullback to the actual path
by positive occupation regularization, rather than evaluating a
distribution pointwise at a random path.

Substituting the actual bracket into that regularization gives the
factor delta/(2a^2) and the square (phi_x/phi_c)^2 in TML8. The
ratio is bounded and continuous on the stopped transverse region.
The weighted occupation passage is legitimate: on this compact,
phi has bounded drift and bracket coefficients; nondegeneracy near
zero bounds its occupation time in a level interval by a constant
times the corresponding local-time integral. Tanaka then gives
uniform second moments and L1 continuity of local times at nearby
levels. Continuous adapted weights can be approximated by time-step
weights, with the remaining error controlled by those same moments.
This justifies both the expectation limit and the claimed extension
after the actual local-time Stieltjes measure has been defined.

It follows that the bounded-weight singular cofactor MASS is paid
by the original height local-time sink with precisely the stated
transversality factor. This makes no assertion of a time density
for that local time or for an interface crossing law.

## Response weights and native limitations

For a continuous finite-variation weight, the product formula adds
the literal signed integral U dchi. There is no extra quadratic
covariation in that case. Its positive variation needs an actual
bound; boundedness of chi by itself does not give one. General
semimartingale weights require their additional covariation as the
note states. In particular inserting an arbitrary unbounded fan
response without that ledger would be invalid.

JMA's purely spatial transported profile gives Delta V=-tDelta Y/
(2bdelta), hence |phi_x/phi_c|=1/t. This confirms the warm-strip
constant in TML11. A general transported initial field has the
explicit initial velocity-derivative remainder, and a focal
Maxwell interface can have Delta V=0 at a warm time; neither is
silently included in the transverse theorem.

Finally this payment concerns the measure of a completed gap.
It does not replace an original field at an intermediate noncontact
point by its proximal-envelope height. Both that receiving defect
and the center-degenerate part remain unresolved. No full native
rough-current passage or Holder theorem is certified by this audit.

## Exact version 2 applicability

The source-only TML31 v2, blob
`35bf8d53ba30127f1215d69f1b4839fe9e797d81`, adds the exact JMA31
provenance hash already reconstructed above and a version record.
No mathematical statement or proof changes. This audit therefore
applies to that exact v2 with the same **NO_GAP_FOUND** verdict and
all the same scope limits. The original audit bytes, blob
`e6725ce21743e4ad7ec88bf81815ff52ad17ef79`, are preserved in
`versions/communication_audit_transverse_maxwell_local_time_v1.md`.
