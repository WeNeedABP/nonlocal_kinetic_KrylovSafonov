# Independent reconstruction of GLM35

Date: 22 November 2026 UTC. Auditor: `/root/proof_challenge`.
Source: `../notes/contact_all_gaussian_logloss_and_noise_moments.md`.
Exact source Git blob: **34ebbaab128b6b5be3fee49158d1291445bf6d58**.
Verdict: **NO_GAP_FOUND within the stated auxiliary scope**.

I read the complete frozen source and reconstructed its four delicate
steps, rather than inferring them from the earlier second-moment result.
The conclusion concerns one fixed original prior, its retained base and
Gaussian velocity observations. It does not control a spatially blurred
prior, a changing physical carrier, or constants uniformly in moment order.

## 1. Source logarithmic moments and the negative OU exponent

For a finite source action, `1-P_r f(v)<=C r^sigma D_f(v)` implies that
the source logarithm tends to zero at small r and is finite at every
positive r. The Gaussian comparison gives `q(2r)<=q(r)+d log 2`.
On a run after the last dyadic index with q<=1/2, each deficit is bounded
below and q at the end is at most a constant times the run length.
Summing polynomial run weights gives (L7). Multiplication by the geometric
weight and Tonelli pays every fixed finite power of q; no monotonicity
of the Gaussian average is needed. Integrating the dyadic origin with
its scale weight recovers the full continuous scale integral.

For (L8), the exponent path is `p(s)=1-(1/2)e^(2s)`. At s=log 2 it is
-1, and the OU correlation is 1/2. In the differentiated logarithmic
norm, the multiplier of entropy is negative. Applying Gaussian LSI
therefore reverses the inequality and cancels the gradient term exactly.
This remains true on both sides of zero; the logarithmic norm has its
usual continuous geometric-mean limit at zero for a positive bounded
input. For a Borel input one can first smooth and bound it away from zero.
The subsequent replacement `(f+epsilon)/(1+epsilon)` decreases to f, so
the inverse powers increase and monotone convergence gives the stated
inequality. The factor `sqrt(3)r` at output and `2r` at input is exact:
the OU noise has variance 3/4 after scaling the input by 2r.

Thus `E exp(L)<=exp(2q)`. The small-q argument uses
`L^a<=C_a(e^L-1)` and keeps a LINEAR q gain; the large-q tail integral
gives `C_a(q+q^a)`. Losing that small-q gain would invalidate the
critical-scale conclusion, but it is retained in the proof.

## 2. Decoder log-loss powers and the wider-prior scalar inequality

For posterior minority probability q, its a-th log-loss moment is
comparable to `q(1+log(1/q))^a`. If the decoder minority probability
is at most `q^(1/(2a))`, its minority loss gives this quantity up to
a fixed constant. Otherwise its majority loss is at least `q^(1/2)/2`,
which also dominates it up to an a-dependent constant. This establishes
(L10) without claiming that the posterior minimizes powers of log loss.
The same decoder is used before integrating latent senders.

In (L11), multiplying the original Gaussian density by
`exp(|Z|^2/4)` gives exactly `2^(d/2)` times the wider Gaussian density.
Conditional polynomial moments therefore have the logarithmic bound
(L12), with the original noise retained.

For (L13), write m=min(a0,a1), n=min(A0,A1), M=a0+a1 and N=A0+A1.
Coordinatewise domination implies m<=n. The minority term is bounded
by `m(1+log(N/m))^(1+s)`. In the majority term,
`a_major log(M/a_major)<=m`, while `a_major>=m`; hence the same upper
bound applies to its noise weight. The right-hand side is comparable
to `n(1+log(N/n))^(1+s)`. With z=log(n/m), the ratio is bounded by
`C_s exp(-z)(1+z)^(1+s)`. This is uniformly finite. Zero-color limits
are harmless. The degree-one homogeneity then yields the true wider
posterior comparison (L14), without any lower bound for a color density.

## 3. Arbitrary finite derivative orders

At a positive observation scale, Hermite differentiation of a Gaussian
convolution gives relative density derivatives as conditional
polynomials in the original noise. Derivatives of a log density or of
a conditional coefficient mean are finite sums of products of these
moments, with total degree at most the derivative order. Conditional
Holder and ordinary Young bound those products by a constant times
`1+M_(0,m)+M_(1,m)`. The posterior is a logistic function of the log
density ratio; every positive-order logistic derivative has a factor
`p(1-p)` and a bounded polynomial remainder. Squaring replaces m by 2m.

The reversed-weight identity (L19) is exact:
`u p0 p1 M_i = u_i p_(1-i) M_i`. Summing over i is precisely the
original-noise expectation with weight `1-p_I`, bounded by log loss.
This pays (L15)--(L17), including derivatives of an arbitrary bounded
matrix label that may change with r. No derivative in r or of a latent
physical coefficient is taken.

For an arbitrary singular retained base, disintegration first gives
finite conditional velocity measures. Their Gaussian convolutions are
smooth in observed velocity at every positive scale; all conditional
polynomial moments are finite there. Compact restrictions and
nonnegative convergence give the global integrals. No Lebesgue density
of the retained base is assumed.

## 4. Scope and conclusion

Every fixed finite log-loss moment, polynomial ORIGINAL-noise moment,
and fixed-order velocity derivative in the source is paid by the same
critical source action. The native application is valid when the
exact saturated classifier has that action on the actual stated
occupation. Constants may grow with order. Neither an exponential
noise moment nor a spatial-observer estimate follows by summation or
data processing. In particular the horizontal communication gate for
the unrestricted kinetic target remains unproved.
