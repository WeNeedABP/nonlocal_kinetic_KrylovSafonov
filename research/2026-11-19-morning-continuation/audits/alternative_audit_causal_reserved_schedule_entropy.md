# Independent audit of causal reserved-schedule entropy

Date: 19 November 2026 UTC. Auditor: `/root/alternative`.
Target: CRS32, `notes/native_causal_reserved_schedule_entropy.md`.
Frozen target blob: `abb397cf4681be45e885d3cf2e08c0cb089bc543`.
Result: **NO_GAP_FOUND** in the actual-law comparison and stated
fixed-metric common phase ranges.

The complete CRS32 target and the complete RCS32 source
`baf3fe1648d5ad71e5ab628e453aa08c0e0e0e7a` were read. RCS32 was
previously independently audited at
`2327f69d6a2c6abf2d32cccdb1a2dc3da985882c`.
The full SDE32 and final SMU32 sources were also read in the course
of the independent SMU audit, bound to
`9f224af52845aed9e6755efef01dd6abc2fea4f3`.

## 1. The exact schedule and its causal projection

The ballistic inverse in CRS2 has determinant
`(tau2-tau1)^(-d)` in every dimension. The displayed time intervals
give the stated lower and upper bounds on that difference. Combining
these with the y- and c-box radii places both marks strictly inside
the reserved annulus, including in dimension greater than one by the
triangle inequality. The pulled-back density is therefore comparable
to `h^(d+2 sigma)` uniformly on the full parameter box.

The two time volumes h and ell and the velocity volume `h^(-d)`
give exactly the common mass `h^(1+2 sigma) ell`. The common
parameter measure uses the minimum of the two complete schedule
densities. Its pushed-forward weights are functions of the reserved
schedule alone; neither uses a residual-path acceptance event.
Under the additive reference, the residual terminal noise is the
same independent noise for both tags, so their full phase endpoint
submeasures are identical.

In the actual construction, the residual likelihood at a causal time
depends only on the reserved past. Conditional on each complete fixed
schedule, the future residual likelihood has conditional mean one.
Consequently future reserved increments remain independent of the
joint causal filtration under the actual law, not merely under the
reference. This is the precise inherited RCS property needed to
identify `E[g|F_t]` with a function of the observed reserved prefix.

Dropping future mark restrictions gives the three upper bounds on
this conditional weight: order `m1 m2` before the first valid reset,
order m2 after the first, and at most one after the second. The
unconditional probabilities of the latter two prefixes are at most
order m1 and `m1 m2`, because the reserved schedule keeps its Poisson
law. Invalid prefixes contribute zero. The second reset can occur
only in the last ell interval.

## 2. Original source, entropy, and removal of temporary stops

On each prefix stage, Holder's inequality uses only the original
unconditioned first height moment. It gives precisely the three
terms in CRS7. In particular no source estimate for a process
conditioned on a future schedule event is asserted.

Integrating the fixed-schedule relative-entropy formula, dividing by
the common mass, and using these bounds yields CRS8. Here `P_g,Q_g`
are the normalized cohort laws inherited from RCS; the endpoint
measures in CRS9 are unnormalized and keep their factor m_h.
The constant part of the action uses `E g=m_h` exactly.

The argument can be proved first after the temporary height stop
from RCS. Its difference from the original unnormalized cohort is
at most the original height-hit probability. For fixed positive
cohort mass this tends to zero also after normalization as the stop
level increases. Lower semicontinuity of entropy therefore removes
that artificial stop while preserving the actual honest source exit
and midpoint continuation. Pinsker then gives the relative endpoint
error as stated.

## 3. Exponents and actual scope

Substituting `B_h<=C_s h` into CRS8 gives
`h^(1-sigma a)` and `ell^(1-a) h^(-2 sigma a)`.
Taking `ell=h^p` with CRS11 makes both small exactly under the
displayed conditions. For the original selector, the full-action
range `sigma<kappa<1-sigma/2` exists for `sigma<2/3`; then `a<1`
and `sigma a<1`. This improves the earlier comparison without
changing its original law or source.

For bounded nonzero birth, the exponents instead give CRS12. The
smoothed selector's capped radial estimate yields
`a=sigma/[2(2-kappa)]` and the stated action constants. Combining
`a(1+sigma)<1` with `kappa>sigma` gives the exact native smoothed
range `sigma<1`. Its actual fixed-radius birth is retained as
`eta^2+o_j`; it is not declared zero. The conditional abstract
zero-birth range `sigma<sqrt(5)-1` is a correct separate exponent
calculation and is not promoted to a native assertion.

The improved relative error comes with the smaller actual mass
`h^(1+2 sigma+p)`. The resulting sufficient retention height and
exponential metric requirement in CRS14 are kept. No common
original-contact image, native color retention closure, or unrestricted
target theorem follows from this audit.
