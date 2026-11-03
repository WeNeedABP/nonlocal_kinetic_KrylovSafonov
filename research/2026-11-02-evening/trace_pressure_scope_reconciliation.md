# Reconciliation of the inherited full-tail pressure and singular-projection scope

Date: 2 November 2026. Author: `/root/trace_geometry`.
Status: exact source recovery and independently reconstructed scope check.
This note corrects the novelty wording attached to LVM6 and AWP. Their
proofs remain valid, but the full-tail sigma>1 convex-potential interface
and the low pressure-label moments were already available in inherited
sources. No new singular-carrier exclusion is claimed.

## PSR1. Exact sources recovered and read

The following complete sources were fetched from the repository and
materialized without changing their bytes:

* `research/2026-11-01-window/carrier_packing_monge_ampere_pair_trace.md`,
  blob `2acce745b980370034d923ebca8f18879fa3b87d`, especially MAP8.
* `research/2026-11-01-window/direct_monge_ampere_hp_extension_audit.md`,
  blob `307d7cac3fc11f7d12693438839898d57dfa251e`.
* `research/2026-11-02-window/rank_universal_weighted_crossing_pressure.md`,
  blob `5bcb52cbbf46275b1e57798ebeffcb5b6f1038ca`, especially WCP1--3,7.
* `research/2026-11-02-window/rank_bh_pressure_stieltjes_separation.md`,
  blob `db593c4736d131bd4cab6dcb895842205b7c2bf2`.
* `research/2026-11-02-window/root_weighted_crossing_bh_audit.md`,
  blob `a7803fd9fbe884e0e3d2b6f1196524e473b09cda`.
* `projected_singular_velocity_hyperplane_20261027a.md`,
  blob `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`, PSH1--5.

MAP8 expressly includes the SAME original full-tail law for 1<sigma<2,
with a true H^p velocity martingale for 1<p<sigma. Its bounded-hinge
product proves local spacetime finiteness of the second velocity moment,
the exact momentum equation and the jointly convex full hinge potential.
It also supplies the necessary interior time smoothing for curvature
identification, and preserves the actual tail and original chronology.
These conclusions were not limited to the older bounded-jump/H6 scope.

WCP1 explicitly retains that original full-tail scope. WCP7 proves the
stronger uniform L^p bound on the random critical pressure tube

    A_epsilon=integral g_epsilon(X-X')(V-V')^2 dt,
    sup_epsilon E A_epsilon^p<infinity, 1<p<sigma.

This follows from the exact bounded martingale transform in WCP6. It is
not merely an expected-mass bound. Together with the original maximal
velocity moments it already implies AWP's low velocity-label moments.
Indeed, for r<sigma-1 choose p<sigma so that r p'<sigma. Holder gives

    E[A_epsilon (1+sup|V|+sup|V'|)^r]<=C_r.

This even pays a future-path supremum weight in this limited exponent
range, whereas AWP's elementary product proof only states a present-label
bound. Thus AWP is an independent direct proof of an inherited consequence;
its low-exponent statement does not extend WCP's scope.

LVM's all-order unbounded-test moments, uniform observation-local moments,
cutoff-free information balance and HCT application remain the relevant
refinements. Its sigma>1 momentum/convex-potential paragraph is a convenient
reconstruction of MAP8, not a newly available same-law theorem.

## PSR2. The singular-spacetime Dirac reduction was already proved at every order

PSH is stronger than the proposed new sigma>1 Hessian argument. Under an
arbitrary actual predictable even stable UPPER row, at every 0<sigma<2,
it proves that the conditional velocity law on the singular part of
the physical-time-retaining spatial occupation is supported in a proper
affine velocity hyperplane. In d=1 that law is a Dirac mass. It permits
actual stopping, keeps the true stopped endpoint, and needs no unweighted
velocity moment or lower row.

Its bounded positive matrix is

    M=integral exp(-|v|^2)(1,v) tensor (1,v) rho(dt,dx,dv).

Each row is the actual spacetime current of the bounded smooth velocity
test exp(-|v|^2) or v_j exp(-|v|^2). The test, its first two derivatives,
and its transport multiple are bounded, so its divergence is a finite
measure with the actual initial, stopped and generator terms. The matrix
and projected occupation have exactly the same null sets because the
weight is strictly positive. The singular polar is rank deficient by
the matrix-measure divergence structure theorem. A null vector (s,xi)
then gives integral exp(-|v|^2)|s+xi.v|^2 dpi=0, forcing the affine
constraint and, in one dimension, a single velocity.

I checked the cited primary source directly: De Philippis--Rindler,
*On the structure of A-free measures and applications*,
[arXiv:1601.06543v2](https://arxiv.org/pdf/1601.06543), Theorem 1.1,
Remark 1.3 and Corollary 1.13. Remark 1.3 explicitly allows measure-valued
right-hand sides. For row divergence the principal symbol is matrix
multiplication by the frequency, so its wave cone is precisely the
rank-deficient matrices. This is the actual PSH interface, not an
assumed density theorem.

There is also the requested independent sigma>1 Hessian derivation. By
MAP8/LVM6, write the locally finite Hessian as

    D^2 F = mu [[s,-u],[-u,1]],
    u=E[V | t,X],   s=E[V^2 | t,X].

Its trace measure is (1+s)mu and is equivalent to mu. Since grad F is
locally BV, Alberti's rank-one theorem applies to its singular derivative.
On mu_s the matrix therefore has rank one. Its determinant is
s-u^2=Var(V | t,X), which must vanish. The conditional law is consequently
delta_u there. I checked Alberti's original author-hosted paper,
*Rank one property for derivatives of functions with bounded variation*,
Proc. Roy. Soc. Edinburgh 123A (1993), Corollary 4.6 and local extension
Remark 4.7, PDF page 22:
<https://web.dm.unipi.it/alberti/ricerca/1989-91/rangouno.pdf>.
This alternative proves no more than the already saved all-order PSH
conclusion.

## PSR3. Why a singular conditional graph is not a whole-graph actual law

Let N be a spacetime Lebesgue-null carrier of mu_s. PSH supplies an
ordinary conditional graph on N only. The restricted occupation
1_N(t,x)rho is a positive submeasure, but it has not been shown to be
the occupation of a conservative kinetic law with the same row. Nor is
its characteristic or entropy current known to have finite boundary.

Multiplication by the Borel factor 1_N preserves mass domination, not
normality. Differentiating the restricted transport current introduces
an unproved boundary distribution. Actual jumps can leave N immediately;
their receiving contribution may be balanced by transport through the
discarded complement. Replacing physical time by the clock integral
1_N(t,X_t)dt also collapses excursions and requires its own time-coordinate
and boundary proof. None follows from rank deficiency or positive pressure.

Accordingly, a theorem stated for a WHOLE ordinary graph cannot simply
be applied to mu_s. In any event WCP7 itself does not close the arbitrary
whole-graph source problem: it identifies weighted pressure and its
critical support, while leaving the unweighted count, the complete
entropy chain rule and the source-sensitive receiving trace open.
The later EMD/OMG/NSL investigations explicitly retain those lifting and
restriction obligations. AWP's inherited low positive pressure-label
moment supplies no missing normality and no inverse-gap estimate.

PSH4 additionally observes that proving a non-Dirac conditional velocity
almost everywhere would give qualitative projected absolute continuity,
but this alone does not force two colored spatial densities to overlap.
Their disjoint measurable supports and the required communication estimate
still need a common-law transport or renormalization argument.

## PSR4. Current consequence for the active investigation

There is no new scalar sigma>1 target theorem from the rank-one observation.
The exact useful new work is instead the LVM/HCT information interface and
PET's original-profile-to-immutable-label trace on actual killed pressure.
PET retains the original continuous U and all genuine stopped endpoints;
it does not declare a singular subcurrent normal or identify an ordinary
posterior on off-occupation states. The macro covariance, the signed
pressure/source derivative and the receiving/refitting passage remain
the substantive closing obligations.
