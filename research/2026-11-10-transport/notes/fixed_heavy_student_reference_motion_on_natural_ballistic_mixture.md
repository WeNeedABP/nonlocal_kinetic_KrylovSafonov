# Fixed heavy Student reference motion on the natural ballistic mixture

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **HSR**.
Status: auxiliary reference-motion theorem; independent audit requested.

The parent proposed the fixed heavy spatial reference. This note proves
its pointwise homogeneous motion bound on the exact natural-Doob
ordinary/recent mixture, including the moment, large-mark, source-fiber,
and birth-restriction obligations. It then pays the reference-motion
part of BRP by a constant clock. The heterogeneous original-row current
is not estimated.

## 1. Exact law, birth restriction, and source fibers

Use GSR's natural ground state and its full actual continuation:
\[
 m=d+\sigma,\quad g(v)=c_g\langle v\rangle^{-m},\quad
 Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v),
 \quad \lambda_*\le q\le\Lambda_* ,
 \tag{HSR1}
\]
where q is increment-even, 0<sigma<2, and d>=1.
All constants may depend on the fixed finite horizon T.
No fast ground-state weight is substituted for g.

The original birth coordinate s remains observed. On each s-fiber
start from the genuine product spatial/velocity birth used by GSR,
with fixed natural tilted velocity receiver eta. In the BSC application
r_0=r and eta=r g/int r g, so the initial receiver is the same as the
constant reset receiver. The full transformed process contains the
actual constant reset a>0, with count N_t and receiver eta.
The count starts at zero at that original birth.

First restrict the original spatial birth by the ONE common indicator
\[
 {\bf1}_{\{|X_{\rm birth}|\le R\}}.                    \tag{HSR2}
\]
Choose a fixed birth-moment exponent beta_b in (0,min(1,sigma))
from BPS3. Choose R once: each color loses at most
M_(beta_b)/R^(beta_b), so both retain a fixed positive mass when
R is sufficiently large.
The same R works on the full fixed birth strip and is fixed before
the native parameter or classical index is sent to a limit.

This restriction preserves the velocity product, the common future
law, and every original exit record. All native nonnegative path work
and candidate-field errors decrease as finite measures. The Bayes risk
also decreases under componentwise removal of colored mass, since
every nonnegative candidate loss decreases and one then takes its
infimum. If a probability normalization is desired, the retained
fiber masses are bounded below, so only a fixed constant is incurred.
There is no restart, source deletion, or future selection.

Write M_s>0 for the retained uncolored fiber mass. Every estimate
below is homogeneous in M_s, with constants independent of s.
There is no need to divide an arbitrarily small source mass out of
a later generator term.

For elapsed time t from this original birth, let mu_t be its full
actual phase law, and set
\[
 L_h(t)=e^{-t/h}+\frac1{a h}\sum_{S_k\le t}e^{-(t-S_k)/h},
 \quad \nu_h(t)=E[L_h(t)\delta_{Z_t}],
\]
\[
 \Xi_h(t)=(1-h)\mu_t+h\nu_h(t),\qquad 0<h\le1.
 \tag{HSR3}
\]
All these measures retain s if needed. The uncolored versions are
enough for the present theorem. Their masses are M_s, because
E L_h(t)=1 conditional on the original birth. The path density is
\[
 W_h(t)=1-h+hL_h(t),\qquad
 0\le W_h(t)\le1+N_t/a.                               \tag{HSR4}
\]
For fixed h the exact equations are
\[
 (\partial_t-A^{g,*})\nu_h=(B_t-\nu_h)/h,\qquad
 (\partial_t-A^{g,*})\Xi_h=B_t-\nu_h,\qquad
 B_t=(\pi_x\mu_t)\otimes\eta.                         \tag{HSR5}
\]
The genuine reset remains inside A^g. Thus the source in the mixture
equation is B_t-nu_h, not a second reset and not B_t-mu_t.

## 2. Uniform strict-sub-m moments, including the count

Choose one fixed
\[
 0<\beta<\sigma,\qquad p_0=d+\beta<m.                 \tag{HSR6}
\]
This reference-tail exponent beta is distinct from the possibly smaller
birth-moment exponent beta_b used only for HSR2. In particular p_0>1.
GSR's exact product-start likelihood gives,
fiberwise and uniformly on t<=T,
\[
 E^g|V_t|^m\le C_T M_s.                              \tag{HSR7}
\]
Indeed the endpoint g(V_t) in that likelihood cancels the polynomial
growth: sup_v |v|^m g(v)<infinity. The lower bound for the potential
and the fixed product normalizer are independent of s and x.

The birth restriction and X_t=X_0+int_0^t V_r dr now imply
\[
 E^g|X_t|^m\le C_T M_s,\qquad
 E^g|X_t+\tau V_t|^m\le C_T M_s,\quad 0\le\tau\le1.
 \tag{HSR8}
\]
For m>1 this is ordinary Holder/Jensen in the time integral.
No original stable m-moment is asserted.

The actual reset count has deterministic intensity a. Hence, on
every normalized original-birth fiber, it has all Poisson moments
uniformly on t<=T. Holder with exponents m/p_0 and m/(m-p_0), together
with HSR7--8, yields
\[
 \boxed{\quad
 \int \big(\langle x+\tau v\rangle^{p_0}
                    +\langle v\rangle^{p_0}\big)\,d\Xi_h(t)
       \le C_T M_s ,
 \quad t\le T,\quad 0<h\le1,\quad 0\le\tau\le1.
 \quad}                                               \tag{HSR9}
\]
Only HSR4 is used for the mixture. Dependence of N on the state
does not matter; no independence is invoked in Holder.
The strict inequality p_0<m is essential at this step.

The instantaneous product B_t also has the same p_0 bound: its
position law is that of mu_t and eta has finite moments of every
order below d+2 sigma. The argument just given establishes HSR9 specifically for Xi_h.
The later exact-reset renewal estimate RPM8 strengthens this: in this
same genuine product-reset setting, the PURE recent law nu_h has a
uniform endpoint m moment as well. The source B_t-nu_h in HSR5
still remains explicit; a moment bound does not remove that source.

## 3. Full natural large-mark moment

Uniformly in t,x,v,
\[
 \boxed{\quad
 \int_{|w|>1}|w|^{p_0}Q(t,x,v,w)\nu(dw)
          \le C\langle v\rangle^{p_0}.
 \quad}                                               \tag{HSR10}
\]
Here nu(dw)=|w|^(-d-sigma)dw. The factor q is bounded above,
so it suffices to estimate the natural ratio.

For |v|=R>=4, split at |w|=R/2. On 1<|w|<=R/2,
g(v+w)/g(v)<=C, and the integral is bounded by
\[
 C\int_1^{R/2}r^{p_0-\sigma-1}\,dr
 \le C\langle v\rangle^{p_0}.
\]
On |w|>R/2, use p_0-m=beta-sigma<0:
\[
 \begin{split}
 \frac1{g(v)}\int_{|w|>R/2}
       |w|^{p_0-m}g(v+w)\,dw
 &\le C R^m R^{p_0-m}\int g(y)\,dy\\
 &\le C R^{p_0}.
 \end{split}
\]
For bounded v the integral is finite because at infinity the radial
power is p_0-2m+d-1, and p_0<d+2 sigma.
This proves HSR10 with the whole physical tail retained.

GSR additionally supplies
\[
 \int_{|w|>1}Q\nu\le C,\quad
 Q^{\rm e}\le C\quad(|w|\le1),\quad
 |Q^{\rm o}|\le C|w|\quad(|w|\le1),                   \tag{HSR11}
\]
where even and odd refer to w. The odd bound uses the original
evenness of q and the bounded logarithmic derivatives of g.
Its first-difference action includes the full compensated Doob drift.

## 4. One fixed heavy spatial kernel

Let
\[
 K(y)=c_\beta\langle y\rangle^{-p_0}
\]
be normalized to integrate to one. It is independent of tau,h,L,
the native parameter, and the classical index.
For every fixed derivative order j,
\[
 |D^j K|\le C_jK,\qquad
 K(y-z)\le C K(y)\langle z\rangle^{p_0}.              \tag{HSR12}
\]
On bounded z the reverse inequality also holds with a fixed constant.

Let k_tau be exactly the TBC tempered ballistic noise density and put
\[
 J_\tau=K*k_\tau,\qquad 0<\tau\le1.                  \tag{HSR13}
\]
The Levy measure of its underlying symmetric process S is
A_0 ell(w)nu(dw), ell(w)=<w>^(-m).
It has a finite p_0 moment on the large marks because
p_0<d+2 sigma. Its bounded-jump part has every finite moment.
Since p_0>1, the finite-p_0-moment symmetric process is a martingale,
and Doob plus
W_tau=tau S_tau-int_0^tau S_r dr gives
\[
 \sup_{\tau\le1}E\langle W_\tau\rangle^{p_0}<\infty.
 \tag{HSR14}
\]
This can equivalently be proved by its small-jump/compound-Poisson
decomposition.

HSR12 and HSR14 give the upper comparison below. For the lower one,
one fixed ball carries at least half the mass of every W_tau;
apply the reverse shift inequality there. Positivity permits the
derivatives to be placed on K. Therefore
\[
 \boxed{\quad
 cK\le J_\tau\le CK,\qquad
 |D^jJ_\tau|\le C_jJ_\tau\le C_jK .
 \quad}                                               \tag{HSR15}
\]
These are fixed spatial scale bounds. There is no singular
tau^(-1-1/sigma) factor in them.

The independent-copy evolution also satisfies
\[
 \partial_\tau J_\tau
 =\frac{A_0}{2}\int
       \delta_{\tau w}^2J_\tau\,\ell(w)\nu(dw),\qquad
 |\partial_\tau J_\tau(y)|\le C K(y).                 \tag{HSR16}
\]
For |w|<=1, Taylor's theorem and HSR15 give C tau^2 |w|^2 K(y);
relative translations by at most one only change K by a fixed factor.
For |w|>1, HSR12--15 bound the absolute second difference by
C K(y)(1+|w|^{p_0}), whose ell nu integral is finite.
The same bounds justify differentiation after convolution at a
positive floor and extend the resulting estimate uniformly to zero.

## 5. The reference has a uniform homogeneous focal derivative

Fix L<=T and let t=L-tau, with 0<tau<=min(L,1).
For the same actual mixture define
\[
 P_{L,h}(\tau)=\Xi_h(L-\tau){\cal H}_\tau,\qquad
 S_{L,h}(\tau,y)=(K*P_{L,h}(\tau))(y)
   =\int J_\tau(y-x-\tau v)\,d\Xi_h(t).              \tag{HSR17}
\]
Keep s as an observed fiber throughout. From HSR9, HSR12, and HSR15,
\[
 \boxed{\quad
 c_T M_sK(y)\le S_{L,h}(\tau,y)\le C_T M_sK(y).
 \quad}                                               \tag{HSR18}
\]
For the lower bound, HSR9 supplies one fixed ball carrying at least
M_s/2 of the center Y=x+tau v, uniformly in h,t,tau. On that ball
J_tau(y-Y)>=cK(y). This explains why a high moment of the truncated
birth is enough; no lower phase density is used.

At fixed h, separate the exact derivative into its homogeneous
physical/copy part and the literal source:
\[
 \partial_\tau S_{L,h}
   ={\cal D}_{L,h}
      +K*\big[(\nu_h(t)-B_t){\cal H}_\tau\big].       \tag{HSR19}
\]
The homogeneous part is
\[
 \begin{split}
 {\cal D}_{L,h}(y)
 =\int d\Xi_h(t)\Big[
 &\partial_\tau J_\tau(y-Y)\\
 &-\operatorname{P.V.}\int Q(t,x,v,w)
       \{J_\tau(y-Y-\tau w)-J_\tau(y-Y)\}\nu(dw)
 \Big].
 \end{split}                                         \tag{HSR20}
\]
The original absolute physical time is s+t in Q; it is abbreviated
in HSR20. The transport terms cancel exactly because Y=x+tau v
and t=L-tau. The sign of the physical collision term is negative.

Here is the required pointwise generator bound:
\[
 \left|\operatorname{P.V.}\int Q
       [J_\tau(y-Y-\tau w)-J_\tau(y-Y)]\nu(dw)\right|
 \le CK(y)\big(\langle Y\rangle^{p_0}
                       +\langle v\rangle^{p_0}\big).
 \tag{HSR21}
\]
For small marks use HSR11. The even second difference costs
C tau^2 |w|^2 K(y)<Y>^(p_0); the odd first difference costs
C tau |w|^2 K(y)<Y>^(p_0). Both are integrable for sigma<2.
This retains the odd compensated drift.

For large marks, the crucial shift inequality is ADDITIVE:
\[
 J_\tau(y-Y-\tau w)
  \le CK(y)\langle Y+\tau w\rangle^{p_0}
  \le CK(y)(\langle Y\rangle^{p_0}
                            +\tau^{p_0}|w|^{p_0}).
 \tag{HSR22}
\]
Use the uniform full large-mark rate in HSR11 and HSR10.
A product bound <Y>^(p_0)<w>^(p_0) would unnecessarily demand
a mixed moment not provided by GSR; HSR22 avoids that mistake.

Combining HSR9, HSR16, and HSR18--21 proves
\[
 \boxed{\quad
 |{\cal D}_{L,h}(y)|\le C_T M_sK(y)
                     \le C_T S_{L,h}(\tau,y).
 \quad}                                               \tag{HSR23}
\]
The constant is uniform in 0<h<=1, in the positive copy floor,
in L in the fixed horizon, and in each original birth-time fiber.

These estimates also justify the density derivative and its
symmetric-PV limit: first use mark cutoffs and compact spatial tests,
then the common integrable small-mark bounds and HSR10, followed
by the finite moments HSR9. The resulting derivative is locally
L1 in tau and y, with the stated pointwise representative for its
homogeneous part. No derivative of q or a latent conditional density
is taken.

If h=h(tau), the complete formula has the additional term
\[
 h'(\tau)\,\partial_h S_{L,h}(\tau).
\]
Neither that term nor the literal source in HSR19 is included in
HSR23. They retain their exact joint reference/color counterparts
and are paid by BRP/BSC's separate source and age identities.
There is no assertion that the entire reference satisfies
|partial_tau S|<=CS in the presence of those terms.

## 6. Constant-clock payment in the exact BRP convention

Use BRP's fixed parameters 0<c<=1, 0<p<1, a>0 and gamma satisfying
BRP3. To avoid confusion with physical time, denote its c by c_ref.
Set
\[
 Q_{\rm ref}=c_{\rm ref}P+(1-c_{\rm ref})S,\quad
 r=Q_{\rm ref}/P,\quad
 \Psi_\eta=P H_\eta(u)f(r),
\]
\[
 f(r)=1+\gamma-\gamma r^{-a},\qquad
 \partial_{Q_{\rm ref}}\Psi_\eta
      =\gamma a H_\eta(u)r^{-a-1}.                   \tag{HSR24}
\]
The regularizer eta is fixed on the differentiated characteristic.
These are precisely BRP's definitions, with r=Q_ref/P.

Isolate the reference's HOMOGENEOUS contribution
\[
 {\cal E}_{\rm ref}
 =(1-c_{\rm ref})\int
       (\partial_{Q_{\rm ref}}\Psi_\eta)
                      {\cal D}_{L,h}\,dy.
\]
Then HSR23, (1-c_ref)S<=Q_ref, and r>=c_ref imply
\[
 \begin{split}
 |{\cal E}_{\rm ref}|
 &\le C\int H_\eta r^{-a-1}Q_{\rm ref}\\
 &=C\int P H_\eta r^{-a}
 \le C\int P H_\eta
 \le C\int\Psi_\eta .
 \end{split}                                         \tag{HSR25}
\]
The final inequality uses f(r)>=f(c_ref)>0, already proved by BRP3.
The constant is independent of eta, the copy floor, and h.
It is a genuine constant-clock bound for this reference-motion term.

The c_ref P component moves with the actual uncolored population and
must remain in that population's full generator ledger. The source
and h-variation of S are the fixed positive convolution K of the SAME
uncolored source/variation; hence BRP19--22 applies to their complete
joint contribution. HSR25 must not be used to count those terms twice.

## 7. Scope and next use

HSR removes an explicit reference-motion obligation for the fixed
heavy Student choice K. It does not estimate the heterogeneous
physical row, prove a density bound for P, or make a conditional
row common to the two colors. Joint concavity of BRP alone gives
no such conclusion. The live-field jump and extended-source terms
are separate; the concurrent transport-worker extension treats them.

In particular a smooth reference need not be comparable from below
to the ACTUAL uncolored density by a small ratio-independent constant:
P can concentrate while S remains smooth. Only Q_ref>=c_ref P
and the two-sided polynomial envelope for S have been used.
Any proposed absorption of the heterogeneous current must retain
its full supporting-plane defect and verify the concentrated regime.

Exact dependencies:
- GSR, natural_ground_state_constant_reset_and_native_transfer.md,
  3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, especially GSR7,10,14.
- BPS, unweighted_ballistic_projection_native_faces_and_scalar_current.md,
  d636cb0366a843dbf1820ea8e55afec6abc6eed7, especially BPS3 and the
  common fixed-ball birth restriction in its coarse-face proof.
- CWF, native_count_weighted_fold_and_uniform_mixture_fidelity.md,
  41e902b8db9f8a77f6255e2abbb16c97e4156c9e, for the same path/count
  convention and native nonnegative-work transfer. HSR9 itself uses
  only GSR moments, the Poisson count, and W_h<=1+N/a.
- BSC v2, ballistic_recent_source_cancellation_and_full_mixture_current.md,
  88882729ae4723847f06e644d59d3a4c33dbae9e, matching audit
  4bdbd5f7e7609284732428b9ffec2901aa2f424a:
  exact Xi_h equation and full ballistic source/age payment.
- TBC, tempered_ballistic_copy_scores_and_conditional_native_ledger.md,
  f23d3bc7796fb18dc49b423d1a43ad40fd456cfc:
  exact independent noise and copy derivative.
- BRP, bounded_one_sided_reference_power_potential_and_source_payment.md,
  eac97c5503aef4ae3a4c8e34e9c179c865c9896e, matching audit
  2e53881f19054c0486183929a91fc4583939f371:
  exact potential, concavity range, positive lower factor,
  and complete source/age derivative convention.

The target and its quantifiers are unchanged. This note was preserved
through the functioning GitHub connector after the local executor outage.


## Version record

Version 1, blob 06157729cb4c5b732b255386b400ba621c120b36, is preserved
at ../versions/fixed_heavy_student_reference_motion_on_natural_ballistic_mixture_v1.md.
Version 2 distinguishes the BPS3 birth-moment exponent beta_b in
(0,min(1,sigma)) from the independently chosen reference-tail exponent
beta in (0,sigma). The fixed birth-ball restriction only uses beta_b.
No estimate or mathematical conclusion changed.

Version 2, blob ac8b718cba3b10c30a065b11cb26356039796d72, is preserved
at ../versions/fixed_heavy_student_reference_motion_on_natural_ballistic_mixture_v2.md.
The present v3 corrects its overly cautious pure-recent moment sentence
using RPM, exact_reset_renewal_endpoint_moments_and_full_relative_reference_clock.md,
blob b4ec2916f74605a35d41ff1d3cc23f49b0e21719, with independent audit
1c29d000b7dab8b47cc93179ed5bb3ae35f5542b. HSR's theorem and proof
are unchanged; RPM also pays the full reference source and age motion.
