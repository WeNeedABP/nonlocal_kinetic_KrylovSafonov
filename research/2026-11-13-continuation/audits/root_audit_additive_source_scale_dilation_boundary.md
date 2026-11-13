# Root audit: exact additive-source dilation boundary

Date: 2026-11-13 UTC. Auditor: /root.
Source: notes/additive_source_scale_mixture_and_exact_dilation_boundary.md,
SMD v1, Git blob f06df238881bcb874ec340cc80349b9866f0b083.
Verdict: NO_GAP_FOUND in the stated bookkeeping identities and static
calibrations. No actual-age source estimate or target result is certified.

## 1. Observation and derivative

I read the complete source. The output is
O=X_(L-tau)+tau V_(L-tau)+tau lY+W_tau, with immutable I and the
original birth record retained. On the diagonal c=L-tau, transport
contributes -V while the derivative of tau V contributes +V.
The remaining fresh-velocity contribution is lY. At fixed c,tau its
scale derivative is tau Y, so it is exactly (l/tau)partial_l of the
prior. The binary perspective chain rule is linear in the prior current,
which proves the stated decomposition of the risk derivative. C_l
retains every other current and has not been estimated. Positive floors
or the stated smooth/localized calculation justify the chain rule.

## 2. Moving boundaries and normalization

For l_-=a tau^b and fixed l_0, integration of the dilation gives
[B_(l_0)-B_(l_-)]/tau. Differentiating the lower limit subtracts
b B_(l_-)/tau. Thus M'=int C_l dl/l+
[B_(l_0)-(1+b)B_(l_-)]/tau. Since Z'=-b/tau, the quotient derivative
adds +bF/(tau Z), exactly as SMD6 states. In particular the upper
boundary is positive and cannot be omitted. For b=1/sigma the
normalization coefficient has leading constant one in
1/[tau log(1/tau)].

The unconditional averaging inequality is only
average(l^-sigma B_l)<=l_-^-sigma average(B_l). The improved factor
1/Z requires the stated monotonicity of B_l. Opposite monotonicity of
l^-sigma and B_l proves SMD9 by the two-variable covariance identity.
A scaled family of arbitrary even densities is not automatically
ordered by independent convolution; the note does not assume otherwise.

## 3. Static calibration and changing the fine face

For fixed distinct anchors, V=0, and no copy, the posterior risk depends
only on delta=tau l. A nearest-anchor error is bounded by
P(|Y|>=c/delta), hence by C delta^p for any available positive p moment.
Binary Bayes risk is no larger than classification error. This proves
the finite logarithmic fine integral near delta=0; the remaining
compact scale interval is bounded.

The substitution u=-log(tau l) gives exactly SMD12 and its two endpoint
derivatives. Its decay is consistent with the fine budget because the
upper boundary supplies that decay. This is a calibration outside the
full native dynamics, explicitly not a target counterexample.

For a moving upper endpoint R/tau, 1/tau+l_+'/l_+=0. The scale integral
now reaches the fixed spatial radius R. Its limit is finite and strictly
positive for the stipulated positive smooth noise density: both shifted
anchor likelihoods are positive at every positive noise scale. Division
by Z~(1+b)log(1/tau) therefore gives the stated critical 1/log decay,
whose logarithmic-scale integral diverges. The old fine budget really
has changed.

## 4. Remaining scope

The proof does not identify an instantaneous additive prior with an
actual positive-age population. It retains the birth/current mismatch,
the complete harmonic jump square, and the score-propagation question.
SAC's counted fidelity does not remove any of those terms. The source
correctly parks only the incomplete scale-mixture argument, not all
possible actual-age mixtures or the original Holder estimate.
