# Physical-clock comparison: growing reset budgets and sharp interfaces

Date: 2026-10-26. Author: `/root/clock_variance`.
Status: auxiliary derivations; author checked, separate audit requested.
The full target in `launch_message.txt` remains unresolved.

## GRC1. The finite-count theorem permits a growing deterministic cap

Use the actual compatible marked jump laws of SRE and BCE, with every
original residual jump retained. For each parameter l>0, let P be a pair
of original stopped kinetic laws on the same physical clock. Let Q_l add
finitely many nonoverlapping predictable reset stages k=1,...,N_l,
with at most one tagged reset in each stage. The stage kernel may depend
on the full observed pair history; assume its finite total rate is bounded
for each fixed l, and its ratio to the original kernel of the reset
coordinate obeys j_k/K_i<=M_k(l). These finite bounds need not be uniform
as l decreases. The stage flags and auxiliary mark rule are the same
predictable path functionals under P and Q_l. Stops are legitimate common
stops; a terminal tagged jump is included, and admitted receiving marks
must not be retrospectively discarded.

For each fixed l the compatible marked likelihood is exactly the one in
SRE1 and BCE. Its entropy bound is

    H(Q_l|P)<=H_l:=sum_(k=1)^(N_l) log(1+M_k(l)).       (GRC1.1)

Indeed the entropy rate is at most j_k log(1+M_k), and the expected
compensator of that stage's tags is at most one. Summing the finitely many
stages proves the bound. No step requires a uniform-in-l cap on N_l.

For coordinate i, let g_i=f or 1-f be the appropriate normalized gap,
0<=g_i<=1, with original initial gap<=epsilon and original drift bounded
in absolute value by eta, over a horizon<=T. Write

    delta=epsilon+eta T,
    d_delta=delta(1+log(1/delta)),
    b_l=min(1,(H_l+log2)/log(1/d_delta)),

assuming 0<d_delta<1. The original maximal-supermartingale bound applies
in the enlarged pair/mark filtration, because the original coordinate
still has its original generator there. Entropy transfer therefore gives

    E_(Q_l) sup_(r<=tau) g_i(r)<=b_l.                 (GRC1.2)

Let N_i(l) be a deterministic upper bound on the number of tags which
change coordinate i. The exact stopped square identity gives

    E_(Q_l) integral Gamma_(K_i)(f_i) dr
       <=(1+N_i(l))b_l+2 eta T,                      (GRC1.3)

    E_(Q_l) integral Gamma_(K_i+j_i)(f_i) dr
       <=(1+2N_i(l))b_l+2 eta T.                    (GRC1.4)

The terminal square and each negative tagged square difference are bounded
by the same path supremum; each tagged squared increment is also bounded
by that supremum. This is the complete source of the count factors.
Controls on either coordinate enter the JOINT entropy H_l; only tags
changing coordinate i enter N_i(l). No independence under Q_l is needed.

## GRC2. Dyadic steering costs only a polylogarithmic budget

Suppose r_k=r_0 2^(-k), with r_0 fixed, and the number of scales m_l
obeys m_l<=C_0(1+log(1/l)). Assume a uniformly bounded number of sequential
stages at each scale and

    M_k(l)<=C_1(k+1)/r_k

for those stages. Add one final observation stage with M_fin<=C_2/l.
Then

    N_l<=C(1+log(1/l)),
    H_l<=C(1+log(1/l))^2.                            (GRC2.1)

For the second estimate use
log(1+C_1(k+1)2^k/r_0)<=C+k log2+log(k+1), sum over
k<=m_l, and add log(1+C_2/l). Constants here depend on the fixed
stage multiplicity, r_0, and C_j, not on l or delta.

Let L=log(1/delta). Since

    log(1/d_delta)=L-log(1+L)>=L/2

for all sufficiently large L, GRC1 yields

    b_l<=C(1+log(1/l))^2/L,
    E_i:=E_(Q_l) integral Gamma_(K_i)(f_i) dr
       <=C(1+log(1/l))^3/L+2 eta T.                 (GRC2.2)

In particular, for any fixed a in (0,1), choose l=L^(-a). Then

    b_l=O((log L)^2/L),
    E_i=O((log L)^3/L)+2 eta T,
    E_i/l -> 0.                                    (GRC2.3)

The last statement uses eta T<=delta=exp(-L), as part of the definition
of delta, so its source contribution divided by l also vanishes.

## GRC3. The final same-velocity comparison remains paid

Assume the final tagged stage changes only coordinate 0, chooses its
receiving velocity U with a fixed bounded probability density H on an
admitted bounded set, and has pre-tag hazard at most C/l. Stop at that
tag or the comparison endpoint. Assume H(u)<=C K_1(V_1,u) on the
pre-stop source/receiving range. These comparisons follow from the stable
lower bound when both ranges are fixed bounded sets inside the region
where the equation is used.

The actual marked compensator and GRC1.3 give

    E_(Q_l)[1_success |f(S,X_1,U)-f(S,X_1,V_1)|^2]
       <=(C/l) E_1.                                 (GRC3.1)

The first coordinate's incoming gap and the second coordinate's gap at
the final tag are each bounded in expectation by b_l. Consequently

    E_(Q_l)[1_success {f(S,X_1,U)-f(S,X_0,U)}]
       >=Q_l(success)-2b_l-C sqrt(E_1/l).            (GRC3.2)

Thus the dyadic budget GRC2.3 permits arbitrarily many (but finitely many
for each l) preliminary controls while preserving the positive label
separation supplied by a uniform success probability.

This corollary proves neither success geometry nor a spatial comparison.
The successful positions must still satisfy the required closeness, and
their SAME actual joint-clock record measures must still be compared.
Small displacement alone is not total-variation closeness. In dimensions
d>1, a scalar crossing does not identify the full positions. The proposed
multidimensional geometric construction is in
`adaptive_geometric_steering_20261026.md`; its proof and audit are separate.

## Interface diagnostic from the same work block

`receiving_energy_transfer_diagnostic_20261026.md` gives exact elementary
obstructions and one sharp positive bound. Source energy at v controls
receiving value differences, but cannot control full receiving energy,
even for the constant kernel. For arbitrary source-dependent elliptic
kernels, energy above an increment cutoff satisfies the sharp estimate

    integral H(u) Gamma_K^(|w|>=epsilon)(f)(u) du
       <=C epsilon^(-sigma) Gamma_K(f)(v).

This integrates on the SAME actual clock-position occupation law.
The omitted increments cannot be filled in from snapshot data; a
fixed-contrast scalar kernel can even make a smooth signed receiving
average of L_K f diverge while source energy and the supremum norm
vanish. These are scoped method-interface statements, not target
counterexamples or temporal persistence results.
