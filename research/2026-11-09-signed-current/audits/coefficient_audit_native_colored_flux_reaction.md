# Reconstruction audit: native colored flux and reaction defects

Date: 2026-11-09 UTC. Reviewer: `/root/coefficient_potential`.

Frozen source: `notes/native_small_colored_flux_and_reaction_defects.md`
(CFR), blob `02185e35f4e597933a3e33d227b5e1d211bf8cdb`.

Verdict: **NO_GAP_FOUND in CFR1--10 and their unobserved measure scope.**

I read the complete note and reconstructed the conditional projections,
the endpoint exponent, and the distributional equations. I authored
the underlying RPT ledger and independently considered related
weighted Hölder estimates; those connections are disclosed. CFR's
specific frozen derivation was written by the native agent.

The incoming multiplier is common to the tags. Therefore conditioning
the original tag at phase gives the exact factors `b` in the formulas
for `F_1` and `g_1`. Conditioning once more on `(c,s,x)` under
`kappa M_c` gives `beta`. The variance `int kappa|b-beta|^2 dM_c`
is exactly the product-source birth-risk increment, and is bounded
by that genuine channel's receiving energy. The integrated bound
uses `D`, not an extra copied or ordinary-risk baseline.

For `q_*=min(2,d+sigma)`, the natural multiplier gives the endpoint
bound `sup |v|^(q_*)kappa(v)<infinity`, including equality
`q_*=d+sigma`. Since `q_*'>=2` and `|b-beta|<=1`, Hölder on the
ENTIRE incoming spacetime measure gives precisely

    int ||E_F||_TV <= C(Ap)^(1/q_*) D^(1-1/q_*).

No actual velocity moment has been inserted. The exponent is
`sigma/(1+sigma)` for one dimension below order one and `1/2`
otherwise. Applying the relative natural-tail bound for `L_q kappa`
and Cauchy--Schwarz gives the stated `C sqrt(ApD)` reaction estimate.

All the flux and reaction measures are absolutely continuous with
respect to the incoming weighted spatial measure where needed, so
multiplication by its posterior `beta` is legal. Substituting
`F_1=beta F+E_F` and `g_1=beta g+E_g` into the original colored
continuity equation produces exactly the sign
`E_g-div_x E_F` in CFR9. There is no differentiation of `beta` in
this identity. The bounded relative reaction follows directly from
the same kernel bound. CFR10 uses the safe native ordinary-risk
bound `4D` integrated for time `A`; it does not silently add a
factor of the cohort mass `p` to that baseline.

Finally, the bounds concern the UNOBSERVED colored discrepancies.
They do not bound the common spatial flux's covariance after copying,
or a spatial derivative of the copied posterior. The note explicitly
retains this limitation and invokes no renormalization or uniqueness
theorem for the rough measure-valued continuity system. The RPT/ERN
combined transport action remains an independent obligation.
