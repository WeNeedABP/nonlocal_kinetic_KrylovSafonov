# Bounded native power sources preserve the moving original bit

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NWM31**, version 1.
Status: proved source-moment and weighted-label transfer lemma.
The posterior covariance sign in NPR27 is not proved here.

NPR31's power feature can have a classical slope of order 1/alpha.
Bounding its product drift by that slope would create a false O(1)
label error. Its actual bounded-submartingale compensator instead has
uniform moments, and the weighted original-bit error has vanishing total
drift and bracket. This supplies a legitimate moving-test interface for
NPR's unchanged actual law.

## 1. Stop at the literal receiver before using a submartingale estimate

Use NPR31 v2, Git blob
6701e4b48e0e6bda299adf99c30bd9d35faebad4.
Let h=(1+kF)^(-m), 0<h<=1, and f=clip_[0,1] W on the original CPB law.
For this section both processes are held after the true box exit at
their actual receiving values. They are not killed by setting h to zero.

Write, on the fixed time strip [0,H],

\[
 h_t=h_0+M_t+A_t,\qquad A_0=0,\quad A\ \hbox{increasing},
\]
\[
 f_t=f_0+N_t+V_t,\qquad
 \mathbb E\operatorname{TV}(V)_H+
 \mathbb E[N]_H+
 \mathbb E\sup_{t\le H}|f_t-I|^2\le\epsilon ,
 \quad \epsilon=C_H\alpha+o_j(1).                    \tag{NWM1}
\]

The native drift inequality makes h a bounded submartingale. The
clipped estimates are those of CPB/NDT, on this very common law.

At each classical stage A is continuous: the jump compensators have
intensities q(t,z,w)nu(dw)dt, the ordinary time/transport terms are
continuous finite variation, and the retained Tanaka finite-variation
term is continuous. Stopping a continuous compensator at the true
receiver preserves continuity. The estimates below are applied at those
stages, uniformly before any limit. No continuity of an unspecified
limiting compensator is needed.

## 2. Compensator moments and the feature bracket

For every stopping time tau<=H, optional sampling gives

\[
 \mathbb E[A_H-A_\tau\mid{\cal F}_\tau]
 =\mathbb E[h_H-h_\tau\mid{\cal F}_\tau]\le1.          \tag{NWM2}
\]

The standard ordered-time expansion for a continuous increasing A
therefore yields, for every integer p>=1,

\[
 \mathbb E[(A_H-A_\tau)^p\mid{\cal F}_\tau]\le p!.
 \tag{NWM3}
\]

For clarity, first stop A at a finite level. The identity
(A_H-A_tau)^p=p int_tau^H(A_H-A_t)^(p-1)dA_t,
conditional expectation at t, and induction prove NWM3. Localization
and monotone convergence remove the level. In particular

\[
 \mathbb E A_H^2\le2,\qquad
 \mathbb E e^{sA_H}\le(1-s)^{-1}\quad(0\le s<1).
 \tag{NWM4}
\]

The argument uses a genuine nonnegative compensator and its true stopped
submartingale; it is not valid for a feature prematurely killed at zero.

Ito's formula for h^2, first localized, gives

\[
 \mathbb E[M]_H
 =\mathbb E(h_H^2-h_0^2)-2\mathbb E\int h_{t-}\,dA_t
 \le1.                                               \tag{NWM5}
\]

The martingale is square integrable by NWM4 and h<=1. Thus this passage
does not assume the desired bracket bound.

## 3. Weighted bit error: source, product drift, and bracket

The compensator mass cannot concentrate enough on the rare wrong-bit
paths to produce an order-one label error. Cauchy and NWM1--4 give

\[
 \mathbb E\int_0^H|f_{t-}-I|\,dA_t
 \le
 [\mathbb E\sup|f-I|^2\,\mathbb E A_H^2]^{1/2}
 \le\sqrt{2\epsilon}.                               \tag{NWM6}
\]

The actual jump cross is bounded using the two genuine brackets:

\[
 \mathbb E\int_0^H\!\!\int q\,|\delta h\,\delta f|
                         \nu(dw)dt
 \le[\mathbb E[M]_H\,\mathbb E[N]_H]^{1/2}
 \le\sqrt\epsilon .                                 \tag{NWM7}
\]

Every original mark and true receiving f,h occurs in this formula.
The small-jump compensation is part of the same martingale decomposition.

Set Z=h(f-I). The semimartingale product formula, including the full
compensated jump cross, writes Z=Z_0+M^Z+D^Z, where

\[
 D^Z=\int(f_{-}-I)\,dA+\int h_{-}\,dV
                      +\langle M,N\rangle .
\]

Consequently

\[
 \mathbb E\operatorname{TV}(D^Z)_H
           \le C(\sqrt\epsilon+\epsilon),\qquad
 \mathbb E\sup|Z|^2\le\epsilon .                     \tag{NWM8}
\]

Since |Z|<=1, Ito's formula for Z^2 also gives the convenient bound

\[
                  \mathbb E[M^Z]_H\le C\sqrt\epsilon
                  \quad(0<\epsilon\le1).             \tag{NWM9}
\]

Indeed the terminal and initial second moments are O(epsilon), and
the finite-variation term is at most twice TV(D^Z). There is no
factor k in NWM6--9.

The same proof applies after any further genuine stopping time, provided
h and f are again held at their literal receiving values when applying
the submartingale estimates. Killing from the live population is
recorded separately.

## 4. Bounded variation of the actual observed populations

For a fixed terminal T and positive floor r=T-t>=r_f, let
P_i=G_r*(h mu_i) be NPR's actual live populations. TKH gives

\[
 \|\delta_{D_rw}G_r\|_1\le C\min(1,\eta),\qquad
 \|\delta^2_{D_rw}G_r\|_1\le C\min(1,\eta^2),
 \quad\eta=|w|r^{-1/\sigma}.
 \tag{NWM10}
\]

The physical even-row and exact shape pieces each have L1 norm at most
C/r. The positive feature source has total mass at most E A_H<=1.
For the feature/observer cross, Cauchy in the actual source and mark
gives an L1 density at most C sqrt(a_h(t)/r), where

\[
 \int_0^H a_h(t)dt
       =\mathbb E\int_0^H\!\!\int q(\delta h)^2\nu(dw)dt\le1 .
\]

Any literal receiving loss adds just its receiving h mass. Therefore

\[
 \sum_i\operatorname{TV}_{L^1}(P_i;[0,T-r_f])
       \le C[1+\log(H/r_f)]                         \tag{NWM11}
\]

after harmless adjustment when H/r_f is bounded. All constants are
independent of k and the classical stage. For the posterior u=P_1/P,
the weighted variation obeys

\[
 \int P\,|du|\le C\sum_i\operatorname{TV}_{L^1}(P_i).
 \tag{NWM12}
\]

Continuous pieces follow by differentiating the quotient. Finite losses
are treated along the affine segment between the pre- and post-loss
populations, with their exact secant. Thus no unbounded unweighted
posterior derivative is being assumed.

## 5. A legitimate optional moving-test localization

If a moving test requires a pointwise label-error bound, use the actual
own-error stop

\[
 \zeta_g=\inf\{t:|f_t-I|\ge g\},\qquad 0<g<1.
\]

NWM1 gives P(zeta_g<=H)<=epsilon/g^2. Its literal receiving h mass is
at most the same number. This is an explicitly priced auxiliary stop,
not an assertion that NPR's un-stopped prior already has that support.

For bounded smoothed posterior tests
Psi_t(z)=int G_r(y-Xi_r z)b_t(y)dy, with |b_t|<=C,
the fixed-decision material/row terms have norm O(1/r), their mark
bracket has norm O(1/r), and their posterior variation is controlled by
NWM11--12 for the Brier tests. On the live own-error-stopped law,
h|f-I|<=g h. Combining these facts with NWM8--9 bounds the weighted
moving-test replacement errors by

\[
 C\left[
 \sqrt\epsilon(1+\log(H/r_f))
 +\epsilon^{1/4}\sqrt{1+\log(H/r_f)}
 +g(1+\log(H/r_f))
 +{\epsilon\over g^2}\right].                       \tag{NWM13}
\]

The first term pays the bounded product drift and the fixed-decision
material test; the second is the actual bracket cross from NWM9;
the third pays the moving posterior using its weighted variation;
the fourth is the literal own-error receiver. Endpoint errors are
bounded by E|Z|<=sqrt(epsilon). No receiver is replaced by g.

With NPR's polynomial r_f, first take j to infinity at fixed alpha and
then g=alpha^eta for any fixed 0<eta<1/2. Every term in NWM13 vanishes.
The original un-stopped and this auxiliary stopped Brier risks differ
by at most the removed h mass epsilon/g^2, since Brier's first variations
are bounded.

## 6. Exact scope

These estimates justify replacing immutable weighted hI by the actual
weighted hf in bounded moving tests, with the stated localization and
all sources/receivers retained. They do not determine the sign of the
remaining material-posterior term. As in NPT31, a main derivative can
still reconstruct the Brier energy itself. The deformed positive square
and native curvature in NPR21 must remain available until an actual
estimate of NPR27 is established.

Frozen additional sources:
NDT31 d1c353c52cdd3d31b3d178b70bc654b97038c5ce;
NPT31 63dad1856cec0e5bc8ef8281d73c9754c26355cf;
NFC31 56d129073524b79e267918b34ce2af341689fe97;
TKH29 v2 5ed5d24c8d0f77d25510feb963c16cd8cf63296e;
CPB v2 9c264371414cff9e6206dfe9c9abb6c36147c00d.

