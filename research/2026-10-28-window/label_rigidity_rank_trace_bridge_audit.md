# Independent audit of the intrinsic CDF-rank trace bridge

Date: 2026-10-28. Auditor: `/root/mixed_current`.
Source: `label_rigidity_rank_trace_bridge.md`, blob
`fe7c3353ff0e29d41a612aa72d75c77709972f00`.
Verdict: **NO_GAP_FOUND under the explicit trace premise RTB1.1.**

The source was read in full after the CBL audit. The following steps were
reconstructed independently.

1. Weak continuity of the spatial laws follows from continuous X paths.
   Absence of atoms at the limiting deterministic time lets moving CDF
   thresholds pass by dominated convergence, so F(t,x) is jointly
   continuous. Full support makes each spatial CDF strictly increasing.
   Thus the actual rank is a continuous path and has uniform marginal
   distribution at every deterministic time.

2. The local expected-variation premise makes
   E[M'_t delta_(M_t)]dt a locally finite signed rank current. A set of
   zero dt dm measure has zero rank occupation, hence also zero current
   measure: multiplying its zero indicator by the finite derivative
   does not change that fact. This justifies absolute continuity of the
   current and its conditional-density interpretation.

3. For a compactly supported smooth psi in rank, its bounded primitive
   Phi has derivative supported in the same compact set. The AC path
   chain rule is therefore integrable by the LOCAL premise. Uniform
   rank marginals make E Phi(M_t) constant, giving integral psi J=0.
   A countable test family forces J=0 almost everywhere. This argument
   proves zero current directly; it does not merely produce an unknown
   constant-in-rank current or require a boundary flux at ranks 0,1.

4. The inverse CDF is jointly Borel, and the exact spatial tag is thus
   a binary Borel function theta(t,m) of current rank. Its current is
   theta J=0. The same integrable chain rule, now multiplied by the
   immutable initial tag, freezes the tagged rank measures. Functions
   with compact rank derivative determine these finite measures (one
   may in particular take compactly supported test functions).

5. Tagged spatial full support at one good time makes both fixed rank
   colors have positive Lebesgue mass on every rank interval. A locally
   AC nonconstant rank path would map its bad-time null set to a null
   set while covering an interval, making its own color occupy almost
   all that interval. This contradicts the opposite-color mass, exactly
   as in the separately audited CBL argument.

6. Constant rank and deterministic quantiles make the entire future X
   path measurable at any fixed earlier time. Right derivatives recover
   the cadlag V. Martingality then forces constant V, contradicting the
   strictly positive stable quadratic rate when that actual law is used.

The proof does not infer RTB1.1 from fractional Sobolev regularity or
finite crossing count. Those remain strictly weaker: the PCT singular-BV
rank example violates the needed Lusin-N property despite such bounds.
The absence of ordinary spatial densities in the statement is legitimate;
the unpaid assumption is the actual AC rank trace and its locally
integrable expected variation, precisely as the source states.
