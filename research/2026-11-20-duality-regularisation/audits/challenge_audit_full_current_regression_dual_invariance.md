# Independent audit of full-current regression dual invariance

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/mollification_full_current_regression_dual_invariance.md`,
exact Git blob **4903daad66fdd056082233bfc6006885d3450e89**.
The complete candidate, PTS34 **1f42952965916a45d0d37cd245a8e80580bb04c9**,
NTR34 **3b46e22df72dd6ae53dce9107407bc1a080b4ef9**, ODP32 and its
matching audit, TDP, TQB and TNF were read. I authored NTR, so this
is an independent review of the new full-current/dual extension,
not a second independent proof attribution for NTR itself.

Verdict: **NO_GAP_FOUND in the stated full-current constrained-gain
and live-source scope**.

The two-increment product formula gives
delta^2 R_h=delta^2 B_h-2W delta^2 A_h
+2(W-A_h)delta^2 W+G_w(W,W)-2G_w(W,A_h).
Replacing W by the literal source posterior only in the original
coefficient adds 2(W-r)delta^2 A_h. This proves D3 with exactly its
signs. Because the coefficient is UNMASKED, integration over h
leaves one scalar tau_nat(z), independent of the physical mark w.
This distinction from NTR's tail mask is essential and correct.

Bounded backprojected classifiers and TDP's first/second derivative
estimates imply both full stable bounds D4 by splitting at
|w|=h^(1/sigma). Evenness gives integral G_w(W,W)nu=2 Gamma_nu W;
the actual lower row then proves D5. Original-source Cauchy and the
two different age integrals give D6, with h^-1/2 for the cross square
work and h^-1 for the source-posterior fidelity term. No generic
coefficient-square absorption is used.

The identity E|I-r(Z)|=2 integral r(1-r)dmu is exact. Its comparison
to twice the error of any [0,1]-valued deterministic classifier
follows pointwise from the binary Bayes risk. Combining this with
the live raw-W square fidelity and the actual exited mass gives D7.
The post-exit current is kept in its original bounded form and costs
only C J_crit times that exited mass; no raw post-exit regression
energy is silently assigned.

ODP's feasible set annihilates every finite scalar multiple of a.
Thus D8 is exact even when tau_nat has no uniform j bound. The
bounded control interval makes the gain functional Lipschitz in
the coefficient's L1 norm, yielding D9--11. This removes the known
natural scalar component only. It neither bounds the optimal dual
multiplier nor proves transversality of delta^2 Rbar to delta^2 W.

The extension of PTS to the full objective is consistent: on each
finite control annulus its projection and weighted source-posterior
TV argument apply unchanged. The full absolute coefficient has the
uniform bound C J_crit from D4. For output removal, the kernel
envelope integral |delta_w^2 K_h|nu is L1 and uniformly tight on a
fixed positive age interval: small marks use relative second
derivatives and kernel tightness, bounded intermediate marks use
translated kernel tightness, and large marks have arbitrarily small
total stable mass. Convolution with the upper-row tight source laws
then controls the absolute coefficient error; compact positive
output density bounds remove padding. A new law must indeed be
constructed for this full objective, as the candidate explicitly
requires.

Finally D13 is the elementary difference of two squared prediction
losses, using live raw-W L2 fidelity and removing only the actual
exited mass from the bounded original loss. Positivity and this mass
comparison do not sign the remaining adjoint curvature. The note's
last restriction against adding the optimized gain a second time to
the same physical current is necessary and accurately retained.
