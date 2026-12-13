# Interrupted forecasts and decoding risk

**Verdict — NO_GAP_FOUND in scope.** I checked the construction in
§§1–7 through the deterministic choice in (risk), focusing on the
pathwise estimates from the clean-block argument onward. The PDE
conversion is outside this review. The result under review concerns
large finite ratios on compact order intervals in \(0<s\le 10/19\).

I recomputed the blob digests using SHA-1 of the blob header and bytes.
The candidate is research/2026-12-13-order2/proof/recovery.tex,
de3a5081e571c9b439b5cd4f9b3faa730e2f5f7c.
The target is work/gates/launch_message.txt,
524f80602f92cc3a7529e4dff5a6d3a849de0c50, as in the audit packet.

## Attempts to break the forecast

* In cell units write \(h\) for the restart cell and
  \(H_*=K\lceil(h+K)/K\rceil\) for the target boundary, measured
  from the block start. Then \(K\le H_*-h<2K\). If the previous
  refinement at distance \(K\) failed, the new target time can equal
  the old one. The second pulse still computes a fresh nearest point
  from its own pre-state. Even arbitrarily bad clipping by the first
  pulse cannot affect the bound \(K r_j/(2(K-\zeta))\) on the new
  requests. Observation before that rescue pulse finishes is covered
  by erasure. Aligning the target beyond block end causes no problem
  for the forecast test, which allows the next \(2K\) boundaries.
* Successive distances satisfy \(f<f_{\rm old}\le 2f\), including
  a non-dyadic initial distance. Integrating the changes in the
  forecast over those cells costs \(O(f^2 b^{-q}\ell_j)\).
  At a negative sign the old nearest point still witnesses at most
  twice the preceding distance, even if the next ring changes target.
  Sum the intervening disturbances with weights \(2^{-p}\) after
  factoring out the maximum doubling. Dividing by at least
  \((f-\zeta)\tau_j\) bounds the request by
  \(C f b^{a-\gamma-\chi-q}r_j=O(b^{-0.0015}r_j)\).
  This closes the induction before a first possible clip. A run
  exceeding the threshold simply moves the beginning of the final
  uninterrupted portion. At \(f=1\) the new point gives the sharper
  \(O(b^{-q}\ell_j)\) error at the reset.
* The reset's velocity change during the slot contributes only
  \(O(m\zeta\ell_j)\) to position relative to the new line. For
  a line pulse, success restores a fresh bound at the next boundary,
  while the outgoing velocity error depends on the entering position
  error plus slot drift, divided by at least \((1-\zeta)\tau_j\).
  Thus one can fix the boundary position constant first and the
  velocity constant second. With \(p\) preceding negatives the
  request \(C2^p b^{-q}r_j\) fits both caps, using \(q-a=0.001\)
  and \(2^p\le b^{a-\chi}\). This avoids growth over a whole block.
* With integer spatial and velocity indices \(I,J\), the identity
  \((X_*-(v_0-u)V_*)/(K\ell_j)=A+I-(H_*/K)J\)
  cancels the hidden time. The corrected velocity picks the exact
  anchor by the half-spacing margin. In particular the position test
  does not multiply the velocity rounding error by \(H\).

## Ordering, overlap and corrections

* The previous cell of a coarser source is too early since
  \(H/b+\zeta<1\). All first rings, used or unused, have age at
  least \(e_i\). The cell start in that definition erases every
  observation inside a slot. For \(j>i+m_i\) only \(j=i+m_i+1\)
  can see such a ring in its block. For a short source the ring
  precedes the current cell and triggers within range. If \(E_i=0\),
  age greater than \(4K\) cells covers both the boundary wait and
  the entire recovery. A long source pays for this endpoint even
  if no jump was used.
* At a short positive endpoint \(j=i+m_i\) with \(m_j>0\),
  \(d_i>4\tau_{j+1}\) and
  \(d_j\le4\tau_{j+1}+\zeta\tau_j\). The reverse ordering is
  excluded by separation. The coarse slot width is at most
  \(b^{-100}\tau_j\), less than the separation gap. Hence even
  an unused first ring inside the block has initiated a new plan.
  The forecast score suffices. Any later restart has its own
  trigger, long-run or initialization charge.
* For full intervals, every source in their union lies strictly
  inside another interval, since its own length is positive.
  Its successor witnesses a repeated index. Distinct sources have
  distinct successors, giving \(S_f-U_f\ge N_f+U_f-n\).
  Together with \(U_f\le MN_f\) this proves the two branches of
  \(kTU_f-S_f\le z'n\). Endpoints beyond \(n\) lose at most
  \(m_i-1\) tests. Short non-full lengths therefore have surplus
  at most \(zM-kT_1<0\).
* For long sources the two forbidden intervals for \(G_p\) are
  disjoint and their combined span has ratio less than \(A_0^5\),
  since \(m_i/A_0^3>10^5 A_0\). In the chosen band every earlier
  window below the gap predates all its blocks by
  \(l-G_p\ge 0.15g\). Earlier windows above the gap and the latest
  potential time share one recent collection across the band.
  If the latest event is the cell start the collection is empty.
  For \(l>M\) the age bound at the tested level separates the
  collection from its last slot. For \(l\le M\) grid separation
  and \(A_0g/2>l+5\) rule out a recent ring in or before that slot.
  These arguments also apply to first rings whose signs were
  never used. Multiple sources may overlap. Erasures only add cost,
  and all surviving recent impulses occur after the tested level
  has finished jumping. Subtracting their linear contributions
  leaves the realized finer increments unchanged.
* The long-source error per corrected level in either unit is
  at most \(b^{-a-4-0.02g}\). Summing over \(i<j\) uses \(g\ge j-i\).
  For background entries the position error includes the factor
  \(1+2H\), absorbed by \(b^{-4}\). The excess-load erasure costs
  at most two indices per entry by \(\sum_{j\le e}r_e/r_j<2\).
  Each earlier level of a long entry has \(e-j\ge M+6\), so the
  mark comes after its slot. At \(i=0\) the value \(r=e+1\)
  overcounts the length by one and is safe.

## Prices and risk

Rounding the net pulse velocity uses at most
\(1+O(m)b^{Pg+a+4+0.02g}\) mesh points. Each price leaves at
least \(0.02g\) in the exponent after absorbing constants, and
\(g\ge\lfloor m_i/A_0^3\rfloor\). The long surplus is at most
\(zm_i+7-0.20g\le-0.05m_i/A_0^3\). Counting outside the final
level adds nonnegative cost, even when the whole band lies beyond
it. The two background grids use at most
\(C H b^{2a+8+2P(r-1)}\) pairs, covered by \(2Pr+C_0\) in the
exponent. The geometric sum over sequences converges. The Poisson
means use \(b^{i+1-e}=b^{2-r}\), with disjoint age and size bins.
The strict margin \(k(2P+0.001)<1\) permits uniform choice of \(B\).
Discarding lists priced above \(nT\) preserves the lower bound
because such a list has negative net score.

For fixed corrections the false regular test has probability at
most \(4\theta^2/K\). The single union over forecast boundaries
costs at most \(4K^2\theta\), covered by the \(0.001\) slack.
Independence of unused label offsets then bounds the full expected
weight by \(C^n\), with a constant independent of \(b,n\). Before
conditioning on separation, stationary potential ages are independent
of block indices. The latter cost exponent \(\gamma-\ell+0.65=-0.135\).
The recent-run exponent is at most \(-0.0255\). Counting flags with
both losses covers their dependence on those runs. The disturbance
exception is paid separately. In the disturbance estimate I checked
the normalized finer-block sum exponent
\(2q-2P+1-\ell=-0.001\) and the distinction between conditioning on
clocks for block bounds and conditioning only on the design for
the stopped exponential inequality. Multiplication by the separation
penalty and the list factors adds \(o_b(1)n\) in log base \(b\).
The fixed margin \(z-z'>0\) absorbs these terms and \(2\eta(1+z)\)
before \(n\) increases. Integrating the two label risks and including
terminal errors before selecting a design is sufficient.

## Exact checks performed

I ran the following integer and rational checks in memory. All passed.
The finite checks supplement the general estimates above.

1. Enumerated 495,238 profiles, over \(3\le n\le6\),
   \(1\le M\le n-2\), and all \((m_i)\in\{0,\ldots,n\}^n\).
   I constructed the full-interval union by bit masks, checked both
   combinatorial bounds and tested
   \(((100M+1)U_f-100M S_f)(2M+1)\le2Mn\)
   at the upper endpoint \(z=1/(100M)\).
2. For every \(K=2,4,\ldots,256\) dyadic, \(0\le h<3K\),
   \(A=1/7,D=5/13\), and \(I,J\in[-3,3]\) integral, I checked
   74,970 anchor identities in cell units. I tested 12,264
   interruptions at scheduled refinements, including 1,506 where
   the target time remained unchanged, precisely those at \(f=K\).
3. Tested 1,296 long-window cases with
   \(P_+\in\{19/20,1,20,10^6\}\), both endpoints for \(P\),
   \(A_0=\lfloor1000(P_++1)\rfloor+1\), and maximal \(z\) as above.
   For the first eight exponents \(G_p\), each \(c=A_0,A_0^3\),
   I used lengths \(M+1,M+2\) and lengths above \(M\) within two
   integers of \(c\lceil2G_p/A_0\rceil\) or \(c(10G_p+1)\).
   I checked the availability of a band, its age and position
   margins, the number kept, the long surplus, and the strict
   score and moment inequalities.
