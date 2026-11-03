# Independent audit of the even-jump Gaussian information remainder

Date: 3 November 2026. Auditor: `/root/alternative_mechanism`.
Audited source: `root_even_jump_gaussian_information_remainder.md`,
frozen blob `4db0612314b36aa0beba4dd8837a298f26f0f699`.
Verdict: **NO_GAP_FOUND in EGR1--15 and their stated positive-copy scope.**
This is not an audit of an unstated density, communication, or Holder theorem.

## 1. Pairing, moments and Gaussian conventions

The source uses g_C for N(0,C), whereas CGL and Hao--Zhang use g_Sigma
for N(0,2Sigma). EGR explicitly substitutes C=2a Sigma_(t,t+h), so its
kinetic precision is kappa_C=2/(a h). The resulting a^-2 h^-2 rate is
correct. No factor two is missing from the covariance surrogate.

Indeed A=(1/2) integral w tensor w J(dw) implies
integral |w|^2 J(dw)=2 trace A<=2d Lambda and therefore the conditional
row fourth moment is at most 2d Lambda epsilon^2. This is a bound on
each actual row before taking its expectation against the incoming prior.

For a quartic, the centered expression
(f(y+u)+f(y-u)-2f(y))/2-(u.grad)^2 f(y)/2 equals
(u.grad)^4 f/24. EGR4's integral coefficient 1/12 times two shifted
derivatives and integral_0^1(1-r)^3dr=1/4 gives precisely that value.
Its general integral Taylor identity is exact. The quadratic term
integrates to A_ij D_i D_j, with A's stated normalization.

Whitening g_C gives the exact directional identity

    ||(u.grad)^4 g_C||_1
      =(u^T C^(-1)u)^2 E|G^4-6G^2+3|,

for a one-dimensional standard Gaussian G. Translation of the derivative
does not alter its L1 norm. Tonelli then proves EGR6 from the actual
row fourth moment. The I-weighted expression has the same bound because
0<=I<=1. In fact this calculation needs only a bounded attached mark,
not its Bernoulli property.

Even pairing makes each convolved row absolutely L1 integrable by the
second moment, including infinite-activity rows. No first absolute jump
moment and no prior phase moment has entered.

## 2. The perspective comparison uses exactly one observed prior

The actual common posterior is b=q/p, with 0<=b<=1 and p>0. The
quadratic perspective has derivatives 2b and -b^2. Thus the difference
between the two TESTING row contributions is bounded by
2||F_J^I-F_A^I||_1+||F_J-F_A||_1, exactly as stated.

This is not a comparison of two refitted posteriors or two transition
laws. The matrix surrogate is evaluated at the same p,q. That distinction
is essential and is retained in EGR8--11. If these terms occur in an
actual moving-copy balance, the common stream and copy derivatives cancel
in the difference only; EGR does not delete them from the balance.

The integrated rate is integral_(h0)^H h^-2 dh<=1/h0. Thus EGR11's
C T epsilon^2/h0 estimate is correct for every positive lower copy
horizon, uniformly in the free-coordinate shear.

## 3. Widened Gaussian and the density-power extension

Under epsilon^2 kappa_C<=c0, every shifted derivative in the Taylor
formula has bounded whitened displacement. A degree-four polynomial
times that shifted Gaussian is bounded by C_(d,c0) g_(2C). Multiplying
by the exact fourth-direction factor and integrating the original row
gives EGR13. The row can depend on the incoming state and mark; only its
pointwise conditional fourth-moment bound is used.

For p_power in (1,2), p_2=mu*g_(2C)=p*g_C. Holder's inequality followed
by convolution contraction gives

    integral p^(p_power-1) p_2 <=||p||_(p_power)^p_power.

This verifies EGR14--15 without a density lower bound, a logarithmic
score bound, or a hidden prior moment. It is the precise estimate used
in CGL's separate finite-matrix telescope and lower-face absorption.

## 4. Scope retained

The bounds do not vanish at fixed epsilon if h0 tends to zero. They
contain no sharp-profile fidelity factor. The surrogate covariance
current need not have a favorable sign: its coefficient/label covariance
and all real physical/copy faces remain. Consequently the result is
compatible with the saved information-rate and weak-to-Borel obstructions.

The source's finite-covariance formulas were reconstructed directly in
this audit. For the separately cited local matrix mechanism I also opened
Hao--Zhang, arXiv:2609.15534v1, Section 2.1, Lemmas 2.1--2.5 and Theorem
2.7 during this run. EGR correctly describes that source as local and
does not attribute its new jump remainder to the paper.

No correction to the frozen EGR source is requested.
