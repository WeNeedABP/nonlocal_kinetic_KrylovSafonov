# Sharp singular-law test for fixed-population phase-area moments

Date: 2026-10-25. Author: `/root/phase_selection`.
Status: complete auxiliary derivation, author checked; independent review pending.
This is a limitation of an inference from GPA terminal moments, not a
counterexample to the kinetic equation or its requested Holder estimate.

## PAS1. Exact Gaussian factorization in one dimension

Let rho be a probability measure on [0,1]. Let X_1,...,X_N be iid rho,
and independently let V_1,...,V_N be iid standard Gaussians. For N>=3 set

    A=sum_i (X_i-Xbar)^2, B=sum_i (V_i-Vbar)^2,
    C=sum_i (X_i-Xbar)(V_i-Vbar), Delta=AB-C^2.

Assume rho has no atoms. Then A>0 almost surely. Given the whole X sample,
the matrix projecting orthogonally to both the constant vector and
(X_i-Xbar)_i is an orthogonal projection Q_X of rank N-2. Consequently

    Delta=A V^T Q_X V,
    law(V^T Q_X V | X)=chi-square_(N-2).                 (PAS1.1)

For beta>0, Tonelli and rotational invariance therefore give the exact
extended-value identity

    E Delta^(-beta/2)
      = E A^(-beta/2) 2^(-beta/2)
          Gamma((N-2-beta)/2)/Gamma((N-2)/2),            (PAS1.2)

when beta<N-2. The velocity factor is infinite when beta>=N-2.
There is no hidden conditional independence assertion: its conditional
law is the same chi-square law for every nonconstant X configuration.

## PAS2. Spatial inverse moments on a singular Cantor measure

Choose a number r in (0,1/2). Let rho be the equal-weight self-similar
measure for the disjoint maps x->rx and x->1-r+rx, and put
delta=log(2)/log(1/r), so 0<delta<1. This is a compactly supported singular
continuous probability measure. It is delta-Ahlfors regular: there exist
c,C>0 such that, for every x in its support and 0<a<=1,

    c a^delta <= rho([x-a,x+a]) <= C a^delta.           (PAS2.1)

For completeness, a level-k cylinder has diameter r^k and mass 2^(-k).
Choose k with r^k<=a<r^(k-1). The containing cylinder gives the lower
bound. An interval of length 2a intersects a number, bounded only in r,
of level-k cylinders because the gaps between distinct nonadjacent
level-k cylinders are bounded below by a structural multiple of r^k.
This gives the upper bound. The support has Lebesgue measure zero because
the total length of the level-k cover is (2r)^k.

The elementary pair inequality

    |X_i-X_j|^2 <= 2 A

implies, after conditioning on X_1,

    P(A<=a^2) <= min(1, [C (sqrt(2)a)^delta]^(N-1))
               <= min(1,(K a)^(delta(N-1))),            (PAS2.2)

where K=sqrt(2) C^(1/delta), enlarged to at least 1. Layer-cake then yields

    E A^(-beta/2)
      <= K^beta delta(N-1)/(delta(N-1)-beta)
                    whenever beta<delta(N-1).          (PAS2.3)

To see the exact threshold, if all i>=2 satisfy
|X_i-X_1|<=a/sqrt(N), then

    A=min_b sum_i |X_i-b|^2 <=sum_i |X_i-X_1|^2<=a^2.

The lower Ahlfors bound gives P(A<=a^2)>=c_N a^(delta(N-1)) for
0<a<=1, with c_N>0. The layer-cake integral diverges at and above
beta=delta(N-1). Thus

    E A^(-beta/2)<infinity iff beta<delta(N-1).          (PAS2.4)

Combining PAS1 and PAS2 proves, for this singular spatial law,

    E Delta^(-beta/2)<infinity
       iff beta<min(delta(N-1),N-2).                   (PAS2.5)

This is a threshold calculation, not just one finite inverse moment.

## PAS3. The same obstruction with bounded velocities

Let nu be a standard Gaussian conditioned on [-1,1], and let
p=P(|G|<=1)>0. Replace the Gaussian V_i in PAS1 by iid nu samples,
still independently of the X sample. For every nonnegative integrand,
the product density of these velocities is bounded by p^(-N) times
the unconditioned Gaussian product density. Hence PAS1.2 and PAS2.3 imply

    E Delta^(-beta/2)
       <= p^(-N) K^beta delta(N-1)/(delta(N-1)-beta)
          2^(-beta/2) Gamma((N-2-beta)/2)/Gamma((N-2)/2) (PAS3.1)

for beta<min(delta(N-1),N-2). All velocities now lie in a fixed compact
interval and all positions in [0,1]. The spatial marginal remains rho,
which assigns mass one to a Lebesgue-null set.

Fix any population slope L>1 and choose delta in (1/L,1). Then there is
an integer offset N_0, depending only on L and delta, such that every
beta>0 and every integer N>=N_0+L beta satisfy both strict thresholds
in PAS3.1. Thus a single compact-velocity singular law has every inverse
phase-area moment in this entire linear population regime.

GPA2.4 requires N>=2+2(ell^(-2)L_tail^2)(beta+2), whose slope is at least
2. Its permitted regime is therefore of exactly the type covered here.
The statement is about finiteness and structural population/exponent
dependence. It does not assert that this constructed law satisfies every
specific numerical constant obtainable in GPA, or its generator inequality.

## PAS4. A single null-supported law has the full Gaussian-admissible range

There is a stronger test which removes even the fixed population slope.
Construct a symmetric variable-ratio Cantor set as follows. At step k>=1,
retain two endpoint children of relative length

    r_k=k/[2(k+1)].

Every level-n interval has length ell_n=2^(-n)/(n+1). Give each such
interval mass 2^(-n), obtaining a continuous probability measure rho_*.
The level-n union has total Lebesgue length 1/(n+1), so the limiting
support is Lebesgue null. For every 0<a<=1/4,

    rho_*([x-a,x+a]) <= C a log(e/a), uniformly in x.  (PAS4.1)

Indeed choose n with ell_n<=a<ell_(n-1). The ratio
ell_(n-1)/ell_n=2(n+1)/n is at most 4. An interval of length 2a can
intersect at most 2a/ell_n+2<=10 disjoint level-n intervals of length
ell_n: only the first and last can fail to be wholly contained.
Its mass is therefore at most 10·2^(-n)=10(n+1)ell_n<=10(n+1)a.
The relation a<2^(-(n-1))/n implies n<=C log(e/a), proving PAS4.1.
In particular, for each delta<1 there is C_delta such that the upper
bound in PAS2.1 holds for rho_* with that delta.

Apply PAS2.2--3 with any delta satisfying beta/(N-1)<delta<1. Then

    E_(rho_*^N) A^(-beta/2)<infinity for every beta<N-1. (PAS4.2)

Consequently the single law rho_* tensor nu, with the bounded-velocity
law nu of PAS3, satisfies

    E Delta^(-beta/2)<infinity for every N>=3
                            and every 0<beta<N-2.      (PAS4.3)

This is the entire Gaussian-admissible exponent range in PAS1, even
though its spatial marginal is singular. The constants can depend on
N,beta as in a bare finite-moment assertion; no quantitative uniformity
as beta approaches N-2 is claimed.

This range is also exact for these bounded velocities. The product
density of nu is bounded below on the Euclidean unit ball in R^N.
For any nonconstant X, decompose V into the two-dimensional space
span(1,X-Xbar) and its (N-2)-dimensional orthogonal complement. Inside
the unit ball the integral of |Q_X V|^(-beta) diverges exactly when
beta>=N-2, by radial integration in the complement. Since A is finite
and positive almost surely, conditional Tonelli proves divergence of
E Delta^(-beta/2) at every beta>=N-2.

For comparison, the same exact finiteness/divergence range holds if
rho_* is replaced by uniform Lebesgue probability on [0,1]. The upper
spatial bound is then C a, yielding PAS4.2 for beta<N-1, and the same
velocity obstruction fixes the threshold N-2. Thus the complete table
of finite inverse phase-area moments, over all N and beta, cannot
distinguish this singular spatial law from a smooth spatial law.

## PAS5. Kinetic time scaling does not by itself repair the inference

For any 0<sigma<2 and t>0, push the law of (X,V) in PAS3 forward under

    (x,v) -> (t^(1+1/sigma)x, t^(1/sigma)v).

Its N-sample phase area satisfies exactly

    Delta_t=t^(2+4/sigma) Delta_1,
    E Delta_t^(-beta/2)
       =t^(-beta(1+2/sigma)) E Delta_1^(-beta/2).       (PAS5.1)

This is precisely the GPA temporal power. For every t the spatial law is
singular; integrating these marginals over, say, t in [1/2,1] gives a
singular projected spacetime measure by Tonelli, supported on the Borel
set {(t,t^(1+1/sigma)x):t in [1/2,1], x in supp(rho)}.

These marginal laws are not asserted to arise from an actual kinetic
process. They demonstrate why the temporal exponent in a terminal
moment estimate, even at every positive time, is not a missing dynamic
selection argument.

## PAS6. Exact research consequence and reopening criterion

The global phase-area barrier remains a valid and useful actual-process
result. Its fixed-population inverse-area moment family, even with bounded
velocities and exact kinetic time powers, does not by itself imply spatial
absolute continuity or projected occupation uniform integrability. A
proof using GPA must exploit information absent from PAS: the actual
transport/collision evolution, a quantitatively paid spatial selection
mechanism, a stronger conditional moment family, or a direct
solution-specific argument.

The obstruction is compatible with the repository's existing warning
that finite positive Riesz energy permits singular continuous measures.
Its additional content is the exact N,beta threshold for the new
all-order GPA family, a compact-velocity model satisfying every
moment in the GPA population-growth regime, and the stronger
null-supported example PAS4 with the complete Gaussian-admissible
moment range for every N.

Sources inspected: exact target in launch_message.txt;
global_phase_area_barrier_20261025b.md (all sections);
many_copy_phase_area_20261025b.md (all sections);
deterministic_mesh_rank_groups_20261025b.md (all sections);
multiscale_spatial_energy_20261025.md (all sections). The proof of the
static example above is self-contained and uses no external theorem.
