# Independent audit of all-coupling logarithmic cost and posterior Dini risk

Date: 2026-10-30. Auditor: /root/sharp_current.
Source: `cutoff_log_coupling_posterior_dini.md`, frozen Git blob
49c336cbaa8a94e7f799d8b7d5598681c1e5fc6c.
Outcome: **NO_GAP_FOUND** in LPD1--6. I independently reconstructed the
finite nested coupling before reading the author's proof, and then checked
the complete posterior/noise bridge and all constants below.

## 1. Simultaneous finite-tree matching

Bottom-up matching really gives one partial coupling attaining min masses
in every cell at every retained depth. After processing any child, its
unmatched measure has only one color. Later pairing across the parent's
children therefore cannot add another pair within that already processed
child. At a parent it exhausts exactly the smaller total color remainder,
so the parent's total internal matched mass becomes the minimum of its
two original masses. Induction proves every requested cell identity.

Countably many level-zero roots cause no difficulty because the total
matched mass is at most M/2. No infinite-depth limiting coupling or
measurable optimal-selector theorem is required. The cell masses and
their sums are measurable in the random grid shift by Tonelli.

For a nonidentical pair, common level j implies
|x-y|<=sqrt(m)2^-j. Therefore the number of common levels is bounded
by C_m+log^+(1/|x-y|)/log 2. The diagonal has infinite cost; finite
truncation handles it before using K. Integrating against the finite
matching coupling gives exactly LPD2.3.

## 2. The posterior cross measure is a genuine subcoupling

Tonelli gives the mass of pi_e as R_q(e). Its first marginal relative
to mu_0 is the integral of q_e(z-x) p1(z)/(p0(z)+p1(z)), at most one;
the second is identical with labels reversed. No denominator estimate
or density assumption on the priors is inserted.

On |x-y|>r, at least one of |z-x|, |z-y| exceeds r/2. Apply the same
marginal bound on that term before integrating its q tail. This yields
M P(|U|>r/(2e)), and Markov's inequality gives exactly the stated
finite-moment tail. Null denominator sets can be defined to contribute
zero, and any infinite density values are confined to a Lebesgue-null
set because the convolved measures have finite mass.

## 3. Random grid, logarithmic lengths, and the constant 4K

Since every dyadic side divides one, a shift uniform in [0,1)^m is
uniform modulo that side. The same-cell probability is the product
of the coordinate overlaps. If l>=2sqrt(m)r, the sum of the missing
overlap fractions is at most 1/2, so their product is at least 1/2.
Every subcoupling's mass in Q x Q is bounded by min(mu0(Q),mu1(Q)).
This proves LPD4.1 without a pointwise pair-density estimate.

With r=sqrt(e), each chosen dyadic level corresponds to an interval
of e having logarithmic length 2 log 2. The extra factor 2 from the
same-cell lower probability produces 4 log 2 times the grid sum;
its K term is therefore precisely 4K. The tail becomes
2^beta M A_beta e^(beta/2), which has the finite integral stated in
LPD4. The coarse interval is paid by R<=M/4. A fixed enlargement
r=Le would indeed leave an inadmissible constant tail over infinitely
many logarithmic scales; the square-root enlargement fixes this.

## 4. Joint spacetime prior and exact-time current priors

The joint Gaussian-time/stable-position noise has a positive finite
moment of order sigma/2. Revealing the exact time instead of its noisy
version can only reduce Bayes risk. Likewise, the full kinetic-copy
observation includes its position projection, even though its two
coordinates are correlated. Additional observed latent variables only
decrease risk. These are exact data-processing statements for the same
finite prior; normalization by its total mass cancels on both sides.

The spatial copy scale is e=h^((1+sigma)/sigma), so
dh/h=[sigma/(1+sigma)]de/e. This gives LPD5.2 with the stated factor.
No time-slice disintegration or interchange of supremum with a physical
time integral is needed for this implication.

## 5. Truncation and the remaining actual-law interface

The finite grid count is at most N+1, so replacing the logarithm by
its minimum with (N+1)log 2 retains the bound after adding C_m. Hence
the finite-alpha version only uses scales at which the truncated sharp
logarithmic budget is actually available. Fixed finite depth can be
taken before alpha tends to zero.

The theorem is an all-PARTIAL-couplings statement. A product-pair log
bound does not imply its premise. The source correctly leaves the
same-prior geometric count weighting, actual receiver construction,
weak-limit passage of the all-couplings budget, and physical killing/
source terms outside the lemma. It also does not convert Dini decay
into a power rate or an integrable normalized coefficient current.
No substantive correction was found.
