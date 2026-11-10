# Concentration makes the bounded fixed-reference potential retain a positive signed current

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **CRD**.
Status: exact frozen-current diagnostic; independent audit requested.
This is not an actual positive-age native law. In particular its single
large block violates the available native power concentration estimate.

The calculation tests BRP with the fixed smooth reference used in HSR.
It retains that reference's full homogeneous tangent. The conclusion is
that a concentrated block reduces BRP, to leading order, to its ordinary
color entropy multiplied by f(c). The complete signed SFR current then
remains positive. Neither its negative concavity defect nor the full
mark tail is discarded.

## 1. Exact frozen density tangent

Work in dimension one, fix 0<sigma<2, and put
nu(dw)=|w|^(-1-sigma)dw and ell(w)=<w>^(-1-sigma).
Fix 0<q_0<q_1 and a legal TBC coefficient
0<A_0<q_0 2^(-(1+sigma)/2). Let Delta=q_1-q_0.

The frozen velocity is V=0. The literal binary tag is a deterministic
function I(X), and the common original increment-even row is
q(x,v,w)=q_0+Delta I(x). Consequently the actual natural-Doob row at
the frozen velocity is q_I ell(w).

Let k_tau be the genuine TBC density of
W_tau=int_0^tau r dS_r, where S has measure A_0 ell nu.
For a frozen colored spatial prior mu_i set P_i=mu_i*k_tau.
Write
\[
 {\cal L}_\tau\phi(y)
   =\frac12\int\delta_{\tau w}^2\phi(y)\ell(w)\nu(dw).
\]
The combined reverse-physical/forward-copy density tangent is EXACTLY
\[
 \dot P_i=(A_0-q_i){\cal L}_\tau P_i.                 \tag{CRD1}
\]
At V=0 the kinematic terms vanish, the natural row is even, and the
copy derivative is TBC13. The two tag-conditioned rates are constants
q_i because the row is the same deterministic function of X as the tag.

Every derivative below is the functional derivative in the direction
CRD1 at the selected frozen prior. It is NOT the derivative of the
tau-dependent family of priors constructed later. Thus the calculation
does not give an integrable-in-tau trajectory with all these snapshots.

Fix BRP parameters c in (0,1), p in (0,1), a>0, gamma in BRP3's
strict concavity range, and initially fix 0<eta<=1/2. Define
\[
 H_\eta(u)=[u_\eta(1-u_\eta)]^p,\qquad
 u_\eta=(1-\eta)u+\eta/2,\qquad
 f(r)=1+\gamma-\gamma r^{-a}.
\]
Let K be one fixed bounded smooth probability convolution density with
D^2K in L1; HSR's heavy Student kernel is an example. Put
\[
 P=P_0+P_1,\quad u=P_1/P,\quad S=K*P,\quad
 Q=cP+(1-c)S,\quad r=Q/P.
\]
The functional being differentiated is
\[
 {\cal F}(P_0,P_1)=\int P H_\eta(u)f(r).              \tag{CRD2}
\]
Its literal reference tangent is
dot Q=c dot P+(1-c)K*dot P. If
h_i(u)=H_eta(u)+(i-u)H_eta'(u), the exact derivative is
\[
\begin{split}
 {\mathfrak J}_\tau
  ={}&\sum_i\int
       \{h_i f(r)-H_\eta(r-c)f'(r)\}\dot P_i\\
    &+(1-c)\int H_\eta f'(r)\,K*\dot P .
\end{split}                                                       \tag{CRD3}
\]
This follows directly from BRP13. In particular the c dot P part
of dot Q has been combined with the uncolored tangent; it has not
been omitted. All gradients in CRD3 are bounded for fixed eta.
The last integrand's coefficient is bounded independently of eta.

## 2. A fixed compact stable prototype with positive power current

Let L_*=(1/2)int delta_z^2 nu(dz) be the full stable generator and
let k_* have Fourier transform
\[
 \widehat k_*(\xi)
  =\exp[-A_0\kappa_\sigma|\xi|^\sigma/(1+\sigma)],
 \qquad
 \kappa_\sigma=\int(1-\cos z)|z|^{-1-\sigma}dz>0.       \tag{CRD4}
\]
This is the limiting scaled TBC density.

Here is the general-H version of SFR's calibration. On the circle
use rho=1+b cos x, with 0<b<1/2. If
a_n=exp[-A_0 kappa_sigma |n|^sigma/(1+sigma)], put B=b a_1.
Choose the fractional tag calculation so that its copied posterior is
u=1/2+epsilon g with g=-cos x and its copied density is
P=1+B cos x. Explicitly its unobserved success fraction is
1/2+epsilon psi/rho, where
\[
 \psi=-a_1^{-1}\cos x-B/2-B(2a_2)^{-1}\cos 2x.
\]
This lies in [1/4,3/4] for sufficiently small epsilon.

For the pure color functional int P H_eta(u), its full tangent is
\[
 {\mathfrak J}_{H}
   =\sum_i(A_0-q_i)\int h_i(u)L_*P_i .
\]
To compute the first-order term, write qbar=(q_0+q_1)/2.
At the prescribed posterior,
\[
 \dot P=(A_0-qbar)L_*P-\Delta\epsilon L_*(Pg),\qquad
 \dot P_1-u\dot P=-\Delta L_*P/4+O(\epsilon).
\]
The mass term at epsilon=0 integrates to zero, and
H_eta'(1/2)=0. Hence
\[
 {\mathfrak J}_{H}
 =-\frac{\Delta H_\eta''(1/2)\epsilon}{4}
          \int g L_*P+O(\epsilon^2)
 =-\frac{H_\eta''(1/2)\Delta B\kappa_\sigma}{8}\epsilon
          +O(\epsilon^2)>0.                         \tag{CRD5}
\]
Here
-H_eta''(1/2)=2p(1-eta)^2 4^(1-p)>0.
The remainder is bounded uniformly for 0<=eta<=1/2, because the
posterior stays in one compact subinterval of (0,1). This derivative
includes the entire common concavity defect; it is not a positive-part
current or a linear term with its quadratic remainder deleted.

The finite-interval construction of SFR Section 7 gives a REAL-LINE
prototype. Normalize rho on sufficiently many complete periods,
then hold that compact interval fixed. The stable copy has positive
density and relative derivative bounds, proved by the same
small-jump/one-smooth-jump argument as TBC. In the interior, copied
densities and their first two derivatives converge to their periodic
counterparts as the interval grows. The complementary output mass
and the tails of the integrable bound
C min(|z|^2,1)nu(dz) vanish. Therefore the full signed current converges
to CRD5, uniformly in eta in [0,1/2].

Finally replace the fractional tag by literal binary intervals in
each fine cell, matching its rho-weighted cell mass exactly. Subtracting
one translated kernel value per cell and using its relative derivatives
gives global relative C2 errors tending to zero, exactly as SFR16--17.
Choose the interval first, epsilon second, and the binary mesh last.
They are then all fixed. We obtain compactly supported finite densities
rho_i=rho 1_{I_*=i}, total mass one and both colors of positive mass.
Put p_i^*=rho_i*k_*, p^*=p_0^*+p_1^*, u^*=p_1^*/p^*. There is j_0>0 with
\[
 J_{H,\eta}^*
   :=\sum_i(A_0-q_i)\int h_i(u^*)L_*p_i^*
       \ge j_0,\qquad 0\le eta\le1/2.               \tag{CRD6}
\]
The active posterior is bounded away from zero and one globally:
before the binary replacement this follows from the bounded fractional
duty cycle, and the global relative kernel estimate preserves it.
All constants in this fixed prototype can depend on its chosen epsilon.

## 3. All-mark scaled convergence, with an explicit finite perturbation

Set a_tau=tau^(1+1/sigma), and let
tilde k_tau(z)=a_tau k_tau(a_tau z). Define
\[
 {\mathscr L}_\tau\phi
   =\frac12\int\delta_z^2\phi\,
                   \ell(\tau^{1/\sigma}z)\nu(dz).
\]
The exact change of variables w=tau^(1/sigma)z gives
\[
 {\cal L}_\tau[a_\tau^{-1}\phi(\,\cdot\,/a_\tau)]
        (a_\tau z)
  =(a_\tau\tau)^{-1}{\mathscr L}_\tau\phi(z).         \tag{CRD7}
\]

The convergence to CRD4 can be proved in strong norms without a
tail truncation of the current. The difference between the untempered
and tempered scaled independent copies is a compound-Poisson law:
the removed Levy measure is nonnegative and has total mass
\[
 \lambda_\tau
  =A_0\int_0^1 ds\int
       [1-\ell(\tau^{1/\sigma}z)]\nu(dz)
  =A_0\tau\int[1-\ell(w)]\nu(dw)=C\tau.              \tag{CRD8}
\]
The integral is finite, since 1-ell(w)=O(|w|^2) at zero.
The factor s only changes the mark's image to sz and not its total
mass. Thus k_* = tilde k_tau * CP(D_tau), where D_tau has mass lambda_tau.

For completeness this relation has the finite signed-measure inverse
\[
 M_\tau=e^{\lambda_\tau}
             \sum_{n\ge0}(-1)^n D_\tau^{*n}/n!,
 \quad \widetilde k_\tau=k_* *M_\tau,\quad
 \|M_\tau-\delta_0\|_{\rm TV}\le e^{2\lambda_\tau}-1\le C\tau .
                                                               \tag{CRD9}
\]
Fourier transforms verify the inverse, and its series converges in total
variation. This does not call M_tau a probability measure.

The stable kernel and its derivatives are in L1. Moreover L_*k_* is in
L1: split its second-difference integral at one and use its W^{2,1}
norm. CRD9 therefore gives L1 and uniform C2 convergence of the kernels,
and convergence after applying L_*. Also
\[
 \|({\mathscr L}_\tau-L_*)\phi\|_1
 \le2\tau\!\int[1-\ell(w)]\nu(dw)\,\|\phi\|_1 .
\]
Consequently for each fixed prototype color,
\[
 p_i^\tau:=\rho_i*\widetilde k_\tau\longrightarrow p_i^*
       \quad\hbox{in L1 and uniformly},\qquad
 {\mathscr L}_\tau p_i^\tau\longrightarrow L_*p_i^*
       \quad\hbox{in L1}.                            \tag{CRD10}
\]
The latter convergence also has error O(tau). It controls the entire
signed density tangent, including its far receiving tail.

## 4. Insert the block into a fixed compact two-color prior

Take fixed smooth probability densities beta_0,beta_1 supported in two
disjoint intervals away from zero. Their supports are also disjoint
from a_tau supp rho for small tau. Choose
\[
 m_\tau=\frac1{\log(e/\tau)}
\]
and let the frozen colored prior be
\[
 \mu_{i,\tau}(dx)
  =m_\tau a_\tau^{-1}\rho_i(x/a_\tau)\,dx
       +\frac{1-m_\tau}{2}\beta_i(x)\,dx,\qquad V=0.   \tag{CRD11}
\]
Its actual bit is I_*(x/a_tau) on the active support and i on the
support of beta_i. Thus CRD1 is exact with the same common row
q=q_0+Delta I. Each color has a uniform positive total mass, all
spatial moments have fixed bounds, and all velocity moments are trivial.

Let P_{i,tau}=mu_{i,tau}*k_tau. Since beta_i is smooth,
\[
 \|{\cal L}_\tau(\beta_i*k_\tau)\|_1
 \le\|{\cal L}_\tau\beta_i\|_1
 \le C\int\min(\tau^2|w|^2,1)\nu(dw)
 \le C\tau^\sigma.                                  \tag{CRD12}
\]
Thus the smooth backgrounds' entire density tangents have that size.
The same estimate applies to K:
\[
 \|K*\dot P\|_1
  \le\sum_i|A_0-q_i|\|({\cal L}_\tau K)*P_i\|_1
  \le C\tau^\sigma .                                \tag{CRD13}
\]
In particular the last, literal reference term in CRD3 is O(tau^sigma),
uniformly in eta. This is an elementary stronger frozen-snapshot bound
than is needed from HSR's general actual-law reference estimate.

For every fixed rescaled output z, CRD10 and boundedness of beta_i*k_tau
give
\[
 \frac{a_\tau}{m_\tau}P_{i,\tau}(a_\tau z)\to p_i^*(z),
 \qquad u_\tau(a_\tau z)\to u^*(z).
\]
Also S_tau=K*P_tau<=||K||_infinity, whereas
P_tau(a_tau z) is of order m_tau/a_tau and p^*(z)>0. Hence
\[
 r_\tau(a_\tau z)\longrightarrow c.                 \tag{CRD14}
\]
At fixed eta the local coefficient in the first line of CRD3 is
uniformly bounded and converges pointwise, on this rescaling, to
f(c)h_i(u^*).

Use CRD7 for the active density tangents and CRD10 for their L1
convergence. A bounded pointwise-convergent multiplier paired with
an L1-convergent signed density has the required integral limit:
subtract the L1 error first, then use dominated convergence against
the absolute value of the limiting density. The smooth backgrounds
cost O(eta^(p-1)tau^sigma) by CRD12, and the reference costs CRD13.
Therefore
\[
 \boxed{\qquad
 \frac{\tau}{m_\tau}{\mathfrak J}_\tau
        \longrightarrow f(c)J_{H,\eta}^*>0
       \quad\hbox{for every fixed }0<eta\le1/2 .
 \qquad}                                            \tag{CRD15}
\]
For sufficiently small tau, the full signed current is at least
f(c)j_0/[2 tau log(e/tau)].

This proof uses the full signed generator in L1. It does not infer a
whole-current estimate merely from local density dominance. In
particular all interactions with far receiving outputs and both
backgrounds have been included in CRD10--13.

One may also choose a diagonal eta_n down to zero, followed by tau_n
down to zero sufficiently rapidly that the convergence error in
CRD15 is at most f(c)j_0/2. The prototype is uniform in eta by CRD6.
This gives vanishing regularizers with the same positive lower
bound along a sequence. No prescribed quantitative eta(tau) rate
is asserted by this diagonal statement.

For perspective, the fine copied Brier risks of CRD11 tend to zero:
use the separated fixed background supports as a binary estimator,
pay the whole active mass m_tau, and use W_tau to zero in probability
for the backgrounds. BRP12 then makes its fine potential tend to
zero along that diagonal. This is only a static face calculation;
it supplies no native physical history connecting those snapshots.

## 5. Meaning and precise exclusions

The fixed reference is mathematically well behaved and its motion is
paid. Nevertheless, in the concentrated part its independent density
contribution becomes negligible:
Q/P=c+(1-c)S/P tends to c. Its extra uncolored curvature cannot give
uniform coercivity there. The positive first-order SFR density
interaction survives, multiplied by f(c)>0, with the entire signed
color-concavity defect still present.

CRD therefore excludes closing the remaining current by a universal
pointwise fixed-reference concavity argument based only on these frozen
moment, row, observation, and potential premises. It does not exclude
a time-integrated native mechanism or an additional quantitative
constraint on the actual laws.

There is already one such native constraint. Archived PTC proves a
power small-ball bound for actual even stable linear kinetic
projections away from birth. Along a genuine structural focal horizon,
bounded GSR product-start likelihood transfers this to the natural law.
Cauchy-Schwarz with W_h<=1+N/a and the bounded count second moment
transfers a possibly smaller positive power to the ordinary/recent
mixture, uniformly in h. A common independent additive copy preserves
a uniform small-ball bound.

The single active block in CRD11 puts at least a fixed fraction of
m_tau in a ball of radius C a_tau after copying, by CRD10. Since
m_tau/a_tau^beta tends to infinity for every beta>0, it VIOLATES that
native power concentration bound. It is consequently not an admissible
positive-age BSC counterexample. A simultaneous replicated-block
investigation tests whether the same fixed-reference degeneracy
survives a uniform Frostman bound; that requires its own cross-block
and full-current estimates and is not proved in this note.

Neither the exact target nor any coefficient assumption has changed.
No Hölder counterexample and no complete target resolution is claimed.

## 6. Exact provenance

- BRP: bounded_one_sided_reference_power_potential_and_source_payment.md,
  eac97c5503aef4ae3a4c8e34e9c179c865c9896e;
  matching audit 2e53881f19054c0486183929a91fc4583939f371.
- SFR v2: nonuniform_density_signed_current_refinement_obstruction.md,
  0f7147e2882bfee47f10c80b645d672b03ada6af;
  matching audit 516f3ecb324f7a922df3a7bfefbf16b695adf3ef.
- TBC: tempered_ballistic_copy_scores_and_conditional_native_ledger.md,
  f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
- HSR: fixed_heavy_student_reference_motion_on_natural_ballistic_mixture.md,
  06157729cb4c5b732b255386b400ba621c120b36. CRD13 is independently proved
  here; the full actual-law HSR theorem is not needed for CRD15.
- PTC: research/2026-10-28-continuation/
  source_power_terminal_projection_concentration.md,
  b2e48bd3e2adf15c23fc469d1f9b6860b004ccca;
  archived matching audits e186a2682c2534d91c2c9efce5d7206a1a6d5408
  and 42a7a25cae5f99aa48b277d21672b37f973daebf.

Written and preserved through the functioning GitHub connector after
the local executor outage. No local numerical computation is claimed.
