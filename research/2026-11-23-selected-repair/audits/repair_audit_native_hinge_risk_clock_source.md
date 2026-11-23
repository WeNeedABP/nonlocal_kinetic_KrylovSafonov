# Independent audit of the native hinge risk/source clock

Date: 23 November 2026 UTC. Auditor: `/root/established_results`.
Target: HSC37,
`notes/challenge_native_hinge_risk_clock_source_coercivity.md`.
Exact target Git blob: **b7ad61c47019505de5c6af6aaadebc68486d02f9**.

## Verdict and scope

**NO_GAP_FOUND** in the weighted native risk/source inequality S6--S10,
its conditional fine-age absorption, or the same-law two-gauge lower
bound S13. This is an auxiliary and conditional result. It does not
prove entrance into the fine activation interval, remove the barrier
clipping at H, or establish the unrestricted regularity target.

The entire target was read, together with NSC37
`3c25002c75675c48ebf4cf181153d97e07787417`, NSW37
`59ca6151c39788bde28fa586a393c528bc168920`, HPE37
`988fa0496328671ae425faede1f9ee56f8c767c1`, and LGR37
`68b66e5173ba296d528dba77fa4dbf2a2f27c958`. The independent NSW
audit `9579fa607eb6fbcf216885d415bf23ee980454e4` and LGR audit
`1fd41ee64c6c58e794e37e3ded763f8bd81f12b4` were also read.
The full NCF/CFC receiving, Gaussian-noise, and covariance sources
and their matching audits had been read earlier in this run.

## 1. The extra risk weight supplies the correct source marginal

The balanced hinge pair has one-slot marginal K P_i dmu dy and
P_0+P_1=2-(h_0+h_1)/L on its support. Consequently multiplication
by P_0+P_1 gives a measure Xi of total mass exactly F_N, supported
on h_0+h_1<2L. Its one-slot marginal is at most 2 K P_i dmu dy.
The pointwise inequality P_i<=2(1-h_i/(2L))_+=2a_i is valid for
every theta in [-1,1], including hinge thresholds. Thus Xi_i is
bounded by 4 a_i K dmu dy, exactly as asserted in S4.

This bound is strong enough for the observation-centered Student
receiver calculation. The sender's own Gaussian-noise polynomial
can be integrated against a_i J_i before averaging the observer.
The remaining coefficient is C tau E[g_N^(sigma/2) Q_N^(sigma/2)],
which is finite by the stated mixed covariance moments. In particular,
the proof does not discard a posterior/noise correlation in J_i,
or replace the pair by an independent physical two-particle law.

## 2. Compression and the double logarithm

The same marginal bound gives uniform Gaussian exponential moments
of each slot's own noise. Cauchy--Schwarz is sufficient for the joint
noise; no independence of the slots is needed. Fixed-exponent Holder
with the positive and inverse covariance moments permits the clock
multiplier W_N=g_N^(sigma/2). On the normalized measure W_N Xi_N,
the exponential moment first bounds the mean noise/covariance size
by C log(C/F_W), and Jensen applied to its logarithm gives the stated
F_W log(1+log(C/F_W)) error. These are the same two legitimate
normalizations as in NSW, now with the stronger a_i marginal.

The original cap heights satisfy f_i<=h_i and h_0+h_1<2L on Xi.
Therefore M_W<=2L F_W, and the coefficient 4L in S7 correctly
includes the factor 2 in the native receiving bound. The leading
barrier remains min(H,[a_* log(1/tau)-C_*]_+); no infinite-height
barrier is substituted for it.

The trial theta=0 gives F_N<=1 because the complementary caps allow
at most one nonzero source feature and that feature is at most one.
Cauchy--Schwarz then gives Fbar^2<=F_W E[W_N^-1 F_N]<=C F_W.
The required inverse-clock moment is a positive covariance moment.
This proves S8 without any monotonicity or covariance independence
assumption. Since the error is a double logarithm, this quadratic
comparison is sufficient for S9 and hence S10.

## 3. Conditional absorption and same-law gauges

Under Fbar>=c_0 tau^p with fixed positive c_0,p, the logarithmic
correction in S10 grows only as log log(1/tau). In the explicitly
unclipped range a_*log(1/tau)<=H, its positive bracket eventually
dominates any fixed multiple of L/(R delta_src). This gives S12
with the exact retained source (R delta_src/L) J_a. Taking epsilon
strictly below one leaves a nonnegative complete LGR current; the
joint and finite-copy reserves used by LGR are not reused here.

For the two-gauge argument, Gbar>=0 follows from the complementary
caps. Positivity of Fbar-R_hi Gbar and R_hi>=2R_lo imply
Fbar-R_lo Gbar>=Fbar/2. LGR is an inequality on every feasible law,
so both gauges may be evaluated on the SAME physical law, heights,
observer and hinge decision. No second optimizer or second history
is silently introduced. Its clock bound then gives
dF_Rlo>=-(2C/tau)F_Rlo dt, whose integration has exactly the power
(tau/tau_0)^(2C) in S13. The reasoning stops at the first zero of
the larger gauge and remains valid at its positive-age continuous
limit.

## 4. Limitation that remains essential

The argument prevents a later first zero only if the larger gauge
has already reached the activation band while positive. The coarse
gray estimate does not prove that premise: larger L improves its
coarse charge while delaying the native logarithmic activation.
The target explicitly states this unresolved interval and the H
clipping restriction. This audit supplies neither the missing
activation estimate nor a complete target proof.
