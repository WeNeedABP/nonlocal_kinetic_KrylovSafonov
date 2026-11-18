# Independent audit of log-fast observations and stopped-clock potentials

**SC-FLG30-A1, 18 November 2026.**
Verdict: **NO_GAP_FOUND in the stated auxiliary conclusions of FLG30 v2**.
The signed dynamic dilation payment remains unproved, exactly as the
source states. This audit does not promote the static potential estimate
to a bound on its unsigned time derivative.

Audited source:
[forecast_logfast_observation_stopped_clock_potential.md](forecast_logfast_observation_stopped_clock_potential.md),
FLG30 v2, blob
\(\mathtt{9a49d2ac18389fc7bc1c1ce48535ac1b0d012f5a}\).
The complete v1 source,
\(\mathtt{f3d2bbeb8a08578d9dcd9d1513402a9bfa515798}\),
was first read and independently reconstructed. Exact-text comparison
then verified that v2 adds the requested real-moment interpolation and
fixed fine-face exponent, corrects a cross-reference, and records that
lineage; it makes no new dynamic claim.

The reviewer also read FNH30, FGH30, and FKG30 in full, and checked the
exact CPB stopped semimartingale source, true overshoot convention, and
clock continuity in blob
\(\mathtt{9c264371414cff9e6206dfe9c9abb6c36147c00d}\).

## 1. Log-fast kernel and every real mark

For \(g_b(z)=C_b\exp[-(\log(e+|z|^2))^b]\), \(1<b<2\),
the logarithmic gradient is bounded by
\[
 C(1+\log(1+|z|))^{b-1}/(1+|z|).
\]
Its derivative is bounded as well. Splitting the center into
\(|z|\le2|h|\) and \(|z|>2|h|\) proves the source's uniform-center
shift bound. Positive mixtures inherit bounded relative first and second
derivatives, hence bounded logarithmic derivatives, independently of
the mixture amplitudes.

For the fixed-heavy variant, in normalized fast coordinates the heavy
component is \(j_{\rm fixed}(\Gamma_r^{1/2}z)\), up to a scalar
amplitude. The operator norm of \(\Gamma_r^{1/2}\) is bounded for
\(r\le1\), so the same derivative bounds are uniform in age.
Superpolynomial decay of \(g_b\) gives
\[
 g_{b,\Gamma_r}(Y)
 \le C\det(\Gamma_r)^{-1/2}j_{\rm fixed}(Y),
\]
and the actual Student shift ratio supplies the second logarithmic
ratio bound with cost \(CA+M_s\log(1+|h|)\).

For normalized marks below one, the true even pairing removes the
linear term and leaves \(C|h|^2\). For larger marks, put
\(y=\log|h|\). Up to
\(Y_q=c_0q^{1/(b-1)}\), the fast shift bound gives
\[
 (q-1)(e^{\ell_+/(q-1)}-1)
 \le C(1+y)^b e^{\sigma y/4}.
\]
This is uniformly integrable against \(e^{-\sigma y}dy\).
Above \(Y_q\), the Student bound gives a tail at most
\[
 Cq\exp(CD-c_\sigma Y_q).
\]
It tends to zero exactly under \(D=q^a\) and \(a(b-1)<1\).
The constant multiplying \(D\) may depend on the fixed schedule, but
\(D=o(Y_q)\) absorbs every such fixed constant. The final clock constant
can consequently be structural while its asymptotic threshold depends
on the schedule. Physical scaling contributes precisely \(r^{-1}\).

This verifies the full-mark estimate, including the fixed-heavy
alternative. It does not prove a signed lower bound for the log-fast
frozen observation current; such a bound is not claimed in FLG30.

## 2. Parameter and fine-face checks

With \(q\) of order \(\log L\), \(D=q^a\), and \(A=qD\), every fixed
power of \(\log L\) is \(o(L)\). Thus
\(\alpha e^{CA}\) and \(\sqrt{\alpha}e^{CA}\) vanish for any fixed
\(C\). Also \(q\alpha/\delta=1/(\delta_0D)\to0\), and all finite
multiples of \(q\alpha\) tend to zero, preserving the actual raw-tail
moment range.

At the fine face, the velocity coordinate difference is bounded by
\(C e^{-(\delta_0+1)A}\). The spatial coordinate difference after
undoing the future free chart is bounded by
\(C e^{-(\sigma K+\delta_0+1)A}\). Since \(K>\delta_0+1\), taking
its \(1/(1+\sigma)\)-power yields at least the same decay as the
velocity coordinate. The asserted kinetic-distance estimate is
therefore valid in both coordinates.

The sharp \(\alpha\)-modulus then produces the required interval length
\(1-\delta\) for sufficiently small \(\alpha\). The independent fast-noise
tail is \(e^{-cA^b+O(A)}\), and the whole heavy component can be charged
by its probability. The actual phase-tail contribution has exponent
\(-M\beta A/2+O_M(q)\). Since \(q=o(A)\), choosing the fixed phase and
mixture constants in the stated order produces any required fixed
fine-face exponent.

Continuous/common-middle receivers retain zero loss. The remaining
opposite overshoots and true box receivers are paid with the actual raw
moments at fixed \(\alpha\), before the classical limit is removed.
No changed receiving law or omitted overshoot is needed.

## 3. Higher moments of the stopped curvature clock

The inherited identity is
\[
 H=H_0+M-K+E,
\]
where \(K\) is continuous increasing and its charged senders satisfy
\(H_{t-}\le g\). At a bounded clock localization,
\[
 K_T^{m-1}H_T
 =\int K^{m-1}dM-\frac{K_T^m}{m}
   +\int K^{m-1}dE
   +(m-1)\int K^{m-2}H_{t-}\,dK.
\]
The last term is at most \(gK_T^{m-1}\).
The true terminal negative height is bounded by \(O_*\), including
a stopping overshoot. The source term is at most
\(e_TK_T^{m-1}\). Taking expectations and absorbing
\(K_T^{m-1}O_*\) by Young's inequality gives the displayed recursion.

Starting from the actual first moment \(EK_T\le C\alpha\), induction
yields
\[
 \limsup_j EK_T^m\le C_m\alpha g^{m-1}
\]
for each fixed integer \(m\). The source error is removed first at fixed
\(\alpha\); \(g\) is a fixed multiple of \(\alpha A\) and dominates
the remaining \(O(\alpha^2)\) drift. Uniform localized bounds and
monotone convergence remove the clock localization.

The moment bound does not require a bounded positive terminal height.
It uses only the upper sender bound under \(dK\) and the genuine
negative overshoot at the terminal time. Continuity of \(K\) ensures
that no additional stopping-jump product has been missed.

### Real orders

For real \(2m>1\), choose an integer \(k\ge2m\). Hölder interpolation
between the first and \(k\)-th moments gives
\[
 E K_T^{2m}
 \le (E K_T^k)^{(2m-1)/(k-1)}
       (E K_T)^{(k-2m)/(k-1)}
 \le C_m\alpha g^{2m-1}.
\]
This is the repair explicitly included in v2. Merely using the
\(k\)-th moment by a single Lyapunov inequality would lose the required
power of \(A\).

Together with the finite-power estimate \(E\Theta_i^2\le C\), Cauchy
now gives exactly
\[
 E[K_t^m\Theta_i]\le C\alpha^m A^{m-1/2}.
\]

## 4. KKT and outer-power exponents

The paired actual hinge inequality and the current constrained
minimizer give, in an interior or smaller-gradient channel,
\[
 U_i(y;f)^m
 \le F_{1-i}(y)F_i(y;f)H_i(y)^{m-2}.
\]
The power relation
\(H_i\le2P_i^{1/q}B^{1-1/q}\) then yields the source's exponents
\[
 a_m=(1-2/m)/q,\qquad
 \eta_m=(1-2/m)(1-1/q),\qquad
 2/m+a_m+\eta_m=1.
\]
At the remaining boundary, the active gradient is supported on a real
raw overshoot and \(u_i\le\Theta_i\). Direct Hölder gives the larger
risk exponent recorded in FLG24; it can be reduced to the interior
exponent using the uniform upper risk bound. No minority-channel
denominator or \(2^q\) penalty is introduced.

For outer \(p\), the exponent
\[
 \eta_{m,p}=(\eta_m+p-1)/p
\]
is positive for fixed \(m>2/p\) and large \(q\).
The Hölder powers of \(F_{1-i},F_i(f),P_i,e=\rho^{1-p}B^p\), and
the remaining reference factor are
\[
 1/m,\quad1/m,\quad a_m,\quad\eta_{m,p},\quad
 (1-p)(1-\eta_{m,p}),
\]
and they sum to one. Their reference powers multiply to exactly
\(\rho^{1-p}\). This verifies the unpadded, rare-channel estimate
without a negative power of the output padding.

For \(f=K_t\), multiplication by \(q/\delta\) gives
\[
 CqA^{-1/(2m)}
 =Cq^{1-1/(2m)}D^{-1/(2m)}.
\]
It tends to zero precisely when \(a>2m-1\).
The stated example \(p=1,m=4,a=8,b=11/10\) meets both parameter
conditions and gives \(q^{-1/8}\).

## 5. Inward finite-envelope potential

For each interpolation parameter, the losses decrease as
\(H\) is replaced by \(H+\theta K\). Their paired bounds and
boundary estimates retain the same overshoot weight.
The actual envelope theorem therefore gives
\[
 -\partial_\theta E_{p,\theta}
 =\frac q\delta\sum_i\int\beta_{\theta,y}
               K_tu_{i,\theta}G\,d\mu_i\,dy\ge0
\]
at the regularized level, with legal limiting estimates.
Integration in \(\theta\) defines the positive finite difference
\(Q_p=E_{p,0}-E_{p,1}\). It is an actual optimized envelope
difference, not a bare gradient assigned a fictitious time derivative.

The coarse face vanishes because \(K_0=0\).
The fine zeros persist under the inward shift. Version 2 fixes
\(0<\eta_0<1-2/(mp)\) before selecting
\(B_*>\sigma K\gamma/\eta_0\), so the weighted fine face tends to
zero with fixed parameters. Common-middle zero receivers and the
existing source/overshoot payments are preserved.

The exact drift of the augmented history label is
\[
 d(H+\theta K)=dM-(1-\theta)dK+dE.
\]
Its receiving clock value is unchanged at a physical jump because
\(K\) is continuous. This is a legitimate history augmentation of the
same native law.

## 6. Audit boundary

The preceding estimates prove the auxiliary full-mark clock, moment,
static KKT, and finite-potential assertions. They do not determine the
sign of the physical derivative of \(Q_p\), compare two different
optimized current identities, or bound
\(\int r^{-\gamma-1}Q_p\,dt\) by its small endpoint values.
The moderate-noise dilation/reserve obligation remains present.
No unrestricted Hölder conclusion follows from this audit.
