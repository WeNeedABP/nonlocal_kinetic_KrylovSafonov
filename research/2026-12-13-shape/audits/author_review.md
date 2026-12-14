# Review record · Finite certificates and order dependence

The [packet](../audit_packet.md) pins the standalone candidates, exact
original problem, programs and results. The
[combined guide](../proof/paper.pdf) includes the text of C, B, F and I
with separate numbering. Section numbers refer to the named part.
Earlier assignments used the [initial](../versions/initial_packet.md)
or [expanded](../versions/rate_packet.md) version plus separately given
paths and blob identifiers. Resolve those archived packet links from
the directory of the current packet. Working paths in reviews refer
to verification copies. The original checkpoint that several reviews
cite is [preserved here](../../../docs/research/archive/2026-12-13-before-shape/checkpoint.md).

The reports below come from separate AI contexts, with additional
author checks. Their verdicts concern the specified results. They
are neither machine certification nor external peer review. The
interval conjecture for the full class is **open**. The counterexample
to interpolation in I has different quantifiers.

## Terminal overlap and bounds

* [M](../proof/optimal.md) and [review](check_opt.md).
  Two signs and binary feedback give the finite optimum. Weak-star
  convergence of the rule works here because the occupations converge
  strongly. The quadrature trims short free evolutions before using
  density bounds. In §5 normalize the data norm to exactly one by
  homogeneity for a violating pair. In §4 the missing interval length
  is measured in full order $b=2s$, inside the convex hull.
* [U](../proof/limit.md) and [review](check_limit.md).
  Removing a terminal layer trades a small change of launch point
  for enough regularity to compare arbitrary annuli. Bounds in (1)
  concern terminal phase observation. The time-position observation
  is a different quantity.
* [C](../proof/certificate.tex) with [proof review](check_certproof.md)
  and [computability review](check_certnum.md).
  The comparison radius does not require a modulus of the unknown guide
  in time. In the growth argument the rescaled backward state has
  reflected position, so in forward flight coordinates one evaluates
  $F(h,-X_{1-h},V_{1-h})$. Its distance from zero is unchanged.
  The cost $2H\eta$ for ignoring proposals in the final window is for
  one marginal at one time. Integrating in time multiplies it by at
  most two. In the stopping proof the small-overlap branch returns
  an absolute approximation to zero. Only the other branch certifies
  positivity. No finite decision of exact zero follows.
* [B](../proof/rate.tex) with [coupling](check_rateprob.md)
  and [order change](check_ratepde.md) reviews. I rechecked the two
  scale restrictions separately. The matched positions have separation
  in $[4,51]$. Hence $r_1=D^{1/(1+b)}$ is in $[1,51]$ and the pulled
  annulus fits $K_N$ once $r\ge51M/N$ and $r\le1$. The small-mark
  penalties under different orders use their own second moments.
  The uniform contraction comes from bounding the excess over one
  by $C\gamma$ before taking a supremum. For the last equivalence
  in B §4 choose a ceiling **strictly above** the ratio in question.
  For fixed $R_{\max}=R$ the family of larger ratios is empty.
  See also the [uniform constant corollary](../proof/modulus.md)
  and its [review](check_mod.md).

## Single coefficients

* [F](../proof/fixed.tex), [oscillation audit](check_sense.md) and
  [assembly and transfer audit](check_glue.md). The sum of the
  resonant interval radii diverges. The union bound at each true
  tuple charges at most two of those batches regardless of their
  total count. The finer order search is chosen only after this
  cover. Deleting coarse rules preserves the detector specification,
  so the estimate holds under the law needed by the comparison.
  Equal-bound goodness is covered by T §5 on the constant multiplier.
* [Computable choice](../proof/effective.md) and [review](check_eff.md).
  The compact stage requirements are intersections of necessary
  finite inequalities. Exhaustive strict tests can use a finite
  truncation found by search. The singular parameters are not an
  input. Constructing a violating solution at every requested index
  has a bad-input promise.
* [I](../proof/inverse.tex), [PDE audit](check_inv.md) and
  [independent second audit](check_inv2.md). Off the prescribed set,
  $\nu\min(h,4^{-j}/\nu^2)\le2^{-j}\sqrt h$ is used under the
  detector-only comparison law. It makes the generator errors
  summable uniformly in the cutoff index. The positive proof can
  alternatively use openness at equal bounds in T. Increase $j_0$
  to put all subsequent detectors in any sufficiently small good
  contrast interval. The example uses the old failure theorem only
  for the existence of a full bad interval. Singularity for a fixed
  pattern does not compute the numerical value of the optimum.

## Other comparisons and numerical verification

* [Signed occupations](../proof/dual.md) and [review](check_dual.md)
  give a discrepancy formulation and a counterexample to universal
  replay with independent clocks. The sign optimization cannot be
  exchanged with the minimization on that evidence.
* [Periodic observation](../proof/bit.md), [three-order example](../notes/interpolation.md)
  and [review](check_bit.md). The first needs strict contrast. The
  second uses small positive contrast and only refutes interpolation
  of prescribed tests. The review supplies the tail detail for the
  optional position-only variant.
* [Tilted moment](../proof/tilt.md) and [review](check_tilt.md),
  [two moments](../proof/extra.md) and [review](check_extra.md),
  [uniform improvement](../proof/addon.md) and [review](check_addon.md).
  The final linear condition subsumes the two earlier improvements.
  The high-order intersection uses
  [the earlier clean criterion](../../2026-12-13-endpoint/proof/clean.tex).
  The archived programs in [code](../code) were extracted from the
  three Python listings and run with Python 3.14. The least squared
  slack bounds in the [first](../code/tilt.txt), [second](../code/extra.txt)
  and [third](../code/addon.txt) runs are respectively
  $295235915117$, $111575332245$ and $152183777383$ divided by $10^{14}$.
  The last proof also uses the joint-moment polynomial certificates
  from the second proof. All claims include equality at the stated
  sufficient bounds. These computations certify a sufficient region
  and do not evaluate the finite sign optimization in C.
