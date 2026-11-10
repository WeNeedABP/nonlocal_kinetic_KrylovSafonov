# A native count-weighted fold estimate preserves linear spatial fidelity

Date: 2026-11-10 UTC. Author: /root.
Abbreviation: **CWF**.
Status: auxiliary native estimate; independent audit requested.

The sharp CPB overshoot bound is used here at its actual strength:
the overshoot has L2 size O(alpha), not merely O(sqrt(alpha)).
A product-jump count can therefore be inserted into the folded
Lyapunov identity without losing a square root. This gives linear
count-weighted raw/clipped curvature, transport work and near-bit
fidelity. On the natural Doob law it makes the ordinary/recent
mixture's linear spatial fidelity uniform in its source age.

## 1. Exact stopped native setting

Fix a finite strip T with its original strict future buffer and
one original CPB classical prelimit W_j on its common even law q_j.
Write f_j=clip_[0,1] W_j, retain the immutable binary tag I, and
stop at the original true exit tau_j, including its actual overshoot.
Use the original observed birth coordinate if the population is a
first-source cohort. No process is restarted after the original exit.

Suppress j in the formulas. CPB supplies

    H_t=min(W(t cap tau,Z_(t cap tau)),1-W(t cap tau,Z_(t cap tau)))
       =H_0+M^H_t-K_t+integral_0^(t cap tau) a_j(s)ds,
    dK_t>=c 1_(t<tau) A_W(t,Z_t)dt,
    A_W=integral|delta_w^2 W|nu(dw),                         (CWF1)

with K increasing, a_j=h_j+O(alpha^2) nonnegative and deterministic
on the fixed strip, and h_j->0. Its stopped raw drift B obeys

    d|B| <= C dK+h_j dt.                                   (CWF2)

In the prescribed order (fixed alpha, then j->infinity),

    sup_t E|F_t-I| + E integral_0^(T cap tau) A_f dt
                       <= C_T alpha+o_j(1),
    F_t=f(t cap tau,Z_(t cap tau)),
    A_f=integral|delta_w^2 f|nu(dw),
    E O_j^2 <= C_T alpha^2+o_j(1),                          (CWF3)
    O_j=sup_(t<=T)dist(W(t cap tau,Z_(t cap tau)),[0,1]),
    P(tau_j<=T)=e_j->0.

The clipped-curvature statement is the checked CPB/CBRF/CFL
consequence. CPB also supplies the raw and clipped square
integrability needed for localization. Constants do not contain
a classical derivative norm. An o_j(1) below may change to its
square root; it is always removed at fixed alpha.

Let r(v)=c_m<v>^(-m), m=d+sigma>1, and g=epsilon r, with
epsilon structurally small. Reserve the genuine even channel

    K_even(v,dy)=g(v)[r(y)+r(2v-y)]dy <=q_j(v,d(y-v)),

and mark its product part

    J(v,dy)=g(v)r(y)dy.                                    (CWF4)

Let N_t count J events up to t cap tau. This includes a selected
jump that causes the exit. Its pre-exit intensity is g(V_t),
bounded by g_max. Therefore all its fixed count moments are
uniformly bounded, in particular E N_T^2<=C_T. No Poisson or
state-independence assertion is made on this original law.

Even pairing and binary affinity, as in CFL/NLI, give the
unweighted full receiving deficit

    E integral_0^(T cap tau) integral J(V_t,dy)
                          |f(t,X_t,y)-I|dt
                              <=C_T alpha+o_j(1).          (CWF5)

All these inputs are statements on the SAME original law.

## 2. Product with the folded height

At a selected source jump, the combined terms
H_- dN+Delta N Delta H equal the actual receiving height dN H_y.
The stopped product formula consequently gives

    E[N_T H_T]
       =-E integral_0^T N_(t-)dK_t
        +E integral_0^(T cap tau) N_t a_j(t)dt
        +E integral_0^(T cap tau) integral J(V_t,dy)H_y dt.
                                                               (CWF6)

Here H_y=min(W_y,1-W_y), including an exiting receiver.
For either binary tag, H_y<=|clip W_y-I|, even when W_y lies
outside [0,1]. Also -H_T<=O_j. Thus CWF3--5 and Cauchy--Schwarz
give

    E integral N_-dK
       <=(E N_T^2)^(1/2)(E O_j^2)^(1/2)
          +C_T(h_j+alpha^2)+C_T alpha+o_j(1)
       <=C_T alpha+o_j(1).                                (CWF7)

The first term is linear in alpha precisely because of the
sharp overshoot-square estimate. Applying only a generic
E O_j^2=O(alpha) bound would lose this conclusion.

It follows directly from CWF1--2 that

    E integral_0^(T cap tau) N_t A_W dt
       +E integral_0^T N_-d|B|
                              <=C_T alpha+o_j(1).          (CWF8)

The same holds with A_W replaced by |T W|, using the pointwise
CPB bound |T W|<=h_j+C A_W.

For rigor, first stop when N and the relevant compensators exceed
a fixed level. The source term is bounded above by the nonnegative
integrable term in CWF5. The negative terminal contribution is
dominated by N_T O_j, which is integrable. Fatou and dominated
convergence then remove the localization with the required
inequality orientation. No globally square-integrable product
martingale is assumed before this step.

## 3. Count-weighted clipping compensators

Let p0(u)=u^- and p1(u)=(u-1)^+, and denote their predictable
convex Tanaka compensators by C0,C1. Their stopped decompositions are

    dp_k(W)=dM^k+p_k'(W_-)dB+dC_k.

The product with N has the exact receiving term
integral J p_k(W_y), which is NONNEGATIVE. Hence

    E integral N_-dC_k
       =E[N_T p_k(W_T)]
           -E integral N_-p_k'(W_-)dB
           -E integral J p_k(W_y)dt
       <=E[N_T O_j]+E integral N_-d|B|
       <=C_T alpha+o_j(1).                                (CWF9)

The last source term is discarded only with its displayed
favorable sign. Thus no new receiving-overshoot estimate is
needed. Localization is removed as in Section 2.

The CBRF paired-remainder formula and the lower even row now imply

    E integral_0^(T cap tau) N_t A_f(t,Z_t)dt
                              <=C_T alpha+o_j(1).          (CWF10)

Indeed A_f<=A_W+R0,pair+R1,pair, while dC_k dominates the
corresponding nonnegative paired remainder against nu.
Since the old clipped drift is
dB^F=clip'(W_-)dB+dC0-dC1 with |clip'|<=1,

    E integral_0^T N_-d|B^F|
                              <=C_T alpha+o_j(1).          (CWF11)

These are the original law's compensators. A subsequent change
of law does not silently turn them into its new martingale drift.

## 4. Count-weighted live and receiving bit error

The stopped binary error G_t=|F_t-I| is affine in F.
The product formula with N gives, at every t<=T,

    E[N_t G_t]
       =E integral_0^t N_-(1-2I)dB^F
          +E integral_0^(t cap tau) integral J(V_s,dy)
                                      |f(s,X_s,y)-I|ds.

CWF5 and CWF11 yield

    sup_(t<=T)E[N_t|F_t-I|]
                              <=C_T alpha+o_j(1).          (CWF12)

At a live state, even pairing again gives

    integral K_even(v,dy)|f_y-I|
       =2g(v)|f_v-I|+(1-2I)L_(K_even)f.

Multiply by N_t and use CWF10 and CWF12. This proves

    E integral_0^(T cap tau) N_t integral K_even(V_t,dy)
                              |f(t,X_t,y)-I|dt
                              <=C_T alpha+o_j(1).          (CWF13)

There is no count-independence assumption and no count-square
loss in these two estimates.

## 5. Natural Doob transfer and spatial averaging

Apply GSR/NLI's natural g-transform, with the same marked
product channel and the initial product tilt. Under this common
law P^g the marked reset has constant rate a=integral r g and
receiver eta=r g/a. The whole-path product-start density is
bounded on [0,T]. Consequently all count-weighted OLD curvature,
transport and variation integrals above transfer linearly.

For the deterministic spatial field
theta_alpha(t,x)=integral eta(y)f(t,x,y)dy, retain the endpoint
g(V_t) in the exact density as in CFL. The pointwise receiving
inequality from NLI, multiplied by the same live count, and CWF13
give

    E^g integral_0^(T cap tau) N_t
                         |theta_alpha(t,X_t)-I|dt
                              <=C_T alpha+o_j(1).          (CWF14)

Now let N_t count all marked events through t on the un-stopped
continuation. Before exit it equals the stopped count. After exit,
the additional bounded-field contribution is at most
T E^g[N_T 1_(tau<=T)]<=C_T sqrt(e_j), by the bounded whole-path
density and fixed count second moment. It vanishes in the original
fixed-alpha limit. Thus CWF14 holds on the full [0,T] with another
o_j(1). The same convention applies to CWF12's phase estimator.
The original exit is retained; it is not silently replaced by a
new stopping rule.

## 6. Uniform linear fidelity for the ordinary/recent mixture

Under the natural law define SRC's full descendant weight at
source age ell in (0,1/2]:

    L_ell(t)=exp(-t/ell)
        +(a ell)^(-1)sum_(S<=t)exp[-(t-S)/ell],
    W_ell(t)=1-ell+ell L_ell(t),
    Xi_(ell,i)(t)=E^g[W_ell(t)1_(I=i)delta_(X_t,V_t)].

This is exactly the ordinary/recent mixture, with every later
physical jump retained. Pointwise,

    0<=W_ell(t)<=1+N_t/a.

Combining the unweighted and count-weighted estimates proves,
uniformly over ell,

    E^g integral_0^T W_ell(t)
                      |theta_alpha(t,X_t)-I|dt
                              <=C_T alpha+o_j(1),          (CWF15)
    E^g integral_0^(T cap tau) W_ell(t)
                   [A_W+A_f+|T W|](t,Z_t)dt
                              <=C_T alpha+o_j(1).          (CWF16)

The corresponding weighted OLD clipped variation is also paid.
CWF16 does not assert a new full-generator drift decomposition
for the mixture. Its phase source must remain explicit.

All fixed moments of N_T are finite under P^g. NLI's natural
endpoint moments therefore give a uniform mixture velocity
p-moment for every 1<p<m, by Holder with a sufficiently high
count moment. If the normalized spatial modulus holds in the
prescribed classical limit, the level-set classifier gives

    R_Xi(exp(-z))<=C/z

uniformly in ell, on the stated native range. The correlated
ballistic version follows from CBF with those uniform moments
and the original observed birth/age coordinates.

The mixture's ordinary spatial risk is O(alpha). For
theta=1-1/p, its actual ordinary colored flux is consequently
O(alpha^theta), by NLI's binary conditional Holder inequality.
A relative first-score spatial copy at radius rho=alpha^beta
pays this flux whenever beta<theta. This strengthens NLI's
recent-cohort exponent theta/2 for this specified mixture.

## Exact evidence and remaining obligation

- CPB 9c264371414cff9e6206dfe9c9abb6c36147c00d, especially
  the exact folded decomposition, CPB7's O(alpha^2) overshoot,
  its true-exit convention and strict future buffer.
- CBRF 6f50d7b5b3974bedba713b407994f87787f7adf0 for the two
  predictable convex clipping clocks and paired remainder identity.
- CFL 78b977763852b4f062973019e640907d09d831bd, audit
  13da9ce6f2db4041eb1a24316045e49071eab6a0.
- NLI ab373839124c55a376b0e9a88ee5009fe2c7dba8, independent audit
  540c759102bbe703bbde7df1d229982b55d2d32c, for the exact
  natural-law version and low velocity moments.
- GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, audit
  5eb47ecbf978f31a926521f7955d11aacd89755c.
- SRC 0902b10295b966c4f4f785e91f00b5370c97144e and the ordinary/
  recent mixture archived as BCM 207d3b3f9874271190e66aa64703f9c5b06465f9.
  The mixture itself is inherited; the sharp native count-weighted
  folded estimate and its uniform linear-fidelity consequence are
  the present derivation.

The original even-row covariance and the common conditional
mean-velocity transport commutator remain unpaid. This lemma
does not establish spatial occupation regularity or the target.

