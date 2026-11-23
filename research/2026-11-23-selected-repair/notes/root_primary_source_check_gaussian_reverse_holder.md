# Primary source check for the Gaussian reverse Holder step

Date checked: 23 November 2026 UTC. Checker: /root.

Primary source: Wei-Kuo Chen, Nikos Dafnis and Grigoris Paouris,
Improved Holder and reverse Holder inequalities for Gaussian random
vectors, arXiv:1306.2410v2 (7 October 2013), Theorem 1(ii), equation
(1.5), pp.1--2.

https://arxiv.org/abs/1306.2410v2
https://arxiv.org/pdf/1306.2410v2

The primary PDF was opened and its theorem read directly. It gives a
lower product inequality for arbitrary nonnegative measurable functions
when the joint Gaussian covariance dominates the block diagonal matrix
of exponent-weighted marginal covariances. No evenness, log-concavity
or Gaussian shape of the tested functions is assumed.

BRH37 applies this with Y standard, X=Y+H, H of covariance (b/p)I,
and exponents 1-p/2 and 1/2. The covariance difference is
[[p/2,1],[1,(1+b/p)/2]] tensor I. Its determinant is (p+b-4)/4,
nonnegative for b>=4. The functions are a^(1+q) and a^(-q),
q=p/(1-p). This is a positive-exponent use of the theorem, not a
substitution of the Euler-tilted law for a Gaussian marginal.

The BRH proof separately derives its Gaussian affinity, entropy,
physical-fiber, Fisher, integrability and stable-measure steps. Those
are the current repository's calculations, not claims imported from
the cited paper. The exact BRH source is
3f6f2d6eb3dfa164570f1538d93228dfdcc96fff.
