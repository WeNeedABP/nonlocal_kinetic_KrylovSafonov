# Independent reconstruction of logarithmic critical graph exclusion

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Candidate: root_logarithmic_critical_velocity_graph.md,
frozen blob ef0ab7fe44e1480d99df5cca0a0c91fdf15813b6.
Verdict: NO_GAP_FOUND in LCG1--LCG8 at the stated actual-law scope.
This is written mathematical scrutiny, not formal verification.

## LGA1. Probability and geometry checks

The conditional stable maximal bound and the small compensated
martingale estimate use no full-tail first moment. Increment symmetry
cancels the compensation drift on each finite annulus. The factorial
count estimate follows by the predictable compensation identity for
N(N-1), with the deterministic upper intensity bound used twice.

The pathwise inequality

    1_(N_big=1,N_des=1)
       >=N_des-N_big(N_big-1)

is valid in every zero, one and multiple-count case. It is the correct
way to retain a positive desired-event probability of order q; subtracting
the probability of any other large jump at first order would not work.
Choosing the small cutoff eta after delta, and q_* after eta, pays
the two error terms at fractions of the same lower bound c0 q.

For the one-jump skeleton, the target endpoint is the future free-flight
point, including the unspent interval h'. The formula

    Y=x_c+(t-tau)w+int_s^(t-h')M_u du+h'M_(t-h')

is exact. Its mark, timing and small-martingale errors total less than
3 delta h r. Future noise adds at most delta h' r, so 4 delta h r is
a valid overestimate. The chosen opposite signs have residual difference
at least 15r/8; one residual has magnitude at least 15r/16. The graph
modulus and the final velocity error then leave a strict positive gap.

## LGA2. Summability and endpoint checks

For h_n=h_*/(n!)^2 and
r_n=A h_n^(1/sigma)L_n^(beta(1+sigma)/sigma),

    q_n=A^(-sigma)L_n^(-beta(1+sigma)).

Stirling's elementary logarithmic comparison gives L_n comparable to
n log n. Thus the trial probabilities have divergent sum throughout
the claimed range, including beta=1/(1+sigma). The modulus-to-r_n ratio
is bounded by C H A^(-sigma/(1+sigma)); choosing A large fixes the
geometric condition and the count smallness condition simultaneously.

Each trial is measurable at the next annulus's starting filtration.
Iterated conditioning therefore bounds the probability of no successes
by the product of their conditional failure bounds. No independence
of rows or point processes is used.

The remaining-future bad-event bound is
C q_n/(n+1)^2, with a fixed delta factor. Its sum is finite. The first
Borel--Cantelli lemma, which needs no independence, combines with the
infinitely many trial successes to exclude graph membership. This
argument does not need a quantitative terminal martingale convergence
rate.

## LGA3. Scope retained

The proof is on one original actual law, for every predictable even row
within the full stable interval, in all dimensions and all orders
0<sigma<2. The field is frozen at the deterministic terminal time.
Cutoff localization of a locally admissible spatial graph is legitimate:
on the compact collar the Lipschitz cutoff error is bounded by the
specified weaker-than-Lipschitz modulus.

The time variable of the original graph need only be Borel for Tonelli.
No ordinary density, common Markov transition, regularity of the
conditional PSH velocity map, or unrestricted Holder theorem follows.

The separate forthcoming Osgood extension replaces LCG's summable
future-error step by conditional terminal-event martingale convergence.
It does not alter this frozen candidate or its above checks.

