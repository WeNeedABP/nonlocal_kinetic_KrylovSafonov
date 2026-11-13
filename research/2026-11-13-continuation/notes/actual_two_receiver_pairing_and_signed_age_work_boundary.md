# Actual two-receiver pairing and the signed age-work boundary

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **TWR**, version 2.
Status: exact native-profile identities and an executable remaining trace
obligation. Independent audit requested. No additional age factor is proved.

Inputs:
- GSM v2 56bc611c05c4d75045a0b37a1f0ff2e354fced1a;
- CPB 9c264371414cff9e6206dfe9c9abb6c36147c00d;
- CWF 41e902b8db9f8a77f6255e2abbb16c97e4156c9e;
- SAC v1 8cb7aba2f85ab5f2476d59afb802e22eeabde1df;
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4;
- LCP v2 648b60757b8a97b5c3246fbb844c3058e4225924;
- LFT v1 5f5cc9d684c412384c09b203d8d293236b22860b.

## 1. The two receivers are literal and different

Fix a native classical W_j and write f=clip_[0,1] W_j.
Keep its actual original even row q_s, its Student-natural Q_S law,
the genuine first-source cohort, the immutable bit I, and all true
box/gray exits. Let \(\zeta\) denote the already prescribed combined stopping
time, with its actual receiving jump. The physical process continues
globally afterward. Work below is stopped; observation errors retain
the continued path.

There are two actual marked channels:
1. the fixed additive upper channel of LCP, whose natural first half
   has rate kappa and receiver V->V+w, w~Gamma_(ell_+);
2. the old product channel whose ORIGINAL even completion has density
\[
 C(v,w)=g_S(v)\{r(v+w)+r(v-w)\},
 \qquad g_S=\epsilon_0 r .
\]
Its product half has receiver density g_S(v)r(y)dy.
The complete companion half remains in the physical row.

The established spatial decoder has the form
theta(t,x)=int eta_0(y)f(t,x,y)dy, with eta_0<=C r.
This includes the fixed Student averages used in CWF/SAC; its sharp
modulus is always that of the SAME W_j. Define
G_I(t,x,v)=|f(t,x,v)-I|.

By nonnegativity of this binary error, the product-half receiving
error is bounded by that of the full even completion. Binary affinity
and symmetric pairing give EXACTLY
\[
 \begin{split}
 g_S(v)\int r(y)G_I(t,x,y)dy
 &\le\int C(v,w)G_I(t,x,v+w)\,dw\\
 &=2g_S(v)G_I(t,x,v)+(1-2I)L_C f(t,x,v).
 \end{split}                                           \tag{TWR1}
\]
The finite channel has no PV ambiguity. Its original relative density
is bounded by a structural multiple of the stable row, so
\[
 \boxed{\quad
 |\theta(t,x)-I|
 \le C G_I(t,x,v)+C\,{A_f(t,x,v)\over g_S(v)} .
 \quad}                                                \tag{TWR2}
\]
Here A_f=int |delta_w^2 f| nu(dw), with ALL marks. At clipping cusps
the right side may be infinite pointwise; the native occupation
estimate supplies its finite a.e. meaning. No independent receiving
curvature is evaluated in TWR2.

Thus the intermediate-age theta error in LFT is a SECOND old product
receiving value at deterministic elapsed age a after a FIRST actual
additive birth. It is not an ordinary one-source value estimate.

## 2. What the original counted work pays on the natural law

On the continued natural path, let N_t^add count the actual additive
first-half events. The same marking on the original law is a half
of SAC's even completion, so N^add<=N^ev. Its original intensity
is bounded by C kappa, and all native original counted estimates
apply to that dominating even count.

Retain the endpoint g_S factor in the product-start change of law:
for a nonnegative stopped work density A,
\[
 E^S\int {N_t^{add}\over\kappa}
              {A(t,Z_t)\over g_S(V_t)}1_{\{t<\zeta\}}dt
 \le C E^{orig}\int {N_t^{ev}\over\kappa}
                           A(t,Z_t)1_{\{t<\zeta\}}dt .
 \tag{TWR3}
\]
The bounded old potential is the only comparison constant; the
endpoint g_S cancels exactly. This is not a drift identity under a
changed law.

For
\[
 {\cal A}_j=A_f+A_{W_j}+|T W_j|,\qquad
 k_j(t,Z_t)={\cal A}_j(t,Z_t)g_S(V_t)^{-1}1_{\{t<\zeta\}},
\]
SAC/CWF give
\[
 E^S\int {N_t^{add}\over\kappa} k_j(t,Z_t)dt\le C d_j .
 \tag{TWR4}
\]
The clipping compensators underlying A_f are those of the original
law and are included through CWF; A_f is not silently replaced by
A_W. The transport derivative is the actual classical T W_j, on
the same pre-exit occupation.

Let B_s^hist be the actual additive Palm receiver, retaining its past
exit flag, I and original birth coordinate, and continuing the full
physical path. This merely keeps the correct history in formulas;
none of those added bookkeeping variables is revealed to the
observation. Its phase marginal is LCP's B_s. Campbell gives
\[
 K_s(a)=E_{B_s^{hist}}^S k_j(s+a,Z_{s+a}),\qquad
 \int_0^{H}\int_0^{H-s}K_s(a)\,da\,ds\le C d_j .
 \tag{TWR5}
\]
No free flight or restarted pre-exit process has replaced the actual
descendant in this formula.

## 3. An exact positive future-work potential and its signed age boundary

For a.e. actual birth s define
\[
 P_s(a)=E_{B_s^{hist}}^S\int_{s+a}^{H}k_j(t,Z_t)dt,
 \qquad 0\le a\le H-s .
\]
It is nonnegative, absolutely continuous and nonincreasing, with
\[
 -P_s'(a)=K_s(a)\quad\hbox{a.e.},\qquad
 \int P_s(0)\,ds\le C d_j.                              \tag{TWR6}
\]
This is a future potential of the actual W_j curvature AND transport
work. It is not a new pointwise PDE for a projected field.

For ANY positive C1 decreasing age weight w_tau(a), integration by
parts gives the exact identity
\[
 \boxed{\quad
 \int_{a_1}^{a_2} w_\tau(a)K_s(a)\,da
 =w_\tau(a_1)P_s(a_1)-w_\tau(a_2)P_s(a_2)
       +\int_{a_1}^{a_2}w_\tau'(a)P_s(a)\,da .
 \quad}                                                \tag{TWR7}
\]
The last two terms are favorable. The positive LOWER-AGE source
potential is retained. For the full interval it is w_tau(0)P_s(0).
For LFT's intermediate band it is
f(tau+tau^eta)P_s(tau^eta), not zero.

With w_tau(a)=f(a+tau)=sigma/[(a+tau)Z(a+tau)],
\[
 -{w_\tau'(a)\over w_\tau(a)}
 ={1-Z(a+\tau)^{-1}\over a+\tau}.                       \tag{TWR8}
\]
Thus a combination C w_tau P_s+C' w_tau' P_s is indeed favorable
on a sufficiently small fixed age interval, if it occurs with
these exact coefficients in a COMPLETE signed ledger. This local
algebra does not eliminate the positive source boundary in TWR7.
No such combined source/current identity is asserted here.

## 4. The raw folded height gives the same boundary, with overshoots

There is also a direct SAME-W folded identity. Before \(\zeta\), GSM gives
the original drift
\[
 (T+L_{q_s})H_W=a_j-k_H,\quad
 H_W=\min(W_j,1-W_j),\quad k_H\ge c A_{W_j},
\]
where a_j=h_j+O(alpha^2) is the prescribed nonnegative forcing.
The gray stop keeps the sender off the fold cusp; all receivers,
including the actual exit, remain in L_(q_s)H_W.

Let V_S=g_S^(-1)L_(q_s)g_S be the bounded Student potential.
The exact ground identity is
\[
 (T+L_{Q_S})(H_W/g_S)
   ={a_j-k_H\over g_S}-V_S\,{H_W\over g_S}.
 \tag{TWR9}
\]
In particular the potential term is NOT omitted. For this stopped-work identity restrict the Palm measure to its
ALIVE part {s<zeta}; post-exit births have zero stopped work and are
handled in the separate exit estimate below. This does not restrict
the physical population or its observation. Starting at such an actual
birth, stop both factors at the true zeta and put
R_a=exp(int_s^((s+a)cap zeta) V_S dt).
After localization, the natural expected height on that alive part,
h_s(a)=E_(B_s^hist; s<zeta)^S[R_a H_W/g_S at (s+a)cap zeta],
obeys
\[
 h_s'(a)=E_{B_s^{hist}}^S
    [1_{\{s+a<\zeta\}}R_a(a_j-k_H)/g_S].
\]
Existing true-overshoot and count moment estimates justify the same
localization/removal as CPB/CWF; equivalently the endpoint-g factors
reduce the integrable terms to those original stopped formulas.

Consequently
\[
 \begin{split}
 &\int_{a_1}^{a_2}w_\tau(a)
    E^S_{B_s^{hist}}[1_{\{s+a<\zeta\}}R_a k_H/g_S]\,da\\
 &=w_\tau(a_1)h_s(a_1)-w_\tau(a_2)h_s(a_2)
       +\int_{a_1}^{a_2}w_\tau'(a)h_s(a)\,da\\
 &\qquad+\int_{a_1}^{a_2}w_\tau(a)
    E^S_{B_s^{hist}}[1_{\{s+a<\zeta\}}R_a a_j/g_S]\,da .
 \end{split}                                           \tag{TWR10}
\]
All displayed boundary and forcing terms are part of this identity.
Unlike P_s, raw h_s need not be nonnegative because the actual
overshoot is retained. Therefore w_tau' h_s has an additional
positive contribution from its negative part; it cannot simply
be discarded as favorable. TWR6--7 avoid that sign ambiguity
by using a genuinely nonnegative future-work potential.

TWR10 directly concerns raw A_W. Clipped A_f still requires the
positive Tanaka-compensator corrections of CWF, already retained
in TWR4--6. This distinction prevents a false clipped-fold drift.

## 5. The exact remaining native fine estimate

Before the true exit, TWR2 gives, for a suitable structural b'>0,
\[
 1_{\{|\theta-I|>b\alpha z\}}
 \le1_{\{G_I>b'\alpha z\}}
       +{C\over\alpha z}\,k_j .                         \tag{TWR11}
\]
This is an inequality on the actual current descendant. Inserting
it in LFT5 produces an explicit SAME-W phase-tail term and the
work trace
\[
 {C\over\alpha}\int_{z_-}^{M}{dz\over z\log z}
   \int ds\int_{\tau^\eta}^{a_0}f(a+\tau)K_s(a)\,da ,
 \tag{TWR12}
\]
with the genuine horizon indicators retained or enlarged
nonnegatively. Formula TWR7 is the signed identity for its age
integral. Its positive lower-age boundary is still unestimated
at the needed strength.

The continued-path exit contribution is separate. SAC's final
normalized count bound for the true gray/box exit and conditional
expectation of its one future indicator give a literal birth
future-exit potential with aggregate mass C d_j. LCP's horizon/birth
Fubini then bounds the normalized accumulated M exit mass by C d_j
at each z. Its fine integral is C d_j M, without dividing by
the classifier threshold. This keeps every actual exiting receiver.

The source-phase tail in TWR11 is also on the SAME W_j. Existing
sender fidelity or a first-moment future potential alone does not
replace its threshold by zero. In particular the U/F potentials
of LCP11 are not a modulus statement for W_j's spatial average.

The next executable task is to control the COMBINED source-phase
tail and the signed work expression TWR7/TWR12 using the fact that
W_j is ONE deterministic kinetic field. One must either:
(a) prove an age-local two-receiver estimate stronger than TWR5,
while preserving its positive source potential; or
(b) combine that source potential with an actual current/negative
form, with all signs and receivers retained.

The presently established counted curvature, transport and source
fidelity do not supply an extra factor of a in TWR5. No such factor
has been inferred from a scalar pulse or from temporal regularity.
Every identity here precedes j->infinity at fixed alpha and fixed
positive floors. The target remains unresolved.

Version record: v1 6c41a12ee8bb0c85c3e306a1862ffef5de72c1ab is preserved.
Version 2 only disambiguates the stopping time zeta from the kinetic
operator T and specifies the alive Palm restriction in the stopped
raw-height identity. The actual observed population retains all births
and all continued exits, as in Section 5.
