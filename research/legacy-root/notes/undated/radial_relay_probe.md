# Two quantitative obstructions to a radial microbit relay

Version RRP1, 2026-10-24. **Complete self-checked auxiliary candidate; independent review pending.** This directly tests the proposed conversion of the VRS coefficient-instability construction into a same-kernel memory relay. Two particular mechanisms are obstructed: an x-independent velocity latch after writing, and independently equilibrated input/output focus phases whose frequencies are adjusted to keep opposite velocity increments. Neither result excludes every correlated spatial relay or resolves the target.

Dependencies: the audited scalar coalescent coupling SCP1–SCP6 in scalar_coupling_probe.md, frozen 45292c4a2feb92d0188446803beb88193493c48b; and the audited full-kernel terminal affine barrier TAB1–TAB6 in terminal_affine_barrier.md, frozen 6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9.

## RRP1 — A common velocity latch cannot preserve arbitrarily fine statistical codes

Work in d=1. After a write stage, suppose the subsequent velocity evolution uses one common time-dependent, position-independent coefficient k(t,v,w), with full even stable bounds and the actual constant-small-jump cutoff construction. The coefficient may include any measurable majority or self-feedback gate of the current velocity. Let P_(s,s+t) be its transition kernel.

SCP supplies a structural 0<gamma<min(1,sigma) and C such that
\[
 \|P_{s,s+t}(v,\cdot)-P_{s,s+t}(v',\cdot)\|_{TV}
 \le\min\{1,C|v-v'|^\gamma t^{-\gamma/\sigma}\}.          \tag{RRP1.1}
\]
Here TV is sup_A|mu(A)-nu(A)|. For any initial velocity laws mu_+,mu_- and any coupling pi of them, coupling each pair by SCP and then mixing gives
\[
 \|\mu_+P-\mu_-P\|_{TV}
 \le C t^{-\gamma/\sigma}
                    \int |v-v'|^\gamma\,d\pi(v,v').     \tag{RRP1.2}
\]
The right side may be replaced by its minimum with one. The coupling construction is measurable in its initial pair, as in SCP; equivalently (RRP1.2) follows by integrating the pointwise bound against pi for each bounded indicator test.

For example, if two microcoded laws assign equal mass to every cell of a common partition into intervals of length rho, couple their restrictions cell by cell. Then
\[
 \|\mu_+P-\mu_-P\|_{TV}\le C(\rho/t^{1/\sigma})^\gamma.
                                                               \tag{RRP1.3}
\]
This includes arbitrarily complicated periodic velocity microstructure whose conditional distributions inside the cells encode a bit almost perfectly. The number of encoded radial bits does not enter. At a read duration t=A rho^sigma, choose structural A large enough that the right side is at most one half. Under equally likely input labels, every decoder depending only on the terminal velocity then has error at least one quarter.

There is also a write/read clock bound. Suppose two input labels initially have the same deterministic velocity, and during a write interval of length tau_w they may use arbitrary full kinetic coefficients, including position dependence. For every gamma<sigma, the uniform stable maximal-increment estimate gives
\[
 E|V_{s+\tau_w}-V_s|^\gamma\le C\tau_w^{\gamma/\sigma}.
                                                               \tag{RRP1.4}
\]
One proof splits jumps at a proposed excursion level R: larger proposals have probability at most C tau_w R^(-sigma), and the remaining compensated martingale has quadratic variation at most C tau_w R^(2-sigma). The maximal inequality gives the same tail bound; integrating min(1,C tau_w R^(-sigma)) gives (RRP1.4). Evenness removes the truncated drift, and the constants are cutoff-uniform.

Independently couple the two written velocity laws through their common original velocity. Since gamma<1, their gamma-cost is at most C tau_w^(gamma/sigma). If the next interval is one common position-independent velocity latch of duration tau_r, (RRP1.2) gives
\[
 \|\mathcal L_+(V_{\rm read})-\mathcal L_-(V_{\rm read})\|_{TV}
 \le C(\tau_w/\tau_r)^{\gamma/\sigma}.                   \tag{RRP1.5}
\]
Thus arbitrarily fast writing into ever finer velocity statistics does not by itself create a long-lived same-kernel latch. Any fixed accuracy under this particular write/read architecture requires a nonvanishing clock ratio. VRS uses different kernels during the long readout and is not contradicted.

**Scope.** The read-stage coefficient must be independent of position, and the decoder uses terminal velocity. Retaining a spatial label, reading the entire history, or simultaneously relaying through a nonclosed position-dependent phase is not covered. A common read kernel depending on the full kinetic state cannot be substituted into SCP. No unconditional per-scale information loss for the full target is claimed.

## RRP2 — Full-kernel cancellation of regularly chirped spatial phases

Now let the actual forward kinetic process have arbitrary full position-dependent coefficients, and stop it at tau on leaving a fixed bounded phase-space rectangle, or at the end T<=1 of a fixed time window. Let
\[
 \psi(t,x)=a(t)x+c(t),
\]
where a,c are C^2 on the window, |a|>=a_*>0, and their C^2 norms are bounded by A_*. There are structural positive exponents eta and constants C, additionally depending on the rectangle,a_*,A_*, such that for every n>=1,
\[
 \left|E\int_0^\tau e^{in\psi(t,X_t)}dt\right|
 \le C n^{-\eta}.                                      \tag{RRP2.1}
\]
A deterministic time translation changes nothing. Initial phase points are arbitrary in the comparison rectangle. No closed scalar phase process is assumed.

Here is the complete corrector calculation. Put
\[
 D(t,x,v)=(\partial_t+v\partial_x)\psi
         =a(t)v+a'(t)x+c'(t).
\]
The resonance D=0 is an affine velocity graph. By TAB5.3 at each elapsed time, followed by its time integral, for 0<delta<=1,
\[
 E\int_0^\tau\mathbf1_{|D(t,X_t,V_t)|\le2\delta}dt
 \le C\delta^\kappa,
 \qquad \kappa=\sigma\alpha>0,                          \tag{RRP2.2}
\]
where alpha is the structural TAB exponent chosen below one. The division by a(t) costs only a_*; the slope -a'/a and intercept -c'/a are permitted by the uniform affine-graph bound. Their time dependence is not differentiated for (RRP2.2).

Choose a smooth even chi, zero on [-1,1] and one outside [-2,2], and define
\[
 b_\delta(y)=\chi(y/\delta)/y,
 \qquad
 F(t,x,v)=\frac{e^{in\psi(t,x)}}{in}\,b_\delta(D(t,x,v)),
\]
with b_delta(0)=0. Then
\[
 |b_\delta|\le C\delta^{-1},\quad
 |b_\delta'|\le C\delta^{-2},\quad
 |b_\delta''|\le C\delta^{-3},
 \qquad b_\delta(y)=\delta^{-1}b_1(y/\delta).
\]
The transport derivative is
\[
 (\partial_t+v\partial_x)F
 =e^{in\psi}\chi(D/\delta)
 +\frac{e^{in\psi}}{in}b_\delta'(D)
                [a''(t)x+2a'(t)v+c''(t)].                \tag{RRP2.3}
\]
The bracket is uniformly bounded before exit. Since psi has no v dependence and D is affine in v, stable scaling and the centered-difference upper bound give
\[
 |L F|\le C n^{-1}\delta^{-1-\sigma}.                   \tag{RRP2.4}
\]
Explicitly, the fixed smooth bounded b_1 has an absolutely bounded stable centered-difference integral, uniformly in its base point; near zero use its bounded Hessian, and at infinity its boundedness. Scaling the increment by |a|/delta gives (RRP2.4). No coefficient derivative is used.

The stopped endpoint values of F have magnitude at most C/(n delta). Applying Dynkin to its real and imaginary parts, (RRP2.3)--(RRP2.4) imply
\[
 \left|E\int_0^\tau e^{in\psi}\chi(D/\delta)dt\right|
 \le C n^{-1}\delta^{-m},
 \qquad m=\max\{2,1+\sigma\}.                           \tag{RRP2.5}
\]
The bounded endpoint test retains exit overshoots. The transport remainder is only integrated before exit; localization is legitimate for the actual finite-remainder process. Adding (RRP2.2) and choosing
\[
 \delta=n^{-1/(\kappa+m)},\qquad
 \eta=\frac{\kappa}{\kappa+m}>0
\]
proves (RRP2.1).

## RRP3 — The frequency-adjusted input/output focus pair

Consider a proposed relay over a fixed interval [0,T], with 0<T<=1. On a fixed middle subinterval [theta T,(1-theta)T], 0<theta<1/2, define
\[
 \phi_{n,\rm in}=n[X-tV],
 \qquad
 \phi_{n,\rm out}=\frac{nt}{T-t}[X+(T-t)V].
\]
The two velocity coefficients are exactly -nt and +nt. Their sum is
\[
 \phi_{n,\rm in}+\phi_{n,\rm out}
       =n\frac{T}{T-t}X.                                \tag{RRP3.1}
\]
Thus chirping the output frequency to match the input velocity scale does not remove the mixed pure-position phase; it changes it into a regular chirp. The factor a(t)=T/(T-t) has bounded C^2 norm and stays bounded away from zero on the fixed middle subinterval.

Let P_n be the normalized stopped occupation law on that subinterval, with its unnormalized expected occupation bounded below by m_0>0. Apply RRP2 conditionally from the left endpoint, or directly with that deterministic time translation. For every nonzero integer k,
\[
 \left|\int e^{ik(\phi_{n,\rm in}+\phi_{n,\rm out})}dP_n\right|
 \le C_{k,m_0} n^{-\eta}\longrightarrow0.                \tag{RRP3.2}
\]
Every weak limit of the two phase angles therefore has Haar sum-angle marginal. In particular it cannot be a product of two non-Haar laws having nonzero first Fourier coefficients whose product stays bounded away from zero. The same statement excludes the following precise conditional product readout. Let $B\in\{-1,1\}$ be balanced, suppose the two phase variables are conditionally independent given $B$, and suppose their first conditional Fourier coefficients are real signed biases
\[
 \mathbb E[e^{i\phi_{\rm in}}\mid B]
 =\mathbb E[e^{i\phi_{\rm out}}\mid B]=B r_n,
 \qquad r_n\in\mathbb R,\quad |r_n|\ge r_*>0.
\]
Then their mixed first coefficient equals $r_n^2\ge r_*^2$, contrary to (RRP3.2). Matching magnitudes of arbitrary complex coefficients would not suffice for this conclusion, and is not asserted.

This is a full-class actual-law restriction. It does not assume that either individual phase is Markov or independently equilibrates. It extends the earlier affine-time-space MF cancellation to the regular frequency chirp in (RRP3.1).

## RRP4 — What remains for an almost-lossless relay

A velocity-only self-sustaining majority gate is covered by RRP1, regardless of the number of radial microbits. A simple independently biased input/output focus pair is covered by RRP3 even after the natural frequency adjustment. Neither gives a construction of a persistent initial-position label.

A candidate could still try to use strongly correlated phase arrays, retaining spatial information throughout the read interval. RRP3 alone does not control all their information: two phase variables can have a Haar sum while sharing other correlations. Nor does weak convergence of phase laws automatically control arbitrary measurable decoders exploiting finer correlations. Those stronger inferences are not made here.

The remaining task is an actual same-kernel correlated relay with vanishing loss, or a full-class estimate proving a nonzero loss independently of all such correlations. Neither is established in this note. The exact target remains unresolved.
