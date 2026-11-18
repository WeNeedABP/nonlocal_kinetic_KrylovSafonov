# Spatially singular true receivers and an averaged ballistic forecast

18 November 2026. RFA29 v2. Auxiliary projection and full-mark linear response theorems.
Version 2 specifies the spatial tests paired with the blur estimate in
section 4. The estimates and their proof are unchanged.

A bounded true receiving-velocity subchannel has a Lebesgue velocity
fiber even when its actual sender position is singular. PFC v2
(39a3baa2c6322da24ab522acdcb4b3312ed6f5dc) assumed a Lebesgue **position**
fiber and a possibly singular common **velocity** carrier. Here the
singular common carrier is **position**, exactly the orientation supplied
by one genuine physical mark. The proof exchanges the frequency and
age variables. At shrinking ages it localizes the sender positions
before that exchange.

## 1. Actual marked source and positive separated ages

Let \(s\) range over a bounded positive ordinary-time strip \(I\).
Let \(m_s(dx)\) be spatial probability measures. Given
\(|g_s(x,v)|\le M1_{\{|v|\le B\}}\) and any bounded measurable receiving
multiplier \(a_s(x,v)\), put \(b_s=a_sg_s\) and define
\[
  \rho_{s,h}=\big((x,v)\mapsto x+h v\big)_*
                        [b_s(x,v)m_s(dx)dv],\qquad h>0.
\]
Assume \(\|a\|_\infty\le1\); signed and complex multipliers work.
The same conclusion holds for each extra measurable parameter \(w\)
with the same bound. The weight is chosen **before** the forecast age
\(h\). It can be the actual mark's conditional mean cost when that cost
does not itself change with \(h\).

For a true channel firing at ordinary time \(s\) into
\(dv\) at bounded density and with bounded receiving velocities, its
poststate measure has the displayed form with \(m_s\) the original
spatial marginal. It follows by conditioning the actual bounded
channel density on the spatial sender. A concrete example labels
actual jumps of bounded senders into a fixed velocity ball at a
sufficiently small constant density. Each receiver then has its
true physical position and velocity. No source, survivor or postphase
density is assumed. The whole untruncated physical mark measure is
infinite near the diagonal and is not claimed to be a bounded channel.

Suppose that for some \(0<\beta\le1\), all \(s\in I\), all unit \(e\)
and all \(0<a\le1\),
\[
  \sup_c m_s\{|e\cdot x-c|\le a\}\le C_F a^\beta.                  \tag{1}
\]
PTC (b2e48bd3e2adf15c23fc469d1f9b6860b004ccca) supplies precisely
such a structural exponent for the unchanged kinetic spatial marginal
on any fixed positive age strip, for every original stable-comparable
predictable even row. Decreasing \(\beta\) to at most one is harmless.

For each fixed \(b>0\) and spatial dyadic shell \(N\le|\xi|\le2N\),
\(N\ge1\), one has
\[
 \int_I ds\int_b^{2b}dh\int_{N\le|\xi|\le2N}
                   |\widehat\rho_{s,h}(\xi)|^2d\xi
       \le C C_F b^{1-d}N^{-\beta}
                      \int_I\int|b_s(x,v)|^2\,dv\,m_s(dx)ds.         \tag{2}
\]
In particular the actual finite receiver forecasts averaged over
separated ages are uniformly bounded in
\(L^2_{s,h}H_x^\theta\) for every \(\theta<\beta/2\), also after
multiplying by an arbitrary bounded receiving observable. The low
spatial frequencies are controlled by total variation. This is a
spatial translation estimate on the same marked records. It asserts
no uniform temporal translation bound for the arbitrary multiplier.

To prove (2), let \(B_s(x,k)=\int e^{-ik\cdot v}b_s(x,v)\,dv\). Then
\[
        \widehat\rho_{s,h}(\xi)=
                   \int e^{-i\xi\cdot x}B_s(x,h\xi)m_s(dx).
\]
Change coordinates \(k=h\xi,\ \ell=1/h\); on the integration domain
\(h^{-d}dh\le C b^{2-d}|d\ell|\) and \(|k|\asymp Nb\).
For fixed \(k\), \(e=k/|k|\), put \(\tau=|k|\ell\).
The Gaussian Schur estimate from PFC section 1, here applied to the
**spatial** measure and its projection (1), gives
\[
  \int_{|\tau|\le2N}
     \left|\int e^{-i\tau e\cdot x}B_s(x,k)m_s(dx)\right|^2d\tau
       \le C C_F N^{1-\beta}\int |B_s(x,k)|^2m_s(dx).
\]
Indeed the Gaussian majorant gives the positive kernel
\(CN e^{-cN^2|e\cdot(x-x')|^2}\); (1) bounds its row mass by
\(C C_F N^{1-\beta}\). The change from \(\tau\) to \(\ell\) contributes
\((Nb)^{-1}\). Integrate in \(k\) by velocity Plancherel with \(m_s\)
unchanged for every \(k\). This gives (2).

## 2. Shrinking ages with a near-full-dimensional spatial carrier

A different assumption permits a stronger estimate at the natural
kinetic ages. Suppose for \(0\le\kappa<1\)
\[
       m_s(B_r(y))\le C_F r^{d-\kappa}
       \quad(0<r\le1,\ s\in I,\ y\in{\mathbb R}^d),                 \tag{3}
\]
and put \(\beta=1-\kappa\). Below constants may depend on \(B,M,C_F\),
the fixed time horizon, and \(d\). For \(N^{-1}\le b\le H\),
\[
 \int_I ds\int_b^{2b}dh\|\Pi_N\rho_{s,h}\|_2^2
                   \le C N^{-\beta}.                                \tag{4}
\]
Here \(\Pi_N\) is a smooth spatial shell cutoff, compactly supported in
\(N/2\le|\xi|\le4N\), equal to one on \(N\le|\xi|\le2N\).
All constants are independent of \(b,N\) and the bounded multiplier.

For the proof partition sender space into cubes \(Q\) of side \(b\),
write \(m_{s,Q}=1_Qm_s\), and first apply (2) to each restricted
measure. It need not be normalized. For \(0<a\le b\), cover the
intersection of \(Q\) and a width-\(a\) slab by at most
\(C_d(1+b/a)^{d-1}\) balls of radius \(C_d a\). For \(a\ge b\)
bound the whole cube by (3). With fixed-\(H\) constants this gives
\[
   m_{s,Q}\{|e\cdot x-c|\le a\}\le C b^{d-1}a^\beta\qquad(a>0).
\]
Thus the restricted Schur constant in (2) gains \(b^{d-1}\).
After summing the squared estimates over \(Q\), their right sides add
to \(C N^{-\beta}\int|b_s|^2\,dv\,dm_s\,ds\), uniformly bounded.

To recombine the shell estimates, let \(f_{Q,h}\) be the physical
density of the signed forecast from cube \(Q\). It is supported in
\(Q+B_{2Bb}\) for \(b\le h\le2b\). Moreover
\[
 \sum_Q|f_{Q,h}(y)|\le M h^{-d}m_s(B_{Bh}(y))\le C b^{-\kappa},
 \qquad \left\|\sum_Q |f_{Q,h}|\right\|_1\le C .
\]
For an output cube group the sources in a fixed, enlarged neighbor
list and the others. The number in its neighbor list is bounded in
terms of \(B,d\), uniformly in \(b\). The neighbor contributions in
\(L^2\) are bounded by a constant times
\(\sum_Q\|\Pi_N f_{Q,h}\|_2^2\), after summing the output cubes.
For the other contributions, the distance from the integration point
to each source's support is at least \(b\). Their absolute sum is
bounded by convolution of \(\sum_Q|f_{Q,h}|\) with the modulus of the
shell kernel truncated to \(|y|\ge b\). The latter's \(L^1\) mass is
at most \(C_L(Nb)^{-L}\) for every \(L\), by smooth frequency cutoff.
Its integrated squared cost is bounded by
\(C_L (Nb)^{-2L} b\,b^{-\kappa}\le C_L N^{-\beta}\) once
\(2L\ge\beta\). This proves (4). The localization is material:
using (2) without it loses \(b^{1-d}\).

For \(0<h\le N^{-1}\) a complementary pointwise bound is
\(\|\Pi_N\rho_{s,h}\|_2\le C N^{\kappa/2}\).
Indeed the total variation in each \(1/N\)-ball is at most
\(C N^{-d+\kappa}\) by (3) and \(|hv|\le B/N\);
the same bound at larger radii follows with the corresponding radius
power. Convolution with a Schwartz shell kernel bounds the \(L^\infty\)
norm by \(C N^\kappa\) and its \(L^1\) norm by \(C\).
This treats arbitrarily small positive ages on the original source.

## 3. A full-mark operator on that very source

Use the kinetic stable semigroup with velocity generator \(c L_1\),
\(c>0\), and transport \(X'=V\). Apply the adjoint of a bounded
increment-even stable row multiplier \(a(s,x,v,w)\), \(|a|\le1\),
to the marked source \(g_s(x,v)m_s(dx)dv\), then propagate using this
reference semigroup and project onto position. Equivalently define the
exact linear map by
\[
 \widehat{\mathcal D}(t,\xi)=\int_{s<t,\ s\in I}
 e^{-c'|\xi|^\sigma (t-s)^{1+\sigma}}
 \int[\cos((t-s)\xi\cdot w)-1]\,
              \widehat\rho^{\,w}_{s,t-s}(\xi)\,\nu(dw)\,ds ,
                                                                    \tag{5}
\]
where the superscript means \(b_s(x,v)=a(s,x,v,w)g_s(x,v)\).
The ordinary positive constant \(c'\) includes the stable-symbol and
time-integral normalization. This is PFC's actual Duhamel formula with
the present orientation of its source; taking finite mark annuli first
and then the full limit is justified by the bounds below. The input
\(g_sm_s\,dv\) may be the genuine original marked receiver population.
The reference propagation in (5) is part of the stated **linear map**.

Assume (3). For \(0\le\kappa<1/(1+\sigma)\), on bounded physical time
intervals,
\[
  \|\mathcal D\|_{L^2_t H_x^\theta}\le C_\theta,\qquad
          0\le\theta<\tfrac12\{1/(1+\sigma)-\kappa\}.                \tag{6}
\]
No spatial, velocity, or mark regularity of \(a\) is used. To check
the dyadic bound split the age \(h=t-s\) into \([b,2b]\). On the shell
the absolute mark multiplier is bounded by
\(C\min\{(Nb|w|)^2,1\}\), whose \(\nu\)-integral is \(C(Nb)^\sigma\).
By Minkowski over \(w\), Cauchy--Schwarz in the age interval at each
output \(t\), and \((t,h)\mapsto(s=t-h,h)\), (4) gives
\[
 \|\Pi_N\mathcal D_{[b,2b]}\|_{L^2_{t,x}}
 \le C N^{\sigma-\beta/2} b^{\sigma+1/2}
                            e^{-c_1 N^\sigma b^{1+\sigma}},
                    \qquad b\ge N^{-1}.                              \tag{7}
\]
One can use a second smooth shell equal to one on the first one's
support. The estimates above are unchanged on shells of fixed expanded
width. The range \(h\le N^{-1}\), with the complementary bound in
section 2 and direct age integration, costs at most \(C N^{-1+\kappa/2}\).
Summing (7) about \(b_N=N^{-\sigma/(1+\sigma)}\) gives
\(C N^{-[1/(1+\sigma)-\kappa]/2}\). The low spatial block is bounded
from the finite mass and \(\int\min(C_H|w|^2,1)d\nu<\infty\).
Dyadic summation with the indicated strict slack proves (6).
Near zero and infinite mark tails converge after restriction to each
frequency block, by dominated convergence. The common dyadic bounds
give convergence in \(L^2_tH_x^\theta\) strictly inside (6).

AFC29 v1 (fae165fd714f52d8d4cb898bc92b0e88570ebd97) gives (3) for
the full actual spatial carrier with \(\kappa=C_0(\Lambda-\lambda)/
(\Lambda+\lambda)\) at sufficiently small contrast. In its proof the
upper bound is global in the target center: the only initial-profile
factor in the supermartingale upper estimate is \(P(Y_0/R(0))\le\sup P\).
AFC's \(R(0)\) is bounded below on a positive time strip.
Thus (6) applies there directly to a bounded compact-velocity
subchannel from the actual full-mark dynamics, even when its projected
position may have no density.

## 4. Scope for the research target

Formula (2) gives spatial regularity of age-averaged **forecasts**
from true marked receivers at arbitrary contrast. It bounds the change
in their signed pairing with an $L^2$ spatial test after blurring, by
Cauchy--Schwarz over $(s,h,x)$. This includes bounded decoders on a
fixed finite-volume output region. It does not estimate the mean-square
increment of a decoder under a moving path law. In particular, if \(k_\ell\) is a standard smooth blur and \(b\) is a fixed
positive age floor, \(\|(1-k_\ell*)\rho\|_{L^2_{s,h,x}}\le C\ell^\theta\)
for \(0<\theta<\beta/2\). This estimate holds for any one bounded
receiving weight, including a rough function of the true phase.
Formula (6) additionally treats every mark of the linear reference
response from that source down to zero age in its stated contrast range.

The unknown full-law term is the subsequent response from ordinary
evolved senders, whose velocities can immediately cease to have the
common bounded Lebesgue fiber of the mark. A new conditioning on the
receiving phase or an age-dependent multiplier cannot be put into (2).
Replacing the actual later path by its free forecast, or replacing its
generator by the reference in (5), would lose the central requirement.
The exact kinetic Hölder problem remains open.
