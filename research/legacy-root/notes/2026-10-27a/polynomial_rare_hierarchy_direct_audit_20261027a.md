# Independent reconstruction of the polynomial rare hierarchy

Date: 2026-10-27. Reviewer: `/root/direct_hitting`.
Candidate: `polynomial_separation_rare_passive_obstruction_20261027a.md`,
hash `b9ba96c22bc23d9ab52d87bf1dcd55e908e2f032` (PSR).
Verdict: **NO_GAP_FOUND in PSR1--PSR8**, conditional on the separately
checked RGI scalar identity and the stated FNP/APB copied-clock inputs.

I read the entire candidate. I am the author of its RGI/ROR inputs,
which the PSR author independently reconstructed earlier. This review
is an independent reconstruction of the NEW compression, quantitative
separation, and Holder-exponent conversion, not independent discovery
or review of my own RGI/ROR core identities.

## PSR2: exact compression and local colors

The first-hit index K has P(K>=n)=(1-p)^(n-1), including K=infinity.
Thus the conditional rare probability at every active scale is exactly
p. The common future OR mean is 1-(1-p)^(N-n), giving precisely the
same effective delta_n as ROR. H remains fair and hidden until its
final scale. On a resolved K<n group, the ideal posterior is constant
while the local map is c_0, so that group's local current is zero.

For r<1/5, different K groups are farther apart than 2r^(N+1), and
the two H states within each group are exactly that distance apart.
The minimum individual atom mass is at least 1/(8N). The derivative
exception remains one contiguous annulus because the exceptional
indices are exactly n<K. The final visible H charge is unchanged.

## PSR3: the probability dependence of FNP is polynomial

For an isolated pair, its conditional prior odds obey
|ell|<=log(1/p_*), because each original atom has mass at least p_*
and the pair mass is at most one. When D>=8|ell|, the correct-sign
Gaussian/subGaussian classification estimate has a structural exponent.
When D<8|ell|, use D^2/S<=D and choose the structural exponential
constant c small enough that 8c<=1. Then

    p_*^(-1) exp(-c D^2/S)>=1,

so the trivial estimate is indeed absorbed by the displayed prefactor.
This is enough for both pre- and post-observation losses; no bounded
prior-odds assumption is silently retained.

The finite-pair square inequality contributes sqrt(M), and the
classification prefactor contributes p_*^(-1/2). Pair probabilities
can only reduce the resulting bound and may be dropped. The original
small-current estimate is still structural. Since sqrt(M/p_*)>=1,
the elementary minimum inequality permits that factor to be pulled
outside each integrated pair profile. This reconstructs PSR3.1.

For M<=4N, p_*>=1/(8N), and O(N^2) pairs, the exterior-window error
is therefore at most CN^3 R^(-gamma beta). All positive pair distances
are uniformly comparable to the first separating scale r^n. The ideal
four-state local priors have minimum mass at least c/N; their total
exterior error fits the same bound with room to spare. The chosen
R=N^(6/(gamma beta)) gives O(N^-3), with constants independent of N.

## PSR4: all deleted clock and Gaussian regions are paid

The normalized velocity Schur complement is u^(1/a)A_1, hence the
original current bound is exactly C min(1,k u^(-1/a)A_1^(-1)). On
the low-k tail its integral is bounded by

    C N R^(1/a) N^(-P(1-a));

on the high-k tail it is bounded by C N R N^(-Pa). The stated two
inequalities on P make both O(N^-4), in fact with additional slack.

The full k integral is C u^(-1)A_1^(-a). On the small-eigenvalue
event, one extra inverse moment pays Q^-1. On the large-norm event,
Cauchy--Schwarz together with the a/2 positive trace moment gives
Q^(-a/4). The threshold Q=N^(32/a) makes the summed N log R loss
smaller than N^-4. No positive moment at the critical stable index is
used. The covariance and inverse covariance polynomial bound S_N
follows directly from the u^(1/a)D_u C D_u scaling.

On the retained k/u core, total clock measure is at most the displayed
N^(K_M). Standard Gaussian tails beyond norm N are exponentially small
and the current is bounded, so their entire deletion is negligible.
The chosen A_N dominates both the observation displacement and the
physical current-mark displacement on that core, with a spare power
of N. None of these estimates depends on the atom count through an
unpaid Gaussian-mixture constant.

## PSR5: remote clusters and local posterior stability

Some resolved coarse centers have enormous absolute coordinates
r^(K-n), but the proof uses only relative distances. On the good
Gaussian core, the pre- or post-observation lies within A_N of its
true group. A remote group is at distance at least c/r. Its likelihood
is bounded by exp[-c/(S_N r^2)], while the true component's likelihood
is bounded below by p_* exp[-C S_N(A_N+2)^2]. The separation condition
r^(-1)>=C S_N(A_N+2) absorbs this latter exponent. Summing remote
PRIOR masses costs at most one, and dividing by p_* costs only CN.
This verifies PSR5.1 at both observations.

Inside a group, every mean perturbation is at most 2r. Its Gaussian
log-likelihood change is at most C S_N(A_N+2)r. Since this comparison
is multiplicative for EVERY component, normalization introduces no
inverse probability or atom-count loss. After discarding remote
groups, the ideal active readout has spatial diameter one and hence
Lipschitz constant at most CS_N; the final H readout has diameter two
and the same bound. Resolved coarse readouts are constant. The proof
does not differentiate the exponentially small but far-away groups.

For the annular map, the lower and upper normalized endpoints are
r^theta and r^(-theta). Before the upper endpoint, all accumulated
sub-inner slope error is at most Cr^theta. Oddness gives the same
bound for negative inputs. At the final H scale the map is exactly
c_0 throughout the retained input range. These facts verify PSR5.2.

Coupling the actual and ideal Gaussian variables, their readout errors
are therefore bounded by the right side of PSR5.3. The passive score
2F(m_post-m_pre)-(m_post^2-m_pre^2) is uniformly Lipschitz in both
readouts. Later-index colors may be averaged only after replacing
their collapsed means and maps by the ideal values; then the map
depends on H and the rare/common branch alone, making the remaining
color dependence linear. That order is retained in the candidate.

## PSR6: one fixed polynomial exponent suffices

Every exponent K_R,P,K_Q,K_S,K_A,K_M is selected from structural data
before B. The four inequalities on B respectively ensure disjoint
windows, Gaussian group separation, an integrably small core error,
and the annular input condition. Multiplication by the whole core
clock mass leaves the main error O(N^-4); the remote likelihood term
decays faster than any power. The other deletions were paid separately
in PSR3--4. Thus the exact full-current comparison with the ideal sum
has error at most one for all sufficiently large N. No unquantified
diagonal choice of r_N remains at this stage.

## PSR7--8: the precise exponent conclusion and its boundary

The minimum separation 2r_N^(N+1), raised to
beta_N=1/[(N+1)log(1/r_N)], is at least e^-1. Since color oscillation
is below one, the spatial snowflake seminorm is at most e. For large
N, beta_N<1, so the snowflake is a metric and the McShane extension
followed by clipping retains the modulus. Making the extension
independent of velocity gives the claimed kinetic exponent
eta_N=(1+sigma)beta_N and the same fixed constant.

With r_N=N^-B, eta_N is comparable to 1/(N log N), so

    N/(log N)^a
       is comparable to 1/[eta_N (log(1/eta_N))^(1+a)].

Consequently eta_N^kappa J_N diverges for every kappa<1. This is the
claimed obstruction to a strict power improvement of the GENERIC
prior-uniform HCB bound. It says nothing against a bound with extra
Haar/comparable-density assumptions or with genuine physical-time
evolution constraints. The large final cluster and the SR occupation
restriction are explicitly retained. No solution with controlled
PDE source is constructed.
