# Root audit of rotating coordinate-energy profiles

Date: 3 November 2026. Reviewer: `/root`.
Source: `counter_rotating_coordinate_energy_holder.md`, Git blob
`2485ea3c4a02a29c7cf4838a439d54d6dfd846a8`.
Verdict: **NO_GAP_FOUND in the stated proper-class theorem RCE1--7.**
This is an independent reconstruction of the application, not an independent
audit of the reviewer's own QSH analytic input. QSH has the separately
written counterexample-agent audit identified in the source.

## Actual traces and cancellation

At fixed positive y, every sign source is an actual point of the asserted
profile core. The identity with the C1 original solution therefore supplies
the individual time and y derivatives of G without differentiating the
possibly merely Borel velocity frame. At v=V, central evenness of the
profile and classical differentiability force the entire velocity gradient
to vanish. Thus the V' contribution to the trace derivative is exactly zero.

Writing xi=O_x(x-X) and Omega=O_x' O_x^T, direct differentiation gives

    O_x x_epsilon'=O_x X'-Omega xi,
    T f=G_t+2 sum_i xi_i{[O_x(V-X')]_i+(Omega xi)_i}G_i.

The matrix Omega is skew. Averaging all 2^d sign choices kills every linear
xi_i term and every off-diagonal xi_i xi_j term. The remaining diagonal
term is zero because Omega_ii=0. Averaging the upper and lower extremal
inequalities separately is legitimate, even though their actual source
rows are different. This produces both inequalities for the SAME G.
No center-speed or angular-speed estimate enters this cancellation.

## Receiving measure, tails, and the essential source

At each selected source, the reduced receiving increment is
z_i=(O_v w)_i^2. Rotational invariance of the stable comparison measure,
followed by the sum over the 2^d coordinate signs, gives exactly

    nu_+(z)=(sum_i z_i)^(-(d+sigma)/2) product_i z_i^(-1/2).

Each coordinate Jacobian contributes 1/(2 sqrt(z_i)); the sign sum cancels
all factors two. No coordinatewise evenness of the actual row is assumed.
The L1 tail is the ordinary stable tail outside |w|>sqrt(r), namely
|S^(d-1)|r^(-sigma/2)/sigma.

For sources y_i<=a and |w|<=sqrt(a), all reduced receiver coordinates are
at most 2a and the true receiver lies in the original moving box. The
cutoff comparison extension therefore agrees on every such mark. Its
complete discrepancy is supported outside that fixed velocity ball and
costs C Lambda M. The argument correctly truncates the TRUE tail before
extending the almost-everywhere source inequalities by continuity of the
local paired extremals and T f. Restoring the auxiliary tail afterward
does not require continuity of h, the coefficient, or the far exterior.

The common reduced Pucci interval contains every sign-source material
derivative up to H_*. Projection of G_t onto that interval supplies a
Borel reduced row in the original structural interval. Its degeneracy
case and the finite first moment on compact positive-y boxes are retained.

## Positive orthant and the uniform face limit

QSH's reset cube has both marginal increments in the positive orthant,
including when some coordinates of the starting difference are negative.
The residual marginals likewise only increase each coordinate. Fixed
strictly positive starts consequently remain away from lower faces before
the upper ambient exit. Individual derivative bounds may depend on those
starts; they occur only in the omitted-small-generator error, removed by
epsilon->0 before eta->0. The power-cost drift and upper-exit estimate have
constants independent of this distance. Continuity of the actual
square-root trace then extends one uniform estimate to every coordinate
face. No unproved differentiability at y_i=0 is used.

The moving round box maps into y_i<=a/8, inside the proved cube. At each
physical time Y is uniformly Lipschitz there because both frames are
orthogonal and the differentiated square arguments are uniformly bounded.
Composition yields the same-time Euclidean beta estimate.

## Temporal scope and conclusion

A time modulus for G does not control composition with an arbitrarily
moving Y. The source avoids that invalid step. Under RCE6 the fixed outer
round patch really is contained in all moving boxes: 1/8+1/16<1/4 in units
sqrt(a). On that patch the same-time estimate is uniform. The inherited
STF2 characteristic bridge applies to the ORIGINAL equation, with its
actual bounded source and complete velocity tail. Since beta<min(1,sigma),
it gives the characteristic exponent beta/sigma. Undoing the bounded
spatial shift costs h^beta, producing beta/max(1,sigma). For a genuinely
time-independent Y, direct reduced composition gives the stronger beta.

The theorem requires the exact coordinate-energy identity throughout its
moving core. It is a multidimensional proper-class result, not a theorem
for arbitrary kinetic solutions and not a payment of the general spatial
communication obstruction.
