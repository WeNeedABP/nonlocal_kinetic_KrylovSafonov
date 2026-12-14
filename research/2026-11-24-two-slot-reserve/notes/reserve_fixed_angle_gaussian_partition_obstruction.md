# A fixed near-parallel angle already obstructs the narrow Gaussian reserve

Date: 24 November 2026 UTC. Authors: `/root/two_slot_reserve`, with
the fixed-angle strengthening identified by `/root/challenge`.
Identifier: **FAP38**, version 1.
Status: proved static Gaussian method obstruction; independent audit requested.
It does not itself refute a full stable estimate, a native history, or the PDE target.

## 1. Uniform extension of the positive-complement lemma

NPC38,
`reserve_near_parallel_positive_complement_current.md`,
exact blob `94e77d41bdaacee6776376c8de942e4a1ed769cf`, states its
estimates for delta^2 tending to zero. Its proof in fact gives all
of (2)--(5) uniformly under the weaker restriction

    0<delta^2<=delta_*^2,                              (1)

where delta_*>0 is a sufficiently small fixed number depending on
the fixed source displacement a and the chosen physical plateau.

To verify this extension, inspect NPC38 (13)--(15) and (18).
The adverse exponential is exp(C delta^2/p), while the Gaussian
affinity supplies exp(-c|a|^2/p). Choose delta_*^2 so that
C delta_*^2<=c|a|^2/4 for all finitely many occurrences of this
constant. The remaining polynomial factors in 1/p are absorbed
into another fixed fraction of the negative exponent for sufficiently
small p. The minimum principle, global raw-current size estimate,
canonical-source implicit differentiation, and native-energy estimate
use only d=sqrt(1-delta^2)>0 and are already uniform under (1).
No derivative of delta in calendar time is taken; delta is a fixed
configuration parameter in this static calculation.

## 2. A fixed-angle exactly partitioned configuration

Fix any delta in (0,delta_*), independent of p. Use NPC38's global
features

    b_0=delta chi,       b_1=sqrt(1-delta^2 chi^2),

with true rare-sheet plateau/collar and b_0=0 on the entire common
physical sheet. Their squared sum is exactly one everywhere.
Take k=p^(-a0), 0<a0<1, the prior masses 1/k and 1-1/k, and
Gamma=pI. Let W be a centered physical Gaussian of variance B/k,
where B>0 is fixed. Its variance is B/(pk kappa^2), since kappa^2=1/p.

For the primary slot, QSE is exactly two-homogeneous in its original
feature, so its optimized source, complete current, energy, and
Fisher are the corresponding MRS37 one-slot quantities multiplied
by delta, delta^2, delta^2, and delta^2 respectively. MRS37 is the
exact source `potential_moreau_rare_sheet_and_complementary_credit.md`,
blob `63f163affbac696f8a199e5fdafab0bc5359dc3a` in the previous window.
Its paired bound S9 gives

    |E_W Physical_primary|<=C delta^2/sqrt(k)+o(1),
    k E_W Energy_primary<=C delta^2 exp(-c k R^2),
    p V_primary -> delta^2 (a.L)^2 D/(1+D)^2>0,
    D=exp(-|a|^2/2).                                 (2)

The true material receiving tail is contained in the displayed
Gaussian tail term; it is not deleted. NPC38's uniform extension
in Section 1 gives for the positive complement

    |E_W Physical_comp|
       <=C exp(-c/p)+C(delta^2+k delta^4)exp(-c'k),
    k E_W Energy_comp<=C delta^4 exp(-c kR^2),
    V_comp<=C exp(-c''/p).                            (3)

All right sides in the first two lines of (2)--(3) tend to zero,
whereas kappa^(-2)V_total=pV_total tends to the positive constant
in (2). The usual fixed factor c=(k+1)/k tends to one and does not
alter the conclusion.

## 3. Exact consequence and limitation

For any constants A>0 and finite C_E,C_D, the proposed uniform
Gaussian comparison

    E_W Physical_total+C_E k E_W Energy_total
                       >=A kappa^(-2)V_total-C_D p mu(1) (4)

fails along this fixed-angle exactly square-partitioned family.
This holds already for a constant positive physical row. Uniformly
bounded even row weights do not enlarge the left side enough to
change the vanishing estimates above.

Equation (4) is a finite-shift statement: its failure is stronger
than the local Hessian obstruction PLM38. It specifically excludes
the proposed Gaussian scale B/(pk kappa^2) as a universal route for
arbitrary overlapping square-partitioned features.

It does not by itself disprove the full stable reserve. At a fixed
angle, the positive complement's true far-mark current may be of
order k delta^4, and full stable integration retains those marks.
To defeat that stronger full stable statement one must let the
angle shrink with p and compare all exponents; NPC38 supplies the
needed whole-kernel upper estimate, but that assembly is a separate
declared result. Neither calculation realizes an original native
history or supplies a classical solution violating the PDE estimate.
