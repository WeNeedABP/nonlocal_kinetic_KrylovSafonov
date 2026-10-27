# Compact logarithmic stable profiles cannot persist to high-contrast Brownian variance

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Provenance: `/root/clock_hessian` proposed evaluating the stable logarithmic limit first at Y not equal to zero, where receiving values are nonsingular, and then extending the Brownian inequality by continuity. The author reconstructed that argument and supplied the positive-power consequence via exact exponential comparison.
Inputs read fully: SBC `stable_to_brownian_cost_compactness_obstruction_20261026b.md`, `f34420ddc60d1cc5f45b1f0152078efbf5a59341`; BLC `brownian_logarithmic_cost_obstruction_20261026b.md`, `ea5a7dfa7a730bdd7ee6ba8ab6a8518e2e78b491`; LPE `ee9ca7e54ea8f694def8322f65bc3a2c68b5f50d`.
Status: proved parameter-limit diagnostic. No fixed stable order is excluded, and no regularity counterexample is asserted.

## SLC1. Explicit assumptions and conclusion

Use SBC's high-contrast constants 0<a<=A satisfying `2sqrt(a/A)+a/A<=eps_*`, its sequence sigma_n increasing to two, and its normalized constant marginal densities

    (2-sigma_n)a |w|^(-1-sigma_n),
    (2-sigma_n)A |w|^(-1-sigma_n).

Let `rho_n=|W|+|Y|^(1/(1+sigma_n))`. Suppose H_n are C1 in Y and C2 in W with continuous derivatives away from the joint origin and satisfy

    |H_n(Y,W)-k_n log rho_n(Y,W)|<=C,
    0<k_-<=k_n<=k_+<infinity,  k_n->k>0,         (SLC1)

with one uniform C. Suppose H_n and their Y and first/second W derivatives converge locally uniformly off zero to H and its corresponding continuous derivatives.

For EVERY fixed source with Y not equal to zero, assume an arbitrary joint Levy measure Pi_(n,Y,W) with the exact two above marginals is available such that its coordinate-compensated action satisfies

    W (H_n)_Y+J_Pi H_n<=e_n(Y,W),
                               e_n(Y,W)->0.     (SLC2)

No premise at the slice Y=0 is needed. Joint central symmetry, rank alignment, and measurability of the pointwise selections are not assumed. The conclusion is that these hypotheses are IMPOSSIBLE at the stated high contrast.

## SLC2. Work away from the receiving singularity first

Fix a compact source set contained in {Y not equal to zero}. At every receiving velocity, Y remains unchanged, so

    rho_n(Y,W+h)>=|Y|^(1/(1+sigma_n))>=c_K>0

uniformly for large n. The logarithmic comparison therefore gives

    |H_n(Y,W+w_0-w_1)|
       <=C_K+C_K log(1+|w_0|)+C_K log(1+|w_1|).                 (SLC3)

This bounds the NEGATIVE receiving part as well as the positive tail. It is precisely the feature unavailable on Y=0, where an arbitrary coupling could put a difference atom at W'=0.

Choose a fixed 0<d<1 small enough that all small velocity shifts remain in a compact off-origin neighborhood. On B_d={max(|w_0|,|w_1|)<=d}, the original coordinate compensation is h=w_0-w_1. The small-mark Taylor and covariance calculations of SBC2 apply verbatim to H_n:

    integral_(B_d) compensated action
                =q_n (H_n)_WW+O(omega(d)),       (SLC4)

with a common omega(d)->0. The lost diagonal variance from pairing a small coordinate with an outside mark is at most `[(2-sigma_n)a_j/sigma_n]d^(2-sigma_n)`. Cauchy--Schwarz for the retained covariance therefore makes q_n approach the Brownian interval I_(a,A) uniformly at every fixed d. No pairing is omitted.

On B_d^c, the joint mass is O((2-sigma_n)d^(-sigma_n)). The coordinate-compensation magnitude is at most two. For either receiving logarithmic term, split the associated coordinate at |w_i|=d; its small part is bounded by log(1+d) times the outside mass, and its large part by

    2(2-sigma_n)a_i integral_d^infinity
                           log(1+r)r^(-1-sigma_n)dr.              (SLC5)

For fixed d the integral is uniformly finite as sigma_n tends to two. Thus the absolute COMPLETE outside action tends to zero, uniformly in the arbitrary joint measure. All logarithmic generator integrals are well defined at the chosen sources: the local Taylor remainder handles infinite small activity, and (SLC3)--(SLC5) handle the finite outside part.

## SLC3. Pass to Brownian generators, then fill the omitted slice

As in SBC4, (SLC2)--(SLC5) and local derivative convergence give, first sending n to infinity at fixed d and then d to zero,

    inf_(q in I_(a,A))[W H_Y+q H_WW]<=0
                                      for every Y not=0.        (SLC6)

The expression on the left is continuous at every off-origin point: it is the minimum of the two continuous endpoint affine expressions. Therefore (SLC6) extends by Y approaching zero to every point with Y=0,W not=0. This is a statement about the LIMITING LOCAL Brownian operator. It does not assert that the original stable logarithmic actions at that slice are finite or converge.

Passing (SLC1) to the limit gives

    |H-k log(|W|+|Y|^(1/3))|<=C.

Scale both coordinates by sqrt(A). The Brownian interval becomes `[(1-r)^2,(1+r)^2]`, r=sqrt(a/A), inside BLC's near-unit interval. This fixed linear coordinate change changes the logarithmic comparison only by a bounded additive amount. BLC then contradicts the extended nonpositive inequality, proving the claim.

## SLC4. Positive-power costs, including exponents tending to zero

Suppose a prospective family has positive costs

    G_n=exp(b_n H_n),       b_n>0,

and satisfies an exact nonpositive controlled generator inequality at every Y not equal to zero, with the same original transport and coordinate compensation. Assume its jump action is well defined; for example the sufficient tail-growth condition `b_n k_n<sigma_n` ensures this under the displayed marginal bounds. No positive lower bound on b_n is required.

At a fixed receiving jump let `Delta=H_n(post)-H_n(pre)` and let c be the original difference of coordinate truncations. Then

    [G_n(post)-G_n(pre)-(G_n)_W c]/[b_n G_n(pre)]
       = [exp(b_n Delta)-1]/b_n-(H_n)_W c
       >=Delta-(H_n)_W c.                        (SLC7)

The compensation cancels exactly in this pointwise exponential comparison. The transport normalized by `b_n G_n(pre)` is exactly `W(H_n)_Y`. At Y not equal to zero the logarithmic action is absolutely integrable by SLC2, so integrating (SLC7) proves that the SAME coupling has logarithmic generator at most zero. Hence SLC2 applies with e_n=0.

Consequently even if b_n tends to zero arbitrarily fast, such power costs cannot have normalized logarithmic profiles H_n satisfying the uniform comparison and derivative compactness of SLC1. No factor `(2-sigma_n)/b_n` is needed: the proof passes through the exact logarithmic inequality BEFORE taking a stable-to-Brownian limit. For approximate power inequalities, one must separately check that their normalized errors `error/[b_n G_n(pre)]` tend to zero; no unnormalized-error implication is claimed.

## SLC5. Scope

This is a compact-family diagnostic as sigma increases to two with normalized marginal coefficients. It leaves open costs whose normalized logarithmic angular profiles become unbounded or lose local derivative compactness, as well as every individual fixed sigma<2. It does not exclude the actual signed whole-remainder controls, a different global profile at each order, or non-cost-based proof methods.

The proof deliberately avoids testing the singular Brownian potential against stable jumps. Receiving singularities on Y=0 are bypassed only for the LOCAL limiting inequality, after convergence at Y not equal to zero. No claim of a uniformly convergent stable generator on the singular slice is made. The exact nonlocal target remains unresolved.
