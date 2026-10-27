# Endpoint-conditioned stage enclosures for quantile-rank control

Date: 2026-10-26. Author: `/root/assignment_coupling`.
Status: exact upper-bound refinement of QRC3; no numerical sign claimed.
Source: `quantile_rank_coherence_control_20261026b.md`, frozen blob
`94ab255c0179425cde83bb8d95b3142ce1d83699`.

The current stage enclosure uses only its source cells and a single
rectangle for the entire time step. Both losses can be reduced without
changing the direction of the bound.

## QRE1. Exact reachable tube conditional on two endpoint cells

Write ell=1/A, u=1/a and B'=c-B with c in [ell,u]. Consider a log-rank
step of length Delta, starting in cell I and ending in cell I'. At
elapsed time s, every such path belongs to

    F_s(I) = e^(-s)I + (1-e^(-s))[ell,u],
    G_s(I') = e^(Delta-s)I' -(e^(Delta-s)-1)[ell,u],
    T_s = F_s(I) intersect G_s(I') intersect [ell,u].       (QRE1.1)

The first condition is forward reachability. The second is obtained by
solving the terminal variation-of-constants identity backward; interval
subtraction reverses the endpoints of [ell,u]. Conversely, any point
in T_s is reachable from some point of I and can reach some point of I'
by controls constant on the two subintervals. Thus T_s is the exact
set of possible intermediate states under these endpoint-cell
conditions. This pointwise assertion does not mean that arbitrary
independent selections from T_s form one admissible path.

Forward reachable sets expand with s and backward reachable sets
shrink with s. Consequently, on a subinterval [s_0,s_1] of the step,
every path is contained in the single computable interval

    K_[s0,s1] = F_(s1)(I) intersect G_(s0)(I')
                                  intersect [ell,u].       (QRE1.2)

This interval contains the union of the true T_s on that subinterval.
It is never wider than the original whole-step forward interval
F_Delta(I). An empty interval excludes the endpoint-cell pair.

## QRE2. Edge-dependent signed stage costs

For each allowed source/destination cell pair in each of the two
coordinates, partition the step into small subintervals. On each one,
map its K interval through B -> B^(-1/sigma) and combine it with the
exact endpoint radial range. This gives a coordinate-mark interval
[x_k^-,x_k^+] with midpoint xi_k and halfwidth e_k. Apply QRC3.2 to
these narrower intervals, using the subinterval's exact dq mass and
its maximal radius. Summing the resulting upper bounds gives

    U_(n,i,j,i',j') >= integral_stage C dq

for every actual trajectory connecting those source and destination
cells. The valid dynamic-program recursion becomes

    V_(n,i,j) = max_(i',j' allowed)
                   [U_(n,i,j,i',j')+V_(n+1,i',j')].          (QRE2.1)

This conditions the present cost on the same destination cell used
for the future value. It avoids separately maximizing incompatible
stage and continuation choices. The cost can additionally be capped
by the old source-only stage upper bound: the minimum of two upper
bounds remains an upper bound. This cap guarantees that the new
recursion is no worse than QRC3, irrespective of enclosure choices.

Subdividing only the stage quadrature need not enlarge the state graph
or relax the state again at the extra subinterval boundaries. This is
a practical way to remove radial-variation slack while retaining the
same ODE coherence. It requires certified interval arithmetic for all
endpoints, profile evaluations, and sums before numerical output can
be called a certificate. It does not by itself remove fixed state-cell
relaxation error or prove a favorable sign.

Proof: every actual path visits an allowed edge, belongs to QRE1.2 on
each subinterval, and has its signed cost bounded by the corresponding
upper enclosure. Add these costs, apply the inductive future bound in
the actual destination cell, and maximize over allowed edges. No
replacement of an upper bound by a center sample is used.
