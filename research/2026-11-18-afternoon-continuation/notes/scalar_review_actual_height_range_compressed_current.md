# SC-RHC30-A1 — Independent audit of the actual-height-range compressed current

**18 November 2026.** Source: RHC30 version 1, exact blob
`5542ec3c38c7dcca88b003870e9fe1609bdf55b1`,
`forecast_actual_height_range_compressed_native_current.md`.
Supporting exact compressed-current source: HVP30 v2
`13ea526615e62a32e0ded1a95a449a7b86fa2fc0`.

**Verdict: NO_GAP_FOUND in the stated native range inequalities, full stable affine calibration, and actual first-variation height moments.** No general-population copy coercivity is proved.

## 1. The actual one-sided increment constraint

The global lower receiving-height bound \(\widehat H(z')\ge-B_\alpha\) gives, with \(\delta>0\),
\[
 U_z=(\widehat H(z)+B_\alpha)/\delta\ge0,\qquad
 u(z,w)=-[\widehat H(z_w)-\widehat H(z)]/\delta\le U_z.
\]
This applies to every actual receiving mark, not merely a surviving mark. The deterministic bound must retain its physical-horizon and classical-limit dependence, as the source does.

For \(\psi(s)=e^s-1-s\), writing \(x=u+a\) gives
\(e^{u+a}-1-u=a+\psi(x)\).
The constrained interval is \(x\le U+a\), whose closest point to the unconstrained minimizer zero is \(\min(0,U+a)\). Thus the exact infimum is
\[
 a+\psi(-(-U-a)_+).
\]
For the even pair \(a_\pm=L\pm D\), choosing the smaller \(a_\pm\) proves the additional reserve
\[
 {q\over2}\psi(-(|D|-L-U)_+)
\]
beyond \(qL\).

## 2. Sharing the same native expression with the curvature clock

HVP gives the lower bound \(qL+qj_\rho(L)\) for the complete paired expression with clock \(\kappa|u_++u_-|\), where \(\rho=2\kappa/q\le1/2\). Applying that estimate to one half of the whole expression preserves the same \(\rho\). Applying the range estimate to the other half and discarding only its nonnegative half-clock yields exactly
\[
 qL+{q\over2}j_\rho(L)
    +{q\over4}\psi(-(|D|-L-U)_+).
\]
Both contributions arise from the same actual increments; there is no attempt to realize separately minimizing receivers. The signed \(qL\) remains present. In particular a phase-dependent row cannot be canceled using the constant-row Jensen identity.

## 3. Affine profiles and complete stable tails

For \(a_\pm=\pm\xi\cdot w\), the new reserve is the full integral of
\(\psi(-(|\xi\cdot w|-U)_+)\).
Rotation, transverse integration, and \(s=|\xi|\,|w_1|\) reduce it to
\[
 c_{d,\sigma}|\xi|^\sigma
   \int_U^\infty\psi(-(s-U))s^{-1-\sigma}\,ds.
\]
At \(0\le U\le1\), the integral is bounded above by the \(U=0\) integral and bounded below by its part on \([2,3]\). For \(U\ge1\), the bound \(\psi(-t)\le t\) gives
\[
 \int_U^\infty(s-U)s^{-1-\sigma}ds
 ={U^{1-\sigma}\over\sigma(\sigma-1)}.
\]
The interval \([2U,3U]\) gives the matching lower bound because \(\psi(-t)\ge ct\) for \(t\ge1\).
Hence the source's equivalence
\[
 |\xi|^\sigma(1+U)^{1-\sigma}
\]
is correct for \(1<\sigma<2\), including \(\xi=0\). For \(0<\sigma\le1\), the far tail diverges at every nonzero \(\xi\) and finite \(U\), exactly as stated. This extended-current example imposes no affine-tail assertion on actual bounded compressed profiles.

## 4. Actual posterior-weighted height moments

Write \(g=g_*e^{-U}\), \(\nu_i=g\mu_i\). For each \(0\le\eta\le\omega_i\le1\), Hölder with respect to the positive, generally unnormalized kernel measure \(K_r(y,z)\mu_i(dz)\) gives
\[
 \int K_r\,d\nu_i\,e^{\eta U}
 \le g_*^\eta Q_i^{1-\eta}P_i^\eta.
\]
Multiplying by \(F/Q_i\) leaves powers
\[
 Q_i^{\omega_i-\eta}Q_{1-i}^{\omega_{1-i}}P_i^\eta,
\]
all nonnegative and summing to one. The ordinary output Hölder inequality therefore bounds the integral by
\[
 g_*^\eta V_i^{\omega_i-\eta}
 V_{1-i}^{\omega_{1-i}}M_i^\eta.
\]
Nonnegative age integration supplies the stated factor \(A_I\). This directly proves the estimate under the actual \(C_i\,d\nu_i\) first-variation measure, without transporting a height-tail event through an observation posterior.

Markov's inequality gives the exponential tail estimate. The elementary maximum
\(\sup_{u\ge0}u^ke^{-\eta u}=(k/(e\eta))^k\)
gives all positive polynomial moments. Endpoint powers and zero-color limits are treated by restriction/continuity, as declared.

The estimate is absolute in the original masses. It does not normalize by the overlap, and it does not control a Gaussian score-weighted high-\(U\) tail. Those scope qualifications are essential for any later use.

## 5. Consequence and open bridge

RHC restores an actual piece of native information that HGO's separate unconstrained minimum removed: a sender with moderate \(U\) cannot compensate a strongly negative receiving log-dual increment by an arbitrarily positive \(u\). It also supplies an honest way to discard large \(U\) at the unadorned first-variation weight. A proof relating the retained reserves and signed contrast to the complete Gaussian copy for arbitrary actual populations is still required.
