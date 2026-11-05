# Review of the signed classical interface and exact receiving versions

Date: 2026-10-26. Reviewer: `/root/clock_hessian`.
Frozen sources read in full:

- SWI `signed_whole_remainder_classical_interface_20261026b.md`, ffdb74c5555299065920b2bea8bf844b42b5205d.
- ECV `exact_live_calibration_receiving_version_20261026b.md`, e890ec0c771acc67446fc39d2820b10fa2f64dcd.
- KPF `killed_sci_positive_velocity_fibers_20261026b.md`, ac1276d10faea5a79182ebfb2f8aa728c9651f07.

Verdict: NO_GAP_FOUND after the two explicit scope repairs described below. These are auxiliary interfaces; no global negative profile or target resolution is supplied.

SWI: the fixed padded finite clock and shared additive baseline produce the exact coordinate SCI transition rule. Although the joint sampling policy can depend on both states, its coordinate marginal probability depends only on that coordinate's own state, so finite-clock recursion preserves the full marginal law, not merely a formal generator. Aggregate even finite marginals make coordinate-truncated first moments vanish; individual signed cells need not have that cancellation. Raw signed costs therefore remain legitimate only with the complete original compensation accounting.

The finite transport LP has finitely many possible bases of its fixed constraint matrix. Each candidate solution is affine in the moving mass right side; feasibility and objective comparisons are Borel. Selecting the first optimum feasible basis supplies measurable sampling without pretending the vertices are fixed. Conditional bin CDFs and generalized inverses are measurable. Null padding has the correct total clock rate.

The original SWI3 wording inferred positive physical inner scales from a compact separation annulus alone. That is insufficient if a selected policy uses |Y|^(1/m) while |W| stays positive. The corrected source now explicitly requires the selected scale to be comparable to rho on its admitted angular region; compact-angle and velocity-tail patches meet this condition. Its arbitrary independent shrinking-scale cases remain excluded. The central microscopic exterior has its original O(eta^(2-sigma)) cost error; the finite signed band is exact below its inner radius. No such faster rate is asserted for an arbitrary all-scale signed measure. The separate AST theorem supplies a valid slower rate for that broader class.

Last-PROPOSED-event conditioning with a full stable baseline gives individual endpoint density even when the joint pair is singular. This is sufficient for occupation absolute continuity and the original essential-source interface. The cutoff/exterior correction uses each original receiving marginal and retains actual overshoots. The lower-separation cutoff must be fixed before choosing the individual SCI eta, exactly as the source states.

ECV: receiving domination is precisely nu_r=mu_r^X tensor H <<mu_r. KPF's strictly positive density on U_r times the complete velocity ball gives this condition for fixed SCI with velocity killing and the stated spatial margin. Each positive-weight branch receiver is dominated by the mixture receiver; exact equality under the live mixture therefore transfers to both receivers. Reflection of position correctly changes KPF's forward drift to the bank's backward convention. Time integration uses measurability and Fubini, not a quantitative density ratio.

The original likelihood example mentioned only a common-support region. The corrected source requires its odds formula and positivity on the ENTIRE region carrying the live mixture, or a separately justified formula on exclusive parts. This is necessary because an intersection-only finite logistic formula would miss posterior values zero and one on one-branch supports. The principal exact-domination argument was unaffected.

The approximate-error inequality splits at w=dnu/dmu<=L and bounds the other part by nu(w>L). It gives a qualitative modulus for fixed finite measures, but no uniform structural modulus across SCI cutoffs or coefficient families. The source preserves this distinction and does not replace the actual receiving discrepancy by current-law prediction error.

Provenance: this review identified both wording gaps and requested their explicit repairs before freezing the above hashes. The current verdict applies to the corrected files; earlier frozen snapshots should be read with these corrections.
