# A subcritical logarithmic inverse-age clock would close the native comparison

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **CGO**.
Status: conditional closing-interface optimization; independent audit
requested. The requisite heterogeneous-current estimate is NOT proved.

CGD's common-defect absorption makes the live-field payment independent
of the fine copy floor. Optimizing that floor with the color regularizer
permits a specified divergent clock. A uniformly bounded total current
clock is therefore stronger than necessary for this native route.

## 1. Exact inherited native inequality

Use the actual natural GSR fixed-age ordinary/recent mixture, the same
stopped field, true exits, full TBC copy, common birth restriction and
fixed smooth reference as in BRCI/CGD. Fix h_0 in (0,1], the BRP
parameters p in (0,1), a>0, gamma in its strict concavity range, and
the reference cone constant c>0.

For each focal horizon L in [L_0,2L_0], physical age is t=L-tau.
The regularizer eta is held CONSTANT along this characteristic.
Write

\[
 E_{\alpha,L}(\tau)
 =\int \Psi_\eta(P_0,P_1,Q),\qquad
 {\cal H}_{1/2,\alpha,L}
       ={\cal Z}_{\alpha,L}
                  -\tfrac12{\cal D}_{{\rm common},\alpha,L}.
 \tag{CGO1}
\]

Every sender density and receiving gradient in this expression is
the same actual one defined in BRCI13. CGD has already spent at most
one half of the common defect on the actual live-field jump cross.

After the prescribed fixed-alpha classical/true-exit passage,
CGD11--12 give the integrated upper comparison

\[
 dE_{\alpha,L}
 \le[{\cal H}_{1/2,\alpha,L}+C_{h_0}E_{\alpha,L}]\,d\tau
                                      +dR_{\alpha,L},
 \tag{CGO2}
\]

where R is a nonnegative finite error measure and

\[
 \int_{L_0}^{2L_0}R_{\alpha,L}([\tau_f,L])\,dL
 \le C\{\alpha\eta^{p-2}
       +\sqrt\alpha\,\eta^{p-1}
       +\alpha\Phi_\sigma(\alpha)\eta^{p-1}\}.
 \tag{CGO3}
\]

The complete fixed-age source is paid by positivity, including its
induced reference coordinate; its clock is 1/h_0. There is no
h' term. The bounded homogeneous/reference clock is included in
C_(h_0), and no heterogeneous-current term is hidden in R.

The NMS factor Phi_sigma is at most logarithmic:
1 for sigma<1, 1+loglog(e/alpha) at sigma=1 up to harmless equivalent
arguments, and log(e/alpha)^(1-1/sigma) for sigma>1. In particular
alpha^epsilon Phi_sigma(alpha)->0 for every fixed epsilon>0.

The BRP upper bound and fixed cohort mass imply a uniform coarse
upper bound

\[
 0\le E_{\alpha,L}(L)\le C_E.
 \tag{CGO4}
\]

Its genuine product-birth coarse face gives, for small alpha,

\[
 \int_{L_0}^{2L_0}E_{\alpha,L}(L)\,dL\ge c_E>0 .
 \tag{CGO5}
\]

Only this integrated lower bound will be needed.

## 2. Match the fine face and the native error

Choose

\[
 \boxed{\qquad
 \eta=\sqrt\alpha,\qquad
 \tau_f=\exp(-c_f/\sqrt\alpha),\qquad c_f>0\text{ fixed}.
 \qquad}
 \tag{CGO6}
\]

For small alpha this is inside the required positive copy interval.
CBF's exact range is alpha log(1/tau_f)<=1+sigma for the ballistic
displacement exponent one. Here the left side is c_f sqrt(alpha),
so the range holds eventually for every fixed c_f.

The same-law immutable fine Brier risk is therefore O(sqrt alpha).
Its own-field replacement changes the averaged risk by O(alpha).
BRP's power comparison and Jensen then give

\[
 \int_{L_0}^{2L_0}E_{\alpha,L}(\tau_f)\,dL
 \le C\{(\sqrt\alpha+\alpha)^p+\eta^p\}
 \le C\alpha^{p/2}.
 \tag{CGO7}
\]

For CGO3, the first two terms are EXACTLY of this same order:

\[
 \alpha\eta^{p-2}=\alpha^{p/2},\qquad
 \sqrt\alpha\,\eta^{p-1}=\alpha^{p/2}.
\]

The remaining BV term is
alpha^((p+1)/2)Phi_sigma(alpha)=o(alpha^(p/2)). Consequently

\[
 \boxed{\quad
 \int_{L_0}^{2L_0}
 [E_{\alpha,L}(\tau_f)+R_{\alpha,L}([\tau_f,L])]\,dL
                                      \le C\alpha^{p/2}.
 \quad}
 \tag{CGO8}
\]

This uses a less fine floor than CGD13's exp(-c/alpha), without
weakening its leading O(alpha^(p/2)) native face/error scale.
That saved logarithmic interval is the gain used next.

## 3. A precise divergent-clock sufficient condition

Fix a number 0<=kappa<p. Let tau_*>=max(1,2L_0) be fixed and set

\[
 \ell(\tau)=\log(e\tau_*/\tau)\ge1
                 \quad\hbox{for }0<\tau\le2L_0.
\]

Suppose the STILL UNRESOLVED residual current on these actual laws
obeys the upper measure inequality

\[
 {\cal H}_{1/2,\alpha,L}(\tau)\,d\tau
 \le\left[A_{\alpha,L}(\tau)
       +\frac{\kappa}{\tau\ell(\tau)}\right]
                   E_{\alpha,L}(\tau)\,d\tau
                              +de_{\alpha,L}(\tau),
 \tag{CGO9}
\]

where A>=0 and e is a nonnegative finite measure. Assume first

\[
 \sup_{\alpha,L}\int_{\tau_f}^{L}A_{\alpha,L}(\tau)\,d\tau
                  \le C_A,\qquad
 \int_{L_0}^{2L_0}e_{\alpha,L}([\tau_f,L])\,dL
                          =o(\alpha^{\kappa/2}).
 \tag{CGO10}
\]

All bounds concern the COMPLETE chosen native limit, with
eta=sqrt alpha and the same potential exponent p. They cannot
be inferred from a frozen prior or from a different conditional law.

The singular clock has the exact integral

\[
 \int_{\tau_f}^{L}\frac{d\tau}{\tau\ell(\tau)}
     =\log\ell(\tau_f)-\log\ell(L)
     =\tfrac12\log(1/\alpha)+O(1),
 \tag{CGO11}
\]

uniformly over L in the fixed strip. Thus CGO2,9 and the measure
form of Gronwall give

\[
 \begin{split}
 E_{\alpha,L}(L)
 \le C\alpha^{-\kappa/2}
 \{E_{\alpha,L}(\tau_f)
   +R_{\alpha,L}([\tau_f,L])
   +e_{\alpha,L}([\tau_f,L])\}.
 \end{split}
 \tag{CGO12}
\]

No positive error is multiplied by a smaller unproved local factor:
the full worst-case amplification is retained.

Integrating L and using CGO8 gives the explicit bound

\[
 \boxed{\quad
 \int_{L_0}^{2L_0}E_{\alpha,L}(L)\,dL
 \le C\alpha^{(p-\kappa)/2}
    +C\alpha^{-\kappa/2}
       \int_{L_0}^{2L_0}e_{\alpha,L}([\tau_f,L])\,dL
 \longrightarrow0 .
 \quad}
 \tag{CGO13}
\]

This contradicts CGO5. Therefore CGO9--10, if proved for the
native contradiction families, would close this route to the
unchanged target.

In particular a coefficient kappa<1 would suffice whenever
the same current estimate is available for a fixed potential
exponent p in (kappa,1). The exponent p and the BRP concavity
parameters are fixed before alpha decreases. An estimate proved
only for a different p is not transferred automatically.
No p(alpha)->1 limit or uniformity of its constants is asserted.


A sharper location-sensitive sufficient condition for the extra error
is available from the SAME Gronwall formula. The amplification of an
error born at an intermediate tau is at most C ell(tau)^kappa, rather
than its worst value at tau_f. Thus one may replace the second part of
CGO10 by

\[
 \int_{L_0}^{2L_0}\int_{[\tau_f,L]}
       \ell(\tau)^\kappa\,de_{\alpha,L}(\tau)\,dL\longrightarrow0.
 \tag{CGO13a}
\]

Indeed the coarse upper bound is then
C alpha^((p-kappa)/2) plus a fixed multiple of the expression in
CGO13a. The original unweighted o(alpha^(kappa/2)) condition implies
CGO13a because ell(tau)<=ell(tau_f)<=C alpha^(-1/2).
Errors supported away from the fine endpoint need only have
vanishing unweighted mass. No such localization is presumed for
CGD's native R; its full worst-case amplification remains in CGO13.

## 4. The nonsingular remainder clock only needs tightness in L

The supremum over L in CGO10 can be weakened. Put

\[
 a_{\alpha,L}=\int_{\tau_f}^{L}A_{\alpha,L}(\tau)\,d\tau .
\]

It is enough that these nonnegative total clocks are uniformly
tight with respect to Lebesgue measure on the focal horizon strip:

\[
 \lim_{K\to\infty}
   \sup_\alpha\left|
     \{L\in[L_0,2L_0]:a_{\alpha,L}>K\}
             \right|=0.
 \tag{CGO14}
\]

For example, a uniform bound on int a_(alpha,L) dL implies
CGO14 by Markov's inequality. An unweighted average of the
EXPONENTIAL clocks is not required.

To prove the implication, let G_(alpha,K) be the set where
a_(alpha,L)<=K. On that set, CGO12 holds with the constant
C exp(K). Its integrated right side tends to zero for every
fixed K by CGO8 and the error condition in CGO10 (or CGO13a).
On the complementary set use the coarse upper bound CGO4. Write
mathfrak e_alpha for the weighted extra-error integral in CGO13a;
it tends to zero under either stated extra-error condition. Then

\[
 \begin{split}
 \int_{L_0}^{2L_0}E_{\alpha,L}(L)\,dL
 \le C e^K\left[
        \alpha^{(p-\kappa)/2}
       +{\mathfrak e}_\alpha
                         \right]
       +C_E|\{L:a_{\alpha,L}>K\}|.
 \end{split}
 \tag{CGO15}
\]

First let alpha tend to zero at fixed K, then let K tend to
infinity. CGO14 makes the right side tend to zero, again
contradicting CGO5.

Equivalently, one can choose a single fixed K large enough that
the bad horizon set cannot carry half of the positive coarse face.
This uses its uniform upper bound, not a hidden pointwise lower
coarse bound or a reweighting of the physical prior. The selected
set is used only after the same-law inequalities have been
established for each L.

## 5. Optimality within the available power schedules

For a general choice

\[
 \tau_f=\exp(-c_f\alpha^{-r}),\qquad
 \eta=\alpha^k,\qquad 0<r\le1,\quad k>0,
 \tag{CGO16}
\]

CBF remains valid (at r=1 require c_f<1+sigma).
The fine and native powers available from the SAME estimates are

\[
 \gamma(r,k;p)=\min\left\{
      rp,\ kp,\ 1-k(2-p),\
                   \tfrac12-k(1-p)\right\}.
 \tag{CGO17}
\]

The BV term has exponent 1-k(1-p), one half larger than the
last listed term, with only the fixed NMS logarithmic factor.
The own-field O(alpha) fine correction is no worse than the
displayed rp term because r<=1.

The logarithmic inverse-age clock amplifies by alpha^(-kappa r).
The best exponent available from these bounds is therefore

\[
 \sup_{0<r\le1,\ k>0}
       [\gamma(r,k;p)-\kappa r]
                         =\frac{p-\kappa}{2}
                    \quad\hbox{when }0\le\kappa<p.
 \tag{CGO18}
\]

Here is the elementary optimization. The increasing function kp
and the decreasing functions 1-k(2-p) and 1/2-k(1-p) meet
simultaneously at k=1/2, with value p/2. For k<=1/2 the last
decreasing function is the smaller one; for k>=1/2 the other is
smaller. Hence the maximum of their three-way minimum is p/2,
and it is attained at k=1/2. Thus the best gamma at fixed r is
min(rp,p/2). For kappa<p, subtracting kappa r increases up to
r=1/2 and decreases thereafter (or is flat thereafter when
kappa=0), giving CGO18.

In particular gamma(r,k;p)<=rp. If kappa>=p, these estimates
alone yield no positive power after amplification. This is an
optimization obstruction for this displayed interface, not a
counterexample to an endpoint current theorem or to another
choice of potential. The coefficient-one boundary is not
resolved by this note.

## 6. Native order and exact open task

Choose p, the strict BRP parameters, h_0 and the fixed birth/reference
restriction first. For each alpha choose eta and the positive floor
in CGO6, holding them constant on each differentiated characteristic.
Remove the original inner cutoff, classical approximation and
true-exit errors in their established order at that fixed alpha.
Only then take alpha to zero, and finally the auxiliary horizon
clock threshold K to infinity if Section 4 is used.

Large fixed-alpha copy derivatives do not change this order.
No quantitative j(alpha) rate is assumed; the original errors
are removed before the factor alpha^(-kappa/2) is sent to infinity.

The new precise sufficient estimate is CGO9 for the ACTUAL residual
Z minus one half of the common concavity defect, with kappa<p,
a tight remaining horizon clock, and the amplified error condition, or its sharper weighted form CGO13a.
This is weaker than requiring a uniformly bounded whole clock.
It is still wholly unproved for the unrestricted native families.
No source, copied-reference, or live-field term is being relabeled
as a bound for the original heterogeneous even-row covariance.

## Sources and provenance

- CGD, regularized_color_gradient_defect_and_floor_independent_live_payment.md,
  339b9379c796492031a1436546be9062e866fc4d, matching independent audit
  185752ba1ffbb634798906207515c049f4d294a7: full defect absorption,
  fixed-age source, and floor-independent native error.
- BRCI, bounded_reference_exact_current_and_native_closing_interface.md,
  f2cdcb0798bb547a06b8761f67ddaaaa61b6386a, matching independent audit
  55493b9f4c43dde9735a3b2ef4f8070ebe8767f8: exact residual, reference
  motion, and the earlier bounded-clock sufficient criterion.
- CBF, Correlated ballistic observations have a quantitative logarithmic
  fine face, 938529b7a5bb5f0cd8a5a514b8c591de0e652fa2: the exact range
  alpha log(1/tau)<=1+sigma and the averaged 1/log fine Brier face.
- BRP, bounded_one_sided_reference_power_potential_and_source_payment.md,
  eac97c5503aef4ae3a4c8e34e9c179c865c9896e, matching audit
  2e53881f19054c0486183929a91fc4583939f371: concavity, power faces,
  fixed parameter range and uniform upper bound.

The optimized half-power schedule was proposed by /root.
The complete native reconstruction, exponent optimality and
horizon-clock tightness extension were checked here.
Written through the functioning GitHub connector during the
local executor outage. No local numerical execution is claimed.
