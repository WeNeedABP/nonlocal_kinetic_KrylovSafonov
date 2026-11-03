# Independent audit of the bounded-alive near-endpoint spatial trace

Date: 3 November 2026. Auditor: /root/intrinsic_pairing.
Source: `alternative_bounded_alive_spatial_trace_near_log_endpoint.md`,
`05940f0e05aa4980508ae862a37c20d92e6c699e`.
Verdict: **NO_GAP_FOUND in its stated ordinary alive scope.**

The complete BAT, PST and HCT notes were read. The capped-source
principle is inherited; the bounded-alive global trace is the
scope refinement checked here.

## 1. The source clock and POSTerror remain original

The factor \(H_{s-}\) is predictable for a genuine stop, including
at a source-caused death. The receiving weight is at most one by
the original full lower row bound, and its weighted intensity is
at most the fixed \(a_L\). Thus PST's weighted-jump exponential
bound applies unchanged. The cap functional is at most \(n+1\)
pathwise even if infinitely many small source weights are present.

The original martingale continues after the stop. Its optional
POSTvalue identity therefore gives the explicit
\(C(n+1)\alpha\) receiver error with no hidden cap-dependent
constant. At a source that causes death, this identity still tests
the true original POSTprofile. It is not restricted to surviving
newborns.

Forward compensation factors out the PRE alive/cap flags. Since
\(|V_t|\le L\) on the alive law at Lebesgue times, the exact receiver
average \(q_L(t,X_t)\) in BAT10 follows. No Markov law conditioned
on survival has been introduced.

## 2. The classifier and all discarded flags are paid

With
\(\theta_S=\min(S,c_*/\alpha)\) and
\(\epsilon=\alpha\theta_S/[16(1+\sigma)]\), the original sharp
spatial modulus gives
\(r_\epsilon\ge c e^{-\theta_S/4}\).
The outgoing deterministic displacement \(hL\) is smaller than
this scale for a fixed sufficiently large \(S_0(L)\), since
\(\theta_S\le S\).

For any fixed \(0<\kappa<\sigma\),
\(a\le C_1h^\sigma\) implies
\[
 \mathbb P(|N_a|>r_\epsilon/8)
       \le C e^{-\kappa S+\kappa\theta_S/4}
       \le C e^{-3\kappa S/4}.
\]
The same nearest-set classifier as PST is measurable. Its receiver
error alone is divided by \(\epsilon\). The saturated source flag
and the independent-noise failure are discarded separately before
that division. There is no remaining high-velocity event on the
ordinary alive population. These facts give exactly BAT13.

## 3. The growing-cap optimization is uniform

For
\[
 n=\left\lceil C_2{\log(e+\theta_S)\over
                              \log\log(e^e+\theta_S)}\right\rceil
\]
and fixed sufficiently large \(C_2\), the elementary asymptotic
\(n\log(n/(eB))\ge2\log\theta_S\) holds beyond a fixed threshold.
Thus the source tail is at most \(\theta_S^{-2}\), while
\((n+1)/\theta_S\le C F(\theta_S)\).
The noise term is smaller. Constants depend on the fixed
alive velocity bound and source data, not on \(\alpha,S\).

For \(S>c_*/\alpha\), the proof uses the same capped tolerance
and actual displacement estimate directly. It does not need
monotonicity in the outgoing shear. The stated two-term bound
\(F(\min(S,c_*/\alpha))\le F(S)+F(c_*/\alpha)\) is immediate,
as the left side is one of the two terms.

Finally,
\(2^{j(1-\gamma)}F(2^j)\lesssim
  2^{-j\gamma}j/\log j\), so the numeric dyadic series converges
for every \(\gamma>0\). This is only a trace input. The note
correctly leaves the physical score and genuine spatial dyadic
increment requirements open, and makes no copied-current sign
or unrestricted target claim.
