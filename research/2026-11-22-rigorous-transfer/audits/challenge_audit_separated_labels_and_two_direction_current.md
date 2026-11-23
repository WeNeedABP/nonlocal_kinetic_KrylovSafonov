# Audit of SCP35: exact labels and two positive posterior currents

Date: 22 November 2026. Auditor: `/root/proof_challenge`.
Source: `../notes/contact_separated_label_posterior_and_two_direction_current.md`.
Exact source blob: **b5c0031a012264a08b63ebb68981af038d1dc6cc**.
Verdict: **NO_GAP_FOUND in the stated finite-law scope**.

I read the complete source and reconstructed its algebra, source-law
conjugation and entropy inequality. I authored the COL collapse input
and independently discussed the strict-gap variance observation with
the author, so this is not an independent origin claim for those
ingredients. The exact SCP proof and the half-amplitude conjugation
have nevertheless been checked as written. No source changes were
requested. This is not formal verification or a target resolution.

## 1. Exact source saturation and color projection

The fixed separated original feature bands allow one smooth saturation
psi. At every live source its value is exactly the entrance color,
and psi' vanishes, including at the plateau endpoints. Taylor's theorem
therefore gives S5 with the ORIGINAL full receiver, without requiring
any receiver lower bound. This pays first variation by Gamma G at
all sigma<2. Because the source classifier is zero or one, the two
paired first increments have one sign; hence J1_X=J_X exactly.
The warning that smoothing generally destroys this finite-variation
property at sigma>=1 is necessary and correctly retained.

At the occupation-measure level, X equals the entrance bit on each
live source. Thus n_(1,I)=X n_I and n_(0,I)=(1-X)n_I for every held
index. This is sufficient to factor the pooled conditional row into
each colored generator term, giving the common-row S10. The conclusion
is special to the disjoint phase supports; it is not a general claim
that a common policy forgets latent-index information. The actual
terminal measure remains unchanged in its height ledger, while the
virtual endpoint is used only in COL's exact bounded-test equation.

## 2. Half-amplitude observer and true Brier smallness

For a constant isotropic stable reference, multiplying the amplitude
by a fixed factor dilates both noise coordinates by that factor to
the power 1/sigma. The checked two-sided kinetic profile is comparable
under this common fixed dilation. Hence S11 is a GLOBAL density
comparison, including its non-Gaussian receiving tails. It applies
only to the constant references with amplitudes c and c/2.

Conditional total variance gives S13: both conditional color means
remain inside their original separated feature bands, so their
difference is at least a_*-b. Thus the actual immutable-color Brier
is bounded by the original feature's same-prior conditional variance
divided by the fixed gap squared. The kernel comparison transfers
NPC's physical-reference fidelity to the half-amplitude observer.
This proves the exact O(h alpha) bound integrated over the actual
physical calendar. No O(alpha) approximate label error is differentiated.

Physical occupation disintegrates against dt because calendar time
advances at unit speed in physical mode; pauses contribute to a,
not to n. Each mu_i(t) is a finite subprobability measure for almost
every t. The notation in S12 keeps source calendar t and receiver
calendar t+s distinct.

The Bernoulli identity E|I-p|=2p(1-p) is exact. The quotient-derivative
induction from NPC therefore gives all-order absolute posterior
derivatives LINEAR in the Brier density, as S16 states. Its intrinsic
second-derivative weights and the Fisher weights in S17--S18 follow
by dividing the kernel's squared spatial/velocity scales by h. These
are estimates on the posterior's own observed carrier.

## 3. Exact conjugation, signs, and both full directions

Write the common collapsed generator as

    A_eff=A_(c/2)+L_(q_eff-c/2).

Its constant kinetic part commutes with P_s^(c/2). A source velocity
mark before this observation becomes exactly D_s w=(s w,w) at its
receiver. Consequently the residual source current in S20 retains
its original source weights and its oblique direction. The constant
reference part remains the ordinary receiver transport together with
the vertical c/2 stable operator. This verifies the sign and direction
of the complete conjugation; no pure-velocity observer commutator has
been silently discarded.

The row q_eff-c/2 has a strict c/2 floor. Applying NPC's exact full-mark
current identity to the immutable bit retains (c/2)D_s and loses at
most C B_s/h. The vertical constant row contributes +(c/2)D_0. The
normalization is the full first-increment-square Gamma convention,
so neither positive term needs an extra one half. The outer incoming
current has its favorable nonnegative sign and is retained completely.

## 4. Stopping terms and the entropy passage

On the open calendar strip S10 has a nonnegative removal measure
whose total mass is p_p+p_a. Initial and completion-time edges are
excluded only by the compact time test; they are not included in that
small mass. The Brier Euler derivatives with respect to u_0,u_1 are
p^2 and (1-p)^2, both in [0,1]. Thus removing positive mass has an
entropy loss bounded by that mass. The same bound holds for an actual
finite receiving secant, so time-atomic true terminations are covered.

At fixed h and s, the observed paired small-mark current is integrable
by the relative kernel estimate, and the large-mark current has finite
rate. A finite annular approximation and positive denominator
regularization therefore give the chain calculation before passage
to the complete current. The transport can be removed by its
unit-Jacobian flow before taking the full phase integral, avoiding
an unjustified first velocity moment at sigma<=1.

After multiplying the distributional entropy inequality by the
nonnegative compact calendar cutoff zeta, integration by parts gives
the displayed sign in S22. The derivative term is bounded by
int|zeta'|B_s. S14 pays that term and the B_s/h loss, and S3 pays
removal. This proves S23 with constants depending on the fixed cutoff,
without discarding an uncontrolled time edge.

## 5. Scope retained

All improvements are at observer ages comparable to the actual
implementation h. The oblique direction moves position by s w, and
its direct rate for a macroscopic spatial displacement degenerates as
s tends to zero. Neither this audit nor the source extends the fine
O(h alpha) Brier bound to a fixed coarse age. The remaining spatial
communication obligation is stated accurately.

