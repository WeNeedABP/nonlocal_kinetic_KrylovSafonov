# Independent audit of high-rate seeded source refit

Date: 2026-11-10 UTC. Auditor: /root/transport_alternative.

**Source audited:**
`notes/high_rate_seeded_reset_total_variation_and_uniform_source_refit.md`
(HST), exact Git blob `4f6bd2a92baa18b9baa033985f7d40865440438a`.

**Verdict:** NO_GAP_FOUND in HST3--19 and their stated bounded-observable
scope. The all-observation comparison is between the actual tagged law and
its actual descendant cohort. The spatial source pairing requires a
spatial-only channel. Neither assertion identifies the instantaneous product
source or transfers an unbounded curvature functional.

## 1. Independent reconstruction of the inverse-intensity weight

Let \(N\) have positive predictable intensity \(\lambda_t\) in the
full filtration including the initial tag and birth coordinates. For
\(M=N-\int\lambda\,dt\), the proposed positive shot weight satisfies
\[
 d(L_h-1)=-(L_h-1)dt/h+dM_t/(h\lambda_t),\qquad L_h(0)=1.
\]
The jump increment uses the pre-jump intensity. Its compensated stochastic
convolution has second moment
\[
 E|L_h(t)-1|^2=h^{-2}\int_0^t e^{-2(t-s)/h}E[\lambda_s^{-1}]ds.
\]
This follows from the compensated-count isometry, whose integrability is
exactly the stated inverse-intensity assumption. Conditional expectation
given the initial sigma-field gives \(E[L_h(t)\mid\mathcal F_0]=1\).
Thus initial colors and observed birth fibers preserve their masses; no
independence of the count and the phase is needed. The positive seed gives
the componentwise domination with factor \(e^{-t/h}\).

At CAC's cap event the intensity in the increment is still the high
pre-event intensity. Later increments use the restored low intensity. This
keeps all cap memory and all postcap events in the same formula.

## 2. Arbitrary common observations and Brier refit

On a joint path/observation space, the colored Radon--Nikodym derivative is
\(dQ_i/dP_i=E[L_h\mid O,I=i]\). Jensen therefore gives the colored
\(\chi^2(Q\mid P)\) bound by \(v_h=E(L_h-1)^2\). Cauchy--Schwarz
then gives the sum-norm total-variation bound \(\sqrt{v_h}\), since
the total incoming mass is one. For a finite homogeneous cohort the same
argument scales with its mass; it does not divide by a small color mass.

The positive seed makes the posterior \(B=dQ_1/dQ\) a legitimate
\(P\)-almost everywhere comparison decoder, without using that seed as
an inverse quantitative bound. If \(b=dP_1/dP\), least squares gives
\[
 F=\int|b-B|^2dP=P(\ell_B-\ell_b)
          \le(P-Q)(\ell_B-\ell_b),
 \quad \ell_c(i,o)=(i-c(o))^2.
\]
Since \(|\ell_B-\ell_b|\le2|B-b|\),
\(F\le2\sqrt{\chi^2(Q\mid P)}\sqrt F\), and hence
\(F\le4v_h\). This verifies the quadratic refit bound, including
the zero-risk cases. Separately, bounded optimal-decoder comparison gives
\(|r(P)-r(Q)|\le\|P-Q\|_1\).

These estimates are uniform over the entire family of common channels,
including parameter-dependent channels and the identity. They require no
regularity of posterior densities. They do not give total variation from
the actual law to a reset product law.

## 3. Exact source direction and its scope

Apply the product rule to \(L_h\psi(X_t)1_{\{I=i\}}\). Position is
continuous at every designated reset, so the inverse intensity cancels the
reset compensator and gives the spatial source
\[
 \partial_tn_{h,i}+\operatorname{div}G_{h,i}=(m_i-n_{h,i})/h.
\]
For a general phase test, the jump cross term instead uses its postreset
value; the source is \((\mu R-\nu_h)/h\) on the augmented state.
In particular the reset changes the cap count there. HST correctly retains
this distinction.

A fixed spatial-only copy sends that source to \((P-Q)/h\). The Brier
perspective derivative is exactly
\[
 S=h^{-1}(P-Q)(\ell_B)
       =h^{-1}[r(P)-r(Q)+F(P,Q)].
\]
Boundedness of \(\ell_B\) gives \(|S|\le h^{-1}\sqrt{v_h}\).
For the refined bound, Cauchy--Schwarz under the colored \(P\) measure
and \(\ell_B^2\le\ell_B\) give
\[
 |S|\le h^{-1}\sqrt{v_h\,P\ell_B}
      =h^{-1}\sqrt{v_h[r(P)+F]}
      \le h^{-1}[\sqrt{v_hr(P)}+2v_h].
\]
Time integration proves HST15 with its displayed constants and powers.
The source component is only one part of a current with a moving copy;
kernel derivatives and physical transport have not been included in this
estimate.

A ballistic observation is covered by the ordinary population comparison
in Section 2, but its reset image contains the new velocity. It therefore
does not have the spatial source direction used here. HST explicitly makes
that exclusion.

## 4. High-rate and capped exponents

For constant rate \(a_n\), the variance is at most
\((2a_nh)^{-1}\). The resulting three bounds are respectively
\((a_nh)^{-1/2}\), \((a_nh^3)^{-1/2}\), and \((a_nh^2)^{-1}\).
Thus \(a_nh^3\to\infty\), with \(h\to0\), pays both the copied
source and refit. No exponential seed factor has been used.

For CAC, the event that the low rate has begun by time \(t\) is contained
in the actual cap event by \(T\). Its already checked Poisson-tail bound
therefore gives
\[
 E[\lambda_t^{-1}]
    \le a_*^{-1}[R^{-2}+R^\sigma e^{-c_TR^2}].
\]
Substitution into the exact variance convolution proves HST18. With
\(h=R^{-\gamma}\), the three powers are
\(R^{-1+\gamma/2}\), \(R^{-1+3\gamma/2}\), and
\(R^{-2+2\gamma}\). The range \(0<\gamma<2/3\) is sufficient
for all three. The exponentially rare low-rate paths are paid, not removed.

The estimates coexist with CAC's slow native choice of \(R\). They do
not improve CAC12's separate fidelity-to-modulus ratio or establish a
uniform native noisy trace at polynomial-in-\(R\) spatial scales.

## 5. Remaining distinctions

The weight averages actual descendants, with every later physical jump.
When \(a_nh\to\infty\), most contributing descendants have experienced
many additional resets. The reset-only centered-velocity calibration
\((1+a_nh)^{-1}\) correctly records the loss of memory of the initial
receiver. It prevents an identification with the literal birth normal or
the instantaneous product source.

The uniform estimates apply to bounded risk, refit, and source losses. An
unbounded copy score or full curvature integral still needs its own
moment/payment argument. In particular total variation alone cannot pass
CAC's unbounded curvature budget to \(\nu_h\). HST states this final
restriction explicitly, and the present audit does not remove it.

Evidence used: HST was read completely; SRC and SCF had already been
reconstructed for the SRC and RCM work. CAC's exact frozen candidate was
independently audited in
`transport_audit_capped_broad_source_native_curvature.md`, blob
`62823a554d73ed411bec1f2b03a10f5c180dd49c`. The variance and posterior
arguments above are rederived directly, without importing an uninspected
literature theorem or archived higher-moment claim.
