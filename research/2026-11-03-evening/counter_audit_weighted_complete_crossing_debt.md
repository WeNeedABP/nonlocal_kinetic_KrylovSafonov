# Independent audit of the original-velocity weighted crossing debt

Date: 2026-11-04. Auditor: /root/counterexample.
Status: NO_GAP_FOUND in the stated auxiliary scope.
Abbreviation: WCA.

## WCA1. Frozen statements and reconstructed dependencies

Audited source:

- comm_weighted_complete_crossing_debt.md (WCD),
  9c510d0b8d43dafac3c1d0989647a310a2057c11.

The source and the following exact premises were read in full:

- defect_controlled_curvature_uncapped_spatial_trace.md (UCT),
  1efa64a567829cba3b575c59c958dcdd58a5fbd6;
- ../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md (OLU),
  dff516979027fa63cb85d0d789f7e5fd17514f06;
- counter_all_cells_fixed_amplitude_debt.md (MCD),
  46da6108e81f64363a25ed307fab56c3e7a34a2a.

The original one-jump geometry in root_one_jump_spatial_domination.md
(OJD), 1ae2662f9af83a633d39a78b2e6177c4411e6ba3, was independently
reconstructed in counter_audit_one_jump_spatial_domination.md,
1035e8554aa9e1e9d00c2e4c042ab06c06bfdb8a. That receipt includes
its actual-event probability, velocity bound, measure interpretation,
and generic exponent sharpness.

## WCA2. Retaining the weight pays the entire crossing speed

Put q=1+sigma and a(v)=(1+|v|)^(-q). The measures

    mu_i^a(dt,dx)=dt E[1_{I=i}a(V_t)delta_(X_t)(dx)]

are finite nonnegative measures with time marginals bounded by dt.
They are not asserted to be laws of a reweighted conservative
process. This distinction is used correctly throughout WCD.

A uniform positive phase moment and positive tag masses give one
compact incoming event of each tag with mass at least p_*/2 at
EVERY deterministic restart time. The same event size and compact
radius work for every cell in a partition of the fixed horizon.

On OJD's successful event, L=C_0/h>=1 is fixed from the cell length,
the selected one-jump event has probability at least c h L^(-sigma),
and the final monotone position segment covers at least half the
chosen spatial set E. Its velocity satisfies |V|<=3L everywhere
on that segment. Its unweighted occupation is at least |E|/(6L).
Pointwise on the SAME segment,

    a(V)>=(1+3L)^(-q)>=4^(-q)L^(-q).

Consequently

    mu_i^a(H x E)>=c h L^(-sigma-1-q)|E|
                    =c' h^(3+2sigma)|E|.

Every factor has been paid on the original event, including the
large velocity cost. The event may depend on E; the physical law,
the deterministic weight, and the resulting finite measure do not.
The positive moment enters only the compact restart constants.

## WCA3. The all-cell exponent is 2+2sigma

For a continuous time section m(.,x), a cell failing to contain
both middle-band levels has one tag with deficit at least 1/4
throughout that cell. Its assigned spatial set is Borel by the
countable rational-time extrema. Tag assignments are disjoint
within each cell; different time cells are disjoint modulo
endpoints of zero mu_i^a mass. Therefore all assigned deficits
may be summed despite repeated selection of the same x in
different cells.

With p=3+2sigma, N equal cells of length h=|J|/N yield

    e^a >=c h^p sum_(j,i)|D_(j,i)|,
    sum_j |good_j|>=N|B|-C e^a N^p.

Each good cell supplies one ordered complete [1/4,3/4] crossing.
Pairs from different cells concatenate. Choosing N comparable to
(e^a)^(-1/(p-1)), with a sufficiently small fixed factor, proves

    integral_B C(m(.,x);J)dx
       >=c(e^a)^(-1/(2+2sigma))-C.

The crossing count is Borel on C(J): its integer superlevel sets
are closed, by compactness of ordered endpoint tuples and the
strict positive gap between the two value levels. The induced
C(J)-valued map is Borel because the sections are continuous and
the original field is jointly Borel. Infinite counts cause no
problem. Every crossing contributes at least 7/16 to TV^(1/16),
so the same lower bound holds for truncated variation. If e^a=0,
the unoptimized bound for every N gives infinite count.

This proof uses only the displayed finite-measure inequality and
time-endpoint nullity. It does not require those measures to be
unweighted process occupations.

## WCA4. Original-P fidelity and its explicit recording factor

For |y|<=1,

    1+|y-v|<=2(1+|v|),
    J(y-v)>=j_0 2^(-q)a(v).

For a binary tag i, absolute error is affine on [0,1]. Thus the
receiver integral dominates c a(v)|m_alpha(t,x)-i| for EVERY v.
No discarded source-velocity tail or moment optimization is needed.
Applying the actual capped estimate OLU1.2 gives

    E_P integral a(V_t)|m_alpha(t,X_t)-I|dt
         <=C(n+1)alpha+T P(N_T>=n).

The retained count is only a record and does not alter the process.
The inherited deterministic-intensity count tail is
(e q_J T/n)^n. For L=log(2/alpha), take
n=ceil(K L/log(e+L)). For sufficiently large L,
log(n/(e q_J T))>=one half log(e+L); choosing K>=4
and then enlarging fixed constants gives the tail <=C alpha^2.
Hence the stated factor

    mathcal L(alpha)=1+log(2/alpha)/log(e+log(2/alpha))

and the original-P weighted deficit C alpha mathcal L(alpha)
follow. Applying WCA3 gives the exponent 1/(2+2sigma) with this
recording factor. The previous velocity moment exponent is absent
from the power, but its compact-restart use is still explicit.

## WCA5. The uncapped specialization is genuinely on Q's own law

UCT6 pairs the even finite receiver kernel. Its three payments
are Q's source clipped deficit, Q's absolute RAW paired curvature,
and the source plus full receiver range overshoots. UCT7--8 pay
both overshoots by the deterministic two-anchor envelope and
Q's own positive moment. This proves UCT9 with cost C alpha on
that controlled population. No original-P likelihood is used.

The same deterministic receiver comparison from WCA4 therefore
gives Q's weighted deficit <=C alpha directly. Q has fixed even
stable bounds [lambda/2,Lambda+lambda/2], the same positive tags,
and its own uniform phase moment, so the weighted OJD restart is
legitimate on Q. The resulting deterministic common-field debt is

    integral_B C(m_alpha(.,x);J)dx,
    integral_B TV^(1/16)(m_alpha(.,x);J)dx
                           >=c alpha^(-1/(2+2sigma))-C.

This is not asserted as an improved original-P fidelity estimate.
It is a complexity bound on the SAME common field, established
by one verified law on which both requisite estimates hold.

## WCA6. Smooth weights, unclipping, and exact unresolved scope

A fixed smooth compactly supported nonnegative velocity weight
psi of integral one is bounded. The receiver lower density on its
support, together with ||psi||_infinity, proves the same comparison
with constants depending on psi. No change in exponent occurs.

The unclipped average differs by O(alpha) on every fixed compact
rectangle by the two-anchor range bound. An original [1/4,3/4]
crossing remains a [5/16,11/16] crossing once the uniform difference
is at most 1/16. Truncated variation transfers at threshold 1/32
by CTD's explicit threshold-perturbation inequality. No equality
of crossing counts after perturbation is used.

The audit found no gap in this quantitative auxiliary consequence.
It does not prove a corresponding upper bound on macroscopic
crossings, positive overlap of the actual spatial tags, or a
Lebesgue source-curvature estimate. It does not by itself resolve
the unrestricted kinetic Holder target.
