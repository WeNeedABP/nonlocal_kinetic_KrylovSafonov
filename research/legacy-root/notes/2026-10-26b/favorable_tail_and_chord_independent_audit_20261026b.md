# Favorable-tail and null-inclusive chord audit

Date: 2026-10-27. Reviewer: `/root/entropy_flux/tube_adjoint`.
Outcome: **NO_GAP_FOUND in the analytic statements and the added finite-matrix
constraints, under the explicit hypotheses below.** This is an independent
reconstruction, not a formal proof verification or a floating-point certificate.

Frozen inputs read:

- `favorable_tail_profile_implementation_20261026b.md`,
  `03596185eb97784e2de0e837e44f744c83d621af`;
- `mass_box_chord_tightening_20261026b.py`,
  `166e3448a7fdec6ef4911addb1375cf503430781`;
- `mass_box_c_transform_tightening_20261026b.md`,
  `b98812c0b069c066071e1fe673edb2a6be6d0134`;
- KP11 in `coupling_probe.md`, whose whole-file hash at review was
  `db4951cee5f2ffa7472a29b1d9e44834702d4ba1`.

Provenance: the favorable tail is KP11's existing mechanism. The new chord
idea/proof was supplied by `/root/assignment_coupling`; `/root/entropy_flux`
implemented it independently. The reviewer reconstructed the arguments below
and independently tested the implementation. The whole older mass-box MILP,
physical cost enclosures, and numerical generator sign were not re-audited here.

## FTC1. Tail differentiation and global bounds

Write `m=1+sigma`, `p=(m+1)/2`, `Q=R^2+z^2`, and `psi=-z Q^(-p)`.
Differentiation gives

    psi'=(m z^2-R^2) Q^(-(m+3)/2),
    psi''=(m+1)z(3R^2-m z^2) Q^(-(m+5)/2),
    psi'''=(m+1)[3R^4-6(m+2)R^2 z^2+m(m+2)z^4]
                                      Q^(-(m+7)/2).

For example, the last numerator follows by differentiating
`z(3R^2-mz^2)` and subtracting `(m+5)z^2(3R^2-mz^2)/Q`.
Its three absolute coefficient sums are

    m+1,   (m+1)(m+3),
    (m+1)[3+6(m+2)+m(m+2)]=(m+1)(m+3)(m+5).

After `z=Rt`, each numerator monomial is bounded by the corresponding
power of `sqrt(1+t^2)`. The remaining denominator has nonnegative decay
power. This proves, in orders zero through three, exactly the four bounds
`R^(-m)`, `(m+1)R^(-m-1)`, `(m+1)(m+3)R^(-m-2)`, and
`(m+1)(m+3)(m+5)R^(-m-3)` in the input. These are safe bounds, not claimed
sharp. Also `psi'~m|z|^(-m-1)`, so the added ledger transport is
`-(A/m)z^2 psi'~-A|z|^(-sigma)` on both tails.

## FTC2. Actual-backward axis and regularity

Use the actual backward convention `Y'=-W` and
`z=-sgn(Y)W/|Y|^(1/m)`. Direct substitution, with no parity assumption on
the compact angular correction, gives

    psi(z)=Y W/(W^2+R^2|Y|^(2/m))^((m+1)/2).

Where the base angular profile equals `m log|z|`, the positive cost is
therefore exactly

    G(Y,W)=|W|^beta exp[(beta A/m)
              Y W/(W^2+R^2|Y|^(2/m))^((m+1)/2)].

On every compact set away from `W=0`, the extra logarithm is

    (beta A/m) Y W |W|^(-m-1)+O(|Y|^(1+2/m)).

The claimed `C1` assertion does not rely only on this value expansion:
differentiating `Y Q_Y^(-p)`, with
`Q_Y=W^2+R^2|Y|^(2/m)`, gives

    Q_Y^(-p) -(2p/m)R^2|Y|^(2/m) Q_Y^(-p-1),

which converges continuously to `|W|^(-m-1)`. All derivatives in `W`
through order two also converge locally uniformly, since `W` stays away
from zero. Thus the extension by `G(0,W)=|W|^beta` is `C1` in `Y` and
`C2` in `W` off the joint origin. On the axis,

    -W partial_Y G(0,W)=-(beta A/m)|W|^(beta-sigma).

The bounded angular perturbation multiplies the old cost by a uniformly
positive bounded factor for each fixed finite `A,R`. Homogeneity and
comparison with the kinetic beta-power persist. This verifies the stated
regularity/comparability component of
`global_signed_cost_classical_bridge_20261026b.md`; no generator-sign,
positive-exponent, or numerical-enclosure premise is supplied by this audit.

## FTC3. Exact simultaneous chord inequalities, including the null mark

Let `I={0,...,M}` be finite, with arbitrary real costs `C_ij` and
`C_00=0`. Let feasible potentials satisfy

    phi_0=psi_0=0,    phi_i+psi_j<=C_ij  for every i,j in I.

Define a full row transform and then a full column transform by

    phi'_i=min_(j in I)(C_ij-psi_j),
    psi'_j=min_(i in I)(C_ij-phi'_i).                 (FTC3.1)

Feasibility first gives `phi'>=phi`. The pair `(phi',psi)` is feasible,
so the second transform gives `psi'>=psi` and retains feasibility.
For the null row, every `C_0j-psi_j>=0` while the term `j=0` equals zero;
hence `phi'_0=0`. Similarly `psi'_0=0`. This is the extra argument needed
to extend CRT's compared nodes to include the null node.

In fact both final families are saturated. Antitonicity gives

    min_j(C_ij-psi'_j)<=min_j(C_ij-psi_j)=phi'_i,

while final feasibility gives the reverse inequality. Thus equality
holds for every `i`, including zero. This stronger observation is useful
but not necessary: numerical row inequalities established after the
first transform also persist because that row vector is unchanged.

Choose distinct ordered real mark coordinates `x_i<x_k<x_l` and put
`theta=(x_l-x_k)/(x_l-x_i)`, so `0<theta<1`. At a minimizing column `j*`
for row `k`, the two upper inequalities and middle equality imply

    theta phi'_i+(1-theta)phi'_l-phi'_k
       <=theta C_(i,j*)+(1-theta)C_(l,j*)-C_(k,j*)
       <=max_j[theta C_ij+(1-theta)C_lj-C_kj].       (FTC3.2)

The coefficients of `psi_j*` cancel exactly. Applying the same argument
to the saturated columns gives

    theta psi'_i+(1-theta)psi'_l-psi'_k
       <=max_j[theta C_ji+(1-theta)C_jl-C_jk].       (FTC3.3)

All ordered triples, including those containing the null mark, satisfy
both inequalities simultaneously. They do not require translation
invariance, symmetry, smooth costs, or uniform spacing of the marks.

For a coordinatewise nondecreasing objective on this feasible set, both
transforms cannot lower its value. Consequently a global maximizer can
be replaced by a global maximizer obeying any or all of FTC3.2--3. The
same argument using approximate maximizers preserves a supremum if an
attaining maximizer has not yet been established. The finite potential
boxes in CRT are retained by these transforms. This is an optimum
preservation statement for the whole problem, not each fixed binary
branch of a particular MILP encoding.

## FTC4. Implementation scope and independent diagnostics

In the frozen helper, the matrix uses index zero for the null mark;
nonnull row potentials use variable `index-1`, and nonnull column
potentials use `2*n+index-1`. Omitting a coefficient when its matrix
index is zero correctly substitutes its fixed zero potential.
`argsort(marks)` obtains the actual spatial order, including the
reflected negative half. The implemented `theta`, signs, maxima over
all opposite nodes, and selected adjacent/multiscale triples agree with
FTC3.2--3. The final version explicitly rejects unknown chord modes and
`C_00!=0`. Each chosen triple contributes two constraints.

The added `1e-12` padding is explicitly heuristic floating arithmetic;
it is not a rigorous outward error bound for forming these constants.
The helper therefore remains a diagnostic unless all relevant matrix
and solver arithmetic is independently enclosed. The source's 20 tiny
exhaustive comparisons agree within `1.43e-14`; that evidence is not the
proof of FTC3.

The independent script
`favorable_tail_chord_reconstruction_checks_20261026b.py` uses seed
992877. It checks all 35 ordered triples on each of 200 arbitrary
7-by-7 matrices, including null-containing triples; maximum saturation
and chord residuals are `8.89e-16`. It also compares original and
chord-constrained MILPs on 10 further arbitrary matrices in both modes;
the largest objective discrepancy is `1.69e-14`. Its JSON stores the
actual diagnostic results. Neither these tests nor this audit claim a
physical-cell or all-angle generator certificate, or a speed improvement.
