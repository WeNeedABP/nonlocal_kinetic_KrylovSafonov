# Independent audit of the actual short-slab phase and pressure limit

Date: 2026-11-03. Auditor: `/root/trace_geometry`.
Source: `entropy_actual_short_slab_tilt_limit.md` (ASL),
frozen blob `44fd5c2d48911aaaf868987600c79254f59fb42c`.
Result: **NO_GAP_FOUND** in ASL1--7 in their stated auxiliary scope.

I reconstructed the actual flagged-law coupling, all cumulative
limits, the global moment-interaction estimate, and the explicit
stretched limit. I also reread the full inherited MI, CVR, and SSC
sources specified below; the claimed distinction from those results
is accurate.

## 1. The actual coupling and the uniform cumulative limits

Restarting the age at s makes the initial positive LMT density the
constant M0. The deterministic unborn hazard gives distinguished-time
density `lambda e^theta/M0` and no-birth probability `D(ell)/M0`.
Their sum is one, and this choice is independent of the initial
phase. In the flagged filtration the remaining ORIGINAL marks retain
row K. Removing the one distinguished even mark therefore leaves a
square-integrable martingale with bracket at most `q2 ell h`.

Doob gives ASL3. Integrating the actual velocity gives ASL4 with
second-moment displacement O(h²). The reference velocity keeps the
same distinguished jump time, so its supremum error is meaningful.
The explicit mixture in ASL6 has unchanged zeroth and first moments
and the stated additional second moment. The latter is essential:
one does not have a small absolute velocity change at the birth.

For a nonatomic initial spatial probability measure, its uniform
interval-mass modulus tends to zero. Combining it with ASL4 proves
the uniform mass-CDF limit. The momentum-CDF comparison uses the
exact conditional martingale identity against the INITIAL spatial
indicator, then only changes that indicator; Cauchy--Schwarz pays
this change by ASL10. Compact velocity entropy uses its Lipschitz
norm for the O(sqrt(h)) velocity error and its sup norm for the
indicator error. Thus the three CDF limits retain both true edges
and hold uniformly in x and theta.

## 2. Raw-chart collapse and full quadratic-pressure removal

The conservative moment equations give the raw hinge gradient
`(-A_h,F_h)`. Its uniform limit is the displayed initial moment
curve. On a compact x interval that curve has finite variation and
is rectifiable, hence has planar area zero. This is a genuine raw
chart collapse; no outside-slab nonatomicity is introduced.

The zero-source MI identity at each positive SPATIAL Gaussian scale
gives exactly the difference of the two interaction endpoints.
The two-independent-copy formula for I is correct, including the
Gaussian variance sqrt(2) factor. Conditional martingality removes
the velocity increment multiplying the initial difference CDF.

The estimate
`|Phi_e(r+d)-Phi_e(r)|<=C min(1,|d|/|r|)` is uniform in e: when
`|d|<|r|/2`, the largest Gaussian density away from zero is at most
C/|r|; the complementary case uses the bound one. On the near-initial-
diagonal event, Cauchy--Schwarz and its probability at most omega(delta)
give `C sqrt(omega(delta))`. Off that event, ASL4 and the velocity
second moment give `C h/delta`. Therefore ASL17 holds uniformly over
all positive spatial Gaussian scales.

Time observation can be removed first at each fixed h and fixed
spatial scale, followed by the spatial-scale pressure limit. This
gives precisely the stated sequential conclusion. The proof does
not assert a new arbitrary simultaneous time-space diagonal theorem.
All original moment/pressure endpoint terms remain in the MI
identity; there is no assumed source or flux cancellation at infinity.

## 3. Explicit stretched geometry and the missing velocity graph

The buffered time stretch adds gradient `1+theta` on the actual
slab. The map `x -> x+M0 F_s(x)` is a continuous increasing
homeomorphism with 1-Lipschitz inverse g. Its elementary cumulative
identity gives

    (x+M0 F_s(x))_# rho_s = (1-g')/M0 dy2.

The marked first-momentum push has derivative `u_s(g) r`. Since
`r<=1/M0`, its L2 bound is exactly ASL20. This verifies the
normalized clock and, in particular, `partial_1 Theta=1`.

Pushing the explicit reference phase mixture through the limiting
map gives ASL21, with both the incoming graph velocity and its
annular translates. The change in theta has Jacobian one. For a
compact eta, differentiation of ASL22 cancels its theta-derivative
terms in `Jac(Theta,c_eta)`, leaving precisely the mixture average
in ASL23. The claimed H1 regularity also follows directly from
this expression and ASL20.

Thus noncritical normalized time and the exact first-Jacobian
identity coexist here with a nonmonokinetic LIMIT. Replacing the
mixture average by a single graph value would be false without an
additional uniform graph/receiving theorem. ASL does not make that
replacement, nor does it identify a physical born-only current as
a subcurrent of an unrelated lift.

## 4. Supporting sources and scope

- LMT's actual positive martingale/flagged source construction was
  read in full in the RCC/HST audits and supplies the law used here.
- `moment_interaction.md`,
  `eac872ed9584705971170a3f79db6be08550a871`: its conservative
  interaction identity, rather than a newly assumed density theorem,
  supplies ASL13.
- CVR `cutoff_cohort_volterra_and_reset_germ.md`,
  `1f97f4d468bbab5e517fc7915cbe6a75963b1b65`, and SSC
  `direct_separated_source_cohort_current.md`,
  `2e89158b8558371a1dbb67d36855fbd4bcf57466`, both read in full for
  this audit. They establish the cited earlier source-spine and
  separated-current results, but do not contain the restarted
  shrinking-slab CDF/pressure limit proved here.

The enhanced source rate is of size 1/h, and normalized transport is
`dX/dtheta=hV`. The limiting model therefore changes the kinetic
scale. This is a limitation of the specific auxiliary limit passage,
not a construction violating the unrestricted stable-row target.
