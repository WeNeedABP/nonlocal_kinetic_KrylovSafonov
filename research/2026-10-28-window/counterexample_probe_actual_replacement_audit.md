# Fresh audit of actual scalar replacement and its martingale calibration

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND**, with the single-color and actual-source scope
limitations retained exactly.

Complete frozen sources read and freshly reconstructed:

- `label_rigidity_actual_l1_replacement_obstruction.md` (LRO),
  `7ff2d4eb1b2a0905716bd54c8a040c8f9ecd7deb`.
- `label_rigidity_adaptive_scalar_replacement_corollary.md` (ASR),
  `7acf167d4b4805f75b11c70024e1a8562b281450`.
- `label_rigidity_bounded_jump_replacement_corollary.md`,
  `9ffeb23fb5fb2a147850e4bd492eb84ddf061128`.
- `label_rigidity_replacement_martingale_calibration.md` (RMC),
  `a45e539f56117edc42c917e37126d0601de3cbdc`.

## 1. One admissible kernel and the Fourier-measure obstruction

The construction uses one fixed dimension-one kernel and one fixed
1<sigma<2, lambda<Lambda. For sufficiently small fixed tau>0,
dominated convergence gives C(tau) close to the positive C_sigma, hence
nonzero. The multiplier a+b cos(tau log|w|) is even and lies strictly
between the ellipticity endpoints. Scaling y=nw in its symbol gives

    psi(n)=|n|^sigma[a C_sigma
                        +b Re(C(tau)|n|^(-i tau))],

with the asserted lower and upper bounds. The ratio m(n) is exactly a
positive, smooth, nonconstant periodic function M(log n) for n>0.

If m were the Fourier coefficients of a finite complex circle measure,
the bounded normalized geometric sum converges pointwise to the
indicator of the identity point. Dominated convergence with respect to
the measure's total variation would force the positive-frequency Cesaro
average to converge to its atom at zero. In contrast, the Riemann-sum
calculation is uniform in log N: first discard x<delta, then use the
common Lipschitz bound on [delta,1]. Its result is

    N^(-1) sum_(n=1)^N M(log n)=H(log N)+o(1),
    H(s)=int_0^infinity exp(-u) M(s-u)du.

Integration by parts gives H'+H=M. Thus H is nonconstant. Integer
subsequences nearest exp(s+j*2pi/tau) realize each phase limit, so these
Cesaro averages cannot converge. This proves the required finite-measure
obstruction without assuming any unproved multiplier theorem.

## 2. Fejer tests and uniform actual budgets

The Fejer kernel has normalized Haar mass one and is nonnegative;
f_N=F_N-1 has mean zero and L1 norm at most two. With the negative sign
in g_hat_N=-f_hat_N/psi, the actual equation is L_k g_N=f_N, while
the unit stable generator gives L_1 g_N=m(D)f_N=H_N. The signs are
consistent with both generators having negative characteristic symbols.

Since sigma>1, the absolute Fourier sum of g_N is bounded uniformly in
N. The corresponding beta-weighted sum is finite for every fixed
0<beta<sigma-1. This proves the stated uniform sup and global C^beta
bounds on the circle and its periodic real extension. If the L1 norms
of H_N were bounded, weak-star compactness of finite signed measures
on the circle and convergence of every fixed Fejer coefficient would
produce a measure with coefficients m, including zero coefficient zero.
Section 1 rules this out. Therefore ||H_N||_1 is unbounded.

The actual additive Levy process with initial velocity uniform modulo
2pi keeps that marginal Haar at every time. Its real initial phase is
compactly supported; passing to the circle is used only to compute
expectations of periodic observables. The law itself is a conservative
real kinetic law with X'=V and the exact fixed stable multiplier.

Haar invariance gives int L_k(g_N^2)=0, so

    int Gamma_k g_N=-2 int g_N f_N<=4G.

Each N is a smooth finite Fourier polynomial, so its actual Ito formula
and this energy identity are justified independently of any uniform
Hessian bound in N. Scaling by alpha and adding alpha(G+1) puts the
field in [0,1] for small alpha. Its actual drift variation is at most
2T alpha, and its actual jump energy is at most 4GT alpha^2. For
alpha<=beta, split distances at one to obtain the uniform C^alpha
seminorm bound C alpha. Its one-color deficit is also O(alpha).

Choosing N after alpha and the desired lower bound is legitimate
because ||H_N||_1 is unbounded. The actual kernel and actual law remain
the same throughout. Constants are killed by both generators.

## 3. Adaptive scalars and bounded jumps

For an arbitrary predictable scalar c_t in [c_-,c_+], no independence
from the current state is needed for

    |c_t H_N(V_t)-f_N(V_t)|
                      >=c_-|H_N(V_t)|-|f_N(V_t)|.

Haar averaging gives alpha T(c_-||H_N||_1-2), uniformly over all such
choices. The conclusion is therefore stronger than failure for a
single preselected scalar baseline, but remains a statement about
scalar increment dependence.

For a fixed retained jump radius R_0, removing the tails changes each
characteristic symbol by a bounded quantity independent of integer n.
The truncated actual symbol is strictly positive for every nonzero n;
its high-frequency asymptotics and the finitely many remaining
frequencies give the lower bound c_(R_0)|n|^sigma. Consequently

    psi_(0,R)(n)/psi_R(n)=M(log n)+O_(R_0)(n^(-sigma)).

The error has vanishing Cesaro average. The same measure obstruction,
Fejer argument, source equation, energy identity and adaptive-scalar
lower bound all follow. Constants may now depend on the fixed R_0.

The resulting velocity is indeed an L2 martingale with finite moments
of every order on finite horizons: its jumps are bounded and its Levy
measure has finite second moment, and the compensated exponential
integrals are finite for every fixed exponential parameter. Its positive
quadratic variation rate is comparable to R_0^(2-sigma). The corollary
correctly does not assert stable ellipticity beyond the retained ball.

## 4. Exact martingale evolution removes this divergence

For U(t,v)=alpha[C+P_(T-t)g_N(v)], the backward equation
U_t+L_kU=0 is exact. The Markov conditional-expectation identity makes
U(t,V_t) a true bounded martingale. Sup-norm positivity/contraction
preserves its range; the Fourier or translation argument preserves
the fixed C^beta bound. Its full actual martingale energy is O(alpha^2)
by the bounded terminal range and the martingale square identity.

For any bounded predictable scalar, the absolute Fourier coefficient
bound for its comparison operator is

    C |n|^sigma |g_hat_N(n)| exp(-s psi(n)).

There is no assertion that multiplication by a state-dependent scalar
preserves frequencies: this is simply a pointwise triangle bound,
uniform in its scalar value. Tonelli and time integration yield

    int_0^T |n|^sigma exp(-s psi(n)) ds <=C.

Summing the remaining absolutely summable |g_hat_N(n)| gives the
uniform O(alpha) actual replacement bound. No Haar stationarity is
needed for this upper bound. The same argument works for the fixed
bounded-jump symbols. Thus the explicit divergent stationary example
uses its small but nonzero source to maintain the high frequencies;
the exact source-free martingale version of this example does not
invalidate a replacement estimate.

## 5. Exact supported implication

These results disprove control of actual weighted L1 scalar-generator
replacement by only the listed one-color range, Holder modulus,
actual source variation and jump-energy budgets. The disproof survives
adaptive positive scalar choices, finite variance and genuine bounded
jumps. It does not supply a nontrivial binary tag, two sharp anchors,
an exact immutable spatial classifier, or a classical PDE failure with
uniform essential source norm. The actual source is L1 along the law;
its pointwise sup grows with N. Choosing the actual increment profile
k itself as reference has zero error. RMC further demonstrates that
the exact pre-clipping profile martingale and the mechanism of its
clipping source remain substantial extra hypotheses that this example
does not defeat.
