# Conditional closure with sublinear penalty loss and variable clock exponents

Date: 23 November 2026. Author: /root.
Identifier: **SLC37**.
Claim status: **CONDITIONAL**. The parameter-selection implications below have written proofs. No estimate for the actual selected current is proved here.
Audit status: independent check requested against these exact bytes.

## 1. Exact antecedents and purpose

The antecedent is 22 November GRC36, notes/root_growing_gray_penalty_conditional_closing_criterion.md, Git blob 5482042dcea4c52d92d187dd908da3e384df8b86, in research/2026-11-22-rigorous-transfer/. Its matching audit is blob 2d41f5c36bdc0c5de2ca18b39ff6c6e55a239893. The native geometry and actual law are those of JLD35 (10ec603e4bd4e66118188500458521dd586da1cd), RTO35 (b892602da21bb595d11a16dc13a3cc885e57455c), and CFC35 (9b4d41fb047eb8281481c3d0de39505b6f4ad87a). All were inspected in the preceding explanation/recovery; their original premises remain.

GRC36 gives a clean sufficient criterion with a genuinely R-independent H^(-1) history error and fixed finite clock exponents. It explicitly permits testing other vanishing prefactors in its first-zero inequality. This note carries out that test. A strictly sublinear R loss, including sqrt(R), can be sufficient. Certain controlled growth of clock exponents is also allowed. These relaxations may be used as targets for a current estimate; they supply none of the missing physical/source/observer comparison.

All constants below may depend on the fixed original tuple, fixed B, fixed positive observer-intensity interval and other fixed construction parameters. They may not conceal classical-stage dependence.

## 2. Conditional interfaces and general first-zero test

Fix one terminal T>0 in a fixed compact positive terminal band. For each admissible pair H,R with R large and L=H/R large, suppose an actual source-feasible native law and its complete averaged shifted signed functional F_(H,R)(t,T) have been constructed.

Assume the following, uniformly over that parameter regime and over all sufficiently accurate classical stages.

(A1) F is continuous on [0,T), locally absolutely continuous, or continuous local BV with the stated distributional inequality. Its coarse value is at least z_*>0.

(A2) With fixed positive c_2,C_2, the functional is strictly negative whenever
\[
 0<T-t\le \tau_{H,R},
 \qquad
 \tau_{H,R}=c_2 e^{-C_2L}L^{-\sigma/2}.
 \tag{S1}
\]
One may decrease c_2 so this age lies below the terminal band. This is GRC36's weaker sufficient random-observer strip.

(A3) On the positive set of F, for finite nonnegative \gamma_R,m_R,
\[
 dF\ge-\gamma_R F(T-t)^{-1}\,dt
       -E(H,R)(T-t)^{-m_R}\nu_{H,R,T}(dt),
 \qquad \nu_{H,R,T}([0,T))\le1.
 \tag{S2}
\]
The known coefficient and total-mass bound can be absorbed into E. It must include every adverse excess, material/source and observer term remaining after valid comparisons. This is a hypothesis on the same shifted gauge and same law, not on an isolated repair component.

The thresholds for large R and L must be independent of R,H, or an explicit threshold must be respected in each parameter choice below. An unknown R-dependent threshold in L cannot be suppressed.

Let p_R=\gamma_R+m_R. Continuity and A1--A2 give a first zero t_* with T-t_* >= \tau_(H,R). Multiply S2 by (T-t)^(-\gamma_R), integrate up to that zero, and use the unit mass of \nu:
\[
 z_*\le
 E(H,R)T^{\gamma_R}\tau_{H,R}^{-p_R}.
 \tag{S3}
\]
Every integration is on the positive component before the first zero. No terminal integrability at t=T is asserted or used.

Therefore any legal parameter sequence satisfying
\[
 R\longrightarrow\infty,\quad H/R\longrightarrow\infty,
 \quad
 E(H,R)T^{\gamma_R}\tau_{H,R}^{-p_R}\longrightarrow0
 \tag{S4}
\]
contradicts the native failure family.

The proof of S3 is the same exact integrating-factor cancellation as GRC36. The mathematical content below is the permitted parameter regimes in S4.

## 3. Power loss in R and polylogarithmic loss in H

Suppose p_R=p is fixed and finite, and
\[
 E(H,R)\le C H^{-1}R^a(1+\log H)^b
 \tag{S5}
\]
for a fixed a<1 and finite b>=0. Take
\[
 R=\frac{H}{\kappa\log H},
 \qquad
 0< C_2\kappa p<1-a
 \tag{S6}
\]
when p>0; if p=0 any fixed positive \kappa works.

Then L=\kappa\log H, the coarse penalty R/H vanishes, all fixed thresholds are eventually met, and
\[
 E T^\gamma\tau^{-p}
 \le C'
 H^{a-1+C_2\kappa p}
 (\kappa\log H)^{\sigma p/2-a}
 (1+\log H)^b
 \longrightarrow0.
 \tag{S7}
\]
A negative power of H dominates the displayed fixed logarithmic powers.

Consequences include:

* C sqrt(R)/H is sufficient if its complete-current constants and clock exponents have the required uniformity.
* C(1+log H)/H is sufficient; a logarithmic stopped-history loss need not invalidate closure.
* A fixed R-independent C/H error is the case a=b=0.

No one of these current estimates is established by this parameter calculation.

## 4. General sublinear loss at fixed clock exponents

Suppose
\[
 E(H,R)\le \Psi(R)/H,\qquad
 \Psi(R)>0,\qquad \Psi(R)/R\longrightarrow0,
 \tag{S8}
\]
and p_R=p is fixed. With H=RL, the right side of S3 is
\[
 \frac{\Psi(R)}{R}\,
 e^{C_2pL}L^{\sigma p/2-1}
 T^\gamma c_2^{-p}.
 \tag{S9}
\]

Choose L_n=n. Since \Psi(R)/R tends to zero, choose R_n tending to infinity sufficiently fast that
\[
 \frac{\Psi(R_n)}{R_n}
 \le e^{-2C_2pn}n^{-\sigma p/2-2}.
 \tag{S10}
\]
Set H_n=nR_n. The bound S9 is at most a fixed constant times
e^(-C_2pn)n^(-3), which tends to zero. Both R_n and H_n/R_n tend to infinity.

For p=0 even \Psi(R)=O(R) is sufficient, because S9 is then O(1/L). This does not justify a linear R loss when a strictly positive fixed p is present.

A suitable subsequence with liminf \Psi(R)/R=0 would suffice for the same diagonal construction, provided all the other interfaces hold on that subsequence. The full o(R) condition is a simpler sufficient premise.

## 5. Slowly growing clock exponents

The following version allows a controlled R dependence of the clocks.

Suppose S8 holds, define
\[
 A_R=\log\frac{R}{\Psi(R)}\longrightarrow\infty,
 \qquad
 p_R=o(A_R),
 \tag{S11}
\]
and require all coefficients and mass bounds, including those depending on the chosen clock exponent, already to be included in \Psi(R).

Choose
\[
 L_R=\sqrt{\frac{A_R}{1+p_R}},\qquad H_R=R L_R.
 \tag{S12}
\]
Then L_R tends to infinity. A fixed constant C_T bounds the harmless logarithmic factors from T^\gamma c_2^(-p), since 0<=\gamma_R<=p_R. Taking the logarithm of S3's right side gives an upper bound
\[
 -A_R-\log L_R+
 p_R\left(C_2L_R+\frac{\sigma}{2}\log L_R+C_T\right).
 \tag{S13}
\]
Every positive term after -A_R is o(A_R):

\[
 \frac{p_RL_R}{A_R}\le\sqrt{\frac{p_R}{A_R}}\to0.
\]
Putting x_R=A_R/(1+p_R), one also has
\[
 \frac{p_R\log L_R}{A_R}
 \le \frac{\log x_R}{2x_R}\to0,
 \qquad
 p_R C_T/A_R\to0.
\]
Thus S13 tends to minus infinity, proving S4.

In particular \Psi(R)=C R^a with a<1 permits
p_R=o(log R), subject to the complete envelope and uniform-threshold requirements. This is not permission to insert an unspecified growing clock coefficient into GRC36.

If an application requires L>=L_0(R), one must instead exhibit a choice exceeding that actual threshold while retaining
p_R L=o(A_R) and p_R log L=o(A_R). An uncontrolled threshold can defeat this corollary.

## 6. Vanishing clocks can also compensate a linear penalty loss

A different sufficient regime is
\[
 E(H,R)\le C R/H,\qquad p_R\to0.
 \tag{S14}
\]
Let
\[
 L_R=\bigl(\max\{p_R,R^{-1}\}\bigr)^{-1/2},
 \qquad H_R=R L_R.
\]
Then L_R tends to infinity, p_R L_R tends to zero, and p_R log L_R tends to zero. S9 is consequently bounded by C/L_R times a factor tending to one. It vanishes.

This requires the TOTAL inverse-age exponent p_R=\gamma_R+m_R to vanish. A nonzero fixed inverse-age power m cannot be ignored. No vanishing-clock estimate is proved here.

## 7. Native parameter order and implication for the target

The sharp-failure reduction STF6 (research/legacy-root/notes/2026-10-27a/same_time_sharp_failure_profiles_20261027a.md, blob 13af34dfef791bb2d2ff03f3a6b14ffc1cb20e43) supplies native profiles for every sufficiently small candidate exponent if the target fails at a fixed tuple. Thus the corresponding cap heights H may be chosen along the parameter sequences above. Choose H,R and the finite observer/clock parameters first, then the legal native classical approximation and finite implementation parameters. Every claimed current envelope must be uniform in that later approximation.

RTO permits each predetermined finite terminal exponent. Its existence theorem by itself does not bound constants as that exponent varies; section 5 requires those constants in the actual envelope \Psi.

If A1--A3 with any sufficient regime above were proved for the inherited native failure family, the contradiction would establish existence of some positive structural exponent in the original target through STF. No explicit Hölder exponent, Harnack estimate, or generic density theorem is supplied by this note.

## 8. What remains open

The complete shifted same-law current bound A3 is still unproved. The reduction neither removes source-dependent negative-part selection nor converts an unweighted budget into a weighted one. Any reserve spent on the observer must remain unavailable to a second repair payment unless an explicit remaining allocation is proved.

This note changes the quantitative search target: strictly sublinear R loss, or controlled clock dependence satisfying S4, may suffice. It does not resolve the unrestricted mathematical problem.

