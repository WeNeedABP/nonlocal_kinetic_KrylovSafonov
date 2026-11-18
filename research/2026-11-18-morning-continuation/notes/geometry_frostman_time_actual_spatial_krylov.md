# Spatial Krylov estimates at Frostman-distributed observation times (FTK29)

Write \(\sigma=2s\). Let \(\vartheta\) be a finite positive measure
on a buffered time strip \([a,H]\), \(0<a<H<\infty\), with
\[
        \vartheta(I)\le M|I|^\alpha,\qquad
               \frac{\sigma}{1+\sigma}<\alpha\le1                  \tag{1}
\]
for all intervals. For every sufficiently small relative contrast
\(\epsilon=1-\lambda/\Lambda\), depending only on
\(d,\sigma,\alpha\), every actual original predictable kinetic law
satisfies, for Borel \(G\subset[a,H]\times\mathbb R^d\),
\[
 E\int 1_G(t,X_t)\,\vartheta(dt)
       \le C\min\{1,[(\vartheta\otimes dx)(G)]^{
                              \sigma/(2\sigma+d-\alpha)}\}.         \tag{2}
\]
In particular the actual spatial occupation against this possibly
singular time measure has a density relative to
\(\vartheta(dt)dx\). The constant may also depend on
\(a,H,M,\Lambda\); the initial phase distribution is arbitrary.
At \(\alpha=1\) this recovers the ordinary-time exponent of SPK29.
For nonzero \(\vartheta\), and compact starting phases, two such
laws have positive unblurred spatial overlap against \(\vartheta\)
after a further contrast reduction depending on the fixed geometry
and measure. Both populations can be restricted to actual paths with
bounded velocity.

The threshold in (1) arises from an ordinary velocity Fourier trace
of the **actual coefficient**, not an identification of a
Lebesgue-a.e.-time density at a singularly chosen output.

## 1. The age-ray trace against an arbitrary Frostman time measure

Normalize the upper row coefficient to one by a common spatial and
velocity dilation, as in
[SPK29](geometry_small_contrast_actual_spatial_krylov.md), frozen
\(f8a562a19145681079b7d8df9257dab9020c3e22\). Its §§1–2 on the
same original law supply the following exact inputs. For a dyadic
spatial Fourier frequency \(N\ge1\), put
\(b_N=N^{-\sigma/(1+\sigma)}\). Stop at the first velocity excursion
of size \(R\ge1\) relative to the initial Galilean frame.
For a dyadic age slab \(b\le h\le 2b\), denote by \(A_{s,w}\)
the actual signed alive coefficient measure with multiplier
\(q_s(w)-1\). At every relevant \(|\xi|\asymp N\),
\[
 |\widehat A_{s,w}(\xi,h\xi)|
          \le4|\widehat F_{s,w}(\xi,h\xi)|,\qquad
 \|F_{s,w}\|_2^2\le C\epsilon^2 b_N^{-\zeta}
                             \max(1,b/b_N)^d,\quad
                           \zeta=C_{d,\sigma}\epsilon.              \tag{3}
\]
Here \(F_{s,w}\) is the true measure convolved at its two specified
scales. Its velocity support is in \(B_{R+C}\); for each physical
source \(s\) it is fixed as \(h\) varies on this slab. Indeed the
one-sided constant stable kernel test gives the true phase rectangle
mass bound \(C b_N^{d(1+2/\sigma)-\zeta}\) at radii
\(N^{-1},N^{-1/(1+\sigma)}\). Positive compactly supported
phase convolution at scales \(N^{-1},\min(1,(Nb)^{-1})\) and its
nonvanishing Fourier multiplier give (3). These arguments concern
Lebesgue source time \(s\), which remains the original compensator
time throughout.

For any finite measure \(m\) satisfying (1)'s Frostman bound, any
\(B\ge1\), and an \(L^2(\mathbb R)\) function \(g\) with Fourier
support in \([-B,B]\), its continuous bandlimited representative
satisfies
\[
               \int |g|^2 dm\le C_\alpha M B^{1-\alpha}\|g\|_2^2. \tag{4}
\]
Take a Schwartz convolution kernel \(\psi_B(u)=B\psi(Bu)\) whose
Fourier transform is one on this frequency interval. Then
\(|g|^2\le C|\psi_B|*|g|^2\) by Cauchy–Schwarz, while
\(\sup_y\int|\psi_B(u-y)|dm(u)\le C_\alpha M B^{1-\alpha}\)
by summing the rapidly decreasing dyadic annuli. Translates and
restrictions of \(\vartheta\) have this identical upper bound.

For fixed \(s,w,\xi\) apply (4) in \(h\) to
\(g(h)=\widehat F_{s,w}(\xi,h\xi)\), whose spectral support in the
age variable is bounded by \(C N(R+1)\), from its true velocity
support. Plancherel along the projected velocity and
Cauchy–Schwarz on its transverse slices give
\[
 \int_{\mathbb R}|g(h)|^2dh\le
  C N^{-1}(1+R)^{d-1}
            \int|\mathcal F_xF_{s,w}(\xi,v)|^2dv.
\]
Integrate in the spatial shell and use spatial Plancherel and (3).
This yields
\[
 \begin{split}
 &\int_{a/2}^H ds\int_{b\le t-s\le 2b}\vartheta(dt)
    \int_{|\xi|\asymp N}|\widehat A_{s,w}(\xi,(t-s)\xi)|^2d\xi\\
 &\hspace{10mm}\le C M\epsilon^2(1+R)^{d-\alpha}N^{-\alpha}
                   b_N^{-\zeta}\max(1,b/b_N)^d.                    \tag{5}
 \end{split}
\]
The translated observation measure enters within a fixed *source*
time \(s\). There is no assertion of independence between a
state-dependent row and its velocity projection.

## 2. The true signed Duhamel term and the singular output times

Put \(s_0=a/2\). The Fourier transform of the actual signed spatial
Duhamel term at a deterministic output time \(t\) is
\[
 \widehat D_R(t,\xi)=\int_{s_0}^t
 e^{-c|\xi|^\sigma (t-s)^{1+\sigma}}
 \int[\cos((t-s)\xi\cdot w)-1]\,
                \widehat A_{s,w}(\xi,(t-s)\xi)\,\nu(dw)\,ds .
\]
This formula has a measurable everywhere-in-\(t\) distributional
version given by the written integral. Indeed its absolute value
is bounded by
\(C\epsilon\int_0^t e^{-c|\xi|^\sigma h^{1+\sigma}}
  (|\xi|h)^\sigma dh\le C\epsilon\), uniformly in \(\xi,t\).

For one shell and one age slab apply Cauchy–Schwarz in the true
source time (length \(b\)) at each fixed \(t,\xi,w\), then (5)
and Minkowski in the full mark. The exact mark integral of
\(\min(1,(Nb|w|)^2)\) is \(C(Nb)^\sigma\). The contribution in
\(L^2(\vartheta(dt)\,dx)\) is at most
\[
 C\epsilon(1+R)^{(d-\alpha)/2}
  N^{\sigma-\alpha/2} b^{\sigma+1/2} b_N^{-\zeta/2}
   \max(1,b/b_N)^{d/2}e^{-c N^\sigma b^{1+\sigma}} .
\]
Sum the age slabs at \(b_N\), using the positive small-age power
and large-age exponential. The full spatial shell norm is bounded by
\[
  C\epsilon(1+R)^{(d-\alpha)/2}
      N^{-\frac12[\alpha-\sigma(1+\zeta)/(1+\sigma)]}.              \tag{6}
\]
Thus the exact sufficient condition is
\(\alpha>\sigma(1+\zeta)/(1+\sigma)\). Condition (1) ensures this
after the asserted contrast choice. The low-frequency bound follows
from the displayed absolute Fourier estimate. Consequently \(D_R\)
has an \(L^2(\vartheta(dt)dx)\) density of norm at most
\(C\epsilon(1+R)^{(d-\alpha)/2}\). The Fourier-shell sum identifies
the same distributional version at \(\vartheta\)-almost every time:
pair with any Schwartz spatial test, use its integrable Fourier
transform and the preceding uniform bound for all time representatives,
and then a countable determining family.

For each deterministic \(t\) the original Dynkin identity with the
stable reference test stopped at the first true exit is the spatial
measure identity
\[
        \operatorname{pr}_x\mu_t^R
         =\operatorname{pr}_x(P^0_{t-s_0})^*\mu_{s_0}^R+
                                      D_R(t)-J_R(t).
\]
Here \(\mu_t^R\) uses \(\{t<\tau_R\}\), and
\(J_R(t)\) is the nonnegative stable continuation from the actual
exit state on \(s_0<\tau_R\le t\), including the true overshoot.
To obtain this version directly, test the stopped process at the
fixed \(t\) on bounded spatial Fourier characters and use the
full stable backward multiplier as in SPK29 §3. Its generator
remainder has the displayed integrable mark majorant; a countable
spatial test family then gives the measure identity. Thus a
Lebesgue-a.e. change of representatives in an unknown output density
is never integrated against \(\vartheta\). The initial reference
term has uniformly bounded spatial \(L^2\) norm for \(t\ge a\), by
the positive time margin from \(s_0\).

Discarding the nonnegative exit sink gives the alive contribution
on \(G\) at most
\(C[1+\epsilon(1+R)^{(d-\alpha)/2}]
 [(\vartheta\otimes dx)(G)]^{1/2}\). The missing actual paths cost
at most \(\vartheta([a,H]) P(\tau_R\le H)\le C R^{-\sigma}\).
Optimize at \(R=[(\vartheta\otimes dx)(G)]^{-1/(2\sigma+d-\alpha)}\)
for product volume at most one, with the null case by a limit. This
proves (2). For a random starting velocity first condition on the
starting phase and shift to its own Galilean frame; each time-slice
translation preserves the product volume of its transformed \(G\).

For compact initial phases a common bounded compact of phases at
\(s_0\) carries a fixed positive survived mass for both laws, by the
uniform original maximal bound and the transport integral. At every
buffered \(t\) its positive reference spatial kernel has a common
positive lower bound on a fixed output ball, uniformly in the two
starts. The integrated mass of each exit sink is at most
\(\vartheta([a,H])P(\tau_R\le H)\). Taking \(R\) large first, then
\(\epsilon\) small in the true signed \(L^2\) estimate on this
output ball, preserves positive overlap of the two actual alive
spatial submeasures against \(\vartheta(dt)dx\). The measures
being compared retain the original bounded-velocity histories.
