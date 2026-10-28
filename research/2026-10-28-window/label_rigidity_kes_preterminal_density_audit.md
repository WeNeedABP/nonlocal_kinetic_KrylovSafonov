# Independent reconstruction of the KES preterminal densities

Date: 2026-10-28. Reviewer: `/root/entropy_approximation`.
Candidate: `label_rigidity_kes_preterminal_density.md`, Git blob
`bac3f28fb2bf60e03106447e04b040a702f38573`.
Verdict: **NO_GAP_FOUND** in KPD1--KPD5.

I read the complete candidate and TFS1--TFS4, with its independent support
audit. KES is my own construction and has its separate independent audit;
this review reconstructs the NEW density integration and positivity argument.
It does not claim a new independent reconstruction of every inherited
nonkinetic shell lemma.

The actual sampling order in KES is (r,Y), then an independent initial
velocity v with density g, then the integer shift N chosen from the
probabilities P h(r+nP-Tv). Therefore conditioning on the full unshifted
Y path does retain precisely the displayed v density and finite integer
weights. No adaptive residual motion is being declared independent here:
this is an explicit initial product construction.

The deterministic integration-by-parts identity gives
X_t=A_t+NP-(T-t)v. The initial integer translation does not change the
increment integral defining A_t. For each t<T the coefficient of v is
nonzero, so Tonelli followed by the affine change of variables yields
exactly (KPD2.2). This proves a density before any support argument is
used. At t=0 the formula reduces to h by the periodization identity.

A nonzero summand requires r+nP in supp(h)+T supp(g), giving the stated
uniform bound on the number of integers. Since r is itself in a bounded
period, all possible integers belong to one fixed finite set. This remains
true for the derivatives of the compactly supported smooth functions h,g.
Consequently the density and every spatial derivative have a deterministic
bound on each interval [0,T-epsilon], uniformly in the Y path. The process
A is continuous by cancellation of its velocity jumps. Bounded convergence
therefore proves joint continuity, including at t=0, and smoothness in x.
The nonintegrable upper bound C/(T-t) does not obstruct absolute continuity
of the occupation: the exact density already has unit spatial mass at each
t<T, and the single endpoint has zero physical-time measure.

For positivity, the unshifted pair (A,V^0) is itself an ACTUAL kinetic lift
with the same stable lower and upper bounds, initial state (r,0), and no
continuous velocity martingale. The TFS tagged support theorem applies
with initial event {r in R}. A rectangle R x I where g(v)h(r+n_0P-Tv)
is uniformly positive exists by continuity and periodization. On the
positive-probability event

    r in R,    A_t in x-n_0P+(T-t)I,

the n_0 summand is strictly positive. Thus the explicitly derived density
is positive at every x and every 0<t<T. This uses actual phase full support
to show positivity of an already established density; it is not the invalid
inference from topological full support directly to absolute continuity.
Joint continuity then supplies compact preterminal lower bounds.

Hence these particular KES laws have equivalent-to-Lebesgue spatial laws
at every preterminal time and overlapping spacetime occupation on every
compact interior box, despite their singular terminal laws. The conclusion
cannot be imported into an arbitrary LSP law: its future focal process
need not factor from an independently sampled initial velocity as this
explicit construction does. No general reset-entropy bound or original
Holder conclusion follows from this special density formula.
