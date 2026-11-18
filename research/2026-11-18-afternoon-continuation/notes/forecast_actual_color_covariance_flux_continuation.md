# CCF30 — Applicability map for the actual color-covariance flux

**18 November 2026, v3. Status: exact frozen-subcurrent reorganization and
continuation note. No new coercivity or target theorem.**

Versions 1 and 2 are preserved as a0b1bc0a585a0923ffb9322b58b4995cf122f407
and 5db61b5374d8a498055937b72a4774ac9883522c.
This version clarifies the vector notation, conditional-mean cancellation,
the differentiability needed for the copy formula, and the clock sign
for general versus monotone risks. No algebraic identity has changed.

SFI30 excludes a universal individual-row angular/Hilbert/remainder
budget even under its source-zero, one-color future hypotheses.
It does not exclude a comparison which vanishes on a single color
and uses both actual anchor populations. This note records the precise
conditional color-rate covariance in such a comparison and keeps
the remaining native terms explicit.

## 1. Provenance and scope

The coefficient-bit covariance is inherited, not a new construction:
BCV27, 26a80737e803e717c29fc3b48f445d21c3d0dee7, equations BCV1–2
and BCV9–19, and BCC27 v2,
7e444b68ceab39e7e52c1dbd160fb50c2c6e5955, equations BCC1–15,
already identify the binary coefficient covariance and its complete
local diffusion/score currents. Their unpaid covariance-source,
density-score and kinetic-direction terms remain real.

FCS30, 82e47253d6f5345d321d971d4ae1b11bd085ead9, equations (7)–(9),
already isolate the EXACT signed posterior-row contrast in the native
exponential current. Its equations (11), (14) retain the real receiving
height, sender-dependent age law and Gaussian copy. The complete
sources were reread for this note.

The finite-jump formula below is a convenient reorganization of the
FROZEN-height transport/row subcurrent for a general degree-one
concave binary risk. It is not an additional positive estimate to
be added to FCS's existing positive part. One must use one complete
decomposition, or explicitly verify their equality.

## 2. One actual prior, observation, and original mark

Fix a physical time \(t\), prospective age \(r\), and a true physical
mark \(w\). Let \(\nu_i\) be the two actual color measures. They may
be the actual exponential-weighted populations used by FCS/EHC.
Use the SAME observation kernel \(K_r(y-M_rz)\) for both colors.

Let
\[
 P_i(y)=\int K_r(y-M_rz)\nu_i(dz),\qquad P=P_0+P_1,
 \qquad \pi=P_0/P,\qquad \mathbf P=(P_0,P_1),
\]
\[
 Q_i^w(y)=\int q_i(z,w)K_r(y-M_rz)\nu_i(dz)
                =P_i(y)A_i^w(y).
\]
Thus \(A_i^w\) is the conditional mean of the ACTUAL original row
given this output and color, on this same population and mark.
It is not an independently chosen coefficient or a new law.
Different ages do not change the physical prior or the true row.

Put
\[
 \bar A=\pi A_0+(1-\pi)A_1,\qquad
 J_w=\frac{P_0P_1}{P}(A_0-A_1)
                =\frac{P_1Q_0^w-P_0Q_1^w}{P}.             \tag{1}
\]
The second expression defines it without dividing by a missing color.
If \(I_0\) is the indicator of color zero, then
\[
 J_w=P\,\operatorname{Cov}(I_0,q(w)\mid Y).                \tag{2}
\]
Exactly,
\[
 Q_0^w=P_0\bar A+J_w,\qquad
 Q_1^w=P_1\bar A-J_w .                                   \tag{3}
\]
Identical CONDITIONAL color-rate means imply \(J_w=0\), regardless
of the separate variances of the row within each color. A common
physical phase-dependent row need not give identical conditional
means: the two color posteriors may sample that row differently.
No cancellation is asserted from a common physical row alone.

## 3. Complete finite frozen-mark decomposition

Let
\[
 F(P_0,P_1)=P\,\varphi(\pi),
\]
where \(\varphi\) is concave and differentiable on the positive
posterior interval under consideration. Denote \(d_i=\partial_iF\).
Then
\[
 d_0=\varphi+(1-\pi)\varphi',\qquad
 d_1=\varphi-\pi\varphi',\qquad d_0-d_1=\varphi'.           \tag{4}
\]
For \(\delta=D_rw\), the oriented FROZEN-height physical current is
\[
 {\cal J}_{\rm fr}(w)
       =\int\sum_i Q_i^w(y)[d_i(y+\delta)-d_i(y)]\,dy.
\]
Substitution of (3) gives the exact identity
\[
 {\cal J}_{\rm fr}(w)={\cal C}_\varphi(w)+
                            {\cal R}_{\rm cov}(w),       \tag{5}
\]
\[
 {\cal C}_\varphi(w)
 =\int \bar A(y)
       \bigl[DF(\mathbf P(y+\delta))\cdot\mathbf P(y)-F(\mathbf P(y))\bigr]\,dy
 =\int\bar A(y)P(y)b_\varphi(\pi(y),\pi(y+\delta))\,dy
 \ge0,                                                   \tag{6}
\]
\[
 b_\varphi(u,v)=\varphi(v)+\varphi'(v)(u-v)-\varphi(u)\ge0,
\]
\[
 {\cal R}_{\rm cov}(w)
 =\int J_w(y)[\varphi'(\pi(y+\delta))-\varphi'(\pi(y))]\,dy.
                                                               \tag{7}
\]
Concavity and Euler homogeneity give (6). No Gaussian score estimate
or field equation is used for this algebra.

If the physical row is even in \(w\), so is \(J_w\). Pairing \(w,-w\)
and translating \(y\) gives
\[
 \int {\cal R}_{\rm cov}(w)\nu(dw)
 =-\frac12\int\!\!\int
       [J_w(y+\delta)-J_w(y)]
       [\varphi'(\pi(y+\delta))-\varphi'(\pi(y))]
                                      \,dy\,\nu(dw).      \tag{8}
\]
This is a SIGNED color-covariance flux, not an absolute row-variation
norm. For Shannon risk, \(b_\varphi\) is exactly the Bernoulli
relative entropy. For geometric risk,
\(\varphi(\pi)=\pi^{1-p}(1-\pi)^p\), (5) reorganizes the same
frozen current contained in FCS.

These identities first hold on common finite mark annuli with
integrable output expressions, or under one common bounded
regularization. A compact output truncation has its ordinary
translation-boundary terms until it is removed. No difference of
unrelated infinite limits is authorized. Full-mark use requires the
same convergence or paired-current convention as the actual source
argument. Raw powers at a zero posterior are handled by their
declared limiting risk, not by evaluating infinite derivatives.

## 4. The actual receiving height and copy are still present

For the exponential actual weights, let
\(u_i(z,w)\) be the TRUE logarithmic receiving-weight increment and
\[
 C_i(z)=\int K_r(y-M_rz)d_i(y)\,dy .
\]
Here \(C_i\) already includes the complete first variation; no
additional color exponent is silently omitted.

The actual native jump factor in the FCS convention is
\[
 e^{u_i}C_i(z_w)-C_i(z)-u_iC_i(z).
\]
Therefore the difference from the frozen subcurrent (5) is EXACTLY
\[
 {\cal H}_{\rm true}
 =\sum_i\int\nu_i(dz)\int q_i(z,w)
       \bigl[(e^{u_i}-1)C_i(z_w)-u_iC_i(z)\bigr]\nu(dw).
                                                               \tag{9}
\]
It has no free favorable sign. The actual height-clock measure,
source terms, and true stopping receivers are added with their
original signs and remain outside (5) unless explicitly recombined.
For the usual nonnegative monotone binary risks, for example concave
\(\varphi\) with zero endpoint values, the two first variations are
nonnegative and a positive native height clock remains favorable.
For a general concave risk its original clock sign is retained without
that positivity assertion. In neither case is its payment obtained
by (8).

For the following copy formula assume additionally that \(\varphi\)
is \(C^2\) on the positive posterior interval, or use a single smooth
regularization and pass only when the displayed integrals justify it.
For a pure Gaussian covariance parameter
\(Q_r=\theta\Gamma_r\), \(\Gamma'_r=r^{2/\sigma-1}D_rD_r^\top\),
the genuine Gaussian-copy production for this same risk is
\[
 {\cal D}_\varphi
  =\theta r^{2/\sigma-1}\int
        P[-\varphi''(\pi)]|D_r^\top\nabla\pi|^2\,dy\ge0.   \tag{10}
\]
It is subtracted when physical time reduces the remaining age.
For an independent seed, its fresh-noise and accumulated-seed
currents remain separate exactly as in the saved Gaussian/seed
interfaces. Formula (10) cannot be deleted merely because (6)
is nonnegative.

## 5. Why SFI leaves this object open, and the executable next step

SFI has one color. Its missing-color flux (1) is zero, even while
every individual-row feature/remainder budget in SFI diverges.
Likewise, two identical labeled copies of a rough law have
\(A_0=A_1\) and zero covariance flux. A norm containing separate
within-color row variances would charge that irrelevant common
roughness; (1) does not.

This does NOT prove that (8) is small on the actual anchor experiment.
The earlier BCV/BCC score countertests prevent paying all its analogues
by binary information or Gaussian semiconvexity alone. FCS's signed
contrast has already exhibited that distinction.

A precise continuation calculation is to estimate, on the SAME two
actual anchor populations and the SAME physical-time/age rectangle,
the complete sum
\[
 {\cal C}_\varphi+{\cal R}_{\rm cov}
       +{\cal H}_{\rm true}+{\cal K}_{\rm true}
       -{\cal D}_\varphi,                                \tag{11}
\]
with every source, seed and genuine stopping term retained from the
chosen saved ledger. One may instead use the equivalent full FCS
decomposition, including its output and sender-dependent age gaps.
The two positive parts must not be mixed without an equality check.

An estimate for (11) using the exact two-anchor/future constraints
would address an object not refuted by SFI. No such estimate is
proved in this note, and no reduction to a universal individual-row
occupation norm is asserted.
