# Deterministic-mesh rank selection: conditional budgets and the persistence loss

Date: 2026-10-25. Author: `/root/rank_spread/audit_fractional_rank`.
Status: author-checked auxiliary derivation and diagnostic, not independently
reviewed. No original-target conclusion is asserted.

This note answers the proposed strategy: select nearby labels at a mesh
time, wait for MFS smoothing, apply FRS to those frozen labels, and then
reselect. The conditional smoothing step is valid. Summing its endpoint
charges has an exact critical scale cost; bypassing that cost requires
control of how current local packets relate to older selected labels.

## DMS1. Conditional smoothing after an adapted selection

Let M actual particles have the full globally stable, increment-even,
single-block-jump characteristics assumed in FRS. They may in particular
be independent copies of one kinetic law. Fix the structural group size
N required by MFS and beta in (0,1). At a deterministic time a, choose
any N-label set I measurable with respect to the complete past F_a.
Freeze I after that time. Write R_I, Q_I, and F_{I,epsilon} for the
spread, mollified crossing integrand, and storage of FRS for these labels:

    Q_I(t)=sum_{i<j in I} eta_delta(X_i-X_j)
                         (V_i-V_j)^2/R_I^(beta+1)       (d=1).

The same conditional statements hold for the projected FRS integrand
in every dimension. Conditional Dynkin and conditional Jensen in the MFS
proof give, for every h>0,

    E[R_I(a+h)^(-beta) | F_a] <= C h^(-beta/sigma).       (DMS1.1)

In particular this is not a claim about the freshly selected spread at
time a. Every choice of I is fixed under the conditioning, and the
pointwise generator constants are uniform in the entire initial state.
Outside-label jumps leave the selected coordinates unchanged; dependence
of their later kernels on outside particles is allowed by MFS. No Markov
or post-selection independence assertion is needed.

Applying the FRS storage inequality after this delay gives

    E[ integral_{a+h}^{a+2h} (Q_I+R_I^(-beta-sigma))dt
         | F_a ] <= C h^(-beta/sigma).                 (DMS1.2)

The structural positive coefficient of the inverse-spread term is absorbed
in C. A common bounded stopping after a+h is also allowed. Conditional
inequalities follow either directly from the bounded-epsilon martingale
formulas, or by applying them under each conditional law and then taking
the monotone epsilon limit. This is positive elapsed time smoothing after
selection, not an inverse-moment estimate at a selected starting time.

## DMS2. Exact empirical normalization and restart accounting

For clarity let M=GN. Set t_k=kh. At time t_k, partition the labels into
G groups I_{k,g} of N consecutive spatial ranks, with a measurable tie
rule. Other F_{t_k}-measurable partitions work equally well. Keep this
partition fixed while charging the following delayed slab

    J_k=[t_{k+1},t_{k+2}].

These observation slabs are consecutive. Define the per-particle normalized
crossing rate on J_k by

    Qcal_k=(1/M)sum_{g=1}^G Q_{I_{k,g}}.

Summing DMS1.2 for k=0,...,K-1 gives

    E sum_k integral_{J_k}
       (1/M)sum_g [Q_{I_{k,g}}+R_{I_{k,g}}^(-beta-sigma)]dt
       <= C (G/M)K h^(-beta/sigma)
       = (C/N)K h^(-beta/sigma).                     (DMS2.1)

Thus the factor M cancels. If h=r^sigma and Kh is comparable to T,
the bound is C_N T r^(-sigma-beta), not C_N T r^(-beta).
Independence of the M original copies does not improve this accounting:
the conditional per-group bound already permits their selection by rank.
The normalization is the natural empirical-mass normalization, since for
iid copies the expected value of (1/M)sum_i integral 1_E(t,X_i)dt equals
the one-particle occupation of E exactly. If N does not divide M, the
omitted remainder contributes at most NT/M to normalized occupation.

There is also an exact signed form of the reset cost. At fixed epsilon put

    Fcal_k(t)=(1/M)sum_g F_{I_{k,g},epsilon}(t).

Sum the stopped storage inequalities over the delayed slabs. Their right
endpoints satisfy the algebraic identity

    sum_{k=0}^{K-1}[E Fcal_k(t_{k+1})-E Fcal_k(t_{k+2})]
      = E Fcal_0(t_1)-E Fcal_{K-1}(t_{K+1})
        +sum_{k=1}^{K-1}
          E[Fcal_k(t_{k+1})-Fcal_{k-1}(t_{k+1})].      (DMS2.2)

The final sum is the delayed replacement defect. MFS bounds the new
nonnegative endpoint by C_N h^(-beta/sigma); discarding the previous
storage reproduces DMS2.1. There is no favorable sign or sublinear-in-K
bound for the signed replacement sum in MFS/FRS. Delaying the selection
therefore makes each replacement integrable, but does not make the total
replacement cost telescope. This is the mesh version of the unresolved
rank rearrangement issue in NRF.

## DMS3. A rigorous spatial-coherence consequence and its exact scale

Work in d=1. Choose eta_ell(z)=ell^(-1)eta(z/ell), where eta is a smooth
even probability density bounded below by c_eta>0 on [-1,1]. Let

    B_I(ell,t)={max_{i in I}X_i(t)-min_{i in I}X_i(t)<=ell}.

On B_I all pair kernels are at least c_eta/ell. The exact identity
sum_{i<j}(V_i-V_j)^2=N R_I^2 gives

    Q_I >= (c_eta N/ell) R_I^(1-beta) on B_I.          (DMS3.1)

Put p=(beta+sigma)/(1+sigma), so 0<p<1. Splitting at
R_I=ell^(1/(1+sigma)) proves the pointwise inequality

    1_{B_I(ell,t)}
       <= C_N ell^p [Q_I+R_I^(-beta-sigma)].         (DMS3.2)

Indeed, below that threshold the inverse-spread term is at least ell^(-p).
Above it, DMS3.1 is at least c_eta N ell^(-p), using beta<1. R_I=0
causes no time-integral issue by MFS. This is a genuine consequence of
retaining both favorable terms in FRS.

The normalized mass of coherent frozen packets is

    b_k(t)=(N/M)sum_g 1_{B_{I_{k,g}}(ell,t)} in [0,1].

Combining DMS3.2 and DMS2.1 yields

    E sum_k integral_{J_k} b_k(t)dt
       <= C_N K h^(-beta/sigma) ell^p
       = C_N(Kh) [ell/h^(1+1/sigma)]^p.             (DMS3.3)

At the proposed kinetic scales h=r^sigma and ell=r^(1+sigma), the
right side is merely C_N Kh, of order T. The exponent beta cancels
from the scale comparison; taking beta closer to one does not create
a vanishing bound. This is no better in scale than b_k<=1.

Conversely, retaining a delay h much longer than ell^(sigma/(1+sigma))
does give a small factor in DMS3.3 for these old labelled packets. What
is then missing is a lower bound comparing current nearby-rank packets,
or occupation in an arbitrary receiving set, with these old packets.
DMS3.3 is a coherence estimate for frozen labels, not that comparison.
It therefore identifies the persistence-versus-restart tradeoff precisely,
rather than proving that every possible mesh refinement must fail.

## DMS4. Two elementary persistence diagnostics

Spatial rank proximity alone does not keep a selected group local until
its smoothing age. For a concrete full-kernel example take constant stable
kernels, N particles initially in an interval of length ell/100, and give
one label velocity -1 and another +1. Set h=r^sigma and ell=r^(1+sigma).
The upper-noise maximal estimate used in CRC implies

    P(max_{i in I} sup_{0<=t<=h}|V_i(t)-V_i(0)|>1/4)
       <= C_N Lambda h.

On the complementary event those two labels are separated at time h by
at least (3/2)h-ell/100, which exceeds ell for sufficiently small r.
Thus an initially local rank packet can cease to be ell-local with
probability tending to one. This is an admissible initial configuration,
not a counterexample to regularization of any law.

Adding an initial coldness condition does not by itself preserve rank
membership. For example, place N slow labels in [0,ell/100] and N labels
with velocity -1 in [ell,101ell/100]. Initially the slow labels are the
leftmost rank block. On the event that all 2N velocity increments remain
below 1/8 up to h, the fast labels are all to its left by time h when
ell/h=r is small. The initial block has therefore been wholly replaced
in the first N ranks, with probability at least 1-C_N Lambda h. Bounds
on internal motion of the old cold group do not exclude this infiltration.

CRC gives useful persistence of velocity ordering for fixed labels over
a kinetic interval. Its qualification that outside labels can enter the
intervening region remains exactly relevant. Neither CRC nor a bound on
old-group coherence controls the rank packets currently sampling an
arbitrary measurable spacetime receiving set.

## DMS5. Conclusion and provenance

The valid new interface is DMS1.1--2: adaptive selection at a deterministic
time followed by a positive delay admits uniform conditional MFS/FRS
bounds. The valid normalized spatial consequence is DMS3.3. Fresh
selection every kinetic interval pays one inverse-spread endpoint per
interval and gives no small-scale occupation gain at that same kinetic
spatial scale. A route onward must bound the signed reset defect in
DMS2.2, reduce the number of effective restarts, or prove a quantitative
comparison from current local occupation to sufficiently old frozen
labels. None of these assertions follows from the current estimates.

Sources read in full for this derivation: FRS blob
`4ea84e2b4571091243a96f57be09ade400ccac24`; NRF
`nearest_neighbor_rank_flux_20261025.md`, blob
`df662540616b5f5cc9116dae564df04f44c30925`; CRC
`cold_rank_crossing_expansion_20261025.md`, blob
`e912ed246955f254af977ab36649a0494f7029a5`. MFS and the exact target in
checkpoint.md were read in the preceding FRS audit. This note is a new
derivation by that reviewer, not an independent audit of its own claims.
