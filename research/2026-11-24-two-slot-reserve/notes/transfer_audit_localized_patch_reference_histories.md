# Independent audit of localized-patch reference histories

Date: 24 November 2026 UTC. Reviewer: `/root/current_transfer`.
Candidates read completely:

- RPH38, `challenge_localized_patch_reference_history.md`, exact blob
  **6cf874c54ccfe8565e95d61bbfd8880388170d3f**;
- RPF38, `challenge_localized_patch_full_remaining_age.md`, exact blob
  **6e9ee5b79c484baa58a6db9da37e1278c12bb038**.

Verdict: **NO_GAP_FOUND in the declared constant-reference-law history
scope**. The global source condition proved is A_(q_0)v_i>=0. The
full original cap-curvature/birth condition, the new raw optimizer,
the evolved-prior current asymptotics and the fixed macroscopic native
birth stage are explicitly outside these conclusions.

## 1. Exact normalized measure and the off-cone geometry

RSH's normalization was independently checked in
`transfer_audit_rotating_screen_native_fidelity.md`, hash
5efe14b7cd92d2ae53567d49f08b1709e5d38785. With the constant row,
the normalized process is additive with independent increments;
its endpoint Levy measure is the time integral of the physical
one-dimensional stable measures in the deterministic directions l(u).

For z=h(1-A_1 u,Bu), the inverse coordinates in RPH are exact, and
the absolute Jacobian is B|h|. This gives the displayed density
C|h(z)|^(-2-sigma) on its double cone. On either declared compact
time interval, l is bounded above and away from zero, so |h| and
|z| are uniformly comparable on that cone. The density truncated
outside any fixed radius is consequently bounded and integrable.

On the past interval, l_1>0, l_2<=0 and |l_2|<|l_1|. The three
common-to-rare displacements (0,2),(1,2),(-1,2) are therefore a
fixed positive distance from the closed double cone. This remains
true on sufficiently small fixed neighborhoods of those vectors.
No one-jump cone exclusion is used in the longer RPF interval.

## 2. Hitting probabilities with all small jumps retained

At a fixed Euclidean cutoff a, let n_a denote the unnormalized
large-jump density. It lies in L1 and L-infinity. For a compound
Poisson component with at least two jumps, its density is bounded by

    sum_(j>=2) epsilon^j ||n_a||_infinity
                      ||n_a||_1^(j-1)/j! = O_a(epsilon^2).

For at least one jump the same bound is O_a(epsilon). Convolution
with the independent small-jump law cannot increase these bounds.
These unnormalized estimates also make uniformity over shorter time
subintervals explicit: both norms are bounded by those of the full
interval, even when the normalized jump density of a very short
subinterval has a large supremum.

For the compensated small-jump endpoint M, symmetry and the quadratic
small-mark bound give the stated exponential moment estimate

    E exp(t e.M)<=exp[C epsilon t^2 a^(2-sigma)exp(t a)].

At t=log(1/epsilon)/(2a), its exponent is
O_a(epsilon^(1/2)log(1/epsilon)^2), hence bounded. A coordinate
union bound and Chernoff then give any prescribed fixed polynomial
power of epsilon by taking a sufficiently small fixed cutoff.
The order of choices is legitimate; all constants may depend on the
chosen exponent N.

In RPH, zero or one large jump can hit the off-cone target only if
the small-jump endpoint has a fixed nonzero displacement. The
two-or-more component contributes its density bound times the target
area. This proves C_N epsilon^2 rho^2+C_N epsilon^N. In RPF only
the zero-large-jump component needs that small-jump deviation; the
one-or-more density gives C_N epsilon rho^2+C_N epsilon^N.
The proof does not require a pointwise density estimate for the
small-jump process.

The displacement bound C epsilon r^-sigma follows by excluding
all jumps larger than a fixed multiple of r and using the truncated
second moment for the remaining martingale. If this quantity exceeds
one, the probability bound is replaced by one. This is a full-law
estimate, not deletion of the exterior jumps from the process.

## 3. Classical compact fields and genuine fidelity accounting

The terminal function F lies in [-1,1]: the two positive bumps have
disjoint supports, and the outer cutoff is one on those supports.
It is smooth and compact. Convolution against the constant-row
increment law gives the exact backward solution U. Spatial derivatives
can be passed to the smooth F; the generator is finite by the usual
quadratic small-mark and bounded-tail bounds. Thus this is a classical
solution at each fixed construction, including the terminal slice.

The scalar functions defining v_i are convex and C^(alpha-1) for
integer alpha>=4. Their compositions have the required time and phase
regularity. The jump chain remainder is nonnegative, yielding
A_(q_0)v_i>=0 globally with every actual receiver retained. The two
fields are disjoint and bounded by one. Uniform tightness of the
increment laws implies U(u,z)->0 uniformly over the compact time
interval as |z| tends to infinity, so their fixed positive-threshold
active supports are uniformly compact.

The rare own deficit uses only failure to stay in its terminal core.
The common own deficit is the probability of entering one of the
positive bumps or leaving the outer negative plateau. The derived
hitting bounds control the localized rare patch; the elementary tail
bound controls the distant spectator and true outer cutoff. Choosing
the spectator radius, its much larger distance, and then the outer
cutoff in that order makes these errors as small as the prescribed
power of k. None is silently replaced by a cemetery value.

The cohort weights can be balanced exactly as stated for w<1/2.
Convex cutoff powers convert the U deficits to v_i deficits with a
constant depending only on the fixed cutoff parameters. Dynkin then
keeps the same initial own-fidelity budget throughout the actual
reference interval. Finally,

    A_(q_0) sum_i v_i^2 >= sum_i Gamma_(q_0)(v_i),
    1-sum_i v_i^2 <= 2(1-v_j)

on each cohort j. These identities prove the full integrated energy
bound 2D_in. The normalized activity epsilon belongs inside Gamma,
as the candidates explicitly state.

## 4. Exponents and the exact limits of the conclusions

For RPH, balancing
1+sigma/2-gamma sigma and sigma+2gamma gives

    gamma_*=(2-sigma)/[2(sigma+2)],
    e_*=1+sigma^2/(sigma+2)>1.

This gamma lies strictly between max(0,(1-sigma)/2) and 1/2, so
both principal errors are o(1/k) and the rare point has own value
tending to one. For RPF, rho=k^(-1/(sigma+2)) balances the two
principal errors and gives

    e_sigma=sigma/2+2/(sigma+2)
                          =1+sigma^2/[2(sigma+2)]>1.

The full interval to u=1 is genuinely the remaining observer age in
the exact normalization. Choosing 1<h<e and H=k^h gives the claimed
O(1/H) fidelity and o(1) k-weighted native energy. The arbitrary
epsilon^N and true tail terms can be made smaller after fixing these
exponents.

This proves that the wide-slab history obstruction cannot be extended
to these localized reference patches without additional information.
It does not identify the evolved continuous prior with the atomic
screen, and it does not make q_0 the canonical raw selected row.
Convexity of the constructed features proves only A_(q_0)v_i>=0;
it does not by itself provide the original positive full-J source
margin on underlying native caps. The candidates explicitly retain
these qualifications. At the natural observer activity, which is
fixed rather than tending to zero, these cheap-patch estimates no
longer give the claimed o(1/k) cost, in agreement with RSE.

No correction to the reviewed candidate bytes is requested.
