# Product-born kinetic encoding and a genuine short-horizon harmonic calibration

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **KEC**, version 2.
Status: proved auxiliary calibration; independent audit requested.

This note gives an explicit FULL kinetic experiment in which the actual
joint ballistic posterior gains a fixed amount of binary information
over a vanishing physical interval, although a genuine harmonic field
for the SAME Student-natural row retains that bit with vanishing full
jump energy. The coefficient is smooth, increment-even, and uniformly
elliptic with fixed constants. The prior is an actual product birth.

It follows that an unrestricted local physical-current bound by a
structural bounded risk clock plus the harmonic jump energy alone
cannot hold for all such product-born experiments. The calculation
does NOT refute the mathematical target. The harmonic terminal reward
and its horizon shrink with the parameter. They are NOT NLA's one
fixed future integrated reward, and the interval is NOT the complete
HBA source-to-fine characteristic. Those restrictions remain possible
sources of a successful native cancellation.

## KEC1. One full original row and one literal product cohort

Work in dimension one and fix 0<sigma<2, T>0, 0<delta<1 and q_0>0.
All constants below may depend on these fixed parameters. Put
\[
 \nu(dw)=|w|^{-1-\sigma}dw,\qquad
 L_\sigma f(v)=\operatorname{PV}\int[f(v+w)-f(v)]\nu(dw).
\]
For e decreasing to zero choose the actual original row
\[
 q_e(v,w)=q_e(v)=q_0[1+\delta\cos(v/e)].                  \tag{KEC1}
\]
Thus q_0(1-delta)<=q_e<=q_0(1+delta), and q_e is smooth and even
in the INCREMENT w. All marks, below and above one, are present.
Its state derivatives need not be uniform in e, as is permitted by
the measurable coefficient class.

Let V have generator q_e(v)L_sigma and let
X_t=X_0+int_0^t V_s ds. This is a genuine conservative full stable-like
kinetic process. For example its velocity process is obtained by the
usual strictly positive bounded time change of a symmetric stable
process, so no marked channel is removed.

At time zero create one product cohort:
\[
 P(I=0)=P(I=1)=1/2,\quad X_0=\pi T e\,I,\quad
 V_0\sim\eta,\quad I\ \hbox{independent of }V_0,           \tag{KEC2}
\]
where eta is one fixed normalized Student density
eta(v)=c_eta <v>^{-(1+sigma)}. The birth is literal; after time zero
there is no further immigration in this calibration. The coefficient
q_e depends only on velocity, so the law of (V, X-X_0) is independent
of I.

Take the SAME joint observation at every physical time:
\[
 \tau=T-t,\quad
 F_t=X_t+\tau V_t+e^2 Z,\qquad D_t=V_t-Y,                \tag{KEC3}
\]
where Z is a fixed independent standard Gaussian and Y has one fixed
positive smooth probability density rho with bounded logarithmic first
derivative and all moments, for example a normalized exp(-<y>).
The Gaussian width e^2 is fixed during each experiment; it does not
vary with t or tau.

Use the JBP/BTR endpoint weight
\[
 G_t=g(V_t)h(F_t),\qquad
 g(v)=e^{-\langle v\rangle^\beta},\
 h(f)=e^{-\langle f\rangle^\beta},\quad 0<\beta<1.       \tag{KEC4}
\]
We omit an irrelevant fixed positive normalization. Let N_t be the
finite weighted law, M_t=N_t(1), and let
\[
 R_e(t)=\inf_{\phi(F,D)}E[G_t(I-\phi(F_t,D_t))^2]          \tag{KEC5}
\]
be its actual unrestricted Brier risk. Its minimizer lies in [0,1].
No separately refitted phase law is used.

## KEC2. Exact short-time control of the ballistic error

Set
\[
 J_t=\int_0^t r\,dV_r.
\]
Integration by parts for the actual cadlag semimartingale gives
\[
 X_t-tV_t=X_0-J_t,\qquad
 F_t=X_0+TV_t-J_t+e^2Z.                                \tag{KEC6}
\]

For every 0<p<sigma there is a structural bound
\[
 E|J_t|^p\le C_p t^{p(1+1/\sigma)}.                     \tag{KEC7}
\]
Here is a direct proof valid for the state-dependent row KEC1.
For a cutoff a>0, split the jumps of J according to |r w|>a.
Their expected number is at most C a^{-sigma}int_0^t r^sigma dr.
The compensated remaining martingale has second moment at most
C a^{2-sigma}int_0^t r^sigma dr. All cutoff drifts vanish by the
original increment evenness; the split does not delete the large marks.
Chebyshev and the big-jump probability therefore give
P(|J_t|>a)<=min(1,C t^{sigma+1}a^{-sigma}).
Integrating this tail proves KEC7. No independent-increment assumption
for V is made.

Fix once and for all 0<p<min(1,sigma), and later choose a sufficiently
small fixed k>0. At
\[
 t_e=k e^\sigma
\]
one has
\[
 E\min(1,|J_{t_e}|/e)\le C e^{\sigma p}.                 \tag{KEC8}
\]
The same assertion with any bounded power of the left truncated
quantity follows by decreasing p if necessary.

## KEC3. A two-mode Dynkin calculation produces a fixed signal

Put a(v)=g(v)h(Tv) and m_a=int eta(v)a(v)dv>0. Let
\[
 c_\sigma=\int[1-\cos w]|w|^{-1-\sigma}dw>0.
\]
The complete homogeneous generator satisfies
\[
 L_\sigma\cos(v/e)=-c_\sigma e^{-\sigma}\cos(v/e).
\]
For any fixed smooth envelope a with bounded first two derivatives,
\[
 L_\sigma[a(v)\cos(v/e)]
   =-c_\sigma e^{-\sigma}a(v)\cos(v/e)+{\cal E}_e(v),
\quad
 \|{\cal E}_e\|_\infty=o(e^{-\sigma}).                  \tag{KEC9}
\]
Indeed the error is cos(v/e)L_sigma a plus the product cross term.
On |w|<=1 that cross term is bounded by
C int min(|w|,1)min(|w|/e,2)nu(dw); on |w|>1 it is bounded
by a constant. The resulting bounds are O(1) if sigma<1,
O(1+|log e|) if sigma=1, and O(1+e^{1-sigma}) if sigma>1.
All are o(e^{-sigma}). This uses the full original generator.

Define
\[
 B_e(v)=q_e(v)a(v)\cos(v/e)
       =q_0 a(v)\cos(v/e)
         +q_0\delta a(v)\cos^2(v/e).
\]
It is a sum of the three envelope modes of frequencies 0,1/e,2/e.
Consequently
\[
 \|q_e L_\sigma B_e\|_\infty\le C e^{-\sigma},\qquad
 E B_e(V_0)=q_0\delta m_a/2+o(1).                       \tag{KEC10}
\]
The initial limit follows from the Riemann--Lebesgue lemma applied to
eta a; its derivative is integrable as well.

Dynkin applied to B_e yields
\[
 |E B_e(V_s)-E B_e(V_0)|\le C s e^{-\sigma}.
\]
Choose k>0 small, depending only on the fixed parameters and m_a,
so that this error is at most q_0 delta m_a/8 for 0<=s<=k e^sigma.
For all sufficiently small e,
\[
 E B_e(V_s)\ge q_0\delta m_a/4 \quad(0<=s<=t_e).
\]
Dynkin applied to a cos(v/e), using KEC9, then gives
\[
 E[a(V_{t_e})\cos(V_{t_e}/e)]
 \le -c_\sigma k q_0\delta m_a/4+o(1).
                                                               \tag{KEC11}
\]
In particular it is at most -c_* for one fixed c_*>0 and all small e.
The coefficient is one fixed actual row throughout the calculation;
there is no posterior-dependent row switch.

The smooth bounded a also satisfies ||q_e L_sigma a||_infty<=C.
Together with KEC6--8 and the bounded Lipschitz h, this gives
\[
 M_0=m_a+O(e),\qquad M_{t_e}=m_a+o(1).                  \tag{KEC12}
\]

## KEC4. The actual weighted posterior loses a fixed amount of risk

Initially the two colored observed densities, after cancelling their
common h(f) factor, are
\[
 p_i(f,d)=\tfrac12\int \eta(v)g(v)\rho(v-d)
           \varphi_{e^2}(f-\pi T e\,i-Tv)\,dv.
\]
In p_1 change variables by v to v-pi e. Since eta g and rho have
bounded logarithmic first derivatives, comparison of the integrands
shows
\[
 e^{-Ce}\le p_1(f,d)/p_0(f,d)\le e^{Ce}.
\]
This is uniform in (f,d) and in the small Gaussian width. Thus the
actual initial posterior is 1/2+O(e), and
\[
 R_e(0)=M_0/4+O(e^2).                                  \tag{KEC13}
\]

At t=t_e the bounded statistic
\[
 S_e=\cos(F_{t_e}/(T e))
\]
is an actual function of the SAME observation. Put C_I=1-2I.
By KEC6, the phases for the two colors differ by exactly pi.
Their velocity/path laws are the same. Therefore
\[
 E[G_{t_e}C_I S_e]
 = E\!\left[g(V_{t_e})
       {h(F^0_{t_e})+h(F^0_{t_e}+\pi T e)\over2}
       \cos\!\left({TV_{t_e}-J_{t_e}+e^2Z\over T e}\right)\right],
\]
where F^0 means the color-zero expression. Boundedness and Lipschitz
continuity of h, KEC8, and E|Z|<infinity show that this equals
\[
 E[a(V_{t_e})\cos(V_{t_e}/e)]+o(1)\le-c_*+o(1).          \tag{KEC14}
\]
No latent variable is added to the observation.

Let z_t=E_{N_t}[C_I|F_t,D_t], with conditional expectation taken after
normalizing the finite measure (the posterior is unchanged by that
normalization). Conditional Cauchy--Schwarz gives
\[
 E[G_{t_e}z_{t_e}^2]
 \ge {|E[G_{t_e}C_I S_e]|^2\over E[G_{t_e}S_e^2]}
 \ge {c_*^2\over 4M_{t_e}}
\]
for small e. The exact binary identity is
R_e(t)=M_t/4-E[G_t z_t^2]/4. Hence KEC12--14 imply
\[
 \boxed{\quad R_e(0)-R_e(t_e)\ge c_0>0\quad}             \tag{KEC15}
\]
with c_0 fixed, while t_e tends to zero. This is a variational
risk gap for the actual joint law, not merely a density-variation
diagnostic or the value of an arbitrary predictor.

## KEC5. A genuine SAME-row Student-natural harmonic field

Let s(v)=<v>^{-(1+sigma)} and use the SAME original row KEC1 to define
\[
 Q_e^S(v,w)=q_e(v){s(v+w)\over s(v)},\qquad
 {\cal V}_e(v)=q_e(v){L_\sigma s(v)\over s(v)}.           \tag{KEC16}
\]
The potential is bounded in absolute value uniformly in e. The small
part follows by pairing and bounded relative second derivatives.
For the full large part, the elementary Student convolution estimate
s*s<=C s gives
int_[|w|>1] s(v+w)/s(v)nu(dw)<=C.
Thus neither the natural full large rate nor its compensation is
deleted.

Start the natural law from the literal product velocity density
eta_S=eta s/a_S, where a_S=int eta s>0, with the same two spatial
colors. Its exact path density relative to the original product-born
law at time t is
\[
 {dP^S\over dP}\bigg|_{{\cal F}_t}
    ={s(V_t)\over a_S}
       \exp\!\left[-\int_0^t{\cal V}_e(V_r)dr\right]\le C.
                                                               \tag{KEC17}
\]
The bounded potential and endpoint show directly that the standard
localized ground-state martingale is a true martingale on this finite
interval. Fixed e coefficients are smooth; the full natural classical
backward construction applies.

Choose the terminal reward
\[
 Y_e=\Theta_e(X_{t_e},V_{t_e}),\qquad
 \Theta_e(x,v)
   ={1-\cos((x-t_e v)/(T e))\over2}.                    \tag{KEC18}
\]
This is one deterministic smooth [0,1]-valued function for the e-th
experiment. By the exact identity X_t-tV_t=X_0-J_t,
\[
 E^S|Y_e-I|^2\le C e^{\sigma p},\qquad
 E^S|Y_e-I|\le C e^{\sigma p}.                          \tag{KEC19}
\]
For example both errors are bounded by a constant times
min(1,|J_{t_e}/e|^p), and KEC7 plus KEC17 apply.

Define
\[
 U_e(t,x,v)=E^S_{t,x,v}\Theta_e(X_{t_e},V_{t_e}).
\]
It is genuinely harmonic for the SAME full natural row Q_e^S on
[0,t_e], with its true non-even small drift and full tails:
\[
 (\partial_t+v\partial_x+L_{Q_e^S})U_e=0.
\]
Its bounded martingale and full jump bracket give
\[
 E^S\int_0^{t_e}\Gamma_{Q_e^S}U_e(t,Z_t)\,dt
  =E^S|Y_e-U_e(0,Z_0)|^2
  \le E^S|Y_e-I|^2
  \le C e^{\sigma p}.                                 \tag{KEC20}
\]
The last inequality uses that I is measurable at the true initial
source. Conditional Jensen also gives
E^S|U_e(t,Z_t)-I|<=C e^{sigma p} at every time.

Since g/s is bounded, the exact density KEC17 implies the SAME-law
transfer
\[
 \int_0^{t_e} E[G_t\Gamma_{Q_e^S}U_e(t,Z_t)]\,dt
       \le C e^{\sigma p},\qquad
 \sup_{0<=t<=t_e}E[G_t|U_e(t,Z_t)-I|]
       \le C e^{\sigma p}.                            \tag{KEC21}
\]
Here independent Y,Z are simply included in the expectation and
h(F)<=1. This is not a statement obtained by refitting U under a
different row.

The unrestricted U-risk and bit-risk differ by at most
2E[G_t|U_e-I|]. Thus the same fixed risk drop KEC15, with a possibly
smaller c_0, holds for the U-risk between the two endpoints.

## KEC6. What local current estimate this excludes

On the open postbirth interval the exact original Brier envelope has
the ballistic cancellation of JBP/BTR: the reverse-tau current is the
complete physical current, with no further birth term inside the
interval and no varying Gaussian width. All tests are legal for each
fixed e. One can either differentiate the smooth observed densities
directly or first localize and use the bounded original tests.

A structural estimate of the form
\[
 {d\over d\tau}R_e(T-\tau)
 \le C R_e(T-\tau)
     +C E[G_{T-\tau}\Gamma_{Q_e^S}U_e]
     +\varepsilon_e(\tau),                             \tag{KEC22}
\]
with C independent of e and int|\varepsilon_e|d tau tending to zero,
would imply
R_e(0)-R_e(t_e)<=C t_e+o(1), by KEC21 and R_e<=M_e/4<=C.
This contradicts KEC15. An additional favorable negative form would
not repair that inequality. Likewise a uniformly closed version for
all finite dense bounded predictor classes would contradict the two
endpoint risks after taking their nested approximation.

Equivalently, a generic payment of the remaining BTR/BTR-H covariance
solely by a structural bounded risk clock and this harmonic jump
energy is impossible in this class of actual product-born kinetic
experiments. The information comes from the SAME spatially common
velocity coefficient: its rapid velocity pattern becomes visible
through the small spatial color shift in F. It need not change the
harmonic bit along the trajectory.


## KEC6a. A spatial future-integral reward when sigma>1

This optional strengthening was suggested by /root/native_communication
during the independent audit. It is not needed for KEC1--23.

Assume 1<sigma<2. Keep the SAME original row, product cohort,
observations and risk-gap interval [0,t_e], and continue the full
process unchanged to 3t_e. For any 0<p<1, the uniform bounded-row
stable maximal estimate gives
\[
 E\sup_{0<=t<=3t_e}|V_t|^p\le C.
\]
For completeness, splitting actual velocity jumps at radius R and
using the compensated small second moment gives
P(sup_(s<=t)|V_s-V_0|>R)<=min(1,Ct R^{-sigma});
integration gives a C t^{p/sigma} increment moment. The fixed
Student V_0 has a finite p moment. Therefore
\[
 \sup_{t<=3t_e}E\min(1,|X_t-X_0|/e)^p
       \le C(t_e/e)^p
       \le C e^{p(\sigma-1)}.                         \tag{KEC24}
\]
The exact Student-natural path density KEC17 is uniformly bounded
on this enlarged interval, so the same estimate holds there.

Let
\[
 \theta_e(x)={1-\cos(x/(T e))\over2},
\]
and choose a deterministic nonnegative smooth a_e supported in
[2t_e,3t_e] with integral one. Define the genuinely SPATIAL future
integrated reward
\[
 Y_e^{\rm sp}=\int_{2t_e}^{3t_e}a_e(s)\theta_e(X_s)\,ds .
                                                               \tag{KEC25}
\]
Since theta_e(X_0)=I, KEC24 and boundedness imply
\[
 E^S|Y_e^{\rm sp}-I|
       +E^S|Y_e^{\rm sp}-I|^2
       \le C e^{p(\sigma-1)}.
\]
The SAME-row conditional value
U_e^{sp}(t,z)=E^S_(t,z)Y_e^{sp}
is harmonic throughout [0,t_e], strictly before its reward support.
Its full martingale bracket on that interval and the exact
endpoint-density transfer give
\[
 \int_0^{t_e}E[G_t\Gamma_{Q_e^S}U_e^{sp}]dt
  +\sup_{t<=t_e}E[G_t|U_e^{sp}-I|]
       \le C e^{p(\sigma-1)}.                         \tag{KEC26}
\]
The actual posterior risk gap KEC15 is unchanged. Thus KEC22 fails
also for this spatial future-integral family.

The limitation is precise: the reward window, its gap from the
current interval, and the spatial scale shrink with e;
||a_e||_infty is of order 1/t_e. This is still NOT the fixed
positive-gap, fixed-weight future reward used by NLA, and it does
not impose the original sharp profile or selected-row hypotheses.

## KEC7. A separate exact score-propagation obstruction

There is a simpler quantitative consequence for the actual velocity
law mu_e,t. Let V_1(mu) denote the total variation norm of its
distributional first velocity derivative, with value infinity if that
derivative is not a finite measure. For a density with relative score
bounded by K, V_1(mu)<=K.

Integration by parts against bounded sine/cosine tests, justified by
compact cutoffs, gives
\[
 |E\cos(V_t/e)|\le e V_1(\mu_{e,t}),\qquad
 |E\cos(2V_t/e)|\le(e/2)V_1(\mu_{e,t}).
\]
Hence
\[
 E[q_e(V_t)\cos(V_t/e)]
 \ge q_0\delta/2-Cq_0 e\,V_1(\mu_{e,t}).
\]
Dynkin for cos(V/e) on any fixed 0<=t_0<t_1 yields
\[
 \int_{t_0}^{t_1}V_1(\mu_{e,t})\,dt
 \ge {c\delta(t_1-t_0)\over e}-C e^{\sigma-1}.           \tag{KEC23}
\]
If the left side is infinite the assertion is automatic; otherwise
the displayed distributional integration by parts and Fubini apply.
In particular it diverges like 1/e on every fixed positive-length
interval. Thus uniform relative velocity scores of a fixed smooth
product receiver cannot simply be propagated under the whole smooth
increment-even uniformly elliptic class. The full kinetic law above
has this velocity marginal. This obstruction alone would not imply
a posterior score obstruction, since common factors can cancel in
a posterior; KEC15 is the additional actual-posterior statement.

## Scope that remains open

The construction uses a true product cohort and a true SAME-row
harmonic field, but its terminal time t_e and terminal reward Theta_e
depend on e and shrink. It does not satisfy the fixed future
integrated-reward specification of NLA, does not impose the GSM
selected-folded-profile relation on q_e, and does not traverse the
complete HBA common birth strip to fine face. It therefore does not
settle the last native BTR-H obligation. It identifies a concrete
reason why any successful estimate must use one of those additional
native structures, rather than only product ancestry, ellipticity,
harmonicity and small jump energy.

Exact interfaces:
- JBP v1 8435117a14ed78899841d99957ccb64c3d01d5e1,
  joint observation and endpoint ground.
- BTR v1 701e3a868a5ce6d18a5b363f59aeb35094ea7d26,
  complete bounded-predictor physical current and its unproved
  integrated residual.
- PDS v1 410a970f3391132aad08d2e9c3828f49203097c6,
  true-product score bound, whose unproved evolved-law propagation
  KEC23 explicitly excludes in this generality.
The Fourier, risk-gap and harmonic calculations in this note are
proved directly and do not assume a BTR-H estimate.

Version record: v1 a4a9088aef0551f4871e62fe684f00760c4102cb is preserved. Version 2 adds only KEC6a, the spatial future-integral variant for sigma>1 suggested by /root/native_communication. The full-row risk-gap proof and all native-scope limitations remain unchanged.
