# Independent reconstruction of the actual coarsening-budget obstruction

Date: 2026-10-27. Reviewer: /root/viscosity_approximation.
Reviewed source: actual_coarsening_budget_obstruction_20261027a.md,
frozen blob 7e06af6778e5dd120d7e52abc45358c17900224f.

Verdict: NO_GAP_FOUND in ACB1--ACB5. The result is an auxiliary
source-zero obstruction to an automatic coarsening budget, not a
counterexample to the unrestricted kinetic Holder target.

## A. Scope and provenance

I read the complete candidate, FT1--FT2 in
finite_time_nonconcentration.md (1adc77b7c3f27f9bce7f4ffe81a709b7b60e4b2d),
and the relevant fixed-old-list interface in source_checks.md. The
candidate was proposed by the parent; I had authored SWC's earlier
analytic diagnostic. Thus the shared question was known, but I did
not author ACB's actual-PDE construction. This review reconstructs the
new use of the audited FT theorem; it is not a new independent audit
of every microscopic invariant-law dependency inside FT.

## B. Concentration, smooth gating, and fixed time

For each final N, FT's finite-test frequency recursion gives
the average-law second moment
integral (S_N-m)^2 <=9/N. Distinct integer frequencies give exactly
integral S_N^2 dHaar=1/(2N). The gate which is zero below m/4 and
one above m/2 therefore has Haar support O(1/N), while its expected
value under the averaged actual laws is 1-O(1/N).
Consequently g_N=1-gate has Haar mean 1-O(1/N) and averaged actual
expectation O(1/N).

Choosing one q_N in the prescribed compact interval and multiplying
the autonomous generator by q_N indeed produces its q_N-time
semigroup at physical time one. Strict interior ellipticity bounds
leave room for this scalar multiplication for every N. The first
frequency can be chosen above any fixed threshold, and subsequent
frequencies larger still, so all nonconstant shells can be placed
inside the independently fixed coarsening radius r.

The annular real initial density in ACB has total mass one and
projects EXACTLY to Haar modulo 2pi: each of its two intervals covers
one full period. There is no replacement by a stationary initial law.

## C. Exact lower baseline repair and classical equation

For each already fixed finite shell list, lowering only the additive
coefficient on |w|<epsilon_N removes a symmetric Levy process with
quadratic variation O(epsilon_N^(2-sigma)). Its semigroup tends strongly
to the original additive semigroup on continuous periodic functions.
The remaining finite shell operator is bounded on every fixed
periodic C^k space. Its convergent Duhamel series transfers the strong
convergence to the fixed full generator. Since N and its smooth g_N
are fixed first, choosing epsilon_N with expectation error at most
1/N is legitimate; no uniform microscopic radius is claimed.

The final kernel is lambda below epsilon_N, is smooth periodic in the
base velocity, and has a nonnegative finite adaptive remainder above
the lambda stable baseline. The shell representation relative to a_N
may have signed terms, but bounded perturbation theory on C^k does
not require those terms separately to be positive; positivity is a
property of the full admissible Markov generator.

Starting from smooth periodic g_N, the additive semigroup commutes
with derivatives and the finite shell perturbation is bounded on
each C^k. Picard iteration therefore gives all finite spatial jets
on the compact time interval. The additive generator maps C^{k+2}
to C^k, giving the generator-domain and time-differentiability
statement. Hence F_N(t)=P_{N,t+1}g_N is a bounded classical
source-zero solution, including its complete receiving velocities.

## D. Coarsened law, sign, and killing

The coarsened generator is additive. It preserves the Haar modulo
law of the common initial annular density, so
E_coarse g_N(V_1)=integral g_N dHaar=1-O(1/N), whereas
E_rho F_N(0,V_0)=O(1/N).

With R_N=(L_K-L_{K^r})F_N and physical backward time -s,
(-partial_t+L_{K^r})F_N=-R_N.
Dynkin therefore gives
E_coarse integral_0^1 R_N ds
=E_rho F_N(0,V_0)-E_coarse g_N(V_1).
Its negative part has expectation at least 1-O(1/N), with the
correct low-side sign used in SWC. All residuals are bounded for
each fixed N; there is no passage involving a nonunique rough law.

For killing, a single large velocity box has exit probability at
most 1/4 by the uniform upper stable bound and compact initial
support. A spatial box larger than its ballistic reach suffices.
The stopped F_N terminal value differs downward from the unstopped
g_N terminal value by at most the exit indicator, since both lie in
[0,1]. Stopped Dynkin thus retains a positive negative-residual budget.
This bounds only a bounded terminal loss by exit probability; it
does not incorrectly bound the possibly large residual on exit
paths.

## E. Exact limitation

The construction supplies one near-zero averaged population with
source zero. It does not supply the pair of sharp same-time
small-exponent fibres required by CSO, nor a uniform sharp Holder
seminorm for the terminal gates. ACB therefore invalidates a
coarsening claim based only on source, ellipticity and one averaged
near-extremum. The additional sharp two-fibre geometry remains a
possible input to a different coarsening argument.

