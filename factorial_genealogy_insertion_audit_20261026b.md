# Independent audit of ordered genealogy and inserted-reset survival

Date: 2026-10-26. Reviewer: `/root/entropy_flux`.
Frozen source: `factorial_virtual_genealogy_color_budget_20261026b.md`,
blob `e7ac55a09674d58da7937fde3d382fe1270369c1`.
Outcome: NO_GAP_FOUND in FVG1--5, with particular reconstruction of
FVG4's Markov/Palm correspondence and uniform insertion survival.

This review follows the reviewer's earlier PMB audit. The reviewer did
not derive FVG's factorial argument or insertion-survival criterion.
The fixed Markov/hereditary stopping premise and full original uniform
channel premise are retained; no new rough-process construction is
inferred from the formulas.

Expanding n virtual generations gives an ordered time simplex with an
original killed propagator between every pair of H insertions. The sum
over n ordered REAL original uniform tags has exactly the same
propagators by the marked compensator and Markov property, and carries
q^n rather than gamma^n. This proves both the born mass and marked last-
birth-state identities. Inherited flags and the absolute final clock
must remain part of the state; the source correctly requires this.

The product increment of F binom(N,n) at a tag is
F_post binom(N_-,n-1) in addition to binom(N_-,n)dF. This includes a tag
which causes exit. The n-th-tag localization and domination by a fixed
polynomial of the candidate Poisson count justify expectations. The
factorial source integral uses min(r,T_b)^n and equals

    (e q^n/n!)[T_b^(n+1)/(n+1)+(T-T_b)T_b^n],

giving precisely A_n=T-nT_b/(n+1). Counting only before T_b does not
terminate the later source contribution, and FVG retains that term.

For the tail split, shifting the Poisson summation index by n gives
E[binom(P_mu,n)1_(P_mu>n+j-1)]=(mu^n/n!)P(P_mu>=j).
Division by the stated born-mass lower bound yields (j)_n/mu^n exactly.
The fixed-mu Poisson quantile satisfies j~L/log L, so for
n~aL/log L the logarithm of that factor is aL+o(L). The normalized
source term is bounded by eT<=delta for the probability normalization.
The stated exponent consequently follows whenever p_n>=exp(-o(L)).

For FVG4, the real rate-q reset clock is an independent Poisson driver
in the compatible original construction. Mecke insertion of n points
into this driver leaves the other points and all other original noise
in place. Conditional on the inserted times, the actual original
generator operates between them, including its ordinary q channel.
The inserted times are the order statistics of independent uniforms
on [0,T_b], and their H marks are independent. The simplex normalization
is T_b^n/n!, producing the displayed coefficient (gamma T_b)^n/n!.

The last-birth event is rho>=S_n. An insertion causing exit at S_n is
counted, while an earlier exiting insertion kills the lineage before
its n-th birth. Final survival is the different event rho>T. Integrating
that survival indicator over r in [T_b,T] gives the separate occupation
formula. Thus no future-survival normalization is hidden in a born
mass or a birth-color expectation.

The uniform survival estimate is valid under its explicit interior-box
geometry. After conditioning on the independent inserted times and
marks, each segment starts either at an admitted initial velocity or
at an H velocity with fixed margin. Up to the first failure, the FULL
original even kernel acts between resets. The standard large/small-jump
maximal estimate costs at most C a^(-sigma) times that segment's length.
The conditional segment lengths sum to T, so the union bound costs
C T a^(-sigma), regardless of n or the spacing of the insertions.
On this good event velocity remains in B_R and displacement is at most
RT<b, excluding spatial exit. Decreasing the margin by a fixed factor
handles any endpoint equality convention.

Conditioning on inserted marks is harmless here because the H marks
are independent and prescribed. This argument should not be transferred
without modification to marks chosen by looking at future original
noise. The source uses no such marks.

Finally, retaining T_b<T gives a fixed receiving interval after the
last permitted insertion. For a moving boundary tube or an additional
external stop, FVG4 does not claim its interior-box survival lower bound;
those require a separate estimate. Pure deletion cutoffs also do not
contain full qH, and the file correctly declines to reuse PMB's single-
generation missing-diagonal error uniformly over growing n.

The conclusions are quantitative normalized color and energy budgets
for many renewals with positive surviving mass. Neither their positive
mass nor their original martingale variance is a projected-overlap
lower bound. This final limitation is correctly retained.
