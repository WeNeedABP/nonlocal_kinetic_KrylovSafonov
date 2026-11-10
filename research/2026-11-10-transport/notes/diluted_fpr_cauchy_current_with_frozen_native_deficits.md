# Diluted folded-row Cauchy calibration with frozen native deficits

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **DNC**.
Status: auxiliary frozen-prior diagnostic; independent audit requested.

This strengthens the frozen calibration TCC in a specific direction.
The current below retains its whole negative square, the coefficient is
the exact CPB/FPR selector formed from one smooth field, the spatial
alpha/2 modulus is normalized, and the global phase, spatial-receiver,
curvature, and entropy deficits obey their native pointwise sizes.
Nevertheless the full current is positive at order
1/[tau log(1/tau)], while the risk tends to zero like 1/log(1/tau).

The prior is NOT a product birth and is not shown to occur at a fixed
positive age of a native law. There is NO fixed-horizon transport,
folded-supermartingale, source-cohort, or small-equation-residual claim.
In particular this is neither a counterexample to the target theorem
nor an obstruction to BSC on its actual product-started cohort.
Its purpose is to identify what a proposed signed-current proof must
use beyond the collection of frozen native deficits.

## 1. Fixed structural data

Work in d=sigma=1 with the normalized reference
\[
 \nu(dw)=dw/(\pi |w|^2).
\]
Set lambda=1, Lambda=3 in the FPR selector, and write
\[
 \psi(s)=s/\sqrt{1+s^2},\quad r(w)=\min(w^2,1),\quad
 g(v)=\epsilon_g(1+v^2)^{-1},\quad
 \ell(w)=(1+w^2)^{-1},\quad A_0=1/10.                 \tag{DNC1}
\]
The positive scalar epsilon_g cancels from all Doob ratios.
The original selected row will lie in [1/2,7/2].
For every such row its natural Doob transform satisfies
\[
 Q(x,v,w)=q(x,v,w)\frac{g(v+w)}{g(v)}
       \ge \frac14\ell(w),
\]
because 1+(v+w)^2 <=2(1+v^2)(1+w^2).
Thus A_0 is strictly less than half this global floor.

Let W_tau be the independent TBC tempered ballistic noise
\[
 W_\tau=\int_0^\tau r\,dS_r,
 \qquad S\text{ has Lévy measure }A_0\ell(w)\nu(dw).
\]
Its density k_tau has the TBC relative derivative bounds through
every fixed order, at spatial scale tau^2. Moreover
\[
 W_\tau/\tau^2\Longrightarrow {\rm Cauchy}(1/20),\qquad
 E W_\tau^2=C\tau^3.                                \tag{DNC2}
\]
The second assertion follows from the finite second moment of ell nu.

Choose a smooth even nonnegative function phi, compactly supported in
[-3,3], equal to v^2 on [-2,2]. Put c_phi=1/sqrt(5).
Choose mirror-image smooth probability densities zeta_0,zeta_1 supported
respectively in [-1.05,-.95] and [.95,1.05].
All choices in this paragraph are fixed.

## 2. A smooth normalized spatial field

Let S be smooth, decreasing, equal to one on (-infinity,-1/2],
and zero on [1/2,infinity). Let L_S=max(1,||S'||_infinity), and choose
a fixed C_0>=L_S. Put
\[
 \delta=\alpha/2,\quad
 a_{\alpha,\tau}=(\tau/C_0)^\delta,\quad
 e_{\alpha,\tau}=(1-a_{\alpha,\tau})/2,\quad
 p_\tau=\frac1{\log(e/\tau)}.                         \tag{DNC3}
\]
Take tau down to zero and alpha down to zero with
\[
 \alpha\log(C_0/\tau)\longrightarrow0.                \tag{DNC4}
\]
All estimates below are uniform once this product is sufficiently small.

Fix B>2(1+c_phi ||phi||_infinity). Construct b=b_(alpha,tau) as follows.
On [-3,3] set
\[
 b(x)=e_{\alpha,\tau}+a_{\alpha,\tau}S(x/\tau).
\]
On [3,4] smoothly join its constant value e_(alpha,tau) to B alpha^2,
and on [-4,-3] join 1-B alpha^2 to 1-e_(alpha,tau).
Take these joins monotone and with derivative at most one in magnitude;
this is possible for all sufficiently small parameters. Continue
constantly outside [-4,4]. The joins can be flat to all orders at their
ends. Here e_(alpha,tau)>B alpha^2 for sufficiently small parameters
satisfying DNC4.

Then
\[
 0\le b\le1,\qquad [b]_{C^\delta(\mathbb R)}\le1.        \tag{DNC5}
\]
Indeed the central transition obeys
\[
 |aS(x/\tau)-aS(y/\tau)|
 \le a\min(1,L_S|x-y|/\tau)
 \le (L_S/C_0)^\delta |x-y|^\delta.
\]
For |x-y|<1 a segment cannot meet both the central derivative support
and an outer derivative support, nor both outer supports. Thus its
variation is governed either by this central bound or by the outer
Lipschitz bound, which is at most |x-y|^delta. For |x-y|>=1 use the
range bound. This proves the global seminorm assertion without adding
two Hölder seminorms.

Define the smooth time-independent field
\[
 f_{\alpha,\tau}(x,v)=b_{\alpha,\tau}(x)
                         +c_\phi\alpha^2\phi(v).       \tag{DNC6}
\]
The choice of B and DNC4 ensure 0<=f<=1 everywhere.
For every velocity, and also after averaging against any fixed
probability receiver eta(v),
\[
 |f(x,v)-f(y,v)|\le |x-y|^{\alpha/2},\quad
 |\theta(x)-\theta(y)|\le |x-y|^{\alpha/2},
 \qquad \theta(x)=\int\eta(v)f(x,v)\,dv.               \tag{DNC7}
\]
Only this exact spatial modulus is claimed. No ancient spacetime
sharp-field modulus or global small PDE residual is inferred.

## 3. Exact folded-row realization on the frozen support

Let H=min(f,1-f), and form the exact time-zero FPR selector
\[
 q(x,v,w)=2-\frac32\psi\!\left(
              \frac{\delta_w^2H(x,v)}{\alpha^2r(w)}\right).
                                                               \tag{DNC8}
\]
This is a common increment-even row in [1/2,7/2], continuous in
(x,v) for each nonzero w. It is formed from the actual smooth f,
not from the hidden label.

On the low spatial plateaus used below, f<1/4 for every v, so H=f.
On the high plateaus, f>3/4 for every v, so H=1-f.
Consequently the entire row on each such plateau is independent of x.
For v in the two selected velocity supports and |w|<=1/4,
\[
 \delta_w^2 H=(1-2I)\frac{2\alpha^2}{\sqrt5}w^2,\qquad
 q=2-(1-2I)\frac32\psi(2/\sqrt5)
   =\begin{cases}1,&I=0,\\3,&I=1.\end{cases}            \tag{DNC9}
\]
Since psi(2/sqrt5)=2/3, these are exact equalities. The designation by I
in DNC9 only describes which phase plateau the prior occupies;
the definition DNC8 remains one common phase row everywhere.

This verifies the pointwise selector premise. It does not verify CPB's
original equation comparison or its folded-supermartingale identity
along a future trajectory.

## 4. The diluted smooth prior

First define an active probability prior. Choose I=0,1 with equal
probabilities. Conditional on I=i, independently choose
\[
 V\sim\zeta_i,\qquad
 Z_i\sim\frac{p_{\gamma_i}(z)\chi(z/K_\tau)}
               {\int p_{\gamma_i}(z)\chi(z/K_\tau)\,dz},
 \quad K_\tau=\tau^{-1/2},\quad
 \gamma_0=19/20,\quad\gamma_1=39/20,                   \tag{DNC10}
\]
where p_gamma is the Cauchy density and chi is fixed, even, smooth,
one on [-1,1], and zero outside [-2,2]. Put
\[
 X=\tau^2 Z_i-\tau V.                                \tag{DNC11}
\]
For small tau, color 0 has X>=.75 tau and color 1 has X<=-.75 tau;
both lie in [-3,3]. Therefore X lies on the appropriate central flat
plateau of b. The active colored phase densities are smooth.

For the background choose fixed smooth spatial probability densities
varphi_0,varphi_1 supported in small neighborhoods of +6 and -6,
respectively. Conditional on I=i, take X~varphi_i and V~zeta_i
independently. The background color probabilities are again one half.
Let
\[
 M_{\alpha,\tau}
    =p_\tau M_\tau^{\rm act}+(1-p_\tau)M^{\rm bg}.      \tag{DNC12}
\]
All phase moments are uniformly bounded: V is in one fixed compact
set and X is in one fixed compact set. Both colors have total mass 1/2.

The active correlation X+tau V=tau^2 Z_i is deliberate.
This is not the genuine source prior m(dx)eta(dv).
A fresh product eta prior would spread X+tau V on scale tau,
which cannot be omitted from a product-birth comparison.

## 5. Frozen native deficits

Under M_(alpha,tau), write G=|f(X,V)-I|.
On active color 0, G=e+c_phi alpha^2 phi(V), and on active color 1,
G=e-c_phi alpha^2 phi(V). On the background G<=C alpha^2.
Since
\[
 e_{\alpha,\tau}\le\frac{\alpha}{4}\log(C_0/\tau),
\]
we have
\[
 E G\le C\alpha,\qquad
 E|\theta(X)-I|\le C\alpha,\qquad
 E\int\eta(y)|f(X,y)-I|\,dy\le C\alpha.                \tag{DNC13}
\]
Here eta can in particular be the fixed natural Student receiver
eta proportional to (1+v^2)^(-2). The constants are independent of
alpha,tau; this is a genuine linear deficit, not a square-root bound.

At every point of the prior support b'(X)=0, so
\[
 (\partial_t+V\partial_x)f(X,V)=0.                    \tag{DNC14}
\]
Every velocity difference comes from the alpha^2 phi term. Uniformly
on the entire phase space,
\[
 A_f=\int|\delta_w^2f|\nu(dw)\le C\alpha^2,\qquad
 \int|\Delta_wf|^2q\nu(dw)\le C\alpha^4.               \tag{DNC15}
\]
On the compact incoming velocity support, the natural Doob row has
the same bounded small-mark estimates and integrable tails. Therefore
\[
 |L_qf|+|L_Qf|\le C\alpha^2,\qquad
 \int|\Delta_wf|^2Q\nu(dw)\le C\alpha^4                \tag{DNC16}
\]
at all prior points. The full symmetric-PV convention is used for L_Q.

The relative entropy energy is even smaller:
\[
 E\int\frac{|\Delta_wf|^2}{G+G_y+\alpha}\,q\nu(dw)
    \le C\alpha^3,\qquad G_y=|f(X,V+w)-I|,             \tag{DNC17}
\]
and the same estimate holds with Q on this compact incoming support.
The denominator is at least alpha. These estimates retain all receiving
tails. At a frozen initial instant the count is N=0, so multiplying
by 1+N does not alter them. No assertion about their time integrals
or later count-weighted values is being made.

Thus DNC supplies the spatial modulus, phase and fixed-receiver
linear errors, all fixed moments, and instantaneous transport,
full curvature, actual drift, bracket, and entropy-energy bounds.
It does not supply the dynamics that would preserve them.

## 6. Observed risk and the complete signed current

Observe
\[
 O=X+\tau V+W_\tau.
\]
Let P be its density, n its f-weighted density, and
\[
 u=E[I\mid O],\quad p=E[f(X,V)\mid O],\quad
 R_I=\int u(1-u)P,\quad \widehat R=\int p(1-p)P.        \tag{DNC18}
\]
The live-field posterior p belongs to this same prior and observation.
Define the complete frozen-field TBC current
\[
 \mathcal T^F_{\alpha,\tau}
 =\int P(o)\int
 \left[
 2\operatorname{Cov}(f,Q(\cdot,w)\mid O=o)
             (p(o+\tau w)-p(o))
 -(\overline Q(o,w)-A_0\ell(w))
             |p(o+\tau w)-p(o)|^2
 \right]\nu(dw)\,do.                                 \tag{DNC19}
\]
The small-mark integral is symmetrically paired/PV.
It includes the entire negative square.

On the active component, O/tau^2=Z_i+W_tau/tau^2 converges to
Cauchy scale 1 for color 0 and scale 2 for color 1.
The truncation in DNC10 converges in total variation to its untruncated
Cauchy law. The scaled k_tau and all fixed derivatives converge locally:
their characteristic exponents converge to |xi|/20, while a uniform
lower bound c|xi| for |xi|>=2 gives Fourier domination by
(1+|xi|^k)exp(-c|xi|). Thus the active colored densities and their first
two derivatives converge to
\[
 P_0^*=\tfrac12p_1,\qquad P_1^*=\tfrac12p_2.           \tag{DNC20}
\]

The background is separated by a fixed spatial distance. Its density
and fixed spatial derivatives near the active output are O(tau^3):
place these derivatives on the fixed varphi_i and use
P(|W_tau|>c)<=C tau^3 from DNC2. After rescaling output by tau^2 and
dividing by p_tau these contributions vanish locally through two
derivatives. Since f tends uniformly to I on both active velocity
supports under DNC4, the total own-field posterior p and the bit
posterior u both converge locally in the active output coordinate
to the posterior of DNC20. All their relative first/second score
bounds are uniform, by those of k_tau.

For equal-mass Cauchy color densities of scales a,b,
\[
 R(a,b)=\frac{\sqrt{ab}}{2(a+b)},\qquad
 R_*:=R(2,1)=\frac{\sqrt2}{6},\quad
 \partial_aR(2,1)=-R_*/12,\quad
 \partial_bR(2,1)=R_*/6.                              \tag{DNC21}
\]
The limiting complete copy-minus-physical current is
\[
 \mathcal T_*=(A_0-3)\partial_aR+(A_0-1)\partial_bR
      =\frac{1+A_0}{12}R_*=\frac{11}{120}R_*>0.        \tag{DNC22}
\]
This is a derivative of the Brier perspective itself, and therefore
already includes its full dissipative square.

Here are the two nonlocal domination checks needed for the total
current, rather than just for its active limiting covariance.

First, in the active current put w=tau r. The reference measure supplies
tau^(-1). On bounded r, Q(X,V,tau r)->q_i and ell(tau r)->1 uniformly
on the compact velocity supports. Symmetric pairing, uniform relative
output scores, and the O(|w|) odd part of Q bound the full paired
integrand by C min(r^2,1), integrable against dr/(pi r^2).
For the physical tail |w|>1/4 the full absolute current is uniformly
bounded per unit active mass, and disappears after multiplication by
tau. Tightness of the scaled active output and local posterior
convergence justify the remaining output limit.

Second, the background contribution is O(tau), uniformly in the
posterior supplied by the TOTAL prior. This avoids an unjustified
separate-posterior decomposition. The Brier perspective derivatives
with respect to P and n are p^2 and 1-2p, bounded by one in magnitude.
On each background plateau q and f are independent of x. Move output
translations onto the fixed smooth varphi_i before convolution with
k_tau. The even small-mark physical action has L1 norm O(tau^2);
the odd part is O(|w|), so its first-difference action is O(tau).
For |w|>1, compact incoming V gives
Q(V,w)nu(dw)<=C(1+|w|)^(-4)dw, whose first mark moment is finite;
the tail action is O(tau). The independent copy action is O(tau^2),
using the finite second moment of ell nu. These L1 estimates also
hold for the f-weighted background density, since f on a background
plateau is a bounded function of v alone. Pairing with the bounded
TOTAL perspective derivatives proves the claimed O(tau) bound.

Consequently
\[
 \boxed{\quad
 \frac{\tau}{p_\tau}\mathcal T^F_{\alpha,\tau}
        \longrightarrow \frac{11}{120}R_*>0.
 \quad}                                               \tag{DNC23}
\]
The same limit holds with f replaced by I throughout DNC19.

The risk has the compatible asymptotic
\[
 \frac{R_I}{p_\tau}\longrightarrow R_*,
 \qquad
 \frac{\widehat R}{p_\tau}\longrightarrow R_* .         \tag{DNC24}
\]
For the first assertion, superadditivity of the homogeneous concave
Brier risk gives R_I>=p_tau R_active. For the reverse bound, use the
active optimal decoder near the origin and the correct constant bit
near each background support. The active latent output is at most
2 tau^(3/2), and all three regions have fixed separation; the exceptional
noise probability is O(tau^3). Hence
R_I<=p_tau R_active+C tau^3. Finally
|Rhat-R_I|<=E|f-I|<=C alpha, and alpha/p_tau->0 by DNC4.

## 7. The additional live-field terms are negligible here

To interpret DNC19 as an instantaneous live-field calculation, start a
common process from this frozen prior and retain the actual f along it.
At the starting instant its drift is L_Qf, since DNC14 gives zero
transport. The full reversed-characteristic live-field identity LFC
also contains
\[
 C_F=2E\int Q\,\Delta_w f\,\Delta_w p\,\nu(dw)
\]
and the actual drift pairing. On the present compact incoming support,
\[
 |C_F|\le C\alpha^2[1+\log(1/\tau)],\qquad
 |E(1-2p(O))L_Qf|\le C\alpha^2.                       \tag{DNC25}
\]
Indeed |Delta f|<=C alpha^2 min(|w|,1), while
|Delta p|<=C min(|w|/tau,1) by the relative kernel score.
Splitting |w| at tau and one proves the logarithm; the full tail is
integrable. These terms are negligible relative to p_tau/tau.
Thus adding the required live-field cross term and actual drift does
not remove the positive leading frozen current.

There is no claim about a BSC birth/death source here. The construction
does not supply the required product source or the past law from which
an actual recent population would descend.

## 8. Precise exclusion and remaining native obligation

For these smooth frozen priors,
\[
 \widehat R\sim\frac{R_*}{\log(e/\tau)},\qquad
 \mathcal T^F\sim
    \frac{11R_*}{120\,\tau\log(e/\tau)}.               \tag{DNC26}
\]
Therefore a pointwise structural bound
T^F<=A(tau) Rhat valid for every prior satisfying only DNC5--17
would force A(tau)>=c/tau near zero. It cannot have an integrable clock.
The usual Osgood replacement Rhat log(M/Rhat) would require
A(tau)>=c/[tau log log(e^e/tau)], also nonintegrable.
One may take alpha arbitrarily smaller at each tau while retaining
all statements, so an additional error tending to zero relative to
p_tau/tau on such a diagonal does not fix this frozen estimate.

This does not rule out an estimate using the actual native evolution,
the genuine product birth and its complete descendant history, a
time-integrated CPB folded identity, or a restriction on allowable
current priors inherited from those data. In fact the frozen family
changes with tau and cannot be treated as one risk trajectory.
The steep connecting spatial region has a large transport derivative
away from the selected prior, and no assertion is made that future
paths avoid it. The normalized spatial modulus and pointwise small
receiving/entropy budgets alone do not encode that temporal obligation.

## Evidence and relation to existing diagnostics

- TCC, frozen_tempered_ballistic_cauchy_current_calibration.md,
  blob 4da1f45e01ea5cf986bb29cbee42b5da7e0c97f1:
  the complete signed Cauchy current mechanism and Cauchy risk formula.
  DNC adds dilution, exact spatial normalization, FPR realization, and
  the frozen native deficit checks; it does not claim novelty for the
  underlying different-diffusivity current.
- CPB, research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md,
  blob 9c264371414cff9e6206dfe9c9abb6c36147c00d:
  exact FPR selector convention and the stronger actual-law premises
  that DNC explicitly does not establish.
- TBC, tempered_ballistic_copy_scores_and_conditional_native_ledger.md,
  blob f23d3bc7796fb18dc49b423d1a43ad40fd456cfc:
  actual conditional-prior current and relative kernel scores.
- NCE, counted_entropy_even_receiving_bound_and_sharp_doob_drift.md,
  blob 29007ef3adf3fde811316d60c5235b257d13a6de:
  the physical receiving entropy energy whose frozen analogue is
  checked in DNC17; its actual count-weighted time budget is not claimed.
- LFC, own_posterior_live_field_ballistic_current_with_extended_source.md,
  v2 blob df1a5eba2e069c9084e513f7fdac5e80701ea37e:
  required live-field jump cross term, actual drift, and extended source.
- SFR, nonuniform_density_signed_current_refinement_obstruction.md,
  blob dde1a17c0fbe7fcbe4cc45c12f6ccfe4045837e1:
  a distinct frozen full-signed-current/refinement diagnostic, without
  DNC's normalized alpha field, global native deficit, or FPR realization.
- ICP, research/2026-10-28-window/entropy_approximation_inward_current_probe.md,
  blob ceddc9b5cf491160f0e0f3d761b326fb84418e37:
  earlier distinction between instantaneous field tests and genuine
  fixed-horizon native fidelity.

All sources above are repository arguments, not external theorem claims.
The authoritative target and its quantifiers are unchanged.
