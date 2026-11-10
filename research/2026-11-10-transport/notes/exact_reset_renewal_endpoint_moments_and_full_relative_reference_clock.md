# Exact reset renewal gives endpoint moments and a full relative reference clock

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **RPM**.
Status: substantive auxiliary improvement; independent audit requested.

This sharpens the earlier Poisson-Holder moment interface on the SAME
natural GSR/BSC law. The pure recent population has an h-uniform
endpoint m=d+sigma moment because every literal reset has the genuine
product receiver. The exact renewal representation also gives a
uniform weighted derivative in h. Combined with BSC's source TV
estimate and HSR's fixed heavy kernel, these facts pay the FULL
reference derivative relatively, including its source and age terms.

No heterogeneous-current estimate is inferred.

## 1. Exact scope and preserved old statements

Use precisely the full natural GSR continuation, with
\[
 m=d+\sigma>1,\quad g(v)=c_g\langle v\rangle^{-m},\quad
 Q(t,x,v,w)=q(t,x,v,w)g(v+w)/g(v).
\]
The original q is common and increment-even in fixed structural
bounds. Its ground-state potential satisfies |L_qg/g|<=C.
The actual genuine product channel becomes a constant reset of
rate a>0 into
\[
 \eta(v)=r(v)g(v)/a,\qquad a=\int r g,\qquad
 r(v)=c_r\langle v\rangle^{-m}.
 \tag{RPM1}
\]
The initial birth is a genuine tilted product receiver as in GSR.
For BSC's source-TV application below, take the same initial receiver
eta as the reset receiver, exactly as BSC does.

Retain every original birth-time fiber s, the actual spatial birth
and immutable tag, the old exit record, and the full physical phase
continuation after that exit. All moment statements concern that
un-stopped phase. Perform HSR's one fixed common spatial birth-ball
restriction, or assume directly a uniform finite m-moment of the
initial position. Write M_s for the finite fiber mass. All estimates
below are homogeneous in M_s and uniform in s and the fixed horizon T.

HSR v2 remains a correct weaker theorem using strict-sub-m moments.
Its sentence that the pure recent law "need not have an h-uniform
p_0 moment" must not be read as a counterexample in this exact
genuine-reset setting. RPM proves that stronger bound here.
The earlier source is preserved; this improvement uses its literal
renewal/product structure, which the earlier Holder estimate did
not exploit.

## 2. Conditional product-start estimate at a TRUE reset

Let a true reset occur at time s_0 with receiving position x.
Condition on its complete prehistory. The receiving velocity is
eta, independent of that prehistory; all subsequent coefficients
still follow the actual common full continuation.
Restart only the GSR comparison formula at this actual birth,
with original receiver r and normalizer a. Then, for u<=T,
\[
 E^g_{\eta,s_0,x}\langle V_u\rangle^m
 \le \frac{e^{CT}}a\sup_v\langle v\rangle^m g(v)
 \le C_T .
 \tag{RPM2}
\]
This is the exact endpoint-g cancellation, not a bound on a
new product process that ignores the actual future.

Since X_u=x+int_0^u V_r dr and m>1, Jensen gives
\[
 E^g_{\eta,s_0,x}
   [\langle X_u\rangle^m+\langle V_u\rangle^m]
       \le C_T\langle x\rangle^m .                  \tag{RPM3}
\]
These estimates are uniform in s_0,x and in the retained original
history. They apply to the actual full descendant law after that
reset. They do not condition on a future event or erase future jumps.

The initial genuine tilted product birth satisfies the same estimate
with its fixed original normalizer a_0. In particular the ordinary
law mu_t obeys
\[
 \sup_{t\le T}\int(\langle x\rangle^m+\langle v\rangle^m)\,d\mu_t
      \le C_T M_s .                                \tag{RPM4}
\]

## 3. The pure recent population has a UNIFORM endpoint moment

Let
\[
 B_s=(\pi_x\mu_s)\otimes\eta,\qquad
 C_{t,u}=B_{t-u}Q^g_{t-u,t},\quad 0\le u\le t.
 \tag{RPM5}
\]
Here Q^g is the same actual full continuation and C_(t,u) is the
literal full descendant law of a product reset at time t-u.
By RPM3--4,
\[
 \sup_{0\le u\le t\le T}
   \int(\langle x\rangle^m+\langle v\rangle^m)\,dC_{t,u}
      \le C_T M_s .                                \tag{RPM6}
\]

The exact seeded reset law has the renewal representation
\[
 \nu_h(t)=e^{-t/h}\mu_t+
        \int_0^t h^{-1}e^{-u/h}C_{t,u}\,du .
 \tag{RPM7}
\]
Its coefficients are nonnegative and sum to one. Therefore
\[
 \boxed{\quad
 \sup_{\substack{t\le T\\0<h\le1}}
  \int(\langle x\rangle^m+\langle v\rangle^m)\,d\nu_h(t)
      \le C_T M_s .
 \quad}                                             \tag{RPM8}
\]
The same endpoint m bound holds for
Xi_h=(1-h)mu+h nu_h. Thus there is no h-loss at this moment
on the exact genuine-reset population.

This use of RPM7 retains the actual receiving x and all future
state dependence. Replacing C_(t,u) by a free-flight law would
be incorrect and is not needed.

### Independent path-weight verification

The same conclusion has a direct count proof, which also checks
the law interface. On the original law the marked product count
has intensity g(V_t)<=||g||_infinity. On the transformed law its
same path count has constant intensity a. The whole product-start
likelihood is g(V_t)e^(-int V_pot)/a_0.

For
\[
 L_h(t)=e^{-t/h}+(ah)^{-1}
                 \sum_{S_k\le t}e^{-(t-S_k)/h},
\]
original compensation gives E_original L_h(t)<=C uniformly in h.
Keeping the endpoint g before taking expectation gives
\[
 E^g[L_h(t)\langle V_t\rangle^m]\le C M_s .
 \tag{RPM9}
\]
Under the actual constant reset intensity, for r<=t,
\[
 E^g[L_h(t)\mid{\cal F}_r]
   =e^{-(t-r)/h}L_h(r)+1-e^{-(t-r)/h}.               \tag{RPM10}
\]
Multiplying by <V_r>^m and using RPM9 and the ordinary endpoint
bound proves the corresponding uniform expectation for
L_h(t)<V_r>^m. Jensen in the position integral and
E[L_h(t)|F_0]=1 then prove the position part of RPM8.
Neither count/state independence nor a new receiving prior is used.

More generally, for every fixed k>=1,
\[
 E^g[(1+N_t)^k\langle V_t\rangle^m]\le C_{k,T}M_s.
 \tag{RPM11}
\]
Indeed endpoint-g cancellation leaves the kth count moment under
the original law, whose bounded intensity gives a Poisson exponential
moment bound. Conditional future-count moments under the actual
constant intensity satisfy
E[(1+N_t)^k|F_r]<=C(1+N_r)^k.
Using RPM11 at r in the position integral gives
\[
 E^g[(1+N_t)^k\langle X_t\rangle^m]\le C_{k,T}M_s.
 \tag{RPM12}
\]
The original and transformed counts are not assigned the same
intensity; the proof explicitly uses the correct one on each law.

## 4. The source-age derivative has a uniform weighted variation

From RPM7,
\[
 \Xi_h(t)
 =[1-h+h e^{-t/h}]\mu_t
       +\int_0^t e^{-u/h}C_{t,u}\,du .
 \tag{RPM13}
\]
The descendant C_(t,u) is independent of h: h is only the
auxiliary age-weight parameter. Differentiate this exact finite
measure identity at fixed physical t:
\[
 \partial_h\Xi_h(t)
 =-a_h(t)\mu_t
       +\int_0^t\frac{u}{h^2}e^{-u/h}C_{t,u}\,du,
 \quad
 a_h(t)=1-(1+t/h)e^{-t/h}\in[0,1].
 \tag{RPM14}
\]
The positive coefficient measure has total mass a_h(t), exactly
matching the magnitude of the negative coefficient. By RPM4,6,
\[
 \boxed{\quad
 \int(\langle x\rangle^m+\langle v\rangle^m)
                  |\,\partial_h\Xi_h(t)\,|(dx,dv)
       \le C_T M_s,\qquad 0<h\le1 .
 \quad}                                             \tag{RPM15}
\]
In particular its ordinary TV is at most 2M_s, recovering the
previous count formula while strengthening it to endpoint moments.

The same identity holds on the full extended record. Its phase
marginal suffices for RPM15. True postreset values of the stopped
field remain part of that record; no field derivative is asserted
or needed here.

## 5. Output moments and a weighted version of BSC's source estimate

Use the same TBC observation H_tau, 0<tau<=1. Its noise W_tau
has a uniform m-moment: the tempered underlying Levy measure
has finite large-mark m-moment since m<d+2sigma, and its small-jump
component has all finite moments on a fixed horizon.
Together with RPM4,6,8 and |x+tau v|^m<=C(|x|^m+|v|^m), this yields
uniform m-moments for all relevant uncolored output populations.

Let
\[
 D=\nu_h(t){\cal H}_\tau,\quad B=B_t{\cal H}_\tau,\quad
 \zeta=D-B,\quad 0<h\le\tau\le1 .
\]
BSC17 on this exact product-started law gives
\[
 \|\zeta\|_{\rm TV}\le C M_s h/\tau .                 \tag{RPM16}
\]
Choose the independent reference exponent
\[
 0<\beta<\sigma,\quad p_0=d+\beta<m,\quad
 \chi=1-p_0/m=(\sigma-\beta)/(d+\sigma)>0 .
 \tag{RPM17}
\]
Since |zeta|<=D+B and both have m-moment <=C M_s,
Holder on the finite measure |zeta| gives
\[
 \boxed{\quad
 \int\langle y\rangle^{p_0}|\,\zeta\,|(dy)
       \le C M_s(h/\tau)^\chi .
 \quad}                                             \tag{RPM18}
\]
The exponent loss is explicit. This is a weighted variation estimate
for the SAME literal source/death outputs; it is not a new source
or an independent approximation.

## 6. Full relative motion of the fixed heavy reference

Take exactly HSR's fixed probability kernel
K(y)=c_beta<y>^(-p_0). Put
\[
 P=\Xi_h(L-\tau){\cal H}_\tau,\qquad S=K*P .
\]
HSR v2 proves S(y) comparable to M_s K(y), uniformly in h,tau,L.
The polynomial shift inequality
K(y-z)<=C K(y)<z>^(p_0) and RPM18 give
\[
 |K*\zeta(y)|
      \le C(h/\tau)^\chi S(y).                      \tag{RPM19}
\]
This pays the literal reference source RELATIVELY, rather than
only by an unweighted TV pairing.

Likewise, observation of RPM15 preserves a uniform weighted output
moment. Therefore
\[
 |\,\partial_h S(y)\,|
   =|K*[(\partial_h\Xi_h){\cal H}_\tau](y)|
      \le C S(y).                                  \tag{RPM20}
\]
The output copy has no h dependence. These estimates are fiberwise
in the original birth coordinate, with homogeneous mass constants.

Along t=L-tau and any differentiable 0<h(tau)<=tau, the COMPLETE
reference derivative is the exact sum
\[
 \partial_\tau S
   =D_{\rm hom}S
        +K*[(\nu_h-B_t){\cal H}_\tau]
        +h'(\tau)\partial_h S .
\]
HSR controls the first term by CS; RPM19--20 control the other two.
Thus
\[
 \boxed{\quad
 |\partial_\tau S(y)|
 \le C\,[1+(h/\tau)^\chi+|h'(\tau)|]\,S(y).
 \quad}                                             \tag{RPM21}
\]
All actual homogeneous motion, literal source, and explicit age
variation are now included exactly once.

For BSC's schedule h(tau)=epsilon_* tau^M, M>=1 and
0<epsilon_*<=1, this is a uniformly integrable relative clock.
In fact the coefficient is bounded on 0<tau<=1 by
C(1+epsilon_*^chi+M epsilon_*).
There is no fine-floor divergence.

Consequently any differentiable potential whose reference derivative
obeys |S partial_S Phi|<=C Phi can pair the ENTIRE reference motion
with a constant/integrable clock on this same law. This observation
does not control that potential's color derivatives, physical sender
term, source color pairing, or live-field jump cross; each remains
a separate obligation.

## 7. Relation to earlier estimates and exact remaining use

The previous Poisson-Holder bound on pure recent p-moments is a valid
but weaker estimate when only an ordinary moment and count moment
are used separately. RPM's gain comes from retaining the exact
product receiver and endpoint-g factor BEFORE discarding correlation.
The source and future law are unchanged.

HSR v1 and v2 are preserved as prior statements. A navigation summary
should now cite RPM8 for the actual h-uniform pure recent endpoint
moment and RPM21 for the full relative reference clock, rather than
treating a possible h-loss as an obstruction in this exact setting.

This is useful for source/reference estimates and for tests of
density-sensitive potentials. It gives no estimate of the original
even-row covariance, no domination of P by its smooth reference,
and no actual-to-free endpoint comparison for a Borel decoder.
The authoritative target remains unresolved.

Exact sources:
- GSR, natural_ground_state_constant_reset_and_native_transfer.md,
  3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4,
  especially its full product-start and fixed-state likelihoods.
- SRC, seeded_constant_reset_physical_refit_and_source_cancellation.md,
  0902b10295b966c4f4f785e91f00b5370c97144e:
  exact seeded age population and its renewal interpretation.
- BSC v2, ballistic_recent_source_cancellation_and_full_mixture_current.md,
  88882729ae4723847f06e644d59d3a4c33dbae9e, and audit
  4bdbd5f7e7609284732428b9ffec2901aa2f424a:
  exact mixture source and all-mark source-output TV bound.
- HSR v2, fixed_heavy_student_reference_motion_on_natural_ballistic_mixture.md,
  ac8b718cba3b10c30a065b11cb26356039796d72, and audit
  0e8c4ff1f62b1d3d01ced4dbc63e29ea9f3fc51e:
  fixed heavy reference, birth restriction, and homogeneous clock.
- TBC, tempered_ballistic_copy_scores_and_conditional_native_ledger.md,
  f23d3bc7796fb18dc49b423d1a43ad40fd456cfc:
  the exact tempered independent noise.

Written through the functioning GitHub connector after the local
executor outage. No local numerical computation is claimed.
