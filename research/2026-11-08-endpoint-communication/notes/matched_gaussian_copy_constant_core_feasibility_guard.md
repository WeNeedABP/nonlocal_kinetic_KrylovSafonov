# Matched Gaussian copying does not permit a constant core in the same row box

Date: 2026-11-09. Author: /root/paired_trace.
Abbreviation: MCG. Status: exact periodic forward-action feasibility
guard; independent audit requested. No native or target counterexample.

PQM's fixed-\((p,F)\) signed-radius example does not automatically
control a diagonal on which the Gaussian observation also changes with
radius. A possible bypass was to represent the matched copied full
action by a row whose inner core is independent of source phase. The
following elementary test excludes that representation when the row
must remain in the SAME structural box. Enlarging the box is a separate
question which this note does not settle.

Work on the velocity torus with normalized Haar measure, while retaining
the full real stable increment measure
\(\nu(dw)=|w|^{-1-\sigma}dw\), \(0<\sigma<2\). Fix
\(0<\lambda<\Lambda\), put \(D=\Lambda-\lambda\), and take
\[
 p(v)=1,\qquad
 k(v,w)=a(v):=\lambda+D1_{\{\cos v<0\}}.                \tag{MCG1}
\]
The row is Borel, increment-even, has the full stable tail, and has a
genuine scalar stable time-change realization on the torus. Only its
instantaneous full forward action \(F=L_k^*1=L_\nu a\) is used.
It is interpreted distributionally; after positive Gaussian copying it
is smooth. Write
\[
 \psi=\int(1-\cos w)\nu(dw)>0,
 \qquad \psi_{\le R}=\int_{|w|\le R}(1-\cos w)\nu(dw).
\]
Since \(\int(-\cos v)_+\,dv=1/\pi\) for normalized Haar measure,
\[
                         \langle F,\cos v\rangle=D\psi/\pi.
                                                               \tag{MCG2}
\]
This is the maximal cosine pairing allowed by the structural box.

Let \(S_\theta\) be Gaussian convolution of variance \(2\theta\).
The copied prior is still \(p_\theta=1\), and
\[
                    \langle S_\theta F,\cos v\rangle
                                          =D e^{-\theta}\psi/\pi.
                                                               \tag{MCG3}
\]
The copied pair IS feasible: the row \(S_\theta a(v)\), independent
of the jump mark, lies in \([\lambda,\Lambda]\) and has precisely
that full action. Thus no general feasibility issue is involved.

Suppose another even row \(\kappa(v,w)\in[\lambda,\Lambda]\) has
the same copied full action and, for \(|w|\le R\), is independent of
\(v\). Its inner part has zero cosine pairing. For each outer mark,
maximizing over the same box gives
\[
 -\int\kappa(v,w)\cos v\,dv\le D/\pi.
\]
Consequently a necessary condition is
\[
          e^{-\theta}\psi\le\psi-\psi_{\le R},
 \quad\text{or equivalently}\quad
          \psi_{\le R}\le(1-e^{-\theta})\psi.           \tag{MCG4}
\]
For \(0<R\le1\), elementary bounds on \(1-\cos w\) give
\[
                     c_\sigma R^{2-\sigma}
                         \le\psi_{\le R}\le C_\sigma R^{2-\sigma}.
\]
Fix any \(c_0>0\) and take the matched cutoff \(R=c_0\sqrt\theta\).
The left side of MCG4 is bounded below by
\(c_\sigma c_0^{2-\sigma}\theta^{1-\sigma/2}\), while its right
side is at most \(\psi\theta\). For every fixed \(c_0\), MCG4 fails
for sufficiently small positive \(\theta\). Therefore:
\[
 \boxed{\text{No same-box representative of this matched copied full action
 can have a phase-independent core on }|w|\le c_0\sqrt\theta.}
                                                               \tag{MCG5}
\]
The inner coefficient may depend arbitrarily on \(w\); only its phase
independence was used. The obstruction is a missing low-frequency core
contribution of order \(R^{2-\sigma}\), larger than the Gaussian
attenuation of order \(R^2\). It is not a high-frequency forward-null
perturbation.

A quantitative version also follows. For any feasible same-box row,
the cosine contribution of its inner core must be at least
\[
 \frac D\pi[\psi_{\le R}-(1-e^{-\theta})\psi]
                                          \ge cD R^{2-\sigma}
\]
at the matched small radii. Subtract the phase mean of \(\kappa\) at
each mark. Cauchy--Schwarz with the normalized core measure
\(m_R\asymp R^{\sigma-2}w^2 1_{|w|\le R}\nu\) then gives
\[
       \int dv\int|\kappa(v,w)-\overline\kappa(w)|^2m_R(dw)
                                                        \ge cD^2.
                                                               \tag{MCG6}
\]
Indeed the other squared Cauchy--Schwarz factor is
\(O(R^{4-2\sigma})\), using \(1-\cos w\asymp w^2\).
This is a coefficient-variation requirement, not a positive Gaussian
amplitude-loss claim; its phase variation is on the fixed cosine scale.

The example has an actual torus velocity law, but it does not provide a
Euclidean kinetic source package, a persistent native color, or a
negative regularity result. It only closes the suggested same-box
constant-core feasibility shortcut for the full-action quotient. A
structurally enlarged receiving box, a different observation kernel,
or a representation retaining a signed source remains outside MCG5.

Dependencies: PQM,
`power_forward_quotient_entropy_and_signed_radius_gate.md`, blob
`cec8a7d126db01bcb85af06f19a27b3d9ffcb15e`, for the motivating full-action
constraint and the distinction between fixed-radius and diagonal
observations. MCG1--6 are direct full-tail Fourier and box calculations.
