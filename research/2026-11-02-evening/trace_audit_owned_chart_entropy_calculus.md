# Independent audit of the completed own-chart entropy calculus

Date: 2026-11-03. Auditor: `/root/trace_geometry`.
Source: `entropy_owned_chart_compact_entropy_calculus.md`, final clarified
Git blob `5697a2620905ca513212dd908f0ba104edf18ed5`; the mathematical
OCC1--8 calculations were reconstructed at
`ec350097b6c5950bc71e1ed04c2e8eb831e97b4c` and are unchanged.
Disposition: **NO_GAP_FOUND in OCC1--8's stated auxiliary scope.**
The actual selected-law scope and unresolved source-cohort/constant gate
are retained. This is not a resolution of the unrestricted target.

## 1. The finite source stretch is essential and sufficient here

TCM's two cemetery completions conserve total mass and first momentum;
they do not cancel every compact velocity entropy source. For a common
time measure beta dominating the time projections of those sources,
the cumulative source satisfies `|G_eta| <= A_eta beta`. Adding the
convex time potential with second derivative beta therefore gives the
displayed Hessian and the determinant

    J = 1+rho+P+(rho P-j^2)+beta(1+rho).

All its displayed terms are nonnegative. At common positive space and
time smoothing, this is an exact ordinary matrix identity. The same
smoothing of cumulative entropy/source data preserves both distributional
derivative identities and the bound by the smoothed beta.

I independently checked the necessity example in OCC1: a smooth spatial
law at velocity zero can split at a deterministic time into equal
velocities +/-1 and then stream freely. Its mass and first-momentum
sources cancel, and its raw hinge has bounded Hessian. A compact entropy
zero at 0 and equal to one at +/-1 has a cumulative jump equal to the
spatial CDF. The raw completed chart does not make that jump continuous.
The extra beta atom is exactly what opens a chart time fiber here. This
example is an auxiliary free process, not an original even stable-row law.

## 2. Adjugate cancellation and entropy Lipschitz bounds

Starting from `grad C_eta=(G_eta-j_eta,rho_eta)` and multiplying by the
inverse chart matrix gives OCC6 with the stated signs. Symmetrizing the
two pair terms gives exactly OCC7. The first is bounded by
`Lip(eta) pi`; the second by `(||eta||_infty+M Lip(eta)) pi`, where
`pi=rho P-j^2`. The single-row terms use `rho/J<=1`, and the two source
terms use `beta(1+rho)/J<=1` and `|j|<=M rho`.

Thus OCC8 is independent of both smoothing scales, including at an
unsmoothed entropy-source time atom. Together with the uniform bounded
entropy CDF, this gives the simultaneous locally uniform subsequential
limits for a countable separating family. No arbitrary physical pre/post
entropy value is assigned on the added chart fibers.

## 3. The determinant really pays the own-chart horizontal mass

For the active threshold current, the active-active portion of the
moment-matrix product is symmetric in the two copies of the SAME active
measure. Integrating the threshold variable first gives a bound by
`C_(R,L) pi_active`: the threshold interval between the two velocities
supplies the gap in its straddling part; above both velocities the
remaining expression already has a squared gap. This is the symmetric
calculation from FSC8, not the old chart's one-endpoint tag expression.

For an active-cemetery pair, the gap is at least `M-R`; hence a linear
gap is bounded by its squared gap divided by `M-R`. This pays both
fixed cemetery directions. The identity part is bounded by `C rho/J`,
and the added time part by `2L beta rho/J`. OCC10 follows pointwise.
Time smoothing does not break this argument: it mixes measures still
supported in the same active velocity interval and at the same two
exterior velocities.

The base projection of the limiting horizontal variation is therefore
bounded by a constant times base Lebesgue measure. This assertion allows
threshold concentration; no joint density in base and threshold follows
or is used. The given finite physical vertical component is pushed
without multiplication by the base chart derivative, and the same is
true of the scalar boundary measure. Hence the normal-current bound is
valid on the stated compact chart boxes.

I also checked OCC4's stronger pressure observation independently. On a
compact physical box, `pi_active<=J`, while the smooth map
`S=Id+grad F` is injective and has Jacobian J. Thus

    integral_K pi_active <= integral_K J = Leb_2(S(K)).

The uniform gradient bound follows from bounded total mass/velocity and
finite beta; its image lies in a fixed bounded box. At fixed spatial
smoothing the moments are bounded and converge in time L1, so their
products pass as time smoothing vanishes. Outside a larger spatial box,
the common compact support and Gaussian tail bound give a uniform
integral bound for the squared spatial density. This supplies the
physical-time global Gaussian pressure estimate in FSC's finite-source
scope. A separate WCP pressure premise is consequently unnecessary for
THIS own-chart construction. It does not pay an asymmetric old-chart
tag term or supply the old source-history restriction.

## 4. Product rule and exact pair work

The current's horizontal base projection permits Lebesgue-a.e. gradients
of the Lipschitz `c_eta(y)` to be integrated unambiguously. Mollifying in
the base only gives uniformly bounded gradients converging at almost
every base point. Dominated convergence against that projection proves
OCC12. The vertical derivative is zero; a singular vertical component
therefore creates no missing product. Uniform convergence of the
potentials and weak convergence of both current and boundary identify
the distributional limit of the WHOLE positive-scale work.

Direct cancellation of the chart matrix gives OCC13. With the ordered
pair convention, `Lambda_aa=(v-w)^2 nu(dv)nu(dw)/(2J)` and the denominator
`w-v` in Omega give the sign and factor in OCC14 exactly. In particular,
the pair weight is `B B'` with both physical cutoffs when `nu=B mu`.
The active-cemetery term is exactly OCC15, so it vanishes for entropies
zero at both cemetery velocities. The cemeteries still affect the chart
and its determinant. Switching to the total threshold current adds the
explicit OCC17 term; its negative-cemetery pair contribution has the
stated nonpositive sign for nonnegative eta and `-M<a<M`.

The kernel is uniformly integrable after integrating over a compact
threshold strip: the straddling interval cancels its inverse gap, and
the below-both term is a bounded entropy secant. OCC correctly claims
passage of the whole work measure, not a separate pointwise quotient
formula for arbitrary weak pair limits on collapsed/diagonal branches.

## 5. Actual-law source bounds and remaining scope

I reread the full FPE and FAT supporting notes. FPE remains in its
selected bounded-jump whole-graph scope, and FAT fixes the actual common
incoming/receiving age traces. Replacing psi by `1+psi` leaves the
nonlinear finite phase remainder Q unchanged. Compact cutoffs give
OCC19, and the signed cemetery source is exactly OCC20. Uniform bounded
generator estimates for the compact C2 tests provide one common beta.

For zero initial age, the deterministic-rate source clock gives
`E T_h<=lambda_0` and `E T_h^2<=lambda_0^2+lambda_0/(2h)`; conditional
Jensen applies to the ordinary posterior and the stated admissible
endpoints. The inequalities `psi(a)<=a^2/2`, `psi'(a)<=a`, and
`psi(a+c)-psi(a)<=ca+c^2/2` pay the displayed coarse O(h^-2) bound.
The incoming source value is predictable by FAT1, so its gain is
compensated in the original source law. Testing the exact FPE equation
with one, retaining the nonnegative terminal entropy and the initial
face, bounds the sum of all negative remainder terms by that positive
gain plus the initial entropy. Thus total variation of Q has the
claimed bound; it is not inferred merely from a signed cancellation.

These are fixed-h statements. OCC does not turn the weighted measure
into a conservative law with its own posterior clock, transfer the old
source-Palm chart displacement, or assume that an arbitrary history
restriction of the new normal current remains normal. The additional
constant in the target logarithmic dissipation inequality, and the
actual positive source-cohort/current alignment needed to obtain it,
remain unpaid. The chart/source size bound O(h^-2) supplies no such
constant after multiplication by h.

## 6. Provenance and law-scope clarification

I fetched and read the full inherited `moment_interaction.md`, blob
`eac872ed9584705971170a3f79db6be08550a871`. Its MI1--2 already supplies
automatic smoothed interaction pressure from finite mass and momentum
sources, including their time atoms and endpoint extensions. In its
notation the bound is

    integral (m_e q_e-j_e^2)
       <= 4R M^2+R M |g_0|+M |g_1|.

OCC4's determinant proof is a valid alternative route inside the convex
completion, and its pointwise horizontal base-density estimate supports
the subsequent product rule. The automatic finite-source pressure bound
itself is inherited, not a new scope extension. The final OCC revision
now cites this exact antecedent and explicitly distinguishes the entire
inherited bounded-jump generator from an unbounded full-tail extension.
Both clarifications preserve the audited calculations and conclusions.
