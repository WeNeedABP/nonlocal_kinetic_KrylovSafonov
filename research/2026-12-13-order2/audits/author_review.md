# Review record · 13 December 2026

The [packet](../audit_packet.md) contains the complete original problem,
versions and dependencies. The [paper](../proof/paper.pdf) combines a
two-page guide with the proofs below. The source versions in the packet
take precedence. Paths beginning with work/ in reports refer to temporary
verification copies of the named blobs. The two preliminary tracking
fragments are saved under versions/.

These are written mathematical reviews by separate AI contexts and a
self-check, without external peer review or formal verification. The
following links give the arguments checked, stress cases and scope of each
verdict. No material gap remains identified in the stated sufficient
conditions.

## Failure in dimension one

* [A](../proof/recovery.tex) and [standalone PDF](../proof/recovery.pdf).
  [Whole proof](recovery_whole.md), [block moments](recovery_energy.md)
  and [pathwise tests](recovery_stress.md). Distinct sign arrays for
  line and refinement attempts are essential for the conditional block
  estimate. Conditioning on all clocks gives the bound for the jump
  squares only. The signed exponential martingale uses the design alone.
  Stopped occupation projection, the small mark cutoff at $r_n^4$,
  shear, time reversal and dimension lift are explicit in A §8.
* [F](../proof/forecast.md) and [review](forecast_check.md).
  The upper order is open. The limiting inequality
  $2-11h+4h^2>0$ is strict for $h=2-2P<(11-\sqrt{89})/8$
  in the extension range. Each recovery's target is one of the next
  two aligned times even if a restart reuses a target. The two
  refinement flags charged together occur in distinct cells.
* [U](../proof/uniform.md) and [review](uniform_audit.md).
  With equally spaced attempts the short band needs the whole net
  impulse and the far band needs at most one. The base grows with
  $P$, and the rate bounds include the window lengths. Extending the
  order range of the bound via F uses compactness away from zero.
* The independent [earlier proof](../proof/one.tex) through $1/200$
  uses two spatial lattices and is superseded by A. See
  [tracking](one_tracking.md), [timing](one_bands.md),
  [risk](one_risk.md) and [whole proof](one_whole.md).
  The front fragment originally left the mode rule unspecified.
  Its second version and the complete proof supply that rule.
  This intermediate TeX file is preserved verbatim, including
  two lines extending into the margin. It is not used in A.

## Higher dimensions

* [S](../proof/startup2.md), [review](review_startup.md).
  The reference to the rate display in [Q] is (4) in its pinned
  TeX version. The paper corrects this number. S does not require
  the preliminary reset note for any estimate.
* [W](../proof/explicit2.md), [review](review_explicit.md).
  The high moment estimates separate large losses from the ordinary
  defects by Hölder. Stage-dependent derivative bounds suffice in
  the transfer.
* [R](../proof/restarts.md), [whole proof](restart_whole.md) and
  [stress tests](restart_stress.md). The [first version](../versions/restarts_v1.md)
  missed an unused first ring that can still trigger recovery.
  Every long potential point now deletes the last four affected
  levels. Actual long marks alone need entries. The total cost is
  bounded by $6dZ/B$ as required. Both reviews checked this revision.
* [G](../proof/growth.md), [review](growth_check.md). In dimension
  two the base and array budget can be fixed for all $P\ge10$.
  A long run threshold exceeding the array length is harmless
  since an array with no plus is already excluded. The first
  usable stage may depend on $P$.

## Positive region and synthesis

[H](../proof/entropy2.md), [review](review_entropy.md).
The matrix affinity bound includes missing trace on null cells.
The enlarged terminal covariance yields a uniform comparison even
far from the Gaussian center. The loss bound before the exceptional
levels is less than $0.358$. The transfer uses the projection,
positivity and overlap results identified in the packet. The
classical convention in O §1 is retained.

I checked the combinations on the guide pages separately. The
earlier [closed tests](../../2026-12-13-entropy/proof/paper.pdf)
and H place each fixed-contrast failure set away from both
endpoints. Lower semicontinuity in [T](../../2026-12-13-thresholds/proof/thresholds.tex)
makes it compact. A supplies a finite contrast with nonempty
failure set, so minimization there attains the global minimum.
A, F and R give nested connected subintervals at large contrast.
The bounds on the component containing $1/2$ use only such
subintervals, not connectedness of the entire failure set.

The [exact checks](../code/parameters.py) reproduce
[finite samples](../code/parameters.txt) of the inequalities in
U and G and the interval-overlap count. They check arithmetic
and do not replace any limiting argument. The separate
[restricted obstruction](../notes/lattices2.md) is self-reviewed
only and supports none of the theorem claims.
