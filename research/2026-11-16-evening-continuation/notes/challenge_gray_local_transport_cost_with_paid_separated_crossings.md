# Gray-localized absolute transport can diverge while separated crossings are paid

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **GTC26**, version 1.
Status: complete actual-law one-color calibration; independent audit requested.

The parent suggested replacing WTO's single oscillating cell by ALL terminal
cells and then placing them in RGT's rare remote gray receiver region.
This note proves that extension. It tests a local, gray-restricted absolute
transport cost, rather than a supremum over unrelated velocities.

There are actual fixed-gap future spatial time-average fields for which
ordinary, product-source and reset-counted one-color fidelity/work vanish,
but
\[
 E\int_Ja_*\int\eta(v)\,
       {\bf1}_{\{a_g\le U\le b_g\}}\,U\,|\mathcal TU|\,dv\,dt
\]
diverges. Nonetheless the COMPLETE source intensity of jumps crossing any
two fixed separated values tends to zero. The last assertion follows from
a uniform positive velocity Holder modulus of these very same fields.

Thus even a local gray absolute-transport surrogate is stronger than the
desired separated crossing quantity. Signed level geometry and actual
two-color structure remain possible sources of additional control.
No unrestricted crossing obstruction or target disproof is claimed.

## 1. Exact fixed background and notation

Use RGT26's dimension \(3\), order \(\sigma=1\), full Cauchy measure
\(\nu(dw)=\pi^{-2}|w|^{-4}dw\), Student ground
\(g(v)=c_g(1+|v|^2)^{-2}\), and \(\eta=g^2/Z\).
Original rows are even in \(w\). Natural generators use the exact
ground convention and retain all marks.

Keep the fixed finite template of LRE/NSL/RGT:
\[
 c=2^{160},\quad \rho=\kappa_{\rm tpl}/\sqrt c,\quad
 \kappa_{\rm tpl}=63/2000000,\quad
 \phi_*=\frac{3^{12}7^3}{2^{36}5^6}.
\]
Put
\[
 G=\phi_*c^2\rho^3>1000,\qquad
 H=\phi_*c\rho=\frac{G}{\kappa_{\rm tpl}^2}>1.              \tag{GTC1}
\]
Fix RGT's sufficiently small physical root size \(r>0\), and define
\[
 \ell_N=r\rho^N,\qquad
 A_N=c^N\ell_N^2,\qquad
 D_N^{\rm osc}=c^N\ell_N=r(c\rho)^N.                       \tag{GTC2}
\]
The symbol \(D_N^{\rm osc}\) is a transport amplitude.
The remote spatial/velocity scale will be denoted by \(R\), not \(D_N\),
to keep these two parameters distinct.

For each \(R\ge R_0\), RGT supplies the actual baseline
\[
 U_0^R(t,x,v)=E^{g,1}_{t,x,v}
       \int_{\max(t,T_1)}^{T_2}a(s)\psi_R(X_s)\,ds,\qquad
 \psi_R(x)=\frac{|x|^2}{R^2+|x|^2},                         \tag{GTC3}
\]
with fixed \(T_1=2/3,T_2=3/4\) and fixed smooth normalized \(a\).
Its implantation slab is \(I_0=[1/3,1/2]\).
The remote center is \(v_R=AR e_1\), with the same fixed \(A\)
as RGT. The original background field is
\[
 P_{N,R}^0=U_0^R+\theta_R(t,x)h_{N,R}(v),\qquad
 \theta_R=\theta_t(t)\theta_x(x/(\delta_xR)).               \tag{GTC4}
\]
It already has a fixed positive original ellipticity interval and
an exact actual-law spatial-reward representation.

All phase/velocity derivatives of \(U_0^R\) needed here are bounded
uniformly in \(R\ge R_0\), by RGT's fixed baseline ground formula.
The background transport derivative is uniformly bounded:
\[
 |\mathcal TP_{N,R}^0|\le C.
\]
The spatial scale \(R\) in \(\theta_R\) is essential because the
velocity support is near \(AR e_1\).

## 2. The exact background margins retained

Write \(\mathscr D_F\) for the full paired natural increment, as in WTO.
For the background, set
\[
 S^0=\int|\mathscr D_{P_{N,R}^0}|\,d\nu,\quad
 \mathcal A^0=\int\mathscr D_{P_{N,R}^0}\,d\nu,\quad
 I^0=-2\mathcal TP_{N,R}^0.
\]
RGT17--22 give fixed \(0<l<u\) and \(\epsilon_*>0\) such that
\(I^0\) lies in the attainable interval
\([lP-uN,uP-lN]\) with distance at least \(\epsilon_*S^0\)
from either endpoint, everywhere on the phase box.
Equivalently, with
\[
 a_{\rm mid}=(l+u)/2,\qquad d_{\rm mid}=(u-l)/2,
\]
\[
 |a_{\rm mid}\mathcal A^0-I^0|
                       \le(d_{\rm mid}-\epsilon_*)S^0.     \tag{GTC5}
\]

The full lower masses that make this margin useful are:

- at low senders \(|v|\le\varepsilon_0R\),
  \[
    S^0\ge c\,R^{-8}/g(v);
                                                               \tag{GTC6}
  \]
- at high senders outside the remote root, \(S^0\ge c>0\);
- on \(\{\theta_R=1\}\) inside the remote root, a last active
  generation \(k<N\) obeys
  \[
    S^0\ge c(1+c^k\ell_k),
  \]
  and on every terminal generation-\(N\) cube
  \[
    S^0\ge c(1+D_N^{\rm osc}).                              \tag{GTC7}
  \]

For GTC6, the same remote receiving ball supplies the lower mass and
the perturbation exterior. It is not replaced by a uniform absolute
comparison error. For GTC7, RGT18 supplies a fixed coarse negative
receiving mass; the dominant fine saddle supplies both fine signs.
When the fine amplitude is below the fixed threshold, the coarse
mass alone implies the displayed bound after reducing its constant.
On terminal cubes the laminate Hessian is exactly \(((-c)^N-1)M\),
and the translated relative ground derivatives and baseline
derivatives are uniformly bounded. The terminal cone calculation
is the one reconstructed in WTO9.

Choose the background gray bounds with the remote lower constant
\(c_A\), as in the independent RGT audit. After decreasing the fixed
root size if needed, the background stays in one closed gray
interval strictly inside \((0,1)\) throughout the remote root and
phase box. There is therefore a fixed amount of room for the
additional perturbation below.

## 3. All terminal cells, one time phase

Let \(\mathcal Q_{N,R}\) be all terminal cubes, each of side \(\ell_N\),
translated to the remote root \(v_R+rQ\). Fix a smooth bump \(b\)
supported in the interior of the unit cube, equal to one on a
smaller centered cube. Its support and its unit core have fixed
positive relative sizes.

Choose \(\zeta_R(t,x)=\zeta_t(t)\zeta_x(x/(\delta_xR))\), supported
strictly inside \(\{\theta_R=1\}\), and equal to one on
\[
 J'\times B_{\delta_xR/8},
\]
for one fixed positive-length \(J'\Subset J\).
Define
\[
 B_{N,R}(t,x,v)=\varepsilon A_N\zeta_R(t,x)
       \sum_{Q'\in\mathcal Q_{N,R}}
           b((v-v_{Q'})/\ell_N)\sin(t/\ell_N),\qquad
 \widetilde P_{N,R}=P_{N,R}^0+B_{N,R}.                     \tag{GTC8}
\]
The supports in the sum are disjoint. Consequently
\[
 \|B_{N,R}\|_\infty\le\varepsilon A_N,\quad
 \|\nabla_v B_{N,R}\|_\infty\le C\varepsilon D_N^{\rm osc},
 \quad \|D_v^2B_{N,R}\|_\infty\le C\varepsilon c^N.         \tag{GTC9}
\]
There is no factor equal to the number of cells in these bounds.

The uniform global margin estimate is
\[
 \int|\mathscr D_{B_{N,R}}|\,d\nu
          +|\mathcal TB_{N,R}|
                          \le C\varepsilon S^0,            \tag{GTC10}
\]
with a constant independent of \(N,R\). The proof has four parts.

**Inside terminal cubes.** The same full paired split as WTO12,
now using the disjoint-support bounds GTC9, gives increment mass
at most \(C\varepsilon D_N^{\rm osc}\). On the translated root,
both \(gB\) and its derivatives carry a factor comparable to
\(g(v_R)\), which cancels on division by \(g(v)\).
The remaining far-tail part is included in that full integral.
GTC7 pays this mass.

**Earlier last-active regions.** At a sender with last open generation
\(k<N\), ALL terminal supports are at distance at least
\(c_0\ell_{k+1}\). The sup amplitude is still \(\varepsilon A_N\).
The complete receiving rate gives
\[
 \int|\mathscr D_{B_{N,R}}|\,d\nu
   \le C\varepsilon A_N/\ell_{k+1}
   \le C\varepsilon c^k\ell_k,                             \tag{GTC11}
\]
because
\[
 \frac{A_N/\ell_{k+1}}{c^k\ell_k}
       =(c\rho)(c\rho^2)^{N-k-1}\le c\rho .
\]
The fixed collar argument includes boundaries and all other branches.
No sum of the future derivative norms is used.

**High senders outside the root.** The support is separated by
\(c_0r\), so the full uniform Student rate gives at most
\(C\varepsilon A_N/r\le C\varepsilon r\), paid by the high-sender
lower mass in Section 2.

**Low senders and their exact relative tail.** For
\(|v|\le\varepsilon_0R\), the bump vanishes at the sender.
Every receiving point in its support has ground at most \(CR^{-4}\),
and mark length comparable to \(R\). The TOTAL receiving support
has volume at most \(Cr^3\), irrespective of \(N\). Therefore
\[
 \int|\mathscr D_{B_{N,R}}(v,w)|\,d\nu
 \le C\varepsilon A_N r^3\,\frac{R^{-8}}{g(v)}
 \le C\varepsilon r^5\,\frac{R^{-8}}{g(v)}.                 \tag{GTC12}
\]
This is relatively small against GTC6, uniformly even as the latter
tends to zero. Both receiving directions are included.

Finally, the transport forcing is supported inside the terminal
bump supports. Since the spatial cutoff scale is \(R\) and
\(|v|\le AR+Cr\) there,
\[
 |\partial_t\zeta_R+v\cdot\nabla_x\zeta_R|\le C.
\]
It follows that
\[
 |\mathcal TB_{N,R}|
 \le C\varepsilon(A_N+D_N^{\rm osc})
 \le C\varepsilon D_N^{\rm osc}.                          \tag{GTC13}
\]
GTC7 pays it. This finishes GTC10, with the same original tail
and no receiver-independent replacement.

Choose \(\varepsilon>0\) once so small that GTC10 and the triangle
inequalities preserve at least half the relative interval margin
in GTC5. They also preserve a fixed gray interval
\([a_g,b_g]\Subset(0,1)\) on the remote root.
The exact RGT tanh selector with \(b_R\le cR^{-8}\), applied to
\(\widetilde P_{N,R}\) and its new transport target, stays in the
SAME fixed interval \([l,u]\), after fixing the margin constants.
The same phase cutoff glues it to the baseline row outside the box.

At every finite \(N,R\), the full row has the required individual
phase and scaled small-mark bounds. The time frequency and the
possibly small \(b_R\) change those individual bounds, not the fixed
ellipticity interval. NLA's actual construction and bounded Dynkin
therefore give
\[
 \widetilde P_{N,R}(t,z)
 =E^{g,\widetilde q_{N,R}}_{t,z}
      \int_{\max(t,T_1)}^{T_2}a(s)\psi_R(X_s)\,ds.           \tag{GTC14}
\]
No new velocity forcing is introduced. The added bump vanishes
strictly before the reward strip. In what follows
\(U_{N,R}=\widetilde P_{N,R}\) denotes this exact actual field.

## 4. A divergent local gray cost on the actual product source

The terminal core volume is bounded below by
\[
 c r^3\phi_*^N.
\]
Indeed each terminal cube has a fixed core fraction, and the total
volume of the generation-\(N\) cubes is at least \(r^3\phi_*^N\).
The core fraction is applied only at the terminal generation; it is
not an additional \(N\)-fold loss.

On \(J'\times B_{\delta_xR/8}\), at every terminal core velocity,
\[
 \mathcal TB_{N,R}
       =\varepsilon D_N^{\rm osc}\cos(t/\ell_N).
\]
The background transport is bounded by one fixed constant. Hence,
for large \(N\), on the good times
\[
 E_N=\{t\in J':|\cos(t/\ell_N)|\ge1/2\},
 \qquad |E_N|\ge |J'|/3,
\]
\[
 |\mathcal TU_{N,R}|\ge cD_N^{\rm osc}.                    \tag{GTC15}
\]
The small fixed \(\varepsilon\) is included in \(c\).
All these values lie in \([a_g,b_g]\), and
\(\eta(v)\ge cR^{-8}\) on the translated root.
For \(x\in B_{\delta_xR/8}\), GTC15 gives
\[
 \int\eta(v){\bf1}_{[a_g,b_g]}(U_{N,R})
                      U_{N,R}|\mathcal TU_{N,R}|\,dv
 \ge c R^{-8}D_N^{\rm osc}r^3\phi_*^N
 =c r^4R^{-8}H^N.                                        \tag{GTC16}
\]

This lower bound retains the actual parents. For any original-even
row in the fixed interval, RGT's exact ground identity
\[
 L_q^g(1/g)=-(L_qg/g)(1/g),\qquad |L_qg/g|\le C
\]
gives a uniform fourth velocity moment, starting from \(V_0\sim\eta\).
Since \(X_t=\int_0^tV_sds\), it also gives
\[
 E\sup_{t\le T_2}|X_t|^4\le C.                             \tag{GTC17}
\]
Here \(\int\eta/g=Z^{-1}\int g<\infty\).
Thus the actual parent belongs to \(B_{\delta_xR/8}\) with
probability at least \(1/2\), uniformly in time and \(N\), for
all sufficiently large \(R\). Integrating GTC16 over \(E_N\) yields
\[
 \mathcal L_{N,R}:=
 a_*E\int_{J'}\int\eta(v){\bf1}_{[a_g,b_g]}(U_{N,R})
                  U_{N,R}|\mathcal TU_{N,R}|\,dv\,dt
 \ge cR^{-8}H^N.                                         \tag{GTC18}
\]
The future reward has NOT been multiplied by a vanishing amplitude.

Choose now
\[
 R=R_N=R_0 H^{N/16}.
\]
Then
\[
 \mathcal L_{N,R_N}\ge cH^{N/2}\longrightarrow\infty.        \tag{GTC19}
\]
The same lower bound, with changed constants, holds if \(U\) is
replaced in the integrand by \(|U-I|\) for \(I=0\), by \(U(1-U)\),
or by a fixed nonnegative gray weight bounded below on
\([a_g,b_g]\). It is a local velocity integral, not a supremum.

## 5. Small actual fidelities and work under the same new row

Let
\[
 Y_{N,R}=\int_{T_1}^{T_2}a(s)\psi_R(X_s)\,ds
\]
for the actual row in GTC14. GTC17 and
\(\psi_R(x)\le |x|^2/R^2\) give
\[
 EY_{N,R}\le CR^{-2},\qquad EY_{N,R}^2\le CR^{-4}.           \tag{GTC20}
\]
Reserve the same genuine fixed-rate \(a_*\eta\) product channel and
let \(C_t\) count it after the initial birth.
Its deterministic compensator gives
\[
 EC_{T_2}^2=a_*T_2+(a_*T_2)^2.
\]
Cauchy--Schwarz and GTC20 imply
\[
 E[(1+C_{T_2})Y_{N,R}]\le CR^{-2}.                         \tag{GTC21}
\]
The same true-reset compensation and pre-reward harmonic conditioning
give the literal product receiving fidelity bound
\[
 a_*E\int_{J'}\int\eta(v)U_{N,R}(t,X_t,v)\,dv\,dt
                                                       \le CR^{-2}. \tag{GTC22}
\]
It is the source whose gray-localized transport cost diverges in GTC19.

Let \(M_t\) be the accumulated-reward martingale \(R_t+U_{N,R}(t,Z_t)\).
Its jumps are \(\Delta U_{N,R}\).
The ordinary square identity and the count-times-square identity,
with the TRUE receiving value \(R_t+U(t,X_t,v)\), give
\[
 E\int_0^{T_2}\Gamma^gU_{N,R}(t,Z_t)\,dt\le CR^{-4},
\]
\[
 E\int_0^{T_2}(1+C_t)\Gamma^gU_{N,R}(t,Z_t)\,dt
                                                      \le CR^{-2}. \tag{GTC23}
\]
For the counted term, one may use \(Y^4\le Y^2\le1\) and
Cauchy--Schwarz to bound \(E[C_{T_2}Y^2]\) by \(CR^{-2}\).
A terminal count is handled by its conditional compensator.
These are complete actual-path work bounds, with the original parents,
canonical natural drift, large receiving jumps and exits unchanged.

Thus GTC19 coexists with all the stated small one-color data.
It does not manufacture a nondegenerate second color.

## 6. The same fields have uniformly paid separated crossings

Let
\[
 \beta=\frac{\log(\kappa_{\rm tpl}^2)}{\log\rho}\in(0,1).
\]
FHT's exact fixed-template calculation gives
\[
 \sup_{N,R}[h_{N,R}]_{C_v^\beta(\mathbb R^3)}\le C .
\]
Translation does not change this seminorm.

For the all-cell bump in GTC8, the global sup and Lipschitz bounds
GTC9 and elementary interpolation imply
\[
 [B_{N,R}(t,x,\cdot)]_{C^\beta}
 \le C(\varepsilon A_N)^{1-\beta}
                         (\varepsilon D_N^{\rm osc})^\beta
 =C\varepsilon c^N\ell_N^{2-\beta}
 =C\varepsilon r^{2-\beta}.                              \tag{GTC24}
\]
The last equality uses \(c\rho^{2-\beta}=1\).
The estimate is global because the sum is smooth with disjoint
supports and has the stated GLOBAL Lipschitz bound. It includes
pairs belonging to different cells.

The actual fixed baseline \(U_0^R\) has a uniformly bounded velocity
gradient for \(R\ge R_0\), and is bounded. Multiplication by the
time-position cutoffs, which do not depend on \(v\), preserves
the uniform velocity modulus. Therefore
\[
 \sup_{N,R,t,x}
 [U_{N,R}(t,x,\cdot)]_{C_v^\beta}\le C.                    \tag{GTC25}
\]
The rapidly growing time derivative does not change this velocity
statement.

Fix any \(0<a<b<1\). GTC25 excludes every crossing of these two
levels at physical marks \(|w|\le r_{a,b}\), for one positive
\(r_{a,b}\) independent of \(N,R,t,x,v\).
For \(I=0\),
\[
 {\bf1}_{\{\min(U,U')\le a,\ \max(U,U')\ge b\}}
       \le (U+U')/b .
\]
The full Student sender and receiving tail bounds, with this fixed
cutoff, therefore give
\[
 \begin{split}
 &a_*E\int_{J'}\int\eta(v)\int Q_{N,R}(t,X_t,v,w)
       {\bf1}_{\{\min(U,U')\le a,\ \max(U,U')\ge b\}}
                                \,\nu(dw)\,dv\,dt\\
 &\hspace{15mm}\le C_{a,b}\,
       a_*E\int_{J'}\int\eta(v)U(t,X_t,v)\,dv\,dt
 \le C_{a,b}R^{-2}\longrightarrow0 .                      \tag{GTC26}
 \end{split}
\]
The sender/receiver exchange uses only the upper original row bound
and the complete Student convolution; no endpoint symmetry is
assumed. Squared crossing energy is smaller than this count intensity.

This is a direct estimate for the actual calibration, not an appeal
to the unproved unrestricted crossing trace. The full local gray
absolute transport diverges while the desired fixed-separated
crossing cost vanishes. Any attempt to bound that cost through such
an absolute transport surrogate would require stronger premises
than the one-color data used here.

## 7. Scope and source bindings

The construction is at one fixed fractional order and one fixed
original ellipticity tuple. Every finite field and row is classical.
It retains a fixed source/reward time gap and a true later spatial
time average under the same actual law. The reward varies with the
remote scale \(R_N\), as in RGT, but no reward is changed after the
corresponding row/field construction, and no second color uses a
different reward.

The target's all-positive-exponent negation is not met.
In fact GTC25 is a uniform positive velocity Holder estimate for this
family. The example's new role is to exclude local gray
absolute-transport payment from the stated actual one-color data.

Exact dependencies read for this extension:

- RGT26 v1,
  \`challenge_remote_gray_receiver_energy_with_small_native_fidelity.md\`,
  **afec2527e8471fb27d532a8d132757bf1a0653e4**:
  actual remote baseline, full relative low/high receiving margins,
  fixed-contrast attainable interval, exact selector and true moments.
  Its independent audit is
  \`native_audit_remote_gray_receiving_energy.md\`,
  **0c5b98aeef2cbfb1de6a39fdc1a03b2e42139bda**.
- WTO26 v1,
  \`challenge_time_oscillating_cell_and_weighted_transport_fidelity.md\`,
  **b64d972b2497c5c97e9c12eac563623037a5600e**:
  the one-cell perturbation calculation. GTC10--13 explicitly
  reconstruct its all-cell and translated full-tail extension.
- FHT26 v1,
  \`challenge_fixed_template_holder_threshold_and_transport_gate.md\`,
  **59f372111cdefc55f49fb4f71256df63fdf7123c**:
  the critical fixed-template velocity exponent.
- SLT26 v1, **bf8d3ecb9d5f9e8ef817074fa25319f244a02393**:
  complete Student sender/receiver fidelity payment above a fixed
  physical mark cutoff. GTC26 uses that elementary tail calculation,
  not SLT's additional transport premise.
- NSL/NSM and NLA, with the exact versions bound in RGT/WTO:
  smooth-stage actual-law construction and the correct
  accumulated-reward/count-square convention.

The parent supplied the all-terminal-cell/remote-gray proposal and the
identity \(H=G/\kappa_{\rm tpl}^2\). The author reconstructed the full
relative tail stability, actual source lower bound, and the uniformly
paid separated-crossing conclusion. A separate-agent audit is requested.

