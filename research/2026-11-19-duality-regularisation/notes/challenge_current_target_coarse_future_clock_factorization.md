# Current-target coarse overlap: a rare future clock does not divide the height budget

Date: 2026-11-19. Author: regularisation_challenge.

Status: exact conditional coarse comparison, with a concrete clock event.
Independent audit requested. It does not prove that the remaining absolute
history/capacity debits are smaller than the coarse face.

## F1. The factorization specific to a current target

Let omega denote the common original past-clock data at physical t, with
law Pi. Conditional on omega, let mu_i^omega be the original current
phase subpopulation for anchor colour i, restricted to a declared phase
core. Let H_i>=0 be its CURRENT native height. Both this measure and this
height are determined by the original current/past data.

Let xi be the strictly future scalar clock, independent of that data,
and E a future-clock event of probability p>0. Its Gaussian observation
kernel is K_xi, with its sample unrevealed. Suppose a past-clock set B
and constants p_0,b_0>0 satisfy
\[
 \Pi(B)\ge p_0,\qquad
 \gamma_{\omega,\xi}\le K_\xi\mu_0^\omega,\quad
 \gamma_{\omega,\xi}\le K_\xi\mu_1^\omega,\quad
 |\gamma_{\omega,\xi}|\ge b_0
\]
for every omega in B and xi in E, up to null sets. The same observer and
core populations are used in both comparisons.

For the current feature exp(-vartheta H_i), form the corresponding
weighted output populations. Their homogeneous Brier risk is at least
the risk of these core subpopulations. The common joint-output measure
\[
 d\gamma=\mathbf1_B(\omega)\mathbf1_E(\xi)
             \Pi(d\omega)\,\Pr(d\xi)\,\gamma_{\omega,\xi}(dy)
\]
has mass b>=p b_0p_0. Its receiver height numerator is bounded by
\[
 \sum_i\int E_i[H_i\mid\omega,\xi,y,\hbox{core}]\,d\gamma
 \le p\int_B\sum_i\int H_i\,d\mu_i^\omega\,d\Pi(\omega).
                                                               \tag{F1}
\]
Indeed gamma_(omega,xi) is a submeasure of each actual CORE output;
integrating the conditional height against it is no larger than the
entire core height. The latter does not depend on xi, so the future-event
probability p factors out exactly.

Set
\[
 J_t=\int_B\sum_i\int H_i\,d\mu_i^\omega\,d\Pi(\omega).
\]
The receiver-height ratio therefore satisfies
\[
 H_\gamma\le J_t/(b_0p_0),                                  \tag{F2}
\]
with no factor 1/p. The conditional Jensen coarse bound gives
\[
 \boxed{\displaystyle
 \hbox{coarse risk}\ge
 \frac{p b_0p_0}{2}
       \exp[-\vartheta J_t/(b_0p_0)].}                       \tag{F3}
\]
This is exactly where using a CURRENT height matters. A height at t+R
depends on the selected future clock, so F1 cannot be factored for a
coherent future target.

There is also a direct linear version. The unweighted core Brier risk is
at least p b_0p_0/2. Since both first variations are bounded by one and
1-exp(-vartheta H)<=vartheta H,
\[
 \boxed{\displaystyle
 \hbox{coarse risk}\ge p[b_0p_0/2-\vartheta J_t].}            \tag{F4}
\]
Thus retaining a fixed fraction of the raw overlap requires a current
height budget relative to b_0p_0, not relative to the rare probability p.
If J_t<=C t, the condition is vartheta t sufficiently small with a
structural constant independent of p.

No original law is conditioned and substituted for another. The
restriction is a subpopulation used for a lower bound; all complementary
mass remains in the actual full population.

## F2. A concrete small-lag full-phase Gaussian event

For 0<R<=R_0, choose two separated subintervals of the next R physical
units, each of length comparable to R. Require one scalar clock mark in
each with q in [cR^{-2},CR^{-2}], no other mark above a comparable
cutoff, and a total remaining clock mass at most C'R^{-2}. Independence
of the Poisson regions and a Markov bound on the remaining small-mark
sum show
\[
 \Pr(E_R)\ge cR^{2+2\sigma}.                                \tag{F5}
\]
For the mean of the small-mark sum, the ratio to R^{-2} is O(R^{1+sigma}),
so its good probability is bounded below for small R. The two required
large-mark intensities are each of order R^{1+sigma}. All constants are
fixed before R decreases.

On this event, the inverse-sheared future Gramian satisfies
\[
 c\,\operatorname{diag}(I_d,R^{-2}I_d)
 \le \Sigma_{t,R}
 \le C\,\operatorname{diag}(I_d,R^{-2}I_d).                  \tag{F6}
\]
The lower bound uses the two separated normalized directions; the upper
bound uses the total clock mass. Equivalently, the normalized two-by-two
matrix has eigenvalues bounded above and below.

For a fixed observation amplitude b>0 and original current phase cores
of uniformly bounded diameter and uniformly positive mass, the Gaussian
kernels with covariance 2b Sigma therefore have a common output component
of mass at least a structural b_0>0, independent of R. To see this, use a
fixed bounded box in the normalized coordinates (x,Rv), lower-bound both
Gaussian convolutions there by the minimum over the bounded centre set,
and integrate that common lower envelope. This is a statement about
Gaussian observation, not a density estimate for the original law.

A common past-clock set with current core masses bounded below can be
obtained when the declared original even Gaussian-tilt marking supplies
conditional second moments bounded by C S_t: on S_t<=K, conditional
martingale maximal bounds keep both original anchor laws in a fixed phase
core with uniformly positive probability. This last condition must be
verified in the chosen actual realization; F1--F4 themselves require only
the explicit common-core hypotheses and do not infer them from an
unconditional core bound.

## F3. Remaining scale comparison

The event probability in F5 is polynomial rather than a Gaussian
exponential. Its rarity does not worsen the CURRENT receiver height
ratio in F2. This sharpens the input to the current-target rectangle.

It does not remove the absolute frame/capacity debit
C sqrt(T R K_cap)+C R K_cap. For example, the crude source-scale error
R sqrt(c_0R) can still dominate R times the polynomial common mass in
F5 as R decreases. The strict history/source/coarse inequality must still
be proved, preferably using the favorable original source retained in the
current-target ledger. No parameter choice or target resolution follows
from F3 alone.
