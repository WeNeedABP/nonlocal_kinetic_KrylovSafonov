# Independent audit of the low-gray comparator reduction

Date: 23 November 2026. Reviewer: `/root`.
Subject: **LCR37**, `../notes/repair_low_gray_color_preserving_comparator.md`, exact blob **44c7965836df1fca48009bf2cc528c8b69e82d26**.

**Verdict: NO_GAP_FOUND for the stated fixed-terminal complete-current reduction.** The low-gray current in L13 is still unestimated. This review does not assert a new Hölder regime or a target resolution.

## Exact scope and inputs

The full subject, ACK37 (`65edddc55ca7611ab0347c268f35e01bee519765`) and RGC37 (`a2f0a7e6c755c3016a639dc9f61ec1aa20dafbeb`) were read. RGC's new comparison and inverse-covariance averaging were independently reconstructed in the adjacent root audit. The actual source constraints, complementarity, full constant stable floor, finite controlled annulus and one fixed terminal are retained. This audit does not import optimality for one terminal from a row selected for a different terminal mixture.

## Reconstructed steps

For the sole active source constraint, any residual row in `[0,Q]` satisfies
`int_E r d dm >= -Q int_(E,d<0)|d|dm = -Q N_E`. Existence of a feasible row therefore gives `c>=-Q N_E`. If c<0, the proposed coefficient `(-c/N_E)1_(d<0)` lies in `[0,Q]` and saturates the constraint. If c>=0, zero residual is feasible. A globally inactive cap has zero material derivative and nonpositive paired increments; since delta<=a, its source-plus-curvature bound holds automatically. Thus the proposed comparator satisfies both constraints. Borel measurability and evenness follow from those of the paired field increment and its finite-annular integral.

At the actual marginal, only the raw physical collision changes when its row is replaced by the comparator. Material derivatives and the future-covariance copy do not. The selected row maximizes the covariance-averaged raw objective, so its complete averaged derivative is at least the complete comparator current. This is a pointwise-in-time comparison at the same actual prior. The comparator does not need to generate that prior, and no occupation estimate under the comparator is used.

RGC's finite joint comparison and the comparator's source inequalities then give L6. The Gaussian frozen-loss lower bound is sourcewise and applies to the high-gray subset before integrating over its actual mass. Its loss is bounded by `2 exp(B/2)` regardless of R, H and the realized covariance. The high-gray set itself is covariance-independent. CFC therefore gives the directional inverse-age factor, and `mu{D>=H/2}<=2 E_mu D/H` gives L9. PGC is used only for the actual selected history, which is still the prior in this comparison. All factors of two are covered by the stated structural constant.

For the low-gray row, negative paired active curvature says that the two nonnegative receiver values sum to less than `2D<H`. Each receiver is therefore strictly below H for that same cap; complementarity forces the opposite cap to equal H there. Hence the active color is exactly preserved at both true receivers, and the paired increment of D equals the active-cap increment. A concave increasing Phi lies below its tangent at D, so summing its two receiving inequalities proves L12. At D=0 every active paired increment is nonnegative, and c<0 would contradict feasibility; there is no overlooked zero-height branch.

## Limits and remaining obligation

The comparison row's excess is supported on the finite controlled annulus. The full stable floor and every physical receiver are retained. The frozen-source loss estimate also bounds all large and small marks in the same paired convention as RGC, with positive-age covariance inverse moments. No uniform classical derivative bound is inserted into the final constants.

The resulting L13 is a complete inequality with an acceptable `1/[H(T-t)]` high-gray debit and a positive same-prior decision reserve. Color preservation alone does not make the low-gray frozen current nonnegative: different source points or labels may retain different excess rows. Nor does it turn a posterior pair into an independent actual pair. A bound on that remaining low-gray term is the exact additional premise required for a closing argument.
