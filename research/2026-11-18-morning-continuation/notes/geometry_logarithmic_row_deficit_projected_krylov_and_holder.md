# A logarithmic row-deficit condition for projected Krylov and classical Hölder estimates

18 November 2026. LDK29 v1. Proper-class theorem, independent audit
requested. This extends SPK29's full-mark calculation to arbitrarily
large pointwise contrast on the specified sets of angular directions
and radial scales.

## Coefficient class and conclusions

Fix the target tuple \(d,\sigma=2s,\lambda,\Lambda\) and \(M<\infty\).
There exists \(\gamma_*=\gamma_*(d,\sigma,\lambda/\Lambda)>0\).
For each kernel suppose there are a measurable increment-even,
base-independent envelope \(m(w)\in[\lambda,\Lambda]\) and measurable
\(g:(0,\infty)\to[0,1]\) with the following properties. With \(q\)
the multiplier of \(|w|^{-d-\sigma}\), require \(q(z,w)\le m(w)\) and
at every equation base \(z=(t,x,v)\), for almost every radius \(r\),
\[
 \fint_{\mathbb S^{d-1}}\big[m(r\theta)-q(z,r\theta)\big]
                      d\theta\le\Lambda g(r).                       \tag{1}
\]
The normalized counting measure is used when \(d=1\). The sole
scale condition is that for **every** \(0<r<R<\infty\),
\[
                 \int_r^R g(u)\,\frac{du}{u}
                     \le M+\gamma_*\log(R/r).                       \tag{2}
\]
The angular directions attaining the largest pointwise deficit may
change with every base and radius. The two fixed envelopes may vary
with the kernel. The constants below are uniform over them.

1. For any existing actual predictable global kinetic row with these
   deterministic envelopes (pathwise almost everywhere in time), the
   original spatial occupation satisfies SPK29 (1), including its
   Borel sets, arbitrary starting phases and the same exponent
   \(\theta_0=\sigma/(2\sigma+d-1)\) on fixed buffered strips. The
   constants additionally depend on \(M\) and the tuple. In dimension
   one the buffered global spatial \(L^2\) assertion still holds.
2. In the repository's classical convention (CB7), bounded solutions
   on the **exact target domains** under (1)--(2) satisfy its Euclidean
   interior \(C^\alpha\) estimate. Here \(\alpha>0,C<\infty\) may
   depend on \(M\) and the target tuple. No smoothness in \(t,x,v\) is
   required and the original nonlocal receiving-velocity tail is kept.

For example \(m\equiv\Lambda\) is allowed with unrestricted variation
from \(\lambda\) to \(\Lambda\) on a sufficiently small angular fraction
at **every** radius, and otherwise \(q=\Lambda\). The angular sets may
depend on all base variables and the radius. Another permitted case
uses all directions on a measurable radial set whose logarithmic length
in each interval of length \(L\) is at most \(M+\gamma_*L\). No bands, uniform
band widths, or pairwise band gaps are required. A general \(m(w)\) may
have large radial and angular variations even on the complement of the
exceptional marks.

The prior separated-band result SAH
(ffc05970d289e5b31921cdf3bcaadf612a8c3885) uses
a constant baseline with unrestricted two-sided changes on fixed,
sufficiently separated radial bands of bounded logarithmic width.
The present
class uses a **one-sided** envelope and a mean deficit. No inclusion
of every two-sided SAH row into this class is asserted. The supporting
SPK29 result is f8a562a19145681079b7d8df9257dab9020c3e22.

## 1. True rough envelope and the log-scale calculation

Normalize the upper coefficient to one as in SPK29. The normalized
bounds are \(\lambda_0=\lambda/\Lambda\le q\le m\le1\); rescaling
velocity and position translates the radius profile on the logarithmic
line and preserves (2). Hou--Zhang,
<https://arxiv.org/html/2410.18614v2>, Theorem 1.1 and (1.7),
(1.9),(1.13),(1.14), apply to this one autonomous symmetric Lévy
envelope \(m\), including arbitrary radial dependence. Increment
evenness gives the required annular cancellation. In particular for
each duration \(h\) the fully normalized density and its first two
derivatives in the kinetic coordinates obey (2) of SPK29 up to uniform
relative constants depending on \(d,\sigma,\lambda_0\). At scaled
time one the newly scaled envelope is \(m(h^{1/\sigma}\,\cdot)\);
it has the same bounds. This avoids any claim of exact self-similarity
for a nonhomogeneous envelope.

For \(P_s(x,v)=p^m_{T-s}(y-x-(T-s)v,z-v)\), the backward identity
uses \(L_m\). Its negative paired increments are bounded as in SPK29 (3).
Since \(q-m\le0\), (1), polar coordinates and \(h=T-s\) yield
\[
 (\partial_s+v\cdot\nabla_x+L_q)P_s
 \le \frac{C}{h} P_s
        \int_{\mathbb R}K(u)\,g(h^{1/\sigma}e^u)du,\qquad
 K(u)=
 \begin{cases} e^{(2-\sigma)u},&u<0,\\ e^{-\sigma u},&u\ge0.
 \end{cases}                                                        \tag{3}
\]
Indeed \(K\) is exactly the radial integration of
\(\min\{(r/h^{1/\sigma})^2,1\}r^{-\sigma}\) after scaling; the
spherical and normalization constants were folded into \(C\).
The potentially unbounded large positive arriving increments remain
favorable in this sign calculation.

Integrate the right-hand relative coefficient over physical time to
remaining duration \(h<T\). For each \(u\), set \(\ell=(\log b)/\sigma\)
in the integration \(h<b<T\) to obtain
\[
 \int_h^T\frac{db}{b}\int K(u)g(b^{1/\sigma}e^u)du
 \le\|K\|_1\{\sigma M+\gamma_*\log(T/h)\}.                           \tag{4}
\]
This uses (2) on each translated logarithmic interval before integrating
in \(u\). In particular rough bands can be clustered. Gronwall gives
the actual phase rectangle bound SPK29 (5) with
\[
         \zeta=C\|K\|_1\gamma_*,
      \qquad \text{prefactor at most } C_{a,H}e^{C\sigma M\|K\|_1}.
\]
Choose \(\gamma_*\) so \(\sigma\zeta\le1/2\). Initial normalization
and the positive lower bound of \(p_h^m\) on its normalized core are
uniform over the envelope by the same kernel theorem.

## 2. Projected occupation and all normalized start times

Repeat SPK29 sections 2--3 with the true signed measure from \(q-m\).
Its total variation is at most \(\mu_s^R\); a small pointwise multiplier
is no longer needed. The positive constant-envelope Fourier damping
has exact symbol
\[
   \exp\!\left\{-\int_0^h\psi_m(r\xi)dr\right\}
        \le e^{-c\lambda_0|\xi|^\sigma h^{1+\sigma}},\qquad
   \psi_m(\eta)=\int(1-\cos(\eta\cdot w))m(w)|w|^{-d-\sigma}dw .
\]
The same bound gives a uniformly bounded baseline spatial \(L^2\)
norm on a buffered interval. In particular all true marks, the
one-sided subtraction of the true exit in SPK29 (11), and the
high-frequency gain \((1-\sigma\zeta)/(2(1+\sigma))\) survive.
The stop dependence from transverse velocity Plancherel remains
\((1+R)^{(d-1)/2}\). This proves conclusion 1. Its proof does not
claim that the signed source is small in absolute size.

Here is explicitly the early-age modulus needed for the old classical
bridge. Take a normalized horizon of fixed bounded length (one after
a structural choice of units), and let \(|E|=\delta\le1\).
On any dyadic strip \([b,2b]\subset(0,1]\), the kinetic scale change
\(t'=t/b,\ x'=b^{-1-1/\sigma}x,\ v'=b^{-1/\sigma}v\)
gives the same row class with envelopes \(m(b^{1/\sigma}w)\) and
\(g(b^{1/\sigma}r)\), and the corresponding Galilean base shift.
The buffered \([1,2]\) result therefore bounds this strip by
\[
 C b\,\min\{1,(\delta/b^{D_t})^{\theta_0}\},\qquad
                             D_t=1+d(1+1/\sigma).
\]
For \(b\ge \delta^{1/(2D_t)}\) sum \(Cb\delta^{\theta_0/2}\);
the earlier strips cost at most \(C\delta^{1/(2D_t)}\).
The resulting common modulus is
\(C(\delta^{\theta_0/2}+\delta^{1/(2D_t)})\), with a structural
constant for larger \(\delta\). A deterministic time shift does
not alter the envelopes. Pre-stopping at a kinetic-box exit only
lowers a positive occupation. Thus this is a uniform CB1.1 modulus
at every normalized scale and every deterministic start, with either
sign of the kinetic transport by reflection.

## 3. Preserving the class in the classical bridge

We use CB7, the audited conditional classical implication in
research/legacy-root/notes/undated/conditional_holder_bridge.md
(current ledger blob 2cd23572809bca17986841017590f6810fba2d10).
Its CB2--CB6 geometry applies to any realized original row with the
broad ellipticity bounds and the preceding uniform projected
occupation modulus. Its essential-norm and finite-row approximation
must be carried out in this restricted class.

Follow CB7b through its pointwise velocity cutoff \(G\), which preserves
the supersolution comparison almost everywhere at the needed senders.
Define the lower extremal using all even \(q'(w)\) with
\(\lambda_0\le q'\le m\) and
\(\fint(m(r\theta)-q'(r\theta))d\theta\le g(r)\) for a.e. \(r\).
These constraints are independent of the base. The extremal is continuous
on compact interiors because changes are bounded by the integral of
the change of the paired increment against the fixed upper stable
measure. Use the local classical bound for small marks and the cutoff
for large marks as in CB7b. Thus the almost-everywhere supersolution
inequality extends to every comparison point.

For clarity, a jointly measurable admissible minimizing selector exists
without making choices separately at each base. At each \(r,z\) put
\(F(\theta)=\delta_{r\theta}^2G(z)\) and
\(c(\theta)=m(r\theta)-\lambda_0\). Maximize
\(\fint b(\theta)F(\theta)d\theta\) over \(0\le b\le c\),
\(\fint b\le g(r)\), then set \(q_{\min}=m-b\).
If \(g=0\) take \(b=0\). If \(\fint c1_{\{F>0\}}\le g\), take
\(b=c1_{\{F>0\}}\). In the remaining case take a nonnegative weighted
upper quantile \(\tau\) satisfying
\[
 \fint c1_{\{F>\tau\}}\le g\le\fint c1_{\{F\ge\tau\}},
\]
and put \(b=c[1_{\{F>\tau\}}+\omega1_{\{F=\tau\}}]\), with common
\(\omega\in[0,1]\) chosen to use exactly the remaining budget, or zero
when the level is null. The quantile is measurable by its definition
as an infimum over rational thresholds of measurable tail integrals.
In the remaining case \(g\) is strictly smaller than the positive-score
mass, hence the quantile is positive. The threshold rule is optimal
by integrating \((b-b') (F-\tau)\ge0\) for every competitor on each
strict side, and using \(\int(b-b')\ge0\). The evenness of \(F,c\)
preserves increment evenness, including possible atoms when \(d=1\).

Set the multiplier to \(m(w)\) for \(|w|<\delta_0\), retaining the
selector on larger marks. This can only decrease its putative deficit
from \(m\), so (1)--(2) are retained. The operator error in the
supersolution comparison is bounded in absolute value by
\(C\delta_0^{2-\sigma}\|D_v^2G\|_\infty\) locally, or the common
small-increment modulus in CB7's more general classical formulation.
Extend outside the comparison region by \(m(w)\).
The resulting small-mark Lévy driver is deterministic; interlace
the finitely many larger actual proposals by the same recursive
construction as CB7a. This gives the required backward and forward
finite-perturbation laws with their full original receiving values.
No arbitrary measurable-row existence theorem has been used.

Apply CB2--CB6 to the nonnegative corrected supersolution and let
\(\delta_0\downarrow0\) exactly as in CB7c. The minimum radius has
disappeared from the already proved occupation modulus. This proves
conclusion 2 with its original local domains, Euclidean norm and full
velocity-strip bound.

The unrestricted target still allows \(q\) for which every deterministic
upper envelope has a large mean deficit on every logarithmic scale.
The positive threshold in (2) is a proved sufficient criterion, not
something derived for that general case.
