# A single sharp-family row with homogeneous exterior marks

**HEM29 v1.** 18 November 2026. This is a quantitative modification
of the fixed-rate SBR selector. It retains a native small-deficit
estimate with an explicit multiplicative cost, while every sufficiently
large physical mark has exactly one constant amplitude.

Use SBR28's actual classical strip, original comparison multiplier
$k_j\in[\lambda,\Lambda]$, $\nu(dw)=|w|^{-d-\sigma}dw$, true growing
box, cutoff error in $j$, and deterministic nonnegative fields
$g_0=W_j+B_j$, $g_1=1-W_j+B_j$. The barrier and selector tolerance
are chosen as in SBR4--8, so on the box
$(T+L_{k_j})g_i\le-\mathrm{sel}_j$. Fix
$0<q_{\rm lo}<\lambda\le\Lambda<q_{\rm hi}$ independently of the sharp
parameter $\alpha$, and initially fix a smooth positive mark scale
$\varepsilon(t)$ on the whole compact strip. Let $\chi$ be a smooth
cutoff in $[0,1]$ equal to one up to radius one and zero from radius
two onward. Use one common row
$$
 q^*=\chi(|w|/\varepsilon(t))q_{\rm SBR}
                +(1-\chi(|w|/\varepsilon(t)))\lambda .              \tag{1}
$$
The same row is used for both original colors and all amplitudes
$0<r\le r_0$ on NST29's original plateau. The coefficients are
continuous for nonzero marks on the approximations and satisfy the
same fixed ellipticity bounds, so the SBR full-tail law construction
and actual box stop apply. After exit keep the actual phase path and
use the stopped value of the deficit.

Put $d_i=\min(r,g_i)$ before exit and $d_i=r$ afterwards. This is a
bounded nonnegative deficit with actual receiver at the true exit
(the untruncated $g_i$ is at least $r$ there). For an active point
$g_i<r$ set $D=\delta_w^2g_i$. The difference from capping the two
receivers is nonpositive:
$\delta_w^2d_i=D-R_i(w)$, $R_i(w)\ge0$. On the piece of (1) using
$q_{\rm SBR}$, the centered drift relative to the original comparison
is nonpositive up to the already paid SBR tolerance. On the constant
piece,
$$
 \lambda\delta_w^2d_i-k_jD=(\lambda-k_j)D-\lambda R_i
        \le(\Lambda-\lambda)D_-
        \le2(\Lambda-\lambda)d_i,                                  \tag{2}
$$
since both genuine $g_i$ receivers are nonnegative. On inactive
senders $d_i=r$ and the capped receiver motion contributes only a
nonpositive drift; the concave corner contribution has the same
favorable sign. Multiplication of SBR's markwise tolerance by
$\chi$ requires no larger barrier payment. Thus the bounded localized
deficit has drift at most $a(t)d_i\,dt$, where
$$
 a(t)=(\Lambda-\lambda)\int_{|w|\ge\varepsilon(t)}\nu(dw)
         =C_{d,\sigma}(\Lambda-\lambda)\varepsilon(t)^{-\sigma}.
$$
This reasoning can equivalently use a smooth concave cap with
nonnegative range and the finite-variation corner limit of SBR.
The deficit after exit is constant so the same upper drift applies.
Consequently $e^{-\int_0^t a}d_i(t)$ is a nonnegative supermartingale
and, for the original $I=i$ anchor and every stopping time $\tau\le H$,
$$
 \mathbb E_i d_i(\tau)\le
      e^{\int_0^H a}\,[C_H\alpha+o_j(1)].                           \tag{3}
$$
In particular every exterior mark $|w|\ge2\varepsilon(t)$ has exactly
constant amplitude $\lambda$. The law is not transferred from a
different selector: (2)–(3) hold on this declared process. The
comparison uses the original $k_j$ only to verify its drift. For a
fixed floor the coefficient $\varepsilon$ may also be tied to one
declared physical horizon, with positive lower bound on that strip.

On the BRC or TKH observer, the physical covariance numerator $W^w$
therefore vanishes for $|w|\ge2\varepsilon(t)$. In PBS29's square
it suffices to pay the small component of the coefficient energy on
the active marks. At width $h$ its loss in (4) of PBS29 is multiplied,
up to a structural constant, by
$$
 \min\{1,(\varepsilon(t)h^{-1/\sigma})^{2-\sigma}\}.                \tag{4}
$$
Indeed the unit scaled radial integral is only up to
$2\varepsilon(t)h^{-1/\sigma}$, where the small-mark integrand is
$C\eta^2$. The entire positive common production can still be retained
up to the fraction stated there.

On a fixed decreasing-width path $h=T-t$, write
$L=\log(H_0/h_0)$ and $\rho=\varepsilon(t)h^{-1/\sigma}$. Ignoring
fixed coefficients, the fidelity exponent and the coefficient-energy
logarithmic width in the two displayed estimates are
$$
    \int_{h_0}^{H_0}\rho^{-\sigma}{dh\over h},
       \qquad
    \int_{h_0}^{H_0}\min(1,\rho^{2-\sigma}){dh\over h}.             \tag{5}
$$
Their sum is at least $L$ even for an adaptive deterministic
$\varepsilon(t)$, by separating $\rho\le1$ and $\rho\ge1$ pointwise.
This is a limitation of the two actual *upper estimates* as a combined
closure, not an example attaining either cost or an obstruction to a
sharper native signed estimate. A fixed exterior cutoff gives a valid
near-additive law for every fixed observation scale, while its uniform
all-scale use still requires more information on the true deficit or
on the remaining small-mark covariance.

Sources: SBR28 v1 9cebeda3f0951d201b2f6ed53ee7a56c8be97306 and
audit 84a55a28180ad3febf1032cba2d0e2d95837fa20; NST29 v2
a0fbac212c45452d907074e56c23cd70ff49eb03 for the common plateau and
conditional anchor; PBS29 v1 208b71a3c871059dfeadddb36c26dec525af736c.
