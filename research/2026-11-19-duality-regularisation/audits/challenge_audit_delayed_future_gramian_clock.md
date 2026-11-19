# Independent audit: delayed future-Gramian clock and coherent transfer

Date: 2026-11-19. Auditor: regularisation_challenge.

Candidate: notes/root_delayed_future_gramian_clock_and_coherent_transfer.md,
frozen blob **3d8fb266a0362c27cb970028b09d70b6c4cca9eb**.

Verdict: **NO_GAP_FOUND in the declared auxiliary and original-profile
scope.** The whole-age coherent-feature transfer is proved on the stated
random future-Gramian carrier. It does not estimate the immutable-bit risk
or pay the Gaussian copy.

## Read inputs and scope

I read the complete candidate. I had read the full actual marked-clock
and Stein realization, the full PST original-profile source
**3bbea01809952f61915f6758eaa86d7ff5164f93** and its independent audit
**815b62516a3082a75eea2fd8444795c26dc5308f**, and the full ZDH/ODP sources.
The candidate's D5 is an explicit original-law martingale/fidelity
hypothesis; it is not inferred under complete-future-clock conditioning.

## D6--D9: inverse moments

For current t in the block [u,u+r/8], the normalized slopes of J1 lie in
[5/8,7/8] and those of J2 lie in [1/8,3/8]. Their separation is at least
1/4. For any choices of one slope in each interval, the map
\[
 (r\xi,\zeta)\mapsto(l_1r\xi+\zeta,l_2r\xi+\zeta)
\]
has a uniformly bounded inverse. Taking infima over the two compact slope
intervals preserves the lower bound on the sum of squared norms.
Multiplying by the smaller of the two clock masses proves D6.

Inverting this matrix bound and applying D_r yields D7 with no extra power
of r: D_r has unit size after the diagonal spatial rescaling by r. The
negative-moment formula D8 follows from the Laplace representation of
z^{-p}; the integrals converge for every p>0. Thus every moment of the
normalized inverse leverage is finite. Both selected future intervals are
disjoint from the current block, as required for the conditional Poisson
calculation.

## D11: genuine variance, including dependence

The current inserted mark is excluded from its own future Gramian.
Campbell's formula therefore gives the mean using the unchanged future
clock. Direct integration confirms
\[
 \int_0^\infty\Psi(x)x^{-1-a}dx
 =\frac1{1-a}+\frac1a+\frac1{a^2}
 =\frac1{a^2(1-a)}.
\]
Stable scaling gives the claimed T b^{-a}/r factor.

The candidate does not treat the random future weight as deterministic.
On one current block, its independent future-interval upper bound gives a
Poisson sum whose kth cumulant conditional on Y_u is at most
C_k b^{-a}Y_u^a. The relevant radial integral is finite at zero because
k>a, and at infinity because Psi grows logarithmically. Averaging its
second moment yields
C(b^{-a}+b^{-2a}).

The actual block functional uses only the clock from the block's left
endpoint through its right endpoint plus r. Block indices separated by at
least nine therefore have disjoint clock dependence (endpoint choices are
null). There are only a bounded number of possibly nonzero covariances per
block. Cauchy--Schwarz and the one-block second moment prove
\[
 \operatorname{Var}A_r
 \le C(T/r)(b^{-a}+b^{-2a}).
\]
This is a valid finite-range dependence argument for the full infinite
Poisson clock. A possibly shorter last block changes no power or factor.

## D14--D16: delayed honest adaptation

For a finite selection of original marks, each t_j+r is a bounded stopping
time. The complete weight Psi(q_j ell_(t_j,r)) is measurable by that
delayed time. Optional postvalue testing of the original M martingale
therefore gives D14. Increasing finite selections changes only the tested
sum, not the law. D11 and the L2 hypothesis justify the limiting pairing.

The terminal decomposition |M_H-I|=chi+D is exact for binary I. The
covariance estimate
\[
 E[\chi A_r]\le \delta\,EA_r+\sqrt{\delta\,\operatorname{Var}A_r}
\]
uses 0<=chi<=1; the overshoot term is bounded by
eta sqrt((EA_r)^2+Var A_r). No independence between terminal profile error
and the clock is needed. Substitution of the native O(alpha) bounds gives
D16 with exactly the displayed b dependence.

## D18--D20: same-observer coherent feature transfer

At fixed complete clock, the immutable-bit Bayes decision has error at
most twice its homogeneous Brier risk. Conditional Jensen gives
(H_i)^2<=E[g_i(t+r)|current operational past,clock].
The observation noise is independent of the future conditional on that
same current history and clock. Consequently the weighted classification
test can be moved through this conditional expectation without changing
the observer.

The pointwise sum is bounded by
(g_0+g_1)1_{decision!=I}+g_(1-I), proving D18 after observation integration.
The wrong feature is bounded by D17; integration in current fraction
produces the literal Psi weight of D14. Only after this clock averaging
are the original martingale inequalities applied.

Integrating r^{-1} and r^{-1/2} over [epsilon,R] gives D19; one band gives
D20. For epsilon=alpha^K with fixed K,R,b and vartheta, both
alpha log(R/epsilon) and sqrt(alpha R) vanish, as does the exponentially
small feature term times that logarithm. The classical-index limit is
taken first as declared.

The final risk-log Jensen bound records the total carrier mass and has
the correct normalization. A vanishing transfer debit does not supply a
bound for the immutable risk itself.

## Conclusion

The new random future-Gramian carrier is paid without a moment of the
whole stable clock, without a conditional-future-clock source inequality,
and without replacing the original law. The finite-range variance and
delayed stopping-time pairing are the substantive mechanisms. I found no
gap in D1--D20 or the stated limiting order. The manuscript correctly
retains the immutable-history and amplitude-copy obligations.
