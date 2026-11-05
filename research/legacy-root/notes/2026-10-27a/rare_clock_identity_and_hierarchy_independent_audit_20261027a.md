# Independent audit of the rare Gaussian clock identity and OR hierarchy

Date: 2026-10-27. Reviewer: /root/near_local_audit.
Candidates:

- `rare_gaussian_posterior_clock_identity_20261027a.md`,
  `30e254819ea97df36bc50f3ab27a01ce6e23c41d` (RGI).
- `rare_digit_full_signed_passive_obstruction_20261027a.md`,
  `8045f81ecebbf48758af0989a47b5b847e717f70` (ROR).

Result: NO_GAP_FOUND in the displayed exact scalar identities or the
fixed-N finite-hierarchy passage, conditional on the previously read
and independently audited FNP full-current profile. The reviewer
reconstructed both complete files. The only precision requested was
an explicit physical current-clock normalization; it is present in
these final versions. PIP supplied motivating rare-posterior geometry,
but not the new full-clock identity proved in RGI.

## 1. Brownian potential, Fourier branch, and bounded sigmoid limit

Put a=sigma/2. For exp(i xi x), the negative-drift Brownian semigroup
has multiplier exp[-tau(xi^2+i xi)/2]. Its tau^(a-1)/2 integral after
L_sigma is

    -2^(a-1)Gamma(a) |xi|^(2a)/(xi^2+i xi)^a
       =-2^(a-1)Gamma(a) [xi/(xi+i)]^a.

The principal powers agree also for negative xi: xi^2+i xi then has
negative argument, and the quotient has the corresponding positive
argument. For compact smooth f, taking the absolute tau integral
before xi cancels the |xi|^(2a) factor against the Gaussian decay,
leaving a constant times the integrable Fourier transform. Thus this
calculation does not rely on a conditionally convergent Fourier swap.

The one-sided exponential convolution Q has multiplier (1-i xi)^(-1),
and I-Q has multiplier xi/(xi+i). The positive binomial weights
w_n=(-1)^(n+1) binom(a,n) sum to one. Their gamma-mixture jump therefore
has Laplace transform 1-(s/(1+s))^a. For U with Beta(a,1-a) law,
E[1/(s+U)]=s^(a-1)(1+s)^(-a), so an exponential jump of random rate U
has exactly this transform. This verifies both the direction and the
normalization C_a=2^(a-1)Gamma(a) in RGI2.2.

For cutoffs of R or R^2, the uniform derivative estimates at distant
cutoff points are valid: their k-th derivative is O((1+|y|)^(-k)),
k=1,2. Splitting stable increments at (1+|y|)/2 then gives the uniform
O((1+|y|)^(-sigma)) stable-generator bound. Brownian drift puts its
argument at distance comparable to tau outside an exponentially rare
Gaussian event. The resulting majorant tau^(a-1-sigma)=tau^(-a-1)
is integrable at infinity, and the uniform C^2 bound handles zero.
Consequently the compact-support Fourier identity passes to the two
sigmoids without an unspecified boundary constant.

## 2. Posterior identities and the logarithmic rare mass

The change tau=d^2 gives d^sigma dd/d=(1/2)tau^(a-1)d tau.
The common-state logit is -L+B_tau-tau/2, while the rare-state logit
has the opposite drift. This proves Acal=H_-R(-L) with the exact
factor 1/2. The pointwise positivity A(p,d)>=0 also checks: increasing
a centered Gaussian variance raises the mean of a logistic threshold
at a positive location, as follows by pairing the positive/negative
second derivatives around that threshold. Gaussian subordination
then gives the stable-generator sign.

The Bayes identity w r=p phi(s-d) gives

    Dcal=(1-p)H_-R^2+pH_+R^2-2pH_+R.

Substitution yields precisely the two positive square increments in
RGI1.6. For x<=0 and y>=0 the logistic forward increment dominates
the backward increment. Bounding each square increment by twice its
linear increment therefore gives Dcal<=2 Acal, with no missing rare
probability factor.

The Beta-rate mixture has tail comparable to (1+y)^(-a): integrate
u up to 1/(1+y) for the lower bound and split at 1/2 for the upper.
The events Y>=2L and Y>=L/2 respectively give the lower and upper
bounds Acal comparable to L^(-a), uniformly for L>=1. All separately
integrated terms in the Gamma identity are absolutely convergent by
the preceding sigmoid majorants. The nonnegative Dcal integral is
therefore finite, rather than defined by subtracting infinities.

## 3. Kinetic copied scaling and the retained negative charge

For C_h=[[M_2,-M_1],[-M_1,M_0]], the sufficient statistic has variance
2b det(C_h)/M_0. Its standardized spatial gap and vertical-jump
coefficient are exactly

    d_h=z sqrt(M_0/(2b det C_h)),
    ell_h=M_1/sqrt(2b M_0 det C_h).

The marginal scaling is d_h=z h^(-1-1/sigma)d_1 and
ell_h=h^(-1/sigma)ell_1. Thus dh ell_h^sigma becomes
ell_1^sigma dh/h, and changing from h to d_h gives the factor
1/(1+1/sigma). The initial spatial gap cancels. The inequality
ell_1^2<=C_b/lambda_min(C_1) follows from M_1/M_0 in (0,1) and the
Schur inverse bound. Hence the averaged multiplier G_a is positive
and finite using only inverse copied-covariance moments.

The repaired RGI4 explicitly chooses
nu(dq)=2^a a/Gamma(1-a) q^(-1-a)dq for a Gaussian mark of variance q.
This is exactly the clock whose integrated generator has symbol
-|xi|^(2a); any different fixed normalization multiplies G_a by its
ratio. There is now no hidden constant in the exact current identity.

For the latent color a_0+epsilon H+delta B, the common branches give
(1-p)[epsilon delta(c_+^sigma-c_-^sigma) A
-delta^2 c_0^sigma B_2], where B_2 is the common-state derivative of
r^2. The rare branches give delta^2 p c_0^sigma(2Lr-Lr^2).
The choice c_0^sigma=(c_+^sigma+c_-^sigma)/2 combines these terms
exactly into the additive posterior-energy charge -delta^2 c_0^sigma D.
Thus RGI5.3 retains the full negative square and no current band was
discarded. Its delta bound makes the bracket at least
(1/4)epsilon delta(c_+^sigma-c_-^sigma) Acal for p<=1/2.

## 4. The OR hierarchy and its genuine finite-state maps

At first differing digit n, the location difference is comparable to
r^n uniformly for r<1/5; the final sign difference is 2r^(N+1).
Hence all finite physical atoms are distinct. The annuli I_n are
adjacent. A state whose first rare bit is n_0 has exceptional slope
only on I_1 through I_(n_0-1), a single annulus; a state with no rare
bit has their full contiguous union. At the nth normalized scale,
inner contributions are o(lambda_n), so the local map is c_H precisely
when the first n bits are all zero. At the last H scale every finite
normalized mark sees the common c_0 map.

On an active prefix, later OR bits can be averaged because the local
map depends only on H and the current bit, and the current formula is
linear in the attached color once the pre-posterior is fixed. Their
conditional mean gives the exact local color step

    delta_n=delta(1-p)^(N-n).

The active-prefix probability is (1-p)^(n-1). If an earlier bit is
already one, the limiting pre-posterior is constant and that level's
current vanishes. At the final scale the visible H color has step
2epsilon, so its additive charge is
-4epsilon^2 c_0^sigma G_a Dcal(1/2), independent of the prefix and N.

The fixed-N FNP profile controls the entire complement of the scale
windows by C_N R^(-gamma beta). It is legitimate for the unequal but
positive finite probability list and for the coincident states in the
local latent limits. On each fixed normalized horizon window, the
Gaussian small-current bound C min(1,k u^(-1/a)) is integrable in the
entire normalized current variable k. Pointwise posterior/map limits,
then dominated convergence, therefore retain all q. The order is
N fixed, then a finite window size R, then r to zero, then R to infinity.
No uniform-in-N domination or conditionally convergent rearrangement
is being claimed.

The coefficient checks in ROR5.3 are exact:

    sum_n (1-p)^(n-1)(1-p)delta_n
                              =N delta(1-p)^N,
    sum_n (1-p)^(n-1)delta_n^2
       =delta^2(1-p)^(N-1)[1-(1-p)^N]/p.

For p=1/(2N), all active probabilities and relative delta_n are at
least 1/2. RGI's positive bound at every active level then yields
c N/[log(2N-1)]^a minus the one final additive charge. Choosing one
sufficiently small r_N realizes the limit within one. The pushforward
stable density through each odd increasing map has the stated uniform
bounds c_-^(1+sigma)/c_+ and c_+^(1+sigma)/c_-, and its exact tail
identity makes the map canonical. Assigning the common map off the
finite atomic support produces a measurable single-valued kernel.

## 5. Scope retained

The resulting N/log(N)^(sigma/2) growth is a stronger hierarchy-length
lower bound for the FULL SIGNED frozen current than the previous
sqrt(N) example. It does not quantify r_N, and therefore does not yet
supply a claimed sharp lower bound in a Holder exponent. More basically,
it does not construct an actual trajectory or a small-source kinetic
solution: the exceptional physical states form a finite atomic support.
The files state those boundaries correctly. The result strengthens a
passive-budget obstruction and is not a counterexample to the exact
all-order regularity target.
