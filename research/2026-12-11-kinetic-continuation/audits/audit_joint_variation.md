# Review of joint variation and exponent-one covariance

11 December 2026 UTC. Reviewer `/root/gates`.

**CANDIDATE_VERSION**. TJV39 and UPC39,
`tilted_joint_variation_and_unit_power_covariance.md`,
Git blob `d882bbe93a5650eb5d94765f82966a2c5df3a938`.
The notation comes from FRT39, `finite_receiver_transfer.md`,
`3bc221cbfe11a5056e071545d7308b4f631c0d82`.

**REVIEW_MODE_AND_ACTUAL_PROVENANCE**. Separate worker in the same
project. I read the frozen local file, checked the Git hash and
reconstructed the estimates against the prior sources. This is a
written review.

**VERDICT**. NO_GAP_FOUND for (1)–(3) with the normalization below.

**ISSUES**. The phrase before (11) concerning the density is ambiguous.
For \(M_1>0\) the probability measure is \((W_1/M_1)dB\).
Its density with respect to \(dB/U\) is \(U W_1/M_1\).
The calculation in the note includes the needed \(M_1\log(U/M_1)\)
term, and (11) is valid. I give the normalized calculation explicitly.

**SCOPE_CHECKED_AND_NOT_CHECKED**. The variation and Fisher bounds
hold at each positive covariance for finite tagged priors with two
positive masses. The path derivative in (3) assumes compact support
and the cited positive parameter bands, with fixed prior,
\(k\) and \(\Sigma>0\). At an endpoint use the derivative from the
admissible side. No derivative at \(p=0\) is used. Neither an extra
change of \(\Sigma\), a prior variation, the physical current, nor
a stopped death current is covered. Equation (3) is a one-sided
upper bound on the log-power derivative, without an assertion of
its sign.

## Exact source checks

The following inputs are from `research/2026-11-24-two-slot-reserve/notes/`
at `7d34b41dbbc504cb095077e75e19969dcf56d579`.

- WCM38, `transfer_weighted_carrier_moreau_exact_current_and_law.md`,
  `907571e07a7901c9c772233e6f7481659d82c686`, W1–W6.
- GEM38, `reserve_one_hot_gap_entropy_and_influence_moments.md`,
  `89dda5e0947580561628fca950defa862ca0d020`, G1–G7.
- PKD38, `reserve_one_hot_parameter_derivatives_and_noise_entropy.md`,
  `9f06ff6f2bf7212fd538c4f03fc50f2335a59066`, P1–P3, P6–P8 and P11–P12.
- LSE38, `transfer_loss_entropy_retaining_source_information.md`,
  `4bc6bc1803592b20c33d952bcb3103470cab035e`, L1–L2.
- FLI38, `root_full_finite_prior_joint_loss_fisher_identity.md`,
  `3362ad4e91d028ac7be7b992b7ab5979be2dfb5a`, F1–F5.
- GCB38, `transfer_joint_loss_covariance_and_gap_relative_fisher.md`,
  `26251e18163364817e3f8b8973278a0a7368cd71`, C5, C7 and C15–C17.

I checked the scope of the associated PKD, LSE, FLI and GCB reviews,
respectively `189d424cab813b405e3c4d6ba050df297ad9f666`,
`fea73146a8d28561c64aa08e08d1527fa9983abb`,
`fd1e4d07f2b186541bb0cd2950f4247616365210` and
`de5150f25792ed5b1090cc74eb0768cc5917e47e`.

## Marginal tests recover a joint discrepancy

Let \(dB=\nu_i(dz)K_\Gamma(y-z)dy\) with the tag retained,
\(U=\int dB\), \(P\,dy\) its output marginal, and
\(\xi=\Gamma^{-1/2}(y-z)\). For \(m=2/p\), \(0<p\le1/4\),
\(k\ge1\), \(t_0=k/(k+1)\), let the optimal source be \(t_0 b_i\).
Put \(R_i=K_\Gamma*(b_i^m\nu_i)/P\), \(g_i=R_i^p\),
\(g=g_0+g_1\), \(\chi=b_i^m R_i^{p-1}\) on tag \(i\).
Here \(Z\) is the optimized gap and \(0<Z\le U\).

The source density of the tilt relative to \(\nu_i\) is
\(a_i=b_i+k b_i(1-b_i)\). Thus
\(\int |a-1|d\nu\le2Z\) by \(\int(1-b)d\nu=Z/k\).
The tilted output marginal on tag \(i\) is \(P g_i\).
For the base fraction \(\tau_i=K_\Gamma*\nu_i/P\), conditional
power means give \(g_i\ge K_\Gamma*(b_i^2\nu_i)/P\).
The sum of negative discrepancies is at most \(2Z/k\) and the signed
sum \(I-U\) is at most \(Z\), where \(I=\int\chi\,dB\).
Hence \(\sum_i\int P|g_i-\tau_i|\le5Z\).

These marginal bounds alone would not imply a joint variation bound.
The extra property is \(\chi=e^{Y-X}\), where
\(X=-m\log b_i\) depends only on sender and tag and
\(Y=-(1-p)\log R_i\) only on output and tag. Both are nonnegative.
For a bounded nondecreasing \(F\), integration of
\((\chi-1)(F(Y)-F(X))\) therefore lies in
\([0,7Z\|F\|_\infty]\). Testing \(F=\min(\cdot,2r)\) bounds the
integral of \((1-\chi)_+^2\) over \(r\le X\le2r\) by \(14rZ\).
The same band's mass is at most
\(Z/[k(1-e^{-pr/2})]\le C Z/(kpr)\) for \(r\le1/p\).
Cauchy costs \(C Z/\sqrt{kp}\) per band.

Write \(A=\log(eU/Z)\), \(B_*=1+A/\sqrt{pk}\),
\(\delta=pB_*\). The interval from \(Z/(U\sqrt{kp})\) to
\(1/\sqrt{kp}\) uses at most \(CA\) bands whose left endpoints
are at most \(1/p\). Below this interval \((1-\chi)_+\le X\);
above it the mass bound at the upper endpoint suffices. These
bounds also apply when the endpoints coincide. Adding \(I-U\) to
twice the negative part gives \(M_1=\int|\chi-1|dB\le C B_*Z\).

## Most fragile step reconstructed — the leading entropy coefficient

Use the conditional source entropy
\(T=\int\chi\log(b_i^m/R_i)dB\) with respect to the full tagged
base posterior. It is nonnegative and
\(pT\le E=\sum_i\int Pg_i(-\log g_i)\le10ZA\) by PKD and GEM.
All integrals are finite, as also follows from \(a_i\le(k+1)b_i\)
and boundedness of \(-b_i\log b_i\). Since
\(\log\chi=\log(b_i^m/R_i)+\log g_i\), the generalized tilt entropy is
\(G=T-E-I+U\le T+Z/k\). Here \(I-U\ge-Z/k\) follows directly
from \(a_i-1=(1-b_i)(k b_i-1)\).

Let \(W_1=|\chi-1|\). On \(W_1>1\) use monotonicity of
\(\phi(x)=x\log x-x+1\) on \([1,\infty)\) to get
\(W_1\log W_1\le\phi(\chi)+W_1\); on \(W_1\le1\) the left side
is nonpositive. Consequently the correctly normalized entropy test,
with \(0<\epsilon\le1/2\), gives
\[
 (1-\epsilon)\frac p2\int W_1|\xi|^2dB
 \le p\left[
 G+M_1+M_1\log(U/M_1)+\tfrac n2 M_1\log(1/\epsilon)\right].
\]
Indeed the probability reference has a standard Gaussian noise
marginal and the relative entropy times \(M_1\) equals
\(\int W_1\log W_1dB+M_1\log(U/M_1)\). For \(M_1=0\) the bound
is direct. The positive logarithmic mass term is at most
\(C B_*ZA\) by splitting at \(M_1=Z\) and using monotonicity of
\(x\log(eU/x)\) up to \(U\).

Taking \(\epsilon=\min(1/2,\sqrt\delta)\), the excess over
\(pT\) from dividing its coefficient by \(1-\epsilon\) is at most
\(2\epsilon pT\le20\sqrt\delta ZA\).
The other costs are bounded by \(C_n(\sqrt\delta+\delta)ZA\),
including \(npM_1/2\) from centering. This proves
\[
 \frac p2\int(\chi-1)(|\xi|^2-n)dB
 \le pT+C_n(\sqrt\delta+\delta)ZA.
\]
This retains coefficient one without using the forbidden Gaussian
moment at exponent \(1/2\). Taking instead \(\epsilon=1/2\) gives
\(p\int W_1|\xi|^2dB\le C_n(1+\delta)ZA\).

## The ordinary centered output moment and the final derivative

Let \(W_2=|\chi-g|\). Its output marginal density relative to \(P\)
is bounded by \(2g\le4\), and its mass by \(C B_*Z\) by the joint
and output bounds. Write \(D=\Gamma^{1/2}\nabla_y\) and
\(m_P=D\log P=E_B[-\xi\mid y]\). Conditional Jensen gives
\(\int P\exp(|m_P|^2/4)\le 2^{n/2}U\). A weight of mass \(M\)
and density bounded by 4 relative to \(P\) therefore integrates
\(|m_P|^2\) to at most \(4M\log(4\cdot2^{n/2}U/M)\).
Applying the preceding mass split yields
\(p\int W_2|m_P|^2dB\le C_n\delta ZA\).
Similarly \(|g-1|\le1\) has mass at most \(5Z\), so
\(\int|g-1||\xi|^2dB\le C_n ZA\). By \(W_2\le W_1+|g-1|\)
the corresponding tilted bound is
\(p\int W_2|\xi|^2dB\le C_n(1+\delta)ZA\).

Direct quotient differentiation gives
\(Dg=p E_B[(\chi-g)(-\xi)\mid y]\). Using the Gaussian Hessian,
\[
 \int(g-1)(|\xi|^2-n)dB=-\int Pm_P\cdot Dg\,dy .
\]
A cutoff at whitened radius \(R\) costs at most \(C\sqrt n\,U/R\)
since \(g-1\) is bounded. The right side is absolutely integrable
and bounded by \(C_n\sqrt{\delta(1+\delta)} ZA\) by Cauchy using
the two \(W_2\) estimates. This signed calculation prevents an
order-one ordinary-noise cost at small \(p\).

In FLI the output ratios are \(t_0^mR_i\). Taking the trace, the
source-only terms vanish against \(|\xi|^2-n\), leaving precisely
\[
 V=t_0\int[(1-p)(g-1)+p(\chi-1)](|\xi|^2-n)dB,\qquad
 V=t_0p(1-p)\sum_i\int Pg_i|D\log R_i|^2 .
\]
This uses the static finite-prior identity. Combining the two
centered estimates gives the claimed (2). For the separate derivative
statement, on the common PKD/GCB positive band the fixed-covariance
derivative is \(-t_0 T\) in \(p\) and the covariance derivative in
direction \(\Gamma\) is \(V/2\). Since
\(d(p\Sigma)/d\log p=\Gamma\), the net log-power term is
\(V/2-t_0pT\). This proves (3) in precisely that scope.
