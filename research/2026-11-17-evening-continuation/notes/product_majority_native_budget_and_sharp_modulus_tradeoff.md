# Common-bit majority amplification and its sharp-modulus tradeoff

Date: 2026-11-17 UTC. Author: `/root/product_current`.
Identifier: **MAG28**, version 1.
Status: proposed native tensor-budget theorem and exact calibration;
independent audit requested. No target or common-flow closure is claimed.

This is a constraint from the actual native field and its independent
copies, not a consequence of generic positive auxiliary currents.
It amplifies the native own-error, finite variation, jump bracket,
paired curvature and transport budgets. It also records why using
that amplification alone in the old gray-exit Gaussian clock does not
automatically produce a positive-alpha-power contradiction.

## 1. One-copy hypotheses and the unchanged conditional product law

Let I be the ORIGINAL immutable initial bit, with fixed probabilities
pi_i>0. Let 0<=F_t<=1 be the clipped stopped native label of an actual
one-copy law. Assume its semimartingale decomposition is

    F_t=F_0+A_t+M_t,                                   (MAG1)

where A is continuous predictable finite variation and M is a purely
discontinuous square-integrable martingale. Every true stopping
receiver is included in F. Assume there is no deterministic-time
jump atom; this follows from the actual dt Levy compensator in CPB.
No observation or future-survival conditioning is used.

For i=0,1 write E_i for conditioning ONLY on I=i. Define the actual
one-copy bounds

    delta_i=sup_(0<=t<=H) E_i|F_t-i|,
    A_i=E_i TV(A;[0,H]),
    B_i=E_i sum_(t<=H)(Delta F_t)^2.                   (MAG2)

They may be replaced by common upper bounds. If only the original
unnormalized CPB bounds by Delta are known and pi_i>=pi_*>0, then
all three are at most C Delta/pi_*. Conditioning on the initial
bit preserves the original row bounds and the existing stopping
conventions.

Fix an ODD integer k=2m+1, m>=1. Draw I with its original probabilities,
then, conditional on I=i, draw k independent copies of the one-copy
path law conditional on that SAME bit. The original joint color measure
at a deterministic time is

    mu_i^[k]=pi_i (mu_i/pi_i)^(tensor k),              (MAG3)

with the analogous path law. Thus its expression in terms of
unnormalized one-copy colored measures has the fixed factor
pi_i^(1-k). This factor is fixed at the initial time; it is not a
normalization by an evolving live-color mass or surviving mass.

The k blocks retain the actual original even row in each block.
They form a block-axis kinetic jump system. No isotropic stable
kernel in dimension kd, and no extension of the target theorem to
such a dimension, is asserted.

## 2. The smooth majority polynomial and its exact derivatives

For f=(f_1,...,f_k) in [0,1]^k define

    G_k(f)=P(sum_(j=1)^k Bernoulli(f_j)>=m+1),          (MAG4)

where these Bernoulli variables are independent only in the definition
of this polynomial. The actual label is G_t=G_k(F_t^1,...,F_t^k).

The polynomial is nondecreasing, takes values in [0,1], satisfies
G_k(1-f)=1-G_k(f), and is affine in each single coordinate. Its derivative

    a_j(f_(not j))=partial_(f_j)G_k(f)
       =P(sum_(ell!=j) Bernoulli(f_ell)=m)             (MAG5)

is in [0,1] and does not depend on f_j. Put
C_0=binom(k,m+1) and C_1=binom(2m,m).

Conditional independence gives, uniformly over deterministic times,

    E_i|G_t-i|<=C_0 delta_i^(m+1),
    E_i a_j(F_(t-)^(not j))<=C_1 delta_i^m.           (MAG6)

For i=0, the first inequality is the union bound over all subsets
of m+1 successes. The derivative is at most the probability of at
least m successes among the other 2m coordinates, and the same union
bound applies. For i=1 use the failures and the complement symmetry.
Uniform left-limit bounds follow by bounded convergence along
deterministic times increasing to t.

## 3. Exact amplified semimartingale budgets

Distinct independent blocks have almost surely no simultaneous jumps.
To see this, first truncate to marks on finite annuli, condition on I,
and use their dt compensators and independence; then exhaust the
countably many annuli. Their continuous martingale covariations vanish
because there are no continuous martingale parts.

Since the pure second derivative in each coordinate of G_k is zero,
the ordinary polynomial semimartingale formula is EXACTLY

    dG_t=sum_j a_j(F_(t-)^(not j)) dF_t^j.             (MAG7)

There is no omitted single-coordinate jump remainder. Cross jump
terms are absent by the preceding no-simultaneous-jump argument.
Consequently G has continuous predictable finite variation

    A_G=sum_j int a_j dA_j

and a square-integrable purely discontinuous martingale remainder.
The actual bounds are

    E_i TV(A_G)<=k C_1 delta_i^m A_i,
    E_i sum (Delta G)^2<=k C_1 delta_i^m B_i.          (MAG8)

For the first bound use total variation, then disintegrate the
expected one-copy random measure d|A_j| in physical time.
Conditional on I, the other k-1 paths are independent of that entire
measure, and their deterministic-time expectation of a_j is bounded
by MAG6. This argument also covers singular continuous variation;
it does not replace the measure by a time density.

For the second, Delta G=a_j Delta F_j at every block-j jump.
Use a_j^2<=a_j and the same independence/disintegration for the
one-copy quadratic jump measure. The expected measure has its
actual dt compensator, but no bound on a pointwise intensity is needed.

Thus if delta_i,A_i,B_i<=D, the three own-error/FV/bracket quantities
are at most

    C_k D^(m+1),   C_k=C_0+k C_1.                    (MAG9)

The original unconditional bounds are the sum of these conditional
bounds with their ORIGINAL pi_i weights. A rare initial color pays
its explicit conditioning constants; no uniform claim over pi_i
tending to zero is hidden here.

## 4. Full paired curvature and classical common-profile scope

Before any individual true stop, suppose the copies use the SAME
classical clipped native field f(t,x,v). Define the joint profile

    g(t,z_1,...,z_k)=G_k(f(t,z_1),...,f(t,z_k)).        (MAG10)

In a block-j physical increment, the other coordinates are fixed, so

    Delta_(j,w) g=a_j Delta_w f_j,
    Delta_(j,w)^2 g=a_j Delta_w^2 f_j.               (MAG11)

The second identity is the centered paired difference. It remains
literal for a clipped field wherever NFI uses its finite-difference
interpretation. The full original even row and all stable receiving
marks remain in each block.

If the one-copy expected paired-curvature budget is C_i, then

    E_i int sum_j int |Delta_(j,w)^2 g| q_j(w)nu(dw)dt
        <=k C_1 delta_i^m C_i.                       (MAG12)

Likewise, wherever the native classical transport formula is used,

    T^[k]g=sum_j a_j T f_j,
    T^[k]=partial_t+sum_j v_j dot grad_(x_j),         (MAG13)

and a one-copy absolute transport budget T_i gives the bound
k C_1 delta_i^m T_i.

After a copy is stopped and its F value frozen, the polynomial remains
a valid adapted label on the retained path state. It is not in general
a classical function of the current phase alone. For a literal joint
classical-profile application one stops at the minimum of the true
individual stops. Its pre-stop positive integrals are bounded by the
independent individually stopped construction above; there is no
conditioning on joint survival. True joint exit sources must still
be retained. At fixed alpha and finite k, ordinary vanishing one-copy
box errors vanish after a union bound and the fixed-j limit.

Thus MAG9--13 apply to the actual CPB budgets, but do not manufacture
a new classical solution of an isotropic kd-dimensional target PDE.

## 5. Why the same original bit is essential

If the k original bits were independent, the target would instead be
their majority. A single component error can change that majority
whenever the other 2m true bits are tied. For independent fair bits
that event has probability binom(2m,m)/2^(2m)>0.

For example, independently flip each true bit with probability e.
To first order the majority error is
k binom(2m,m)2^(-2m)e+O_k(e^2), not O(e^(m+1)).
Thus the amplified exponent in MAG9 belongs to the conditional product
with ONE shared immutable bit in MAG3. It cannot be transplanted to
unconditioned independent bits.

## 6. The exact Gaussian fine-geometry cost

Let the original clipped field have the sharp same-time native modulus

    |f(t,z)-f(t,z')|
       <=(1+C alpha) rho(z,z')^alpha+o_j(1).           (MAG14)

The clipping does not increase this modulus. For 0<delta<1/2,
if G_k(f)<=delta, at least m+1 coordinates satisfy

    f_j<=delta^(1/(m+1)).                              (MAG15)

Otherwise choose m+1 coordinates greater than that threshold; the
probability that all corresponding Bernoulli trials succeed is
greater than delta, contradicting MAG4. By complement symmetry,
G_k(f')>=1-delta forces at least m+1 coordinates of f' to be at
least 1-delta^(1/(m+1)). The two index sets intersect because
2(m+1)>2m+1.

Therefore opposite joint good sets have a coordinate with field gap
at least 1-2delta^(1/(m+1)). MAG14 yields only the guaranteed
block separation

    h_k(delta)>=c exp[-C delta^(1/(m+1))/alpha]        (MAG16)

in the fixed-alpha classical limit, for small delta. Constants may
depend on the FIXED k and original structural data.

The root order in this argument is sharp for the polynomial itself.
At equal coordinates f_j=t,

    G_k(t,...,t)=binom(k,m+1)t^(m+1)+O_k(t^(m+2)),

while the complementary vector has output 1-G_k(t,...,t).
Their maximum coordinate difference is 1-2t. Hence a uniform
separation argument from only the good-set values and MAG14 cannot
replace delta^(1/(m+1)) in MAG16 by O(delta). This is an algebraic
modulus diagnostic, not an actual target counterexample.

For product Gaussian noise with each block at the genuine kinetic
width R, a union bound gives the same nearest-good-set classifier
tail C_k exp[-c(h_k/R)^2]. Choosing a polynomial-log floor
R=L^(-K), L=log(1/alpha), with fixed K, requires at this level of
uniform geometry

    delta^(1/(m+1))<=C_K alpha log L.                 (MAG17)

Thus the natural gray threshold scale is
delta of order (alpha log L)^(m+1), up to fixed constants. Combining
MAG9's O_k(alpha^(m+1)) budget with a mass estimate dividing by
that threshold yields only

    O_k((log L)^(-(m+1))),                            (MAG18)

rather than a positive power of alpha. Taking the larger threshold
delta=alpha log L would improve the mass ratio but would lose the
polynomial-log fine width through MAG16. The SGC current also sums
the block physical/copy clocks and retains the resulting k dependence.

This does not say that every posterior-weighted exit debit has that
size. A sharper receiving-weight estimate using the actual product
law could improve on the worst-case geometry/mass bound. It shows
that majority amplification ALONE does not discharge SGC10 by
inserting alpha^(m+1) into its numerator while keeping the original
one-copy threshold and fine geometry unchanged.

## 7. Observed-source interface and next action

The nonfactorized live-majority colors can be regularized by one
JOINT evolving reference, rather than by k separate posterior floors.
Use rho_0^(tensor k) as reference weight base and the product of the
actual nominal stable reference laws in EPT28. Its observation
dominates c^k rho_0^(tensor k). The same RPS calculation then gives
a pointwise first variation bounded by

    C^k p epsilon^(p/2-1).

The reference solves the sum of the nominal block physical generators,
so it has no compensator. Every block source and its Gaussian leverage
clock remains, and a fixed k can retain the C^k constants. The
nonfactorized live-majority arrays do not acquire the product formulas
of the immutable colors merely from this bound.

The exact immutable common-bit arrays in MAG3 DO factor at a
deterministic product observation. For example their Hellinger affinity
is sqrt(pi_0 pi_1) times the product of the conditional one-copy
affinities. Its coarse and fine constants and fixed pi_i factors must
be kept when comparing it to the live-majority arrays.

The next concrete task is a receiving-posterior or complete signed-current
estimate that uses MAG11--13 and the actual common-bit product law.
The generic finite-channel divergence data are not strengthened merely
by assigning the amplified scalar Delta a new name; the native
profile identity and its exact blocks must enter the estimate.

## Sources and provenance

- CPB v2, blob `9c264371414cff9e6206dfe9c9abb6c36147c00d`:
  the actual classical common folded law and true-stop budgets.
- LLS28 v2, blob `12f94bb7bb1c9c144cc4ff0fc75151c92c8faba0`;
  NFI28 v1, blob `040f8c6b715545b29c935fd4468f87581242210e`:
  the bounded clipped semimartingale and full paired-curvature inputs.
- EPT28 v2, blob `26f10ae6d60fdf826302cda310551bfc3f53124a`:
  exact evolving reference and explicit p/source constants.
- GEC27 v1, blob `7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`,
  Sections 7--8: exact gray-mass and sharp-modulus Gaussian face
  calculation, read before the calibration above.
- SGC27 v2, blob `c7d805706ca3e8d5ef6f011b11ea43845c3a13bf`:
  the conditional positive-power small/continuous-debit gate.

The budget argument and the majority derivative calculation were
derived directly. Receiving_exit independently pointed out the
delta^(1/(m+1)) geometry limitation and the joint-reference alternative
during discussion; the proof and scope above retain both.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
