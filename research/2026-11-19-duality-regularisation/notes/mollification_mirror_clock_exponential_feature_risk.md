# Mirror clock carrier and the exponential-feature full-phase classifier

Date: 2026-11-19. Author: kinetic-mollification workstream.
Status: auxiliary positive-integral and native feature-risk estimates.
The full original-current/coarse-face balance remains a separate obligation.

## 1. Inputs and covariance convention

The complete proofs in the following sources were read:

* `mollification_full_phase_actual_clock_history_risk.md`,
  blob `f6fc988984a0e66f1d371c4c5d73feb1272dadf9\), H1--21;
* BGR27 v2,
  `research/2026-11-17-morning-continuation/notes/alternative_binary_gaussian_remainder_and_moving_label_budget.md`,
  blob `bd492bf2be595774ac9e6634a668012f8a67462c\);
* `challenge_binary_remaining_risk_stein_current.md`,
  blob `1d61449623eb0ddcda9c8e98b248b13a41f45d9d\).

The independent audit of the first source is
`duality_audit_full_phase_actual_clock_history_risk.md`,
blob `a67f9f83fe594b66b73292082f88104d3235cbad\).

**Convention precision for H11 of the first source.** A matrix \(C\)
in that note indexes a Gaussian of ACTUAL covariance \(2C\).
Consequently its displayed heat-matrix leverage is twice the leverage
computed using actual covariance. The displayed \(k\) in that paragraph
is a valid upper carrier; it should not be called the literal current
weight without this factor-two convention. H12--H13 are exact for
the stated upper carrier, and all upper estimates in H18--H21 are
unchanged. The present note declares its upper carrier explicitly.

Write
\[
 a=\sigma/2\in(0,1),\quad D_r=\binom{rI}{I},\quad
 M_r(x,v)=(x+rv,v),\qquad \nu(dq)=c_aq^{-1-a}\,dq.
\]
The strictly future clock Gramian and inverse-sheared Gramian are
\[
 \Gamma_r=\int_0^rD_{r-u}D_{r-u}^{T}\,dS_{t+u},\qquad
 \Sigma_r=\int_0^r\binom{-uI}{I}(-uI,I)\,dS_{t+u}.             \tag{M1}
\]
Set \(A_r=\operatorname{diag}(r^{1+1/\sigma}I,r^{1/\sigma}I)\).
Then \(A_r^{-1}\Sigma_rA_r^{-T}\) has one scale-independent law
\(\widehat\Sigma\). Define
\[
 L=\|E_v^T\widehat\Sigma^{-1}E_v\|,\qquad
 \ell_b=\|D_r^T(b\Gamma_r)^{-1}D_r\|
                      =\frac{L}{b r^{2/\sigma}}.             \tag{M2}
\]
H9 of the first source proves all positive moments of \(L\), and all
moments of \(\operatorname{tr}\widehat\Sigma\) of order below \(a\).

## 2. The exact mirror carrier

For a copy amplitude \(b>0\), the declared score upper carrier is
\[
 {\mathfrak k}_b(q,s)
      =\frac{q\ell_b}{1+bq(1-s)\ell_b},
                          \qquad 0<s<1.                     \tag{M3}
\]
For ACTUAL covariance
\(2b[\Gamma_r+q(1-s)D_rD_r^T]\), the directional leverage is
\[
 \frac12\frac{\ell_b}{1+bq(1-s)\ell_b},
\]
by Woodbury and monotonicity of \(x/(1+cx)\) on positive matrices.
Thus \(q\) times that literal leverage is \({\mathfrak k}_b/2\).
Other fixed structural covariance normalizations only change constants.

Use the substitution
\[
                  u=bq\ell_b=qL/r^{2/\sigma}.
\]
Unlike the earlier history normalization, the original \(q\) represented
by this variable is independent of \(b\). The COMPLETE mark/fraction
measure becomes exactly
\[
 \nu(dq){\mathfrak k}_b(q,s)\,ds
  =c_ab^{-1}r^{-1}L^a
         \frac{u^{-a}}{1+(1-s)u}\,du\,ds.                    \tag{M4}
\]
Its fraction marginal is
\[
 u^{-1-a}\log(1+u)\,du,\qquad
 \int_0^\infty u^{-1-a}\log(1+u)\,du
                       =\frac{\pi}{a\sin(\pi a)}<\infty.    \tag{M5}
\]
The formula follows by integration by parts and the beta integral
\(\int_0^\infty u^{-a}/(1+u)\,du=\pi/\sin(\pi a)\).
It also follows directly without the explicit constant.
Every \(u^{p/2}\)-moment is finite for \(0<p<\sigma\).

Normalize \(L^a\) times the future-clock law and the finite measure in
(M4) to a probability \(\Pi_{\rm mir}\). This probability is independent
of \(r,b\) and of the original incoming past. Actual source rows and
their bounded Gaussian tilts remain evaluated at the ORIGINAL
\(q=r^{2/\sigma}u/L\). No coefficient label is refitted after the
change of variables. The deterministic factor outside this probability
is \(C_ab^{-1}r^{-1}\).

## 3. Full-phase noise on the same carrier

The actual full-phase current observation is
\[
 O=M_rZ+D_rW_{q,s}
          +G_{\,b[\Gamma_r+q(1-s)D_rD_r^T]},                 \tag{M6}
\]
where \(G_C\) has covariance \(2C\), and the original current increment
\(W_{q,s}\) has its permitted even bounded Gaussian tilt at variance
comparable to \(qs\). The incoming law may have the original mark-rate
reweighting bounded above and below by structural constants.

Undoing \(M_r\) gives \(Z+N\), with
\[
 N=E_vW_{q,s}
        +G_{\,b[\Sigma_r+q(1-s)E_vE_v^T]}.
\]
In particular the original pre-current position has no forecast drift
error. For every fixed \(0<p<\sigma\),
\[
 {\mathbb E}_{\Pi_{\rm mir},{\rm current},G}
       \rho_0(N)^p
    \leq C_p r^{p/\sigma}(1+b)^{p/2},
                         \quad 0<b\leq1,                    \tag{M7}
\]
where the right side could equivalently be replaced by \(C_pr^{p/\sigma}\)
on the stated amplitude range. Here
\(\rho_0(x,v)=|v|+|x|^{1/(1+\sigma)}\).

To verify the bound, scale by \(A_r^{-1}\). The current variance is
comparable to \(us/L\), the remaining-current copy variance is
\(bu(1-s)/L\), and the future copy covariance is \(2b\widehat\Sigma\).
The \(u^{p/2}\)-moment in (M5), the moments of \(L^{a-p/2}\), and
\({\mathbb E}[L^a(\operatorname{tr}\widehat\Sigma)^{p/2}]\)
are finite. For the position part, the required exponent is only
\(p/(1+\sigma)\). Since \(b\leq1\), all its amplitude factors are at
most one. This proves (M7). For \(b>1\) one may retain the larger
factor \(C_p(1+b)^p\), but the useful coercive specialization below
keeps \(b\) fixed in \((0,1]\).

All current mark sizes and all future clock sizes are included.
No moment of the incoming \(Z\) is required.

## 4. Immutable-colour consequence

Under the exact original-law sharp-modulus and fidelity hypotheses
H4--H5 of the first source, repeat its level-set classifier with
\(r=e^{-\sigma z}\). Formula (M7) replaces H15. The noise constants
are now uniform for \(0<b\leq1\). Therefore for
\(z_0\leq Z\leq c_f/\alpha\),
\[
 \int_{z_0}^{Z}{\cal R}^{\,I}_{b,\alpha,j}(z)\,dz
       \leq C(C_{\rm fid}+\overline M+e_j/\alpha).             \tag{M8}
\]
The average is on the exact normalized mirror carrier, and the
original immutable colour has not been changed.

The same perspective Jensen calculation as H19 gives
\[
 \int_{e^{-\sigma Z}}^{e^{-\sigma z_0}}
     \int d\Omega\,{\mathbb E}_{\rm future}
        \int\nu(dq)\int_0^1
     {\mathfrak k}_b R_2\log(eM/R_2)\,ds\,dr
 \leq C b^{-1}
       (C_{\rm fid}+\overline M+e_j/\alpha)\log(e+Z).           \tag{M9}
\]
This is the precise mirror-carrier companion of H19. It is a positive
integral bound and does not assert the sign of an original matrix current.

## 5. Stronger theorem for exponential native features

For this part no immutable-colour fidelity is needed. Let the two
incoming populations be arbitrary original alive measures
\(\mu_0,\mu_1\) on their own actual source histories, with total weighted
mass at most \(\overline M\) under a fixed finite original birth/time
measure \(d\Omega\). Their current rows can be different permitted rows.

Suppose a SAME scalar field \(w_\alpha\in[0,1]\) on the ORIGINAL
incoming box has the sharp same-time modulus H4. Let nonnegative
features \(0\leq g_i\leq1\) satisfy, for fixed \(\tau>0\) and
\(c_{\rm floor}\geq0\),
\[
 \begin{split}
  g_0(t,z)&\leq e^{c_{\rm floor}\tau}
                    e^{-\tau w_\alpha(t,z)/\alpha},\\
  g_1(t,z)&\leq e^{c_{\rm floor}\tau}
                    e^{-\tau(1-w_\alpha(t,z))/\alpha}.
 \end{split}                                                 \tag{M10}
\]
These are the native exponential-feature inequalities to be checked
in an application. They are explicit hypotheses here; no generic
bounded feature is assumed to satisfy them.

At each current fraction observe the populations
\(g_0(t,Z_{t-})\mu_0\) and \(g_1(t,Z_{t-})\mu_1\) through the SAME
channel (M6), retaining their own original mark rows and bounded tilts.
Write \(R^g,R_2^g\) for their Brier and squared-Brier risks.

Choose fixed \(b_0>0\) and \(c_f>0\) with
\(\gamma=4b_0<1\) and \(2b_0c_f\leq1/2\). For
\(\alpha z\leq c_f\), the low/high sets
\[
       \{w_\alpha\leq b_0\alpha z\},\qquad
       \{w_\alpha\geq1-b_0\alpha z\}
\]
inside the original box are separated by \(e^{-\gamma z}\), exactly
as in H16. The population-0 mass outside its own low set is at most
\(e^{c_{\rm floor}\tau-b_0\tau z}\mu_0\); the population-1 mass outside
its high set has the same bound. This is a POINTWISE consequence of
(M10), rather than a Markov inequality applied to a source error.

Use the nearest-set classifier after undoing \(M_r\). The remaining
classification error is bounded by the probability that
\(\rho_0(N)\geq\tfrac12e^{-\gamma z}\). By (M7), for
\(d_p=p(1-\gamma)>0\),
\[
 {\cal R}^g_{b,\alpha}(z)
 \leq C\overline M
       \left[e^{c_{\rm floor}\tau-b_0\tau z}
                           +e^{-d_p z}\right],              \tag{M11}
\]
uniformly in \(0<b\leq1\). This holds for either \(R^g\) or \(R_2^g\),
averaged on the SAME normalized mirror carrier. Empty level sets are
handled by assigning the available colour; their missing population
is already paid by its first term.

Take
\[
 z_0\geq\max(1,2c_{\rm floor}/b_0),\qquad
 \kappa=\min(b_0\tau/2,d_p)>0.
\]
Then
\[
       {\cal R}^g_{b,\alpha}(z)
                       \leq C\overline M e^{-\kappa z}
           \quad (z_0\leq z\leq c_f/\alpha).                 \tag{M12}
\]
The bound has no additive \(O(\alpha)\) fidelity floor.

For fixed classical approximants, fix \(\alpha\), the finite scale
window, and the parameters first. Remove their sharp-modulus and
pointwise-feature errors in the classical limit. No simultaneous
uncontrolled \(j,\alpha,z\) limit is asserted.

## 6. Uniform risk-log payment without a logarithmic-width loss

For each fixed \(z\), use the perspective concavity of
\(R\log(eM/R)\) over the normalized mirror carrier and the original
finite birth/time weight. Its total reference mass is at most a
structural multiple of \(\overline M\). Using the trivial
\(R\leq M/4\) bound when necessary, (M12) gives
\[
 \int_{\Pi_{\rm mir},\Omega}
       R_2^g\log(eM/R_2^g)
       \leq C\overline M(1+\kappa z)e^{-\kappa z}.             \tag{M13}
\]
Equivalently apply the entropy function to
\(\min(1/4,C e^{-\kappa z})\); the elementary resulting bound has a
structural constant independent of \(\tau\) and \(\kappa\).
The original reference mass \(M\) can be taken before feature weighting;
the weighted population has smaller mass, so this only enlarges the
logarithm and is a valid upper estimate.

Integrate (M13) in \(z\), use (M4), and use
\(|dr|/r=\sigma\,dz\). For every finite
\(z_0\leq Z\leq c_f/\alpha\),
\[
 \begin{split}
 &\int_{e^{-\sigma Z}}^{e^{-\sigma z_0}}
       \int d\Omega\,{\mathbb E}_{\rm future}
       \int\nu(dq)\int_0^1
       {\mathfrak k}_b R_2^g
                    \log(eM/R_2^g)\,ds\,dr\\
 &\hspace{25mm}\leq
       C b^{-1}\overline M(1+\kappa^{-1}).                   \tag{M14}
 \end{split}
\]
The bound is independent of the logarithmic width \(Z\).
The same estimate holds with \(R^g\) in place of \(R_2^g\).
More detailed bounds retain the factor
\((1+\kappa z_0)e^{-\kappa z_0}/\kappa\).

This uniform finite-floor statement is NOT a claim that the fixed
\(\alpha\) integral down to \(r=0\) is finite. The two exponential
features can have a tiny simultaneous positive floor at fixed
\(\alpha\). The permitted order is: finite parameters and native scale
window first, classical limit first at that \(\alpha\), then the outer
native limit, and only then enlargement of the scale window if needed.

## 7. Coherent features and the remaining proof obligations

M11--14 concern the PRE-current exponential features in (M10). A
coherent population \(H_i^\tau{}^2\) is not automatically that
population. Its replacement must be proved on this SAME mirror
carrier. The source-only Gaussian feature-freezing mechanism is
applicable only after its domination and moment calculations have
been checked for (M3); a physical-time replacement is insufficient.

The independent source-only freezing audit
`mollification_audit_gaussian_future_leverage_source_freezing.md`,
blob `c7a6c76a0cdf21faa814d6bc46d93e05aca6245a\), concerns the earlier
min-type carrier and does not itself assert the mirror extension.

The gain over M9 is substantive: native exponential feature weights
pay bad classifier levels pointwise, so the full mirror history
risk-log cost is bounded independently of the fine logarithmic width.
The remaining original-current coercivity, its literal source/birth
terms, and its coarse/fine faces must still be combined with compatible
constants. In particular, the source strength generally grows with
the exponential parameter \(\tau\), while the coarse communication
constant depends on the retained observation geometry. Neither
parameter cost has been normalized away here.
