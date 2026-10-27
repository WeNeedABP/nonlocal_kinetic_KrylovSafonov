# Independent audit of adaptive common capacity and its three-choice adversary

Date: 2026-10-26. Auditor: `/root/clock_hessian/general_prior_passive`.
Sources read fully: `mass_conditioned_common_capacity_20261026b.md`, frozen `604d7b3df811d88498f648899e2a3f2d9b96d7e1` (MCC); `whole_remainder_synchronous_capacity_20261026b.md`, `1d6775509029f4db65385ca1f67d17a3c0847e97` (SCP); SWT `12584edf673a58de7eb23fa09bb71c76ce86c514` and MBT `db968bc915b12829420176e9067fa6ebafbdd934` were read fully for SWI. The adaptive implementation and its complete diagnostic loop were also inspected.

Verdict: **NO_GAP_FOUND in the exact finite-control and mass-box reduction.** The independent floating rerun agrees with the saved claims, but neither it nor this algebra audit certifies physical-cell arithmetic or a global kinetic sign.

## A1. Sharp overlap and actual extraction

Pointwise `min(k0,k1)>=a nu` and `min(k0,k1)>=k0+k1-A nu` give the lower common mass `c=max(a mu,m+n-A mu)`. To check sharpness, take coefficients `a+(A-a)1_Ei`, with stable measures `nu(Ei)=(mi-a mu)/(A-a)`. The atomless stable bin measure permits their smallest possible intersection `max(0,nu(E0)+nu(E1)-mu)`. The common integral is then exactly

    a mu+max(0,m+n-(A+a)mu)=max(a mu,m+n-A mu).

This also makes `c<=min(m,n)` explicit. The A=a case is constant and immediate.

At the actual kernels one removes z as a fraction of the actual common minimum measure, whose total is at least c. This is a shared submeasure of BOTH marginals, not a declaration that their entire unknown bin shapes agree. Independent positive/negative extractions can destroy evenness of each residual, but remove the same finite first moment from each coordinate. Their relative compensation still cancels, and reinserting the diagonal restores both original even marginals exactly. Rectangle costs remain valid for every remaining shape.

## A2. The four corners and the dominated both-high corner

At fixed potentials the mass objective is `m Phi+n Psi-c(m,n)H`. The line `m+n=(a+A)mu` meets the square exactly at the mixed corners (A,a) and (a,A). It divides the square into two triangles, with no new interior or edge vertices. The objective is affine on each triangle; checking the four original corners is therefore sufficient.

The four displayed values in MCC2 follow by direct substitution: c=a mu at aa,Aa,aA, and c=A mu at AA. Since

    H=(phi_++psi_+)_+ +(phi_-+psi_-)_+ >=S,

the factor S-H is nonpositive, so AA's `A(S-H)` is no larger than aa's `a(S-H)`. The maximum is precisely

    a(S-H)+(A-a)max(Phi,Psi,0).

The same argument with H=S_+ gives MCC3. Supremum over potentials commutes with the finite maximum over these mass choices, so three choices per positive bin suffice globally, not merely for each already fixed potential. This is an exchange of suprema, not minimax. Its conclusion applies to the finite residual-shape upper model specified in the source.

## A3. Bounded potentials despite the negative penalty

For fixed actual masses, raising one potential by h increases its linear mass term by m h or n h while its capacity penalty increases by at most c h. The verified inequality c<=min(m,n) makes the objective coordinatewise nondecreasing. Taking a mass supremum preserves this property. Equivalently, in MCC2 an individual potential increases S by h and H by at most h, while max(Phi,Psi,0) cannot decrease. Thus the old feasible upward clipping to the explicit lower potential bounds is valid even with negative capacity penalties.

The h_± epigraph variables have strictly negative objective coefficients `-a mu`, so an optimum can take their minimal feasible values, the actual positive parts. Their finite upper bounds are sufficient because the corresponding individual potential sums are bounded above. No extra sign binary is needed for these terms.

## A4. Exact two-bit maximum formulation

The t lower inequalities impose `t>=max(Phi,Psi,0)`. If both bits vanish, the third upper inequality forces t=0 and hence both sums are nonpositive. If the left bit is one, its active upper inequality forces t<=Phi, so equality holds and Phi dominates the other candidates; the right case is identical. Conversely choose the bit corresponding to an attained nonnegative maximum, or both zero when the maximum is zero. Every inactive big-M upper inequality is harmless because its potential is at least its lower bound, making its right side at least U_t. Thus MCC4 is exact also when some or all potential upper bounds are negative. No erroneous independent mass choice for the reflected signs is introduced.

The inspected `adaptive_dual_milp` code uses the same grouped reflected potentials, objective signs, potential bounds, two binary blocks, and continuous penalty epigraphs. It minimizes the negative of the mathematical objective and reverses the solver dual bound accordingly. As the source stresses, a maximizing incumbent is only a lower bound on the worst upper model; floating solver success is not a validated generator certificate.

## A5. Independent execution and exact scope

The full 30-case diagnostic was rerun in a separate output directory so the author's saved report was not overwritten. Observed execution time was 2.739 seconds. The maximum difference between the MILP value and exhaustive 64-vertex primal enumeration was `1.7763568394002505e-15`. Every adaptive case also agreed exactly in the reported floating values with the reduced 27-vertex enumeration.

Code snapshot: `signed_mass_box_duality_probe_20261026b.py`, Git object `90b31878c183628b220db44c6c4682fa7a447db8`.
Independent report: `mcc_independent_recheck_20261026b/signed_mass_box_duality_probe_20261026b.json`, `3c36b77fd0c2945e7329bbab9cd41312aef43d47`.

These checks exercise finite transport algebra. The point costs are not physical-cell certificates; the analytically optimized interval values still use ordinary floating arithmetic, and no exterior tail or all-angle sign follows. The original target remains unresolved.
