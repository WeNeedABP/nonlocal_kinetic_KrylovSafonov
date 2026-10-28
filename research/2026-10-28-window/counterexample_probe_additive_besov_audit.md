# Fresh audit of the additive exact-martingale Besov calibration

Date: 2026-10-28. Auditor: `/root/counterexample_probe`.
Verdict: **NO_GAP_FOUND** against the complete frozen source
`reset_trace_additive_martingale_besov_calibration.md`,
`d4fa5142743cb474f3aca03a9bcbd4880eadfda4`.

## 1. Actual law and spectral estimate

The deterministic increment-even multiplier has a real nonnegative
symbol comparable to |n|^sigma at every nonzero integer frequency.
Its additive real velocity law with uniform initial velocity on a
fundamental torus cube has Haar velocity modulo the torus at every
time. The comparison is a velocity-only terminal semigroup martingale;
no position-Markov or variable-coefficient semigroup assertion occurs.

On a dyadic Fourier block, both actual and isotropic generator symbols
are bounded by C 2^(j sigma), and the actual semigroup multiplier is
bounded by exp(-c s 2^(j sigma)). Parseval gives AMB2.1 without requiring
any differentiability of the actual symbol. Integrating in s cancels
the factor 2^(j sigma). The adaptive scalar is first bounded pointwise
by c_+ times the isotropic term plus the actual term. Only then is
expectation replaced by Haar integration. Thus state/history dependence
of that scalar creates no hidden Fourier multiplier assumption.

Triangular summation proves the stated B^0_(2,1) upper bound. In the
bounded-prior extension, additive convolution preserves a density bound
D; Cauchy with the probability density gives the factor sqrt(D).
This does not identify an actual small color mass with Haar color mass,
and the source explicitly preserves that distinction.

The fixed bounded-jump version uses comparable integer-frequency
symbols, which follow from the high-frequency stable asymptotics and
strict positivity at each of the finitely many remaining nonzero
frequencies. Dependence on the retained radius is legitimate.

## 2. The stronger squared-tail estimate

Let m=||g-i||_1 and K=[g]_(C^alpha), with a constant i. A smooth
low-pass convolution S_J has mass one, uniformly bounded L1 kernel
norm, and uniformly bounded rescaled alpha moments for
0<alpha<=alpha_0<1. Consequently

    ||g-S_Jg||_1<=C m,
    ||g-S_Jg||_infinity<=C K 2^(-alpha J).

The first estimate uses S_J i=i and does not assume positivity of the
low-pass kernel. The second follows by integrating the global torus
Holder increment against its absolute kernel. Schwartz kernel decay
makes the constant uniform as alpha decreases to zero. Multiplication
gives the L2-square estimate C m K 2^(-alpha J).

For high enough Fourier blocks relative to J, the low-pass multiplier
vanishes, so Parseval and bounded overlap bound their squared norms by
this L2-square error. The fixed index offset changes 2^(-alpha J) by
only a uniform constant. The finitely many lowest blocks are paid by
||g-mean(g)||_1<=2m and ||g-mean(g)||_infinity<=C K.
This verifies AMB3.1 at every J>=0.

Take N=ceil(1/alpha). On packet ell, Cauchy uses at most N terms and
the squared tail at ell N. Since alpha N>=1 and N<=2/alpha for small
alpha, the packet contribution is at most

    C sqrt(m K/alpha) 2^(-ell/2).

Summation gives AMB3.2. The tail-square input is essential: separately
summing the weaker individual bound would lose another factor
alpha^(-1/2). The source uses the stronger input correctly.

The actual full martingale energy bound follows from
E|U_T-i|^2-E|U_0-i|^2<=E|g(V_T)-i|^2. A fixed bounded range bounds
this by C m. This is an actual martingale identity under the Haar law,
not an energy calculation for a substituted reference law.

## 3. L2-only variant and asymptotic scope

Parseval and Cauchy give the low-band sum C e sqrt(J), with
e=||g-mean(g)||_2. The low-pass sup error also bounds its L2 error by
C K 2^(-alpha J), producing the squared tail with exponent 2alpha.
The same packet argument gives C K alpha^(-1/2)2^(-alpha J).
Balancing the two terms at J comparable to
alpha^(-1)[1+log_+(K/e)] proves the displayed convenient bound;
the separate bounded-ratio and zero-mode cases cover its edge cases.

Thus m=O(alpha), K=O(1) yields only O(1); this is a bound, not a lower
obstruction. The additional K=O(alpha) yields O(sqrt(alpha)). If only
e^2=O(alpha), K=O(1) is supplied, the displayed estimate is
O(sqrt(log(1/alpha))). No conclusion of nonvanishing replacement for a
true sharp family is drawn. The exact remaining issue is an additional
small factor beyond these color/Holder data, especially for conditional
tagged priors or nontranslation-invariant actual generators.

## 4. Independent check of the small-amplitude conclusion

Before reading AMB I independently derived a weaker all-order bound for
this same additive Haar setting. Parseval gives

    int_0^T s ||D P_s g||_2^2 ds <= C ||g-mean(g)||_2^2

for either deterministic comparison operator D=L_1 or L_k, because
their symbols are bounded by C psi and
int_0^infinity s psi^2 exp(-2s psi)ds is a constant. Cauchy then pays
times s>=delta by C||g-mean(g)||_2 sqrt(log(T/delta)). At small times,
factor the actual semigroup through a free stable lower-bound channel.
Gaussian subordination gives the stable smoothed Hessian bound
C[g]_(C^alpha) s^((alpha-2)/sigma); splitting the generator integral
at |w|=s^(1/sigma) gives
C[g]_(C^alpha) s^(alpha/sigma-1). For terminal amplitudes and Holder
seminorms O(alpha), choosing delta=alpha^(sigma/alpha) gives
O(sqrt(alpha log(1/alpha))). This independently confirms vanishing in
that regime. AMB's squared-tail/packet argument is stronger and avoids
the logarithmic loss, so AMB3.2 is the result to use.
