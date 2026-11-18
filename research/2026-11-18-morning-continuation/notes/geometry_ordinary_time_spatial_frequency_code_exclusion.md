# Ordinary physical time excludes separated spatial Fourier codes (WFC29)

A single actual original kinetic law on a bounded time strip has
quantitative cancellation against many deterministic spatial frequencies,
even with unrelated *measurable temporal* phases. This gives an
ordinary-time obstruction to the cosine decoding of FCG29 and CFT29.
No smoothness of the state-dependent full stable row is assumed.

Let \(U\) be a uniform observation time on a fixed strip, sampled
independently of one unchanged original kinetic path. The result
also applies to bounded deterministic time weights. Put
\(\varphi_t(\xi)=E e^{i\xi\cdot X_t}\). The actual single-frequency
bounds AFH or [SVP29](geometry_signed_power_front_occupation_and_fourier.md)
give, for some structural \(b>0\),
\[
         \int|\varphi_t(\xi)|\,dt\le C(1+|\xi|)^{-b}.               \tag{1}
\]
Indeed use Cauchy–Schwarz on their unweighted squared spatial mode.
AFH requires a buffered strip; SVP29 (blob
\(b35d12be5656e76e42f7d41be8fc8c506e73f5a1\)) also includes a
strip starting at zero, with \(b=\beta/[2(1+\sigma)]\) on a unit
time interval. These are properties of the original physical law.
An arbitrary normalized density attached only after observing
the time and path need not itself have an even compensator.

## 1. Separated frequencies and small Fourier coefficients

Let deterministic \(\xi_j\in\mathbb R^d\) be uniformly separated
by at least one and let \(a_j(t)\) be any deterministic measurable
complex functions, \(|a_j(t)|\le A_j\). If
\(\sum_j A_j\le A,\ \sup_j A_j\le\delta\), then
\[
 E\left|\sum_j a_j(U)e^{i\xi_j\cdot X_U}\right|^2
                      \le C A^{2-b/d}\delta^{b/d},                 \tag{2}
\]
using \(0<b<d\), decreased if necessary. Expand the square and use
(1) with the bounded temporal products for each pair. For each \(i\),
the mass \(\sum_{|\xi_i-\xi_j|\le R}A_j\) is at most
\(\min(A,C_d\delta(1+R)^d)\) by Euclidean packing. Dyadic
summation of its weighted reciprocal distances gives
\(\sum_j A_j(1+|\xi_i-\xi_j|)^{-b}
 \le C A^{1-b/d}\delta^{b/d}\), including the diagonal. Multiply
by \(A_i\), then sum. Absolute convergence or finite truncation
justifies the expansion.

In particular the mean of \(N\) such unit-bounded modulated
characters has squared expectation at most \(C N^{-b/d}\).
For every one fixed infinite sequence, the mean tends to zero
almost surely under the original path/time law. Use the subsequence
\(\lfloor k^m\rfloor\) with \(m b/d>1\), Borel–Cantelli and the
bounded interpolation between successive subsequence indices.
Taking all nonzero integral multiples of the frequencies proves
Weyl equidistribution mod \(2\pi\) of
\(\xi_j\cdot X_U+\phi_j(U)\) for every prescribed sequence of
measurable temporal offsets. In particular all distinct integer
spatial frequencies are allowed. The almost-sure assertion is
for each fixed schedule; it is not an intersection over arbitrary
uncountable choices made after viewing the path.

For a useful time-varying variant suppose deterministic
\(\xi_j(t)\) have separated reference labels \(\eta_j\), with
\(D_{ij}=|\eta_i-\eta_j|\ge1\) for \(i\ne j\).
Suppose all values of \(\xi_i(t)-\xi_j(t)\) have length at least
\(cD_{ij}\) and belong to a finite set of cardinality at most
\(C D_{ij}^{w}\), with \(w<2b\). Use the squared-frequency
estimate underlying (1) before Cauchy–Schwarz: on the disjoint
time pieces of this finite-valued difference,
\[
 \int |\varphi_t(\xi_i(t)-\xi_j(t))|dt
                       \le C D_{ij}^{-(b-w/2)} .
\]
Thus (2) and the strong law hold with \(b-w/2\), provided (1)'s
\(b\) was chosen from the squared estimate with exponent \(2b\).
This variant pays the number of possible frequencies, not merely
the number active at a single time.

## 2. Exponential tails for lacunary schedules

Suppose first \(|\xi_1|\ge1,\ |\xi_{j+1}|\ge Q|\xi_j|\) for a
fixed \(Q>3\). Put \(Z_j=\operatorname{Re}
(a_j(U)e^{i\xi_j\cdot X_U})\), \(|a_j|\le1\). There exist constants
\(C,t_*>0\) independent of the number of frequencies and all their
temporal modulations such that, for real numbers \(|t_j|\le t_*\),
\[
                  E\exp\!\left(\sum_{j=1}^N t_jZ_j\right)
                             \le C\exp(C\sum_{j=1}^N t_j^2).        \tag{3}
\]
For \(|t_j|\le1/2\), the pointwise exponential is bounded above by
\(\exp(C\sum t_j^2)\prod_j(1+t_jZ_j)\), by the elementary scalar
logarithm bound. Expand this positive finite product. Every
nonconstant character from a term with largest selected index \(n\)
has spatial frequency one of \(\pm\xi_n+\sum_{j<n}\varepsilon_j\xi_j\),
\(\varepsilon_j\in\{-1,0,1\}\). Its norm is at least \(c_Q Q^{n-1}\).
The sum of the absolute envelopes of all its temporal coefficients
is bounded by
\(|t_n|\prod_{j<n}(1+|t_j|)\): the two half coefficients in each
real part sum to at most one. Apply (1) to every term, retaining
the genuinely arbitrary temporal coefficient, and sum over \(n\).
This gives
\[
 E\prod_{j=1}^N(1+t_j Z_j)\le
             1+C\sum_{n\ge1} t_*(1+t_*)^{n-1}Q^{-b(n-1)}\le C
\]
as soon as \(1+t_*<Q^b\). This proves (3).
For any smaller fixed geometric ratio \(Q>1\), split into finitely
many arithmetic index subsequences whose growth ratio exceeds
three, and apply Hölder's inequality to the exponentials, decreasing
\(t_*\) by that fixed number. Consequently, for \(0<z\le1\),
\[
 P\left(\left|N^{-1}\sum_{j\le N}Z_j\right|>z\right)
               \le C\exp[-c N\min(z^2,t_*z)].                        \tag{4}
\]
The same argument applies to imaginary parts. A finite menu of \(K_N\)
fully prescribed lacunary schedules, including their measurable
temporal modulations, costs at most the factor \(K_N\) for the maximum
in (4). Selection among that menu can then depend on the entire
time/path record. At any fixed \(z>0\), subexponential menu size
does not erase the vanishing tail.

For an arbitrary joint path/time law \(Q_0\) absolutely continuous
with respect to the original experiment, with relative entropy \(D\),
the variational entropy inequality applied to (3) at positive and
negative tilts bounds the magnitude of its *mean* normalized signal
by
\[
 C\inf_{0<t\le t_*}
           \left\{\frac{D+1}{Nt}+t\right\}.
\]
In particular it tends to zero if \(D=o(N)\); the expected absolute
normalized signal has the same bound after using the sum of the two
exponentials. Equivalently (4) and binary entropy control the
probability of each fixed nonzero signal. This conditions the very
same original experiment and permits terminal or noncausal events
after the fact. Uniformly bounded nonnegative weightings of the
experiment inherit (2) and (4) directly. In particular a true
finite-rate marked observation with bounded sender rate has this
upper domination for its unchanged spatial coordinate, with its
expected-count normalization paid when one is used.

The single physical law supplying (1) must be the same one across
the observation times; substituting a different horizon-dependent
original law at every \(t\) has no such justification. The estimates
exclude this particular kind of spatial code, including fields with
a prescribed frequency but arbitrary time phase. An arbitrary
measurable moving spatial decoder need not have these frequency or
coefficient bounds.
