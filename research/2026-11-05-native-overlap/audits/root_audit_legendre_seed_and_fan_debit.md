# Independent audit of the Legendre seed and ballistic-fan debit

Date: 2026-11-06. Auditor: `/root`.
Candidate: `../notes/receiving_geometry_legendre_seed_and_fan_debit.md`.
Frozen Git blob: `06bdaf1ca54f9c327258cdac046fa8ce08570b3a`.
Verdict: **NO_GAP_FOUND in the stated seed bounds and necessary-debit scope.**

This audit read the complete candidate and reconstructed its identities
against the frozen CML/GBR inputs, the actual native complementary
formula MTP4, and the GCF mean-coordinate identity. It does not turn the
necessary lower bound for the signed debit into an upper bound or a
solution of the original target.

## 1. Variational formula and inner mean geometry

For a probability density p of mean u, expanding the Gaussian penalty
shows that the objective in GSE3 differs from its value at the tilted
Gibbs law by exactly `theta KL(p|pi_c)`. The linear tilt cancels because
the means agree. Since chi is normalized to a probability density,
all three terms of GSE3 are nonnegative. In particular both
`E_pi e<=Phi` and `KL(pi|chi)<=Phi/theta` have the stated sign.

The uniform law on B_eta(u) has mean u, variance
`d eta^2/(d+2)`, and density at most `1/|B_eta|`. Its expectation of e
is at most `K/|B_eta|`. The lower bound on chi gives the stated entropy
cost. Thus GSE5 is pointwise on the whole inner mean ball, rather than
an averaged bound or a separately chosen receiver recovery sequence.

With `eta=2bc/theta`, the log partition function has gradient u and
Hessian Sigma. Its Legendre transform gives
`F_u=2bc`, `F_uu=theta Sigma^(-1)`. Convexity and `F>=0` then bound
the gradient at any point of B_r1 by testing a supporting plane at
distance r2-r1 in its gradient direction. This proves GSE7 with the
displayed constant. At each fixed finite-index source the prior has
full interior ball support and e is classical on that compact, so
the mean map and its inverse are well-defined there as in GCF.

## 2. Covariance and the legitimate renormalized seed moment

Jensen on B_R, using the SAME actual e and the lower bound for chi,
gives GSE8. Nonnegativity of e gives rho<=1. Consequently the normalized
Gibbs density is bounded by `||chi||infinity/rho_*`.

For a density bounded by M, its differential entropy is at least
`-log M`; the Gaussian maximum-entropy bound then gives
`det Sigma>=(2pi e)^(-d)M^(-2)`. All covariance eigenvalues are at
most S^2 because the velocity support lies in B_S. Dividing by the
largest possible product of the other eigenvalues gives exactly
GSE9, including its powers of S and rho_*.

The center Jacobian is `det D_c beta=(2b/theta)^d det Sigma`.
Changing variables over the bounded inverse image of B_r1 proves
both GSE10 identities. The integrand is the renormalized Phi,
not H with its artificial quadratic center growth. No all-center
height integral or later center-face estimate follows.

## 3. Small seed entropy and complementary separation

The scaled smooth radial prior has nonzero isotropic covariance at
zero tilt. The local inverse of its mean map gives uniformly bounded
tilts for `|u|/R` in one fixed small neighborhood. Taylor expansion
of the log partition gives `KL<=C|u|^2/R^2`, and bounded tilts give
the stated density upper bound. The variance is at most R^2.
This reconstructs GSE11--12 and their parameter order: R first,
the actual K_R next, then a finite sufficiently large theta.

MTP4 gives the exact sum
`h_0+h_1=1/alpha+2K Psi_alpha`.
Subtracting the two actual minima, each at most M_H, proves the
candidate's weaker sufficient bound `e_0+e_1>=1/alpha-2M_H`.
For nonnegative a,b with a+b>=L, the largest possible value of
`exp(-a/theta)+exp(-b/theta)` is `1+exp(-L/theta)`.
Integrating against the common probability prior and using the
arithmetic-geometric mean inequality yields the two unconstrained
free-energy lower bounds. Dropping the nonnegative mean constraint
and variance costs in GSE3 gives GSE15 for arbitrary two means.
It is a simultaneous prelimit statement at one spacetime source;
no contact trace or overlap has been assumed.

## 4. The mixed term and the actual source trace on the fan

At fixed mean u, the envelope theorem gives
`Phi_t=E_pi e_t` and `Phi_x=E_pi e_x`. Differentiating the second
identity in u gives

    Sigma:Phi_xu=E_pi[(v-u) dot grad_x e].

Therefore

    T_u Phi=E_pi[T_v h]-m'
                       -Sigma:Phi_xu,

and substituting the literal full operator proves GSE17 with its
minus signs. No source coefficient was differentiated, averaged
before multiplication, or replaced by another collision row.

For each r>s_j, the map from endpoint y to the fan position is
invertible with the stated positive determinant. Its spacetime
map is locally nonsingular away from r=s_j. Taking a countable
union of positive-age strips proves that phase-null source sets
pull back to null sets in `(r,y,v)`. Thus the essential source cap
may be integrated with the positive Gibbs density along these fans.
The initial slice has zero time measure. This argument would not
work for one prescribed singular path, and the candidate does not
use it there.

At each fixed native index all relevant source and prior velocities
lie in fixed classical compacts. The full tail remains in Lh.
Derivatives and collision integrals are finite for that index;
no uniform estimate near the fan's initial slice is inferred merely
from its inverse Jacobian. The source cap itself is uniform, which
is all that the integrated source step uses.

## 5. What the endpoint comparison proves

The actual minimum derivatives integrate to exact endpoint increments.
Thus the total positive minimum-defect budget B, including its full
limiting downward-loss measure, is retained in GSE18. Both fans end
at `(s_j+tau,y)`, so the complementary lower bound applies at the
same source for every endpoint y. It follows that the exact signed
debit must have the lower bound GSE20.

The seed coefficient of theta in GSE12 can be made smaller than any
fixed fraction of log 2 by choosing the common receiver ball first.
Its remaining finite seed cost and B can then be dominated by one
finite theta before the native index. This makes the lower bound
strictly positive without a hidden simultaneous limit.

The missing conclusion remains an UPPER estimate for the same
`mathfrak_D_j`, containing both the full original collision mean
and the mixed covariance derivative. The candidate retains these
terms, their faces if integrated by parts, and the possible later
inverse-center/covariance deterioration. Its necessary-debit result
does not itself contradict the hypothetical native failure family.
