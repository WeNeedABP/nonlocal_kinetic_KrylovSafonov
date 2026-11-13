# The un-killed LCP fine gate is an intermediate-age source trace

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **LFT**, version 1.
Status: proved localization of the actual immutable fine-face gate, followed
by a deliberately scoped scalar-interface countertest. Independent audit
requested. No negative conclusion about the native kinetic theorem follows.

Exact inputs:
- LCP v2 648b60757b8a97b5c3246fbb844c3058e4225924;
- SAC v1 8cb7aba2f85ab5f2476d59afb802e22eeabde1df, especially SAC16;
- STB v2 8a30f8d9d82ae97508e65ba65730ba696582dc91;
- LFB v2 c70dd6a3dca90da8b3718f11048982872a779bbe;
- NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9 and
  NGB v2 2c07b3240b5265ba83bfe59e03f373e114d57ef8.

## 1. One classifier for the entire unrevealed population

Use exactly LCP's ordinary natural cohort, fixed actual additive channel
of rate kappa and width ell_+, complete Q continuation, and accumulated
population M_c^L. The original birth S stays observed. All subsequent
additive birth times and the ordinary/M component stay latent.

Write tau=tau_* exp(-z), c=L-tau, and
\[
 f(u)={\sigma\over u Z(u)},\quad Z(u)=\log(\tau_*/u),\qquad
 N_L(\tau)=1+\sigma\log{z\over Z(L)} .
\]
Horizons L belong to one fixed compact interval [L_0,L_1], and z is
large enough that c belongs to one fixed physical strip. In particular
\[
 c_0\log z\le N_L(\tau)\le C_0\log z.                 \tag{LFT1}
\]
We may enlarge the source/current time strips in nonnegative estimates.
The actual original finite birth measure and its color masses are retained.

Let
\[
 D_\alpha(t)=|\theta_\alpha(S+t,X_t)-I|.
\]
After the original classical/exit limit, the precise counted input is
\[
 E\int_0^{L_1}(1+N^{\rm add}_t/\kappa)D_\alpha(t)\,dt
 \le C\alpha.                                        \tag{LFT2}
\]
At a fixed classical stage replace alpha by its retained error d_j and
take j at fixed alpha and all positive floors.

Fix 0<eta<1 and then 0<gamma<eta. Use the SINGLE spacetime nearest-level
classifier J_z(t,o) from STB, with level thresholds b alpha z and
1-b alpha z. It is the same classifier for every component and every
latent source age. Its two deterministic level sets are separated by
exp(-gamma z), for z_0<=z<=c_f/alpha. The constants b,c_f depend on gamma.

For a current point with D_alpha(c)<=b alpha z, this classifier is
correct if |O-X_c|<exp(-gamma z)/4. For a true source parent at time
c-a with D_alpha(c-a)<=b alpha z, it is correct if
a+|O-X_(c-a)|<exp(-gamma z)/4. Both assertions concern the same J_z;
no separately optimized branch risks are added.

## 2. Full-row displacement estimates remain integrable

Choose 0<beta<min(1,sigma). STB's complete natural-row path moment and
the fixed ell_+ receiver moment imply, uniformly in source age a on
the fixed strip,
\[
 \int B_s P_{s,s+a}|V_{s+a}|^\beta\le C
\]
after integrating the actual original birth/parent measure where needed.
The constant depends on the one structural ell_+, never on j derivatives.
Consequently the normalized M population has a uniformly bounded
horizon-integrated beta velocity moment: the deterministic source
integral is at most C log z and is divided by N_L.

The ordinary H branch also has displacement moment C tau^beta:
all its additional velocity widths are at most the fixed ell_+.
The TBC copy has its established smaller moment. Thus the current-point
displacement error over the WHOLE normalized combined population is
bounded by C exp[-(1-gamma) beta z]. No tail is removed.

For genuinely recent source ages a<=tau^eta, the true-parent displacement
estimate is C(a^beta+tau^beta), as in STB11. Its source mass before
normalization satisfies
\[
 \int_0^{\tau^\eta} f(a+\tau)\,da
 =\sigma\log{z\over Z(\tau+\tau^\eta)}
 \le C_\eta.                                         \tag{LFT3}
\]
Hence the true-parent bad-displacement error in this branch is at most
C exp[-(eta-gamma) beta z]/log z. These errors are summable in z.

## 3. Ordinary, genuinely recent, and fixed old pieces are paid

Let R_alpha,L(tau) be the IMMUTABLE binary Brier risk of LCP's
UNREVEALED combined population, divided by N_L. Since a single J_z is
being used, its expected classification loss upper-bounds this risk.

**Ordinary branch.** Its current bad-level integral is at most
\[
 {C\over\log z}\int E_\mu
       1_{\{D_\alpha(c)>b\alpha z\}}\,dc .
\]
Changing L to c before integrating z and using LFT2 gives, for z>=z_-,
a total contribution at most C/log z_-.

**Genuinely recent branch a<=tau^eta.** Integrate the horizon and change
to the TRUE parent time s=L-tau-a before the layer cake. The source
receiver changes neither parent position nor I. By LFT3 its bad-parent
term is at most
\[
 {C_\eta\over\log z}\int E_{\mu_s}
       1_{\{D_\alpha(s)>b\alpha z\}}\,ds .
\]
The same layer cake bounds its total by C_eta/log z_-.

**Fixed old branch a>=a_0>0.** Its current bad-level term has the exact
actual-path representation
\[
 \int_L E\left[
 {1\over\kappa N_L(\tau)}
 \sum_{R_k\le c-a_0}f(c+\tau-R_k)
       1_{\{D_\alpha(c)>b\alpha z\}}\right]dL .
\]
Since f is decreasing where Z>=1, this is at most
\[
 {C f(a_0)\over\log z}
 \int E\left[{N^{\rm add}_c\over\kappa}
       1_{\{D_\alpha(c)>b\alpha z\}}\right]dc .
\]
LFT2 and the SAME current-time layer cake bound its total by
C f(a_0)/log z_-. There is no independence assertion about the count
and decoder. Thus the fixed-old mass of order 1/log z in LCP does
not by itself create a divergent native fine budget.

Combining these estimates, for fixed a_0,eta and
z_-<=M<=c_f/alpha,
\[
 \boxed{\quad
 \int_{z_-}^{M}\int_L R_{\alpha,L}(\tau_*e^{-z})\,dL\,dz
 \le {C_{\eta,a_0}\over\log z_-}
       +C e^{-c z_-}
       +\mathfrak T_\alpha(z_-,M;a_0,\eta).
 \quad}                                                \tag{LFT4}
\]

## 4. Exact remaining intermediate-age trace

The only unpaid quantity in LFT4 is
\[
 \begin{split}
 \mathfrak T_\alpha
 =\int_{z_-}^{M}\int_L E\left[
 {1\over\kappa N_L(\tau)}
 \sum_{\tau^\eta<c-R_k<a_0}
 f(c+\tau-R_k)
 1_{\{D_\alpha(c)>b\alpha z\}}\right]dL\,dz .
 \end{split}                                           \tag{LFT5}
\]
Every sum uses the actual marked additive events and full descendants.
The inequality in LFT4 merely discards the classifier's favorable cases
in this band; it does not claim that LFT5 equals the Brier risk.

For a useful deterministic representation define the ACTUAL source trace
\[
 H_\alpha(a,z)
 =\int_0^{L_1-a}\int B_s P_{s,s+a}
 1_{\{|\theta_\alpha(S+s+a,X)-I|>b\alpha z\}}\,ds .
\]
The original S measure is included. Campbell and nonnegative enlargement
of the horizon range give
\[
 \mathfrak T_\alpha
 \le C\int_{z_-}^{M}{dz\over\log z}
       \int_{\tau^\eta}^{a_0} f(a+\tau)H_\alpha(a,z)\,da .
 \tag{LFT6}
\]
Since a>=tau^eta>>tau, the deterministic kernel is comparable to
f(a), uniformly for large z. Setting r=Z(a), the remaining interface is
therefore a logarithmic-age trace of the form
\[
 C\int_{z_-}^{M}{dz\over\log z}
   \int_{Z(a_0)}^{\eta z+O(1)}
       {H_\alpha(\tau_*e^{-r},z)\over r}\,dr .            \tag{LFT7}
\]
This is a precise source-age interface on the SAME physical law.

What is already known about this trace:
- At a=0, the additive source leaves X and I unchanged, so
  int H_alpha(0,z) dz<=C by ordinary fidelity and layer cake.
- Campbell and LFT2 give
  int_0^L1 int H_alpha(a,z) dz da<=C.
  In the r variable this controls an EXPONENTIALLY weighted dr trace,
  whereas LFT7 requires dr/r.
- LCP11--14 give uniform source-age first moments for the SAME U and F.
  These are phase-field estimates, not identities for theta_alpha.

In particular a substitution of I by SAME U or F in the normalized
observation costs C d_j per z, hence C d_j M on the whole fine interval.
It does not remove the spatial decoder trace LFT7. No modulus for U or F
is inferred from the modulus of theta_alpha.

## 5. A scalar-interface countertest for the missing trace

The following does NOT define an admissible kinetic counterexample,
an actual spatial posterior, or the complete native coupled fields.
It checks which part of LFT7 cannot follow from the scalar counted
first moments, common-trajectory temporal regularity, and integrated
future-error potentials alone.

Let N be a rate-kappa Poisson process on a fixed time interval, and R_1
its first event. Fix 0<r_*<1, set M_alpha=alpha^(-r_*), and
b_alpha=exp(-2M_alpha). Choose a nonnegative smooth function chi_alpha
supported in [b_alpha,alpha], equal to one on
[2b_alpha,alpha/2], with 0<=chi<=1 and Lipschitz constant C/b_alpha.
Put
\[
 D_\alpha(t)=d_0\chi_\alpha(t-R_1),\qquad D=0\quad(t<R_1),
\]
where d_0>0 is a sufficiently small fixed constant. This is a bounded
adapted continuous process, smooth along each realized trajectory.

Its support has pathwise time length at most alpha. Poisson count
moments therefore give
\[
 E\int(1+N_t/\kappa)D_\alpha(t)\,dt\le C\alpha.
\]
Every future time integral is also pathwise at most d_0 alpha.
At actual source times the current value is predictable and continuous,
so compensating any further marked counts gives the analogous
integrated literal-birth bound. In particular D_alpha(R_1)=0.

For gamma_alpha=alpha/(1+sigma),
\[
 [D_\alpha]_{C^{\gamma_\alpha}}
 \le C d_0 b_\alpha^{-\gamma_\alpha}
 =C d_0\exp[2\alpha M_\alpha/(1+\sigma)]\le1
\]
for small alpha after choosing d_0. Thus even a sharp pathwise
temporal Holder bound with constant at most one is satisfied.
There is no contradiction with continuity at the true mark.

Nevertheless its exact LCP threshold expression is large. For
z in [M_alpha/2,M_alpha], alpha z tends to zero and, on the event
that the first mark has age a in
[tau^eta,alpha/2], the threshold indicator is one. The FIRST mark alone
gives, on a fixed current/horizon strip away from zero,
\[
 E\left[{1\over\kappa N_L(\tau)}
  \sum f(L-R_k)1_{\{D_\alpha(c)>b\alpha z\}}\right]
 \ge {c\over N_L(\tau)}
       \int_{\tau^\eta}^{\alpha/2}f(a+\tau)\,da .
\]
Here the first-event density contributes exp(-kappa(c-a)), uniformly
bounded below on the fixed strip. The displayed integral equals
\[
 \sigma\log{Z(\tau+\tau^\eta)\over Z(\tau+\alpha/2)}
 =\sigma\log z-\sigma\log\log(1/\alpha)+O(1).
\]
Since N_L is comparable to log z, the ratio is bounded below by a
positive constant uniformly on that z interval. Its integrated
intermediate-age threshold budget is at least c M_alpha.

This shows why the origin trace plus an unweighted time integral,
even with a sharp pathwise temporal modulus, does not justify the
weighted Hardy trace in LFT7. A proof for the native family must use
the deterministic SPATIAL decoder, kinetic/source compatibility,
native jump/transport work, or another relation absent from this
scalar test. The test says nothing by itself about the actual native
Brier risk, which can be smaller than this particular classifier bound.

## 6. Continuation point and native order

The useful new reduction is LFT4--7. The fixed-old part is already paid;
the remaining issue is neither a generic fixed-old Bayes loss nor
the path-weight non-uniform-integrability statement LCP18. It is a
source-age trace between the physical scales tau^eta and a_0.

A sufficient next result is an o(D_alpha) estimate for LFT5 on a fixed
deterministic floor family, where
\[
 D_\alpha=\int_{z_-}^{M}{dz\over z\log(e+z)}
\]
diverges. A constant bound would suffice. This must be paired with
LCP's still unpaid complete M physical current before any target
conclusion. Alternatively an exact combined source/current identity
could bypass the standalone classifier trace.

All fixed floors, source parameters, and the common time strip are
chosen before j tends to infinity at fixed alpha. No derivative bound
depending on j was used. The fixed ell_+ is structural. All source
receivers and all subsequent physical tails remain.

Provenance: /root requested a test of SAC16 and LCP11 at the immutable
fine face. The current-time layer cake pays fixed-old cohorts, while
STB's true-parent classifier pays the exponentially recent band.
Their combination yields the precise intermediate-age gate above.
