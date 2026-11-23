# Independent audit of SBC35

20 November 2026. Reviewer: `/root`. Reviewed the complete file
`notes/original_strict_baseline_contact_curvature_and_transport.md`, Git blob
`b1bf83db9d341891253d42177bf2625f3bafebc7`, against ECR35 v2, DCP35 v2,
RCH35, and the literal ZBU32 source convention. This is a written mathematical
review, not a formal proof certificate. **No substantive gap found in the
scoped auxiliary estimates. The unrestricted target remains open.**

## Checks

1. At a contact, `L_k f=L_k U-D`. Splitting the even row into the strict
   reference `ell` and `k-ell`, and using the shifted-contact comparison,
   gives exactly `L_ell U-J+P-N-D` after contact averaging. Both `J` and `N`
   have the asserted signs. The strict inequality `ell<lambda` is necessary
   to control the entire negative second difference.
2. The positive part obeys the full-tail estimate obtained by integrating
   `min(||Q_vv|| |w|^2,2(1-f(contact)))`. The exponents in the DCP comparison
   are `a=sigma/2` and `1-a`; for `Q=epsilon c Qbar`, the integrated cost is
   `O(epsilon)`. No small ellipticity contrast is required.
3. DCP bounds `m(r)+K(r)` uniformly. The displayed `sup m+K(T)` in S8 follows
   with an enlargement of the same structural constant (at most a factor
   two); it is not necessary that the maximum of `m` occur at `T`.
4. The inequality `|delta^2 f|<=|delta^2 U|+R_++R_-` is pointwise at genuine
   contacts, where `R=U-f>=0` vanishes. Evenness and the original lower row
   bound pay both receiver terms with `2D/lambda`, including all tails.
5. The exponential remainder in S13 is nonnegative by convexity. Absolute
   transport requires the absolute original height source in S12, and SBC
   explicitly retains that premise. The literal ZBU bounds supply it only
   after the declared finite-scale/classical-stage order; the structural
   normalized barrier source is retained.
6. The inverse-chain identity in S16 is exact. Its denominator is the
   source feature `f(a)`, so a positive source floor suffices. No far-receiver
   exponential floor is used. The original kernel lower bound pays the two
   nonnegative remainders, and the upper bound then pays the material source.
7. The receiving-average estimate S17 uses nonnegativity of the original
   height and an ordinary Lebesgue change of variables on a bounded receiver
   ball. It does not require source-receiver symmetry.
8. All resources are on the same reference-to-contact coupling, and the
   positive good-feature restriction is explicit. The argument never
   asserts that contacts follow kinetic paths or that their position
   marginal is absolutely continuous.

## Remaining interface

SBC35 establishes a full original contact curvature and material-derivative
budget. It does not by itself give a transport equation for a changing
contact carrier. CST35 rules out obtaining such an equation from arbitrary
Borel contact selection alone. A canonical carrier or a source-paid
reselection argument is still required for a hypoelliptic overlap conclusion.
