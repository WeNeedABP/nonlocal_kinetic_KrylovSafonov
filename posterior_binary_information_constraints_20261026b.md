# Exact binary information constraints on the original phase-Markov law

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: auxiliary derivation, author checked; separate review requested.
This supplements OPE with the actual two-time reverse conditional law and
its binary relative-entropy dissipation. It supplies no spatial overlap
or Gaussian-coarse monotonicity.

Input: `original_markov_posterior_energy_20261026b.md`, Git blob
`310aad6a29a8bbc1419fa1e9404291ff31287a80`, including its ONE fixed SCI
phase-Markov law, positive densities, finite-annulus suppression, and
moving-base proof. RV1 already proves the quadratic two-time identity.
The following records stronger constraints potentially usable in a
time-dependent estimate; it is not a replacement name for that estimate.

## BIC1. Finite-time reverse conditioning and maximal control

Let I be binary, measurable initially, let eta_t=E[I|Z_t], and let
0=t_0<...<t_n=T. Define the decreasing sampled future sigma-fields

    G_j=sigma(Z_(t_j),...,Z_(t_n)).

The phase-Markov property, with coefficients independent of I, gives

    E[I|G_j]=eta_(t_j)(Z_(t_j)).                         (BIC1.1)

Indeed the future after t_j is conditionally independent of I given
Z_(t_j). Thus these posteriors are a reverse martingale on the sampled
future fields, not a forward martingale on the physical filtration.
In particular, for any convex continuous phi on [0,1],

    E phi(eta_s)-E phi(eta_t)
      =E[phi(eta_s)-phi(eta_t)-phi'(eta_t)(eta_s-eta_t)], (BIC1.2)

whenever phi is differentiable with bounded derivative. Here eta_s and
eta_t are evaluated on the SAME actual path, and
E[eta_s|Z_t]=eta_t. The derivative is at the RECEIVING posterior.

Assume I is determined by Z_0, as for the two distinct labelled atoms.
Put D_T=E|I-eta_T(Z_T)|^2. On the reversed sampled filtration,
eta_(t_j)(Z_(t_j))-eta_T(Z_T) is a martingale with terminal value
I-eta_T(Z_T). The elementary L2 martingale maximal inequality gives

    E max_j |eta_(t_j)(Z_(t_j))-eta_T(Z_T)|^2<=4 D_T,
    E max_j |eta_(t_j)(Z_(t_j))-I|^2<=10 D_T.            (BIC1.3)

This holds for every finite deterministic partition with the SAME bound.
Increasing finite subsets proves the corresponding supremum bound on
any fixed countable set of deterministic times. No unproved cadlag
modification of t->eta_t(Z_t), nor forward martingale assertion, is used.
NCL/ILE imply D_T<=delta+P(rho<=T), with the exit probability separate.

## BIC2. General convex outgoing energy from the OPE channel argument

For phi in C2([0,1]) convex write

    Phi_phi(p,q)=int p phi(q/p),
    B_phi(a,b)=phi(a)-phi(b)-phi'(b)(a-b)>=0.

The perspective has bounded derivatives on 0<=q<=p, so its integrated
functional is Lipschitz in the two L1 densities, with a constant depending
only on phi. It contracts under every Markov channel by conditional
Jensen. The OPE proof extends with the exact same actual law and annuli:

    int_s^t dr int p_r(z)K_r(z,w)
          B_phi(eta_r(z),eta_r(z+(0,w))) dw dz
                       <=Phi_phi(p_s,q_s)-Phi_phi(p_t,q_t). (BIC2.1)

Here is the only additional calculus needed. In OPE5's mixture, put
m0=q0/p0 and m1=q1/p1. The nonlinear remainder is

    p_mix B_phi(m_mix,m0).

Since m_mix-m0=beta p1(m1-m0)/p_mix, the remainder divided by beta is
bounded by (||phi''||_infinity/2) p1. It tends to zero almost everywhere
along the OPE positive-density subsequences, and L1 convergence of p1
passes the integral. Thus the moving-base derivative remains valid.
After adjoint pairing the annular first variation is exactly

    -int p(z)K_A(z,w) B_phi(eta(z),eta(z+(0,w))) dw dz.

The background contraction, nonpositive singular BV part, and same-law
monotone exhaustion are precisely OPE6--7. The orientation is important:
the derivative in B_phi is at eta of the RECEIVING state. No symmetry of
the kernel or density is needed. From time zero the inequality uses its
actual initial perspective, by monotonicity and s decreasing to zero.

## BIC3. Full outgoing Bernoulli-KL bound

Choose phi_epsilon on [0,1], affine-normalized to vanish at both endpoints,
with

    phi_epsilon''(a)=1/[(a+epsilon)(1-a+epsilon)], epsilon>0.

These are bounded C2 convex functions. As epsilon decreases to zero,
their curvatures increase to 1/[a(1-a)], and their functions converge
uniformly to

    phi_0(a)=a log a+(1-a)log(1-a),  0 log0=0.

For example integrate the curvatures with the interval Green kernel;
its endpoint-linear vanishing makes the limiting logarithmic singularity
integrable, and monotone convergence gives the claim. Equivalently one
may use the explicit antiderivative of the displayed rational function.
The Bregman divergences increase pointwise to

    B_phi0(a,b)=a log(a/b)+(1-a)log[(1-a)/(1-b)]
              =KL(Bern(a)||Bern(b)),                    (BIC3.1)

with the usual infinite endpoint values. Monotone convergence in BIC2.1
therefore gives, on the SAME full original kernel,

    int_s^t int p_r K_r KL(Bern(eta_source)||Bern(eta_receiver))
                    <=H(I|Z_t)-H(I|Z_s).                (BIC3.2)

This does not assert equality. The right side is nonnegative by Markov
data processing. If I is determined by Z_0, its initial conditional
entropy is zero. If a deterministic phase predictor g_T in [0,1] obeys
E|I-g_T(Z_T)|<=e, its randomized binary classifier has error at most e.
The Bayes classifier does at least as well, so its error p_err<=e.
Conditional Jensen gives H(I|Z_T)<=h_b(p_err)<=h_b(e) for e<=1/2,
with the trivial log2 bound otherwise. This comparison only uses the
randomized classifier as a calculation; it changes no actual process.

In the near-extremal setup, choose g_T=f on the alive core. Its L1 error
is at most e=delta+P(rho<=T), so (BIC3.2) gives the explicit budget
h_b(e) for e<=1/2. This is not an O(delta) claim and does not delete exits.

The finite-time version is exact:

    E KL(Bern(eta_s(Z_s))||Bern(eta_t(Z_t)))
                           =H(I|Z_t)-H(I|Z_s).          (BIC3.3)

To justify endpoints without multiplying zero by an infinite logarithm,
first use phi_epsilon in BIC1.2, then take its monotone Bregman limit and
uniform perspective limit. Summing over any partition telescopes.

## BIC4. What these constraints still do not give

An instantaneous estimate of the entire copied passive current by the
outgoing energy is unavailable: a spatial-only posterior has zero
velocity jump energy at that frozen time, while the PMS spatial coding
experiments can give a large positive signed passive current. Those
experiments need not satisfy BIC1.1 over actual physical time. Therefore
a valid coercive estimate must use the time-dependent reverse conditional
law together with transport, rather than only BIC2 or BIC3 at frozen time.

BIC1.3 controls posterior errors along the actual paths; BIC3 controls
the actual outgoing likelihood changes. Neither compares the posterior
at two different spatial points or proves overlap of two spatial
marginals. In particular no Markov chain of Gaussian-noised observations
has been introduced. The spatial observability step remains open.
