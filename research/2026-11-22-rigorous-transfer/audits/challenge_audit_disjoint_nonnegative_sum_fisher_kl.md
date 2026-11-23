# Audit of the disjoint nonnegative-sum Fisher/KL countertest

Date: 22 November 2026. Reviewer: `/root/proof_challenge`.
Exact source: `../notes/contact_disjoint_sum_nonnegative_entropy_fisher_kl_countertest.md`,
Git blob **ce16c94c24a63ed21241574b25c77dabbfa3e26e** (DSK35).
Verdict: **NO_GAP_FOUND in the stated static same-prior scope**.
The reviewer independently checked the rare-gray-cohort mechanism
before the source was frozen; that contribution is disclosed.

The main-cluster posterior is logistic(D(y-D)) because
eta=exp(-D^2/2). On [D,D+1/D] both its phase density and its
positive weight stay bounded below by fixed multiples of eta
and B, while its logarithmic score is a fixed positive multiple
of D. Integration over that interval gives the claimed eta D
Fisher lower bound. Its deficit is at most (1-B)eta by the
elementary inequality r^p>=r.

The positive remote pair has gap g_p times its mass. Concavity
and degree-one homogeneity imply superadditivity of
P^(1-p)a_i^p; hence D6 is exact without a decoupling limit.
Choosing rho as stated gives a strict positive signed face.

For the complete color-zero KL, the conditional identity gives
KL<=-log r_0, and r^p log(1/r)/(1-r) is bounded. Its integral
is therefore controlled by the literal missing source weight,
exactly as in D8. For color one, reducing the exponent to p/2
pays the logarithm. The within-reservoir Holder bound is O(eta).
The two cross affinities have a strictly negative quartic
exponent because the remote center is D^2; this dominates all
quadratic eta factors. Thus the full, unchanged-source KL is
O(eta), including every receiver tail.

On the main interface the remote densities and first derivatives
are o(eta) with an arbitrarily strong polynomial margin. Quotient
differentiation therefore preserves the nonzero D-sized score
there. This proves D13 for the complete prior and hence the ratio
diverging at least linearly in D. Mass normalization and common
coordinate/covariance scaling preserve the asserted ratios.

The weights are disjoint but nonbinary on the rare gray atom.
The calculation does not supply a native source law or a
zero-birth history, and it does not estimate the full completed
physical current. Those limitations are correctly retained.
