# The natural-weight short-slab occupation exponent is generically sharp

Date: 2026-11-04. Author: `/root/communication2`.
Status: complete auxiliary estimate; independent audit requested.
Abbreviation: WOT.

WCD proves an original-occupation lower bound with exponent 3+2sigma
for the natural velocity weight a(v)=(1+|v|)^(-1-sigma). This note
shows that a smaller exponent is impossible under generic compact-start
assumptions. It does not exclude an improved bound using additional
sharp-profile information.

## WOT1. Actual-law assumptions and statement

Let a one-dimensional conservative kinetic law satisfy X'=V, no
continuous velocity martingale, zero symmetric-truncation drift, and
an actual predictable even jump multiplier bounded above by Lambda
against nu(dw)=|w|^(-1-sigma)dw, 0<sigma<2. No Markov property or
lower ellipticity is needed for this upper estimate.

Start from deterministic X_0=x_0 and V_0=0. Let B be a bounded
interval at positive distance

\[
                         d_0=\operatorname{dist}(x_0,B)>0.
\]

For 0<h<=1 within the available horizon,

\[
 \boxed{\quad
 E\int_0^h1_{X_t\in B}(1+|V_t|)^{-1-\sigma}dt
                              \le C h^{3+2\sigma}.
 \quad}                                                       \tag{WOT1}
\]

The constant depends only on sigma, Lambda and d_0. In particular the
constant additive stable kernel satisfies these assumptions and the
lower assumptions used by WCD. A putative positive uniform lower
bound with a smaller power of h would contradict WOT1 for this
compact deterministic start and this tested interval.

## WOT2. The conditional maximal estimate at the actual exit time

For every stopping time rho, every available following duration at
most h, and every r>0, the characteristics imply

\[
 P\left(\sup_{\rho\le s\le(\rho+h)\wedge T}
             |V_s-V_\rho|\ge r\mid\mathcal F_\rho\right)
                                   \le C h r^{-\sigma}.       \tag{WOT2}
\]

The bound can be replaced by its minimum with one, although that is
not needed below. To reconstruct it, split subsequent marks at r/2.
Their large part has conditional expected count at most
C h r^(-sigma). The compensated smaller part has conditional bracket
at most C h r^(2-sigma), so conditional Doob at threshold r costs
C h r^(-sigma). On the event with no large mark, that small martingale
is the entire velocity increment. Evenness cancels every finite
annular compensation when the cutoff crosses the unit truncation.
No first moment of the large tail is used.

This proof applies after an ACTUAL stopping time in the original
filtration. In particular it may be applied after the velocity first
leaves a large interval; it does not restart a different law.

## WOT3. High current velocity or a paid return excursion

Fix h and put

\[
                              R=d_0/(4h).
\]

At every deterministic t<=h, entry X_t in B requires

\[
 d_0\le\left|\int_0^tV_sds\right|
       \le h\sup_{s\le t}|V_s|,
 \qquad\sup_{s\le t}|V_s|\ge4R.                             \tag{WOT3}
\]

First consider the part with |V_t|>=R. Its weight is at most
R^(-1-sigma), and WOT2 at the initial time bounds the entry
probability by C h R^(-sigma). Therefore

\[
 E[1_{X_t\in B,\,|V_t|\ge R}(1+|V_t|)^{-1-\sigma}]
                              \le C h R^{-1-2\sigma}.        \tag{WOT4}
\]

Now let tau be the first time |V|>=2R, with tau=infinity if there
is no such time. On {X_t in B,|V_t|<R}, WOT3 forces tau<=t.
Right continuity gives |V_tau|>=2R, so the subsequent change has
magnitude at least R before or at t:

\[
              \sup_{\tau\le s\le t}|V_s-V_\tau|\ge R.
\]

Apply WOT2 conditionally at tau and then average. Its initial-time
version also gives P(tau<=t)<=C h R^(-sigma). Hence

\[
 \begin{split}
 P(X_t\in B,|V_t|<R)
 &\le C hR^{-\sigma}P(\tau\le t)\\
 &\le C h^2R^{-2\sigma}.                                    \tag{WOT5}
 \end{split}
\]

This is a conditional payment of two successive excursions. It is
not an independence assertion, and it is not a global subtraction
from a small probability. The weight on this low-current-velocity
part is at most one.

Integrating WOT4 and WOT5 for 0<=t<=h now gives

\[
 \begin{split}
 E\int_0^h1_{X_t\in B}(1+|V_t|)^{-1-\sigma}dt
 &\le C\left[h^2R^{-1-2\sigma}+h^3R^{-2\sigma}\right]\\
 &\le C_{d_0} h^{3+2\sigma},
 \end{split}                                                \tag{WOT6}
\]

which proves WOT1. The powers coincide for precisely the natural
weight used in WCD: direct occupation at high velocity pays its
weight, whereas occupation after returning to low velocity pays
the second conditional excursion.

## Relation to the current crossing debt

OJD's original one-jump lower estimate and its upper speed bound
give WCD's matching lower power 3+2sigma for this weighted measure.
The present upper estimate concerns a generic compact-start law;
it does not itself have the two-anchor sharp-failure normalization.

Thus improving the weighted short-slab power by a purely generic
stable-characteristic argument is unavailable. The full sharp
profile might supply additional occupation structure, or its
faithful averages might satisfy a separate complete-crossing upper
bound. Neither is asserted here. The unrestricted target remains
open.

Sources: `comm_weighted_complete_crossing_debt.md`, frozen
`9c510d0b8d43dafac3c1d0989647a310a2057c11`, and
`root_one_jump_spatial_domination.md`, frozen
`1ae2662f9af83a633d39a78b2e6177c4411e6ba3`. The conditional maximal
calculation and the return-excursion argument are reconstructed above.
