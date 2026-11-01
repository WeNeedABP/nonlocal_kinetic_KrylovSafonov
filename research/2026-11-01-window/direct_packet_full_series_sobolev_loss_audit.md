# Independent audit: compatible full-series Sobolev exponent loss

Date: 2026-11-01. Auditor: `/root/direct_route/audit_ock`.
Candidate: `direct_packet_full_series_sobolev_loss.md`, Git blob
`639c8f29d864ff83249e933ca01d156bc011929e`, verified directly from the
local source bytes.

## Verdict and scope

**PASS. No material gap found in FSL1--FSL5.** The same coefficient at
each N realizes all the selected subsets and all interaction orders
used in the binomial sum. Its actual characteristic has the positive
Neumann expansion claimed in the source. The lower bound proves failure
of a uniform full-solution H^beta estimate above delta_eff/2; it does
not prove failure of L2, singular occupation, or a counterexample to
the original kinetic Holder problem.

This audit independently reconstructed SPS's construction and recorded
its time/mark/domain details in `direct_second_packet_sharpness_audit.md`.
The present check addresses the additional simultaneous-order summation,
which requires stronger uniformity than a statement for separately fixed r.

## 1. The actual positive series uses one generator

Changing every SPS cosine amplitude to -epsilon keeps the kernel real,
increment-even, and between a0-epsilon and a0+epsilon. Its per-mark
Fourier variation is still epsilon. At fixed N there are finitely many
mark bands bounded away from zero, so the same actual-law interlacing
construction applies. In the Fourier equation its perturbation operator
is exactly T_N=-A_N, where A_N has nonnegative integration weights.

The initial point mass has characteristic identically one. Therefore F0
is a positive exponential, and ||A_N||<=epsilon/a0=q<1 gives the uniformly
convergent actual-law identity

    f_N=sum_(r>=0) A_N^r F0.

Every summand is nonnegative at every real frequency. Keeping one chosen
word is therefore a valid lower bound for the full f_N. There is no
replacement by an artificial majorant and no cancellation issue.

## 2. Constants are uniform over ALL subsets at a fixed N

For levels A_j=A_min 4^j, use each selected level once and in decreasing
order. At the flight whose next write is -A_j, the remaining sum S_j
satisfies

    A_j<=S_j<=(4/3)A_j.

The accumulated Fourier error from xi-N is controlled by the TOTAL
duration of all the inner flights. Their simultaneous upper bound is

    sum_j 2 A_j^(-sigma)
       <=2 A_min^(-sigma)/(1-4^(-sigma))<=delta/2,

independent of the subset size and of J_N. This ensures both positive
buffered earlier times and a uniformly small total velocity-frequency
error. It is not an estimate that grows linearly with the word length.

Each inner duration interval has length A_j^(-sigma), while its mark
band has stable mass c A_j^sigma. Their product is constant. Its incoming
mark phase stays in a fixed compact interval away from 2pi Z, and its
stable damping exponent is bounded uniformly, because

    A_j^(-sigma) S_j^sigma<=(4/3)^sigma.

The outer cell has length H=N^(-sigma/p), with outer mark mass c N^(sigma/p),
again a constant product. After all selected writes the remaining Fourier
frequencies are uniformly bounded, so the SINGLE final free payoff has
a lower bound c0>0 independent of the number of inner writes. The selected
Fourier atom at each interaction has mass epsilon/2. This proves

    f_N>=c0(c1 epsilon)^(|E|+1)

with structural c0,c1 independent of N and E, exactly the required
simultaneous subset statement. Reducing c1 to at most 1/(2a0), if needed,
ensures c1 epsilon<1/2 without invalidating any lower bound.

## 3. Empty subset and bin disjointness

The empty subset is the one-interaction word, not the zero-interaction
free term. Its bin is centered at t_k. On that bin the outer writing
branch leaves xi-N and the shifted velocity frequency uniformly small,
so its remaining free payoff is bounded below. It supplies the k=0 term
of the binomial sum.

Every subset sum uses base-four digits zero or one. Different sums are
distinct and separated by at least A_min. Each bin has width 2eta/N,
with A_min>2eta, so they are disjoint even when their cardinalities
differ. The largest sum is at most (4/3)A_(J_N-1)<=N^(1/p)/15. Thus the
entire set of bins at t_k fits inside its O(H) neighborhood, whereas
different centers are separated by 4H. All bins lie in the original
buffered interval and there are c H^(-1) centers. The common frequency
interval has the same fixed positive width for every subset.

## 4. Summation and the exponent

Squaring the lower bound separately on the disjoint bins gives

    integral f_N^2
       >=C epsilon^2 H^(-1)N^(-1)
                       sum_(k=0)^(J_N) binomial(J_N,k)(c1 epsilon)^(2k)
       =C epsilon^2 N^(-1/p)(1+c1^2 epsilon^2)^(J_N).

No cross terms or signed sums are being estimated. Positivity of the
actual series was used only to prove each pointwise bin lower bound.
Maximality of the chosen level set gives
J_N=(log N)/(p log 4)+O_(A_min)(1). Therefore the exponent is exactly

    delta_eff=[1-log_4(1+c1^2 epsilon^2)]/p.

Since 0<c1 epsilon<1/2, this exponent is strictly positive and strictly
less than 1/p. Multiplication by the H^beta Fourier weight contributes
N^(2beta) on the tested interval. The lower bound diverges when
2beta>delta_eff, proving the asserted lack of a coefficient-uniform
H^beta occupation estimate. The interval
(delta_eff/2,1/(2p)) is nonempty.

The comparison with the fixed-order Sobolev range uses FOP at its stated
scope: constants may depend on each fixed r. It is precisely the missing
uniformity in r that the full-series lower example exposes.

## 5. What was not proved

The bound decays as N^(-delta_eff) before Sobolev weighting. Thus it is
not an L2 divergence argument. It leaves room for a smaller positive
contrast-dependent Sobolev exponent, remains compatible with the
bounded-copy occupation theorem, and does not give an actual singular
spatial law. No source, upstream proof, or shared status file was edited
for this audit.
