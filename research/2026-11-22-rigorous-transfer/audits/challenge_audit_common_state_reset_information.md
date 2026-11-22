# Independent audit of the common state reset reduction

Date: 22 November 2026. Auditor: `/root/proof_challenge`.

**Reviewed source:** `notes/contact_common_state_reset_kernel_and_information.md`,
current exact Git blob `07a01989fa2b64b228a860aaf9eac0c109190f45`
(**CSK35-contact**). The first reviewed version,
`4626b9f24cf15f226ce1d923c4fced169461fa24`, is preserved under `versions/`.
The exact delta consists of the two scope clarifications requested in
this audit: stopping expected-budget transfer before the first wrong
reset, and distinguishing finite live reset moments from heavy-tailed
absorbed stable exits.

**Verdict: NO_GAP_FOUND in the stated finite-law reduction and common-channel
identities.** No quantitative mixing or unrestricted-target theorem is
proved here. In particular, high-probability coupling is not being used
to transfer an unbounded expectation on its exceptional branch.

## 1. The classifier defines one genuine phase-state kernel

The strict tag neighbourhoods are disjoint because their radii are less
than half the separation of the two tag values. Choosing the appropriate
own contact kernel there and the identity elsewhere gives a Borel
probability kernel with no initial-label or path-history argument. Each
branch fixes position and preserves velocity mean. Its conditional second
moment is at most `2/q0`; complete exit receivers remain part of that
moment calculation.

At a fixed finite stage these standard Borel kernels admit jointly
measurable uniform-randomizer realizations. Couple the own and common
algorithms with the same initial state, stable increments, and the same
kernel randomizer whenever their states agree. Before the first live
pre-reset state outside the correct tag set, the kernels are identical.
Induction through the finite reset mesh proves equality of the whole
stopped paths on the event of no classifier failure. An earlier real
source exit is also identical in this coupling.

Thus the mismatch probability is at most `epsilon_i`, and the norm
`sup_(|Phi|<=1)` of the full stopped-path law difference is at most
`2 epsilon_i`. There is no use of a density or of source/receiver symmetry.
The common field is required only at live pre-reset sources; the argument
does not extend its compact product/floor premise to an unbounded exit.

## 2. Exact and in-probability resource transfers are distinct

Expected original source, curvature, and reset resources agree up to the
first classifier failure, **stopping before sampling that misclassified
reset**. Past this time the common kernel may differ from the own one.

If the own reset-square resource has expectation at most `2E_i`, the
coupling and Markov's inequality give

\[
 Q_i\{S>b\}\leq\epsilon_i+2E_i/b.
\]

The same event decomposition gives the displayed in-probability reference
path bound. It does not give a small expected total reset square under
the common law: on the exceptional event the number of later resets and
the crude `2/q0` bound can be large. The revised source states this point
explicitly and does not insert an unannounced history-dependent variance
cap. Such a cap would change the phase-only common Markov statement.

## 3. Conservative mass, flux, and stress

For a finite input measure and a mean-preserving velocity kernel, testing
against `phi(x)`, `phi(x)v`, and `phi(x)vv^T` gives respectively

\[
 \rho_x^+=\rho_x^-,\qquad m_x^+=m_x^-,\qquad
 P_x^+-P_x^-=\int C_K(x,v)\,\mu(dx,dv),
\]

where `C_K` is the positive conditional covariance. The first two
identities hold separately for each colour. In particular, preserving
spatial mass does not by itself imply preservation of full-phase risk.

Taylor's exact integral remainder gives

\[
 \phi(x,u)-\phi(x,v)-\nabla_v\phi(x,v)\cdot(u-v)
  =\int_0^1(1-a)(u-v)^TD^2_v\phi(x,v+a(u-v))(u-v)\,da.
\]

The first-order term averages to zero. The resulting positive tensor
measure therefore satisfies `nu-mu=partial_va partial_vb S_ab`, with
trace mass one half the integrated reset variance. This verifies the
sign and factor in `(K9)`.

These are identities for the full conservative reset, including sampled
receivers outside the source. The bounded live input and its localised
contact receivers have the required moments. A full absorbed law may
still contain stable-jump exits with infinite second moment; the source
now explicitly avoids applying the finite-moment assertion to that law.
Killing exit receivers changes mass, flux, and stress by the actual exit
terms and cannot be omitted from these formulas.

## 4. Data processing for the same channel

Under the joint measure `rho(dz) K(z,dz')`, with `rho=mu0+mu1`, the
outgoing posterior is the conditional expectation of the incoming one.
The finite total mass can first be normalised without changing this
identity. Since `p0 p1=p0-p0^2` and the first posterior moment is
preserved,

\[
 B(\mu_0K,\mu_1K)-B(\mu_0,\mu_1)
  =\int\operatorname{Var}(p_0(z)\mid z')\,\rho K(dz')\geq0.
\]

Conditional Jensen likewise increases binary conditional entropy and
decreases label mutual information and total variation. These claims
require the **same** kernel for both colours. They do not require
absolutely continuous densities or finite velocity moments.

At an instantaneous reset the spatial Brier risk is exactly unchanged,
because both spatial marginals are unchanged. Full-phase risk may
increase. Each constant stable kinetic segment is another common Markov
channel, so these inequalities iterate through the conservative finite
algorithm. For a stopped algorithm, the common state can include the
alive/absorbed status and actual exit time/state; data processing still
applies there. Removing absorbed mass needs a separate exit loss.

## 5. The remaining gate

The reduction rules out a colour-aware restoration step that silently
reintroduces lost label information. It does not yet quantify how much
risk a stable kinetic segment must produce when interspersed with many
arbitrary common barycentric resets. Nor does it restore unbounded
expected budgets after a classifier failure. Both limitations are
essential to any subsequent communication argument.
