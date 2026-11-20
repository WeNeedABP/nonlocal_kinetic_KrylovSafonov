# Audit of the native translate-dilate costate comparison

Date: 20 November 2026. Auditor: `/root/kinetic_mollification`.
Candidate: TDM34, `notes/duality_native_costate_translate_dilate_phase_modulus.md`,
exact **43afa6091f14aae41fa36271ed6ea1facb5b59d5**.
Status: **NO_GAP_FOUND in its fixed-alpha, positive-age, same-data
union-value scope**. The construction was proposed by this
auditor; the candidate's complete stopping/exit proof was then
read and independently recomputed. This is not a target audit.

Complete current GOC source **b6a1c46483001788ec0759b01f75c2ca90599b78**
was read for this review (the candidate names its earlier version).
The complete exact ZBU32 **13364903477669cc33c67f721b252a011b191c57**
was reread, including its global raw cutoff, full receiving values,
global O(alpha) barrier derivatives, and source-valid box. Full
UCO/UVC/DCC and their matching scoped audits had already been read.

The following points were checked explicitly.

1. The global lower value v>=0 follows from arbitrarily accurate
   finite-annulus original-row references. It is not a free
   stopping rule. Combining it with a near-optimal gauged payoff
   pays both the running tau F and the literal weighted exit
   tau chi F, exactly as D5 states. This remains meaningful at
   tau=0 without dividing by tau.

2. The affine transform in D6 preserves dX=V dt and its start.
   Choosing 1-r proportional to D/R_j dominates the bounded
   Galilean shifts on the entire finite time horizon, leaving a
   margin proportional to D in both parts of the genuine box.
   Scaling marks gives r^sigma q(w/r), and the independent
   ell(1-r^sigma) stable noise restores the required lower row.
   Outside the scaled controlled annulus the sum is exactly ell.
   Conditional private-history Markovization retains evenness
   and the full source; no common cohort row is asserted.

3. At fixed D, the restoration noise has maximal tail and
   beta-moment on its bad event of order 1/R_j. The actual
   bad-event value loss is therefore O(R_j^(beta-1)), since
   the old source is still in its bounded live box. The old
   discarded continuation has a uniform upper value bound.
   This uses beta<1 and beta<sigma separately. The replacement
   by reference continuation when still live keeps the real
   killing law unchanged.

4. Before that comparison stop, both sources differ by O(D).
   ZBU's unit native modulus, its approximation error, the
   global barrier derivative and the fixed bounded derivative
   of P give D10. The original source A is only bounded; its
   difference contributes the displayed O(tau), and cannot
   be sent to zero at fixed alpha merely by shrinking D.

5. At a nearby old exit, the transformed receiver is also in
   the valid approximation box. At a far exit, the raw field
   difference is bounded only by 2M_j, and D5 pays its expectation
   through P>=c R_j^beta. This gives the actual factor
   M_j/(alpha R_j^beta), not a fictitious probability bound
   uniform in tau. At tau=0 the original term is zero.

6. The cutoff changes only on a normalized compact annulus,
   so its global dilation/translation difference is at most
   C M_j D/R_j, even for arbitrarily far receivers. The
   small-power barrier and P have the stated relative dilation
   estimates; their unbounded factors are paid by the weighted
   true exit resource. No receiving overshoot is discarded.

7. Applying the construction to an epsilon-optimal finite old
   history, then exchanging the two starts, yields D13 for
   exactly the same posterior data and multiplier. Its remainder
   vanishes only at fixed alpha,e,D and compact starts. The note
   states this order and retains the common time-level issue.

No density theorem, rough source continuity, bounded actual
control upper constant, or free cemetery value is used. The
result is a legitimate same-time phase comparison with an
O(tau) source floor. Its use in time-integrated actual-source
traces requires the additional argument recorded separately
in CTR34; a prescribed-time anchor trace and a vanishing common
time value do not follow from TDM alone.
