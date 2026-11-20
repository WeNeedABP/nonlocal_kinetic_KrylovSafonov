# Independent audit of AEL35 — augmented exponential kernel source

20 November 2026. Auditor: `/root/original_law`.
Candidate read in full: `../notes/alternative_augmented_height_exponential_kernel_lift.md`,
Git blob `f21ee9266971d0be5ecd529f5aae61fdd25a1d48`.

**NO_GAP_FOUND in the declared actual augmented-law scope.**
The kinetic observation-clock conclusion remains explicitly unproved.

## Reconstructed checks

1. HSP's ordinary constraints give `A_u f_R<=A`, while singular controls
   have `B_u f_R<=0` and no physical action. Convexity of `exp(-theta h)`
   gives `A_u g_R>=-theta A g_R` and `B_u g_R>=0`. The jump inequality
   follows from `2 exp(s/2)-2-s>=0`; it pays the square increment of the
   square-root exponential. Bounded-coordinate expectation therefore
   bounds the entire positive exponential remainder, including singular
   activity, by entrance mass times `1+theta AT`.

2. For `a=theta H_R` and `l=log(K'/K)`, minimizing
   `exp(l-s)-1+s` over `s>=-a` gives `s=l` when `l>=-a` and `s=-a`
   otherwise. This is exactly A4--A5. The upper bound `H_R'<=R` need not
   be imposed for this lower estimate: enlarging the feasible set only
   decreases the minimum.

3. In the full product generator, subtracting the term
   `-theta g_R K A_u H_R` leaves precisely that Fenchel remainder and
   the physical linear compensation. Pairing with the SAME even row
   cancels only the odd compensated linear term. The physical marginal
   of the joint jump measure is the actual full stable row. Extra
   vertical jumps have K'=K and nonnegative remainder; continuous
   vertical diffusion has the positive exponential second-derivative
   contribution. No unpriced mixed diffusion is inserted.

4. At a singular control, `B_u(g_R K)=K B_u g_R>=0` pointwise on its
   admissible state/control graph. This statement does not require the
   singular random measure to be carried by the realized particle path.
   That distinction matches the actual K&S/HSP output.

5. The uniform convergence of `exp(-theta RH/(R+H))` to `exp(-theta H)`
   on H>=0 follows by first restricting H<=M and then using the bound
   `RH/(R+H)>=RM/(R+M)` outside. At a fixed observation floor, the
   negative SXF lower terms are uniformly integrable after multiplication
   by the exponential weight. Nonnegative births pass by Fatou and
   retain their favorable sign. Transported physical cutoffs use HAT's
   finite activity and the already paid core extension.

6. A9 is the exact previously audited SXF35 v2 full-tail lower estimate
   with the bounded H_R coordinate first. The weighted exponential-tail
   moment bound A10 follows on the actual joint particle/observation
   measure and does not require a deterministic field H(t,a). The
   matched exponent p=sigma/(sigma-1) leaves the explicit negative
   log power `2-sigma`; the positive coefficient
   `(1+theta H)^(1-sigma)` remains, as it must.

7. The Brier first variations are nonnegative and bounded. Consequently
   positive singular observed input is favorable. At a time atom the
   functional's coordinatewise monotonicity, rather than an unjustified
   first-order chain equality, gives the same sign. Ordinary physical
   current, kernel age derivative and source/exit terms remain present.

## Scope retained

The native fine-power statement uses an actual source height H for which
opposite sources with H<=M have separation `c exp(-CM)`. It cannot be
reassigned without change to a logarithmically transformed height G,
for which the same original-height comparison gives a double-exponential
separation in G. A componentwise original-height construction can preserve
this input, but must be supplied separately.

No positive full kinetic observation clock, full-phase density, or target
resolution follows from AEL alone. The candidate states those limitations
correctly.
