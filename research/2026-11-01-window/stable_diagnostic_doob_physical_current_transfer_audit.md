# Audit of the Doob-to-physical signed Student current transfer

Date: 2026-11-02. Auditor: `/root/stable_diagnostic/audit_entropy`.
Exact source: `stable_diagnostic_doob_physical_current_transfer.md`,
Git blob `3150a5ecaddefc36a740575e59ff2f5bb2f8d21e`.
Verdict: **NO_GAP_FOUND in DPT1--4 within the stated actual-law,
positive-observation weak-chronology scope.** It proves a uniformly
paid signed difference; it does not bound either leading current.

## 1. Reconstruction of the chronological signs

Use the actual two-time equations, holding S,R and the master cutoff
fixed. Their simultaneous fixed-lag derivatives are

 F0'=P0+C0-F0/h+E0+L_v^0-L_tilt^0,
 FD'=PD+CD-FD/h+ED-B_Palm+L_v^D-L_tilt^D.

Since eta is constant on that diagonal, subtracting eta times the
first identity gives exactly DPT1. Solving for PD-eta P0 yields
the POSITIVE terminal heat difference and NEGATIVE vertical heat
difference in DPT2. The receiving-source convention in E0 and the
postweighted convention in CD are not interchanged.

For each pair separately the independent auxiliary clock has a
fixed actual prior, so GHC gives P_St-P_phys=L_tilt-L_v. Substituting
in the preceding subtraction cancels both heat differences and
gives DPT3. Thus DPT does not count the same Gaussian term twice.

## 2. Every term used in the integrated estimate has a uniform payment

DST's entropy-defect interval applies before any observation and
therefore survives both actual and auxiliary labels. Its endpoint
bound is uniform here: E Z_h(s)<=a_* by the preserved finite-A
compensator, the old mass is bounded, the future-source addition
has bounded mass, and ell<=c h keeps eta bounded away from zero.
Consequently the endpoint traces of E and integral |E|/h cost
C+C/h. For a weak W^(1,1) or BV representative, a bound holding
almost everywhere also bounds these trace values. No derivative
bound is inferred from the interval alone.

The actual state, receiving-source and terminal-weight terms are
precisely the terms paid in PRV/TSO and RCC for the inherited
bounded-moment actual reduction. Full-phase Student velocity
scores and their physical-mark moderation bounds are independent
of S; common auxiliary Gaussian convolution preserves those
bounds. Thus those payments remain C_R/h as S tends to zero.
No absolute collision estimate for an unrelated full-tail law is
being substituted for that existing actual reduction.

DHC11 at blob `34023acdb3d75c80074aa4853735d9f052e1271e`
supplies the absolute terminal and vertical heat-response bounds.
Its three pieces are distinct: attenuation uses reverse Gaussian
Fisher, bounded future addition uses its own Fisher/entropy cap,
and old addition uses the actual cap K_h=1/h. The latter amplitude
delta=O(ell) cancels the inverse-Gram scale 1/ell. Their integrated
mass bounds are finite and independent of S.

Integrating the exact DPT2, including its endpoint traces, and
applying the triangle inequality therefore proves

    | integral (PD-eta P0) ds | <= C_R/h.

This is the absolute value of the signed time integral, not the
integral of the absolute value of its integrand.

## 3. Labels, cutoffs and limit order

The actual future clock C may affect the Doob prior. The resampled
clock Ctilde is independent of that entire prior; only this second
clock builds the Gaussian observation. This is the independence
needed by DHC/GHC. Conditioning on C does not invalidate it.

A fixed positive master cutoff retains a fixed lower small-q floor.
One first proves the finite-band weak chronology with positive base
devices, then passes to the full auxiliary Gram and actual retained
clock as in FWC/PBC. Its inverse moment is available only after that
passage. Finite bands with an empty-clock event cannot be assigned
the full-Gram inverse bound.

For each fixed positive S and a countable regularization/exhaustion
family, the established full-measure set of good lags suffices.
If a sequence S_j is used, the countable intersection permits the
required good-lag selection after fixing its observation parameters.
The current difference estimate is uniform in these parameters;
it does not claim a current limit at S=0 or ell=0.

## 4. Critical coefficient

The same entropy-defect estimate gives integral FD=eta integral F0
+O(1). Combining it with the signed-current transfer produces

 integral PD-(1/h)integral FD
   =eta[ integral P0-(1/h)integral F0 ]+O_R(1/h).

For ell=c h the positive factor eta=e^(-c) multiplies BOTH leading
terms. Dividing leaves coefficient one. For ell/h tending to zero
eta tends to one. Taking eta very small amplifies the error after
division. DPT4 therefore correctly leaves the signed fine physical
Student current as the unresolved obligation.
