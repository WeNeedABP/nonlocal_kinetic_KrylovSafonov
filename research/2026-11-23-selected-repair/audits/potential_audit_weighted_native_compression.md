# Independent audit of weighted native posterior compression

Date: 23 November 2026 UTC. Auditor: `/root/repository_history`.
Target: NSW37, `notes/challenge_native_compression_with_observer_clock_weights.md`.
Exact target Git blob: `59ca6151c39788bde28fa586a393c528bc168920`.
Status: **NO_GAP_FOUND** in its weighted posterior theorem, normalization
reduction and local-source qualification. No complete-current or target
estimate is certified by this audit.

The entire NSW target and its NSC37 source,
`3c25002c75675c48ebf4cf181153d97e07787417`, were read. The CFC/RTO
sources and EAM37 `6310333648762c0d8f04c90a8b4b7fed6f3e59bc` were
read earlier in this run. The auditor independently derived the
g^(sigma/2)-weighted version in GNP37
`b6b28cd86cb1588329f2412e374e838efedfd715`; that overlap is stated
explicitly rather than counted as a different premise.

## 1. General observer weight and exact marginals

W2 provides the actual mixed moments needed by the proof. On the
finite measure W_N dP(N)dPi_N, the conditional posterior-noise
exponential bound remains uniform at each N. Multiplying it by
exp(c_0 Q_N) and choosing c_0<=c from W2 gives the required finite
unconditional exponential moment. Normalizing its restriction to a
packet of mass A_W gives a first moment of the noise/covariance
variable at most C log(C_W/A_W). Applying the logarithm then gives
the log-log loss in W4. The total measure has mass at most E W_N,
and the ordered opposite packet at most E W_N/4, so the enlarged
constant C'_W makes the stated domain of ell_W legitimate.

The Student receiving term is integrated against each sender's OWN
one-slot marginal before the observer is averaged. Its remaining
factor is exactly E[W_N r_v^sigma]=tau E[W_N Q_N^(sigma/2)].
No independence among covariance statistics and no hypothetical
physical action of a posterior pair is used. The actual source
curvatures are independent of the separately realized observer.

## 2. Inverse clock and normalized kernel

For W=g^(sigma/2), the two W2 moments follow by fixed-exponent Holder
from the stated CFC positive inverse moments and positive exponential
moments of Q. The same is true after a fixed factor exp(lambda B_N),
using EAM. This does not require, or supply, an exponential moment
of B_N g_N or another random product.

For k/m the posterior is exactly the old posterior, while the output
mass and pair measure are divided by m. Hence W/m is the correct
replacement multiplier. The inequality m^(-1)<=exp(gamma B_N), and
the same fixed-exponent Holder calculation, establish the claimed
premises. There is no implicit replacement of the actual normalized
covariance copy by a convolution.

The height-cutoff reading W7 is a direct consequence of M_W<=m_*A_W.
Its use still requires the displayed strictly positive compression
bracket and an independently declared source reserve. The elementary
hard-label variance bound W8 keeps both pair orders and is valid;
it does not authorize a further height restriction without its
complement, as the target correctly states.

## 3. Local ambiguity coefficient and the Gaussian noise loss

For g_i=(1-h_i/L)_+^2, positivity of omega=(g_0+g_1-1)_+ forces
both h_i<L. Then g_i<=1-h_i/L gives h_0+h_1<L. Also
omega<=min(g_0,g_1), and with a_i=1-h_i/L in (0,1],
g_i=a_i^2<=a_i=(L/2)|g_i'|. This proves all of W9 including the
threshold cases by continuity.

The distinction between the local ambiguity-weighted source W10
and the BARE curvature source in W4 is real. An extra own-noise
polynomial remains inside the output integral in the receiving proof.
It is not bounded by a structural constant times the same integral
without that polynomial for arbitrary ambiguity weights.

For completeness, W11 follows by splitting at squared noise radius
R^2=C log(C/A). Inside, the moment is at most C A(1+R)^p; outside,
the Gaussian tail with sufficiently large C gives the same bound.
For separated balanced Gaussian atoms, the ambiguity-weighted noise
integral is proportional to

    exp(-D^2/8) exp(-y^2/2)/cosh(D y/2),

when y is centered at their midpoint. This concentrates y on scale
1/D. Its distance from either sender is D/2+O(1/D), while its total
mass is comparable to exp(-D^2/8)/(1+D). The noise-moment ratio is
therefore of order D^p, verifying the stated failure of a uniform
constant-times-A bound and the logarithmic size in W11.

The target accurately retains this local-source gap. None of the
weighted extension, inverse-mass moments or endpoint arithmetic pays
the order-one weighted-kernel cross by itself.
