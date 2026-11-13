# Independent audit: one kinetic encoding cohort across a horizon strip

Date: 2026-11-13 UTC. Auditor: /root.
Input: KEH v1, cf61bf93cc5238eb7e4e6928007de590fa7fa7c5.
Supporting checked inputs: KEC v2, 6ed6d26b89f73dc75b5c90474d4dc2bba45447f2; its v1 independent audit 6767146ff37bb6939c1f7405012142afdec22694 and spatial-extension root audit 71619837e4550e539ff88487141d8bf54bbdef66.

**Verdict: NO_GAP_FOUND in the stated auxiliary horizon-strip strengthening.**
This is a written reconstruction, not formal verification. It does not resolve the original target or the fixed-model native covariance obligation.

## Reconstruction

1. The physical source is fixed at X_0=pi T_0 e I, independently of T. The coefficient depends on velocity only, so the same velocity trajectory can be used for the two colors and all observation horizons. The observation changes with T; the actual source, law and initial bit do not.

2. On T in [3T_0/4,5T_0/4], the envelopes a_T(v)=g(v)h(Tv) and their derivatives used by KEC are bounded uniformly. Their positive weighted masses have a positive compact-parameter infimum. The L1 derivative bound on eta a_T gives uniform oscillatory cancellation initially. The same finite-mode generator estimates and one sufficiently small k therefore prove KEH1 uniformly. There is no supremum over unbounded horizons.

3. Initially changing the velocity variable by pi T_0 e/T aligns the two spatial Gaussian kernels exactly. The logarithmic derivatives of eta g and rho are bounded, so their density ratios differ by O(e) uniformly. The exterior factor h(F) cancels in the posterior. The initial posterior is consequently 1/2+O(e), including when the Gaussian width is e^2.

4. With phi_T=pi T_0/T, the two observable phases are A-phi_T/2 and A+phi_T/2. Their signed fair average is exactly
   -sin(phi_T/2) cos(A).
   Here A=V/e-J/(Te)+eZ/T. The full-row J moment makes the phase perturbation vanish uniformly on this T interval. The two endpoint h factors can be replaced by h(TV) with a uniform vanishing error, using their bounded derivative and the same J bound. Thus KEH2 has the stated sign. Since phi_T/2 lies in [2pi/5,2pi/3], the sine is uniformly positive.

5. For the actual finite measure dN=G dP, let m(O)=E_N[1-2I|O]. Then its binary Bayes risk is (N(1)-integral m^2 dN)/4. Conditional Cauchy--Schwarz bounds integral m^2 dN from below by the squared correlation with the bounded displayed observable divided by N(1). The fixed nonzero correlation, the uniform vanishing mass change, and the initial O(e) posterior deviation give a uniform fixed risk drop. Integrating this inequality over any positive-measure subset of the displayed fixed horizon interval preserves that drop.

6. The terminal reward and its Student-natural harmonic field use T_0 only. The reward correctly labels the fixed source positions. KEC's fidelity and full jump-energy estimate therefore apply to this ONE field. The original weighted population for every T satisfies G^T<=g<=C g_S; the bounded-potential source comparison is uniform. This proves KEH4 without defining a different U for each horizon. The sigma>1 spatial future-reward extension is equally shared, but its reward window still shrinks.

## Scope that must remain attached

KEH rules out repairing KEC's proposed structural-uniform, local risk-clock-plus-energy estimate merely by averaging the OBSERVATION horizon over a fixed strip. It does not supply a fixed future reward, an entire native first-source-to-fine chronology, or the selected native sharp profile.

It also does not rule out a bound with a fixed-dictionary constant multiplying the vanishing harmonic energy in BTR-U's order of limits. In this calibration the observation floor and frequency depend on e; constants for that changing model may diverge. The independent KEF computation explains why the displayed periodic sinusoid cannot simply be retained with a uniformly bounded averaging weight on a fixed future interval.
