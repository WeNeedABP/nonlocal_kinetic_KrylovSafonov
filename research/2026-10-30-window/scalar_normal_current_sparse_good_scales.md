# Sparse good scales in the dense-grid normal-current countermodel

Date: 2026-10-30. Author: /root/scalar_defect.
Status: auxiliary geometric calculation; independent audit requested.
The sparse-scale question and the single-cylinder Diophantine proof
were developed jointly with /root. This note is separate from NHC,
NGO and NDO, whose frozen statements remain unchanged.

Input: current_normal_currents_no_lusin_holder_countermodel.md,
7427327a8e386a33328ecb2d633ce537feba06f2 (NHC), with 0<theta<1/2,

    R_n=R_(n-1) M_n^(-1/theta),
    Delta_n=(R_(n-1)-R_n)/(M_n-1),
    M_n>=max(32,2^n,R_(n-1)^(-n^2)).

The inverse graph at time t is P_t(a,v)=a+tv. NDO proves that, for
every target sigma<1 after choosing theta suitably, no positive piece
has a concave modulus with divergent integral int dr/omega^(1+sigma).
That does not refute a graph-exclusion criterion requiring a good
critical oscillation estimate only along some sequence of radii.

## SGS1. Statement

For almost every t in [1,2], the NHC initial set K has a finite cover
by compact cylinder pieces on each of which P_t is injective. On each
such piece E there are deterministic radii r_n decreasing to zero such
that its inverse velocity b_E satisfies

    sup{|b_E(x)-b_E(y)|: x,y in P_t(E), |x-y|<=r_n}
        <=R_n=o(r_n^gamma)                         (SGS1.1)

for every fixed 0<gamma<=1. In particular, this holds for the critical
gamma=1/(1+sigma), for every sigma>0. The radii and the initial level
can depend on t. The assertion is stronger than existence of one
positive-mass piece, and is not a uniform-in-time estimate.

Thus NHC has extremely bad oscillation at other radii while admitting
sparse scales with even a vanishing Lipschitz constant. Its failure of
every Holder restriction and, in the NDO range, every concave Osgood
restriction is consistent with (SGS1.1).

## SGS2. Projected separation inside one parent

Choose epsilon>0 with 2+epsilon<1/theta. For almost every t, the
elementary Borel--Cantelli argument in NDO2 gives c_t>0 with

    dist(qt,Z)>=c_t |q|^(-1-epsilon),  q in Z\{0}.

For two distinct child grid centers in one level-(n-1) parent, their
projected difference is Delta_n(k_a+t k_v), where the two indices
have absolute value at most M_n. If k_v is nonzero, its absolute
value is at least

    c_t Delta_n M_n^(-1-epsilon)
       >=c'_t R_(n-1) M_n^(-2-epsilon).

If k_v=0, the nonzero integer k_a gives a larger bound, after reducing
c'_t if necessary. The projected diameter of each entire level-n
child is at most 3R_n. Since

    R_n/[R_(n-1) M_n^(-2-epsilon)]
         =M_n^(2+epsilon-1/theta) ->0,

there is N(t) such that, for all n>=N(t), any two different level-n
children of one parent have projected compact sets separated by at
least

    g_n=c''_t R_(n-1) M_n^(-2-epsilon)>0.          (SGS2.1)

The constant c''_t is fixed once and for all at this time. These gaps
strictly decrease, because

    g_(n+1)/g_n
       =M_n^(2+epsilon-1/theta) M_(n+1)^(-2-epsilon)<1.

## SGS3. First differing child and the good radii

Fix any level-(N(t)-1) parent square Q, and let E=K cap Q. If two
points in E first belong to different children at level j>=N(t),
their projected distance is at least g_j. Therefore P_t is injective
on E: distinct points have some finite first differing level.

Set r_n=g_n/2 for n>=N(t). If two points of E have projected distance
at most r_n, their first differing level cannot be any j<=n, since
g_j>=g_n>r_n. They lie in the same level-n child. Their velocity
coordinates consequently differ by at most R_n, proving the first
inequality in (SGS1.1).

For fixed 0<gamma<=1,

    R_n/r_n^gamma
      =C_t R_(n-1)^(1-gamma)
                  M_n^(-1/theta+(2+epsilon)gamma) ->0.

The exponent of M_n is strictly negative even at gamma=1. This proves
the asserted small-o estimate. There are only finitely many level-
(N(t)-1) parents, and each has positive initial-law mass, so the
finite cylinder cover has the stated properties. The inverse on each
compact projected piece is continuous, since it is a continuous
injection of a compact set into a Hausdorff space.

## SGS4. What this changes and what it does not

The existing countermodels cannot be used to dismiss a sparse-scale
critical graph gate. A concave modulus must fill every interval between
the forced bad scales, whereas the sparse condition may choose the
separation gaps in (SGS2.1). This distinction is quantitative and is
verified directly here; it does not follow just from Lusin continuity.

The construction still has zero jump kernel and lacks full stable
production or a positive diffuse receiving source. No general theorem
that an arbitrary PSH singular graph admits such a sparse cover is
proved. The unresolved task is precisely to obtain a suitable sparse
critical piece or another source-trace condition from the actual
stable law, rather than from this particular free Cantor geometry.
