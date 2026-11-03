# Independent audit of the linear-width critical information bands

Date: 3 November 2026. Auditor: `/root/communication`.
Verdict: **NO_GAP_FOUND in the exact alternate-copy scope.**

Read completely: LCB,
`pairing_linear_width_critical_information_bands.md`,
`29af871b558691ec45387ccd7e4bcad5c6adc7ae`; BAT,
`alternative_bounded_alive_spatial_trace_near_log_endpoint.md`,
`05940f0e05aa4980508ae862a37c20d92e6c699e`; and HCT,
`../2026-11-02-evening/root_local_spatial_trace_higher_clock_cap.md`,
`3ef54b65fbe7918bba6f1510718d269112249297`.
The HMI/NPA proofs and required copy-weight and common source-atom
conventions were independently reconstructed in the preceding
communication receipts.

BAT uses one fixed receiver ball because the genuine alive
velocity is bounded. Its source cap has weighted jumps at most
one, bounded predictable rate, and a Poisson exponential bound.
The original martingale's optional POST identity bounds the
capped receiver error by exactly a constant times
\((n+1)\alpha\). A source that causes death still contributes
its original POST value under the PRE alive flag. Dividing only
that good-source error by the classification tolerance gives
\((n+1)/S\); the saturated-clock and noise flags are discarded
separately. Choosing \(n\asymp\log S/\log\log S\) gives the
displayed \(F(S)\), uniformly through its stated sharp range.
The stable-width observation \(X+hG\) has noise time \(h^\sigma\)
and lies in BAT's exact wedge. No latent shear is present here.

At fixed physical population, binary risk decreases as \(S\)
increases. Two half-intensity stable copies have widths
\(\vartheta h\), \(\vartheta=2^{-1/\sigma}\). Therefore the
HMI conditional variance is exactly
\(f(S)-f(S+\log(1/\vartheta))\), a decrement of the SAME
spatial risk. The fixed bounded velocity readout and relative
score \(C/h\) give LCB2 after Cauchy--Schwarz in space/time.

On a logarithmic band \([S,2S]\), the risk integral is at most
\(S f(S)\). The decrement integral is at most \(qf(S)\),
\(q=\log(1/\vartheta)\), by cancellation of the shifted
intervals and the favorable final interval. This also holds on
a truncated last band. Consequently the absolute physical work
against \(dh\) is at most \(C\sqrt S f(S)\). Only its left
endpoint needs the BAT bound; no unproved estimate beyond the
sharp range is inserted for the right shifted argument.

The series \(\sum_j\sqrt{2^jS_0}F(2^jS_0)\) is bounded by
\(C\sqrt{S_0}F(S_0)\): the factor \(2^{-j/2}\) dominates
the slowly varying logarithmic ratio. For the coherent mixture,
testing at the original predictor adds \(\eta T\) to risk,
and the finite geometric sum of \(\eta T\sqrt{2^jS_0}\)
costs \(C\eta T\sqrt{S_\alpha}\). These are exactly LCB5--6.
No infinite microscopic interval at a fixed \(\alpha\) is claimed.

Finally, direct differentiation of
\(h=c_\sigma A^{1/\sigma}z^{1+1/\sigma}\) gives
\[
 dz=C_\sigma A^{-1/(1+\sigma)}
                          h^{-1/(1+\sigma)}dh.
\]
The unpaid extra weight is real and grows exponentially on
logarithmic bands. The proved \(dh\)-current estimate does not
bound the original kinetic \(dz\)-current down to zero copy.
The alternative linear-width directed balance also retains
its nonnegative copy heat and every genuine source/atom face.
LCB supplies the stated auxiliary physical band estimate and
does not establish an EWR sign or the unrestricted target.
