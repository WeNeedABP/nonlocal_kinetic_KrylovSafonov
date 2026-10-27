# Quantitative Duhamel moduli for actual finite-rate kinetic perturbations

Date: 2026-10-27. Author: /root/viscosity_approximation.
Status: explicit auxiliary estimates, author checked; independent review requested.
These estimates depend on the finite perturbation rate. They do not
give a cutoff-uniform Holder or overlap theorem.

Inputs: HPO2's actual bounded-perturbation formula, reconstructed below
quantitatively; SCI's finite-proposal process construction. The needed
stable kinetic kernel gradient bound is proved by Gaussian conditioning.

## FDM1. Stable kinetic density gradients

Let \(S_t\) be the additive kinetic semigroup with backward spatial
drift \(-v\), and isotropic stable velocity intensity
\(a_0|j|^{-d-\sigma}\), where \(a_0>0\) is fixed. Its centered phase
density \(p_t\) satisfies

\[
 \|D_xp_t\|_{L^1}\leq C t^{-1-1/\sigma},\qquad
 \|D_vp_t\|_{L^1}\leq C t^{-1/\sigma}.                         \tag{FDM1.1}
\]

Here is an explicit proof. A symmetric isotropic stable velocity can
be realized as \(B_{S_t}\), where \(B\) is Brownian motion and \(S_t\)
is an independent positive \(\sigma/2\)-stable subordinator with its
scale chosen for \(a_0\). This identity follows directly by conditioning:
the Brownian characteristic function and the subordinator Laplace
transform give \(\exp(-c a_0t|\xi|^\sigma)\).

At time one, condition on the entire subordinator path. The centered
kinetic vector is Gaussian, with covariance, up to a fixed convention
factor,

\[
 Q=\int_0^1
       \begin{pmatrix} r^2&-r\\-r&1\end{pmatrix}\,dS_r
                                                    \otimes I_d.           \tag{FDM1.2}
\]

Replacing \(r\) by \(1-r\) gives the equivalent integrated-position
convention. Let \(M_1=S_{1/4}-S_0\) and \(M_2=S_1-S_{3/4}\).
For \(r_1\in[0,1/4]\), \(r_2\in[3/4,1]\), the elementary two-point
quadratic inequality gives

\[
 |A-r_1B|^2+|A-r_2B|^2\geq c(|A|^2+|B|^2).
\]

Averaging separately over the two subordinator increment measures yields

\[
                         Q\geq c\min(M_1,M_2)I_{2d}.          \tag{FDM1.3}
\]

Both masses are positive almost surely. Every negative moment is finite:
for \(k>0\), the Gamma integral gives

\[
 \mathbb E M_i^{-k}
   ={1\over\Gamma(k)}\int_0^\infty
      r^{k-1}\mathbb E e^{-rM_i}\,dr
   ={1\over\Gamma(k)}\int_0^\infty
      r^{k-1}e^{-c_i r^{\sigma/2}}\,dr<\infty.
\]

The \(L^1\) norm of a first derivative of a Gaussian density with
covariance \(Q\) is bounded by \(C\|Q^{-1/2}\|\). Condition, use
(FDM1.3), and integrate the preceding negative moments. This proves
finite \(L^1\) gradients for \(p_1\). The same argument gives higher
\(L^1\) derivative norms if needed.

Stable scaling of the centered kinetic vector is

\[
                  (X_t,V_t)\ \stackrel{\rm law}{=}\
              (t^{1+1/\sigma}X_1,\ t^{1/\sigma}V_1),
\]

which proves (FDM1.1). Derivatives in the STARTING velocity also
differentiate the free-transport shift \(x-tv\); its extra term is
\(tD_xp_t\), of the same order \(t^{-1/\sigma}\).
Consequently, for every bounded Borel \(g\),

\[
 \|\Delta_x^h S_tg\|_\infty
   \leq C\|g\|_\infty\min(1,|h|t^{-(1+\sigma)/\sigma}),         \tag{FDM1.4}
\]
\[
 \|\Delta_v^k S_tg\|_\infty
   \leq C\|g\|_\infty\min(1,|k|t^{-1/\sigma}).                 \tag{FDM1.5}
\]

The convention-dependent constants are absorbed into \(C\), depending
only on \(d,\sigma,a_0\).

## FDM2. Actual finite-rate perturbations

Suppose the actual kinetic generator is

\[
                         A_t=A_0+B_t,
\]

where \(B_t\) is a Borel finite-jump operator with
\(\|B_t\|_{\infty\to\infty}\leq2N\), uniformly in time.
For a TVA kernel, \(N\) can be the dominating adaptive proposal rate.
For its residual kernel after removing a finite testing density \(J\),
use the full stable baseline and include \(-L_J\) in \(B_t\).
Then \(N\) may be replaced by \(N+q_J\). Positivity of this particular
bounded perturbation is unnecessary; the complete kernel is an actual
nonnegative Markov kernel and its evolution is a contraction.

Let \(P(t,0)g\) be the bounded evolution from initial datum \(g\).
The finite-proposal construction and bounded-perturbation series give

\[
 P(t,0)g=S_tg+\int_0^t S_{t-s}B_sP(s,0)g\,ds,\qquad
 \|P(s,0)g\|_\infty\leq\|g\|_\infty.                          \tag{FDM2.1}
\]

No derivatives of \(B\) are taken. Put

\[
                          \gamma_x={\sigma\over1+\sigma}.
\]

The elementary split at \(s=|h|^{\gamma_x}\) gives

\[
 \int_0^t\min(1,|h|s^{-(1+\sigma)/\sigma})\,ds
                          \leq C\min(t,|h|^{\gamma_x}).        \tag{FDM2.2}
\]

Therefore the actual transition operators obey the global spatial modulus

\[
 \begin{split}
 \|\Delta_x^h P(t,0)g\|_\infty
 \leq C\|g\|_\infty\{&
       \min(1,|h|t^{-(1+\sigma)/\sigma})\\
       &+N\min(t,|h|^{\gamma_x})\}.
 \end{split}                                                   \tag{FDM2.3}
\]

At any fixed positive time bounded away from zero this is a
\(C^{\gamma_x}\) modulus with constant \(C(1+N)\).
Because the estimate holds for every bounded Borel datum, it is also
a total-variation modulus for the actual full phase transition laws
from starts differing only in position.

For a starting-velocity displacement \(k\), the same argument gives

\[
 \|\Delta_v^k P(t,0)g\|_\infty
 \leq C\|g\|_\infty
     \{\min(1,|k|t^{-1/\sigma})+N\,\Omega_\sigma(|k|,t)\},       \tag{FDM2.4}
\]

where one may take

\[
 \Omega_\sigma(a,t)=
 \begin{cases}
   C\min(t,a^\sigma),&0<\sigma<1,\\
   C\min(t,a[1+\log_+(t/a)]),&\sigma=1,\\
   C\min(t,a\,t^{1-1/\sigma}),&1<\sigma<2 .
 \end{cases}                                                   \tag{FDM2.5}
\]

These formulas also prove a joint phase TV modulus by the triangle
inequality. In particular a radius which is a fixed negative power
of \(1+N\) suffices for a fixed small TV error at a fixed positive
terminal time; at \(\sigma=1\) retain the displayed logarithm or
decrease the velocity exponent.

## FDM3. Bounded projected-reward potentials

For \(0\leq b(t,x)\leq1\), a horizon at most \(T\), and discount \(q\geq0\),
let \(U\) be the actual projected occupation potential from HPO2.
It satisfies \(0\leq U\leq T\) and

\[
 U(t)=\int S_{t-s}[b(s)+B_sU(s)-qU(s)]\,ds .
\]

The input to the semigroup is bounded by \(1+(2N+q)T\).
Thus

\[
 \|\Delta_x^h U(t)\|_\infty
 \leq C[1+(2N+q)T]\min(T,|h|^{\gamma_x}).                     \tag{FDM3.1}
\]

For a potential defined from a more remote lower time, \(T\) denotes
the actual length of its reward/evolution interval in this formula.
On any fixed interval this gives the requested spatial
\(C^{\sigma/(1+\sigma)}\) modulus, with explicit linear dependence on
the finite perturbation rate.

The analogue with \(\Omega_\sigma\) gives its velocity modulus.
The proof is valid for merely Borel rewards and merely Borel base
coefficients because (FDM2.1) and the \(L^1\) density bounds act directly
on bounded measurable functions.

## FDM4. Exact coarsening tradeoff

These bounds improve qualitative finite-cutoff strong Feller continuity
to an explicit polynomial dependence on the proposal rate.
They do NOT themselves produce a fixed lower overlap between spatially
separated starts. At fixed physical separation, the \(N\)-term in
(FDM2.3) does not become small merely by increasing the time.

For a hard adaptive cutoff \(r\), \(N_r\leq Cr^{-\sigma}\).
At fixed positive time, a spatial discrepancy of order
\(r^{\,1+\sigma}\), multiplied by a sufficiently small structural
factor, makes the \(N_r|h|^{\gamma_x}\) term small.
A full-phase capture estimate must also pay the velocity modulus in
(FDM2.4). Only AFTER such a quantitative actual capture estimate could
one combine these moduli with maximal coupling to obtain a common
terminal component. No capture estimate is silently inserted here.

For source-weighted coarsening, the exact missing input is instead
SCW2's signed occupation budgets. If those hold for one fixed \(r\),
BCR already supplies a strictly positive fixed overlap, so no
quantitative rate optimization is needed. With \(r=r(\alpha)\to0\),
both the signed source error and the deteriorating overlap must be
estimated together. The generic \(C^\alpha\) smoothing scale and the
contact-purity data alone do not provide that tradeoff.

