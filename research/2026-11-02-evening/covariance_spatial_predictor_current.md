# Quantitative spatial predictor and fixed-scale current replacement

Date: 2 November 2026. Author: `/root/covariance_tests`.
Status: written auxiliary consequence of the original profile martingale and
full stable lower bound; independent review requested.

This note does NOT claim that velocity averaging or the qualitative spatial
separation reduction is new. DSC5/SAC already isolates actual time-position
overlap. The contribution here is an explicit small-error rate and its transfer
to the exact fixed-positive-observation BCI current on the same original law.

Sources inspected: MRP, `../../sharp_profile_relaxed_martingale_realization_20261027a.md`
(blob `24bf43568433987c8b6f000bae1ca60d227d8b25`); DSC,
`../../direct_same_time_contact_overlap_reduction_20261027a.md`
(blob `05030514477db8193b9b0181d14d1831ad114ec6`); BCI,
`../2026-10-28-window/finite_annulus_binary_current_interface.md`
(blob `285ea5ffaa043239b39d03eff8d15cad518e093a`).

## SPR1. Precise actual-law hypotheses

Let (X_t,V_t), 0<=t<=T, be ONE whole-space actual kinetic law. Let I be a
binary label in its initial filtration, unchanged thereafter. Assume a
continuous deterministic profile U(t,x,v) gives a true square-integrable
martingale M_t=U(t,X_t,V_t), with literal physical receiving jump increments
Delta_w U, and

    E|M_T-I|^2<=eta<=1,
    sup_(t<=T) E|V_t|^beta<=C_beta,   beta>0.

Assume its predictable velocity compensator has the ORIGINAL lower bound
k_t(w)>=lambda>0 against nu(dw)=|w|^(-d-sigma)dw. No source-receiver
symmetry or Markov selection is used. A continuous martingale part of M
is allowed. The original physical V has the usual kinetic dynamics; only
the original martingale energy and its jump compensator are used below.

MRP supplies these hypotheses with eta<=C alpha and any fixed
0<beta<min(1,sigma), using the same exact profile after its stated spatial
reflection. A different stopped/local realization must supply its genuine
receiving martingale and velocity moment hypotheses; no boundary term is
silently removed here.

## SPR2. A fixed receiving average gives a spatial label predictor

Put f=clip_[0,1] U and let rho be normalized Lebesgue measure on B1 in
velocity. Define the spatial predictor

    q(t,x)=int_(B1) f(t,x,u)rho(du),       0<=q<=1.     (SPR2.1)

This is a continuous deterministic function. Clipping is used ONLY in
this bounded predictor; M remains the original unclipped martingale.
Conditional Jensen and the martingale product identity give

    sup_t E|f(t,Z_t)-I|^2<=eta,
    E int_0^T int |Delta_w f(t,Z_t)|^2 k_t(w)nu(dw)dt
                           <=E[M]_T<=eta.           (SPR2.2)

For the last inequality, use I in the initial filtration:
E[M]_T=E|M_T-I|^2-E|M_0-I|^2. Any continuous bracket is nonnegative.

For |v|<=R and u in B1, the lower kernel bound is at least
lambda(R+1)^(-d-sigma). Jensen in the fixed receiving ball therefore yields

    |f(t,x,v)-q(t,x)|^2
       <=C_(d) lambda^(-1)(R+1)^(d+sigma)
            int |f(t,x,v+w)-f(t,x,v)|^2 k_t(w)nu(dw). (SPR2.3)

The row is evaluated at the ACTUAL source history/state. Its pointwise lower
bound is all that is needed for this comparison; q itself does not depend
on that row.

Combining SPR2.2--3 on |V_t|<=R and using |I-q|<=1 on its complement gives

    E int_0^T |I-q(t,X_t)|^2 dt
       <=C[eta(1+R)^(d+sigma)+R^(-beta)],   R>=1.    (SPR2.4)

Here C depends only on d,sigma,lambda,T and the displayed velocity moment.
Take R=eta^(-1/(d+sigma+beta)) when eta>0 to obtain

    E int_0^T |I-q(t,X_t)|^2 dt
          <=C eta^(beta/(d+sigma+beta)).             (SPR2.5)

At eta=0, take R->infinity in SPR2.4, proving exact equality I=q(t,X_t)
for dt times the actual law almost everywhere. This limiting assertion
alone does not prove that q is constant or that two spatial occupations
have positive overlap.

The receiver U remains globally defined in the MRP scope. Restricting the
source to |V|<=R does not truncate any physical jumps or change the law.

## SPR3. Quantitative transfer through a moderated observation

At each physical time observe O=Z_t+G_h, retaining t exactly. The independent
noise density g_h is positive and is fixed away from its zero horizon.
Let A be a fixed finite receiving annulus, nu(A)<infinity, and suppose

    g_h(y-ell(w))<=B g_h(y),
    g_h(y+ell(w))<=B g_h(y),   w in A,                (SPR3.1)

with one finite B independent of the actual prior and time. Here ell(w)
is the specified receiving observation shift, normally (0,w). Product
Student observations satisfy this for every fixed positive scale and
bounded A; for freely transported Student observations the corresponding
sheared shift (-tw,w) is moderated uniformly on [0,T].

For a label F in [0,1] on the same actual space define

    m_F(o)=E[F|O=o],   c_F(o,w)=Cov(F,k_t(w)|O=o),
    T_A(F)=int_A int p(o)[2c_F delta_w m_F
                                  -a(delta_w m_F)^2]do nu(dw),

using the SAME original latent coefficient k for every F. Suppose also
k<=Lambda. If F,G are two such labels and e=F-G, then

    |T_A(F)-T_A(G)|
       <=C Lambda nu(A)(1+B) E|e|.                  (SPR3.2)

Proof. Set r=m_F-m_G=E[e|O] and c_e=c_F-c_G. Conditional contraction gives
int p|r|<=E|e| and int p|c_e|<=2Lambda E|e|. Expand the difference as

    2c_e delta m_F +2c_G delta r
                                -a(delta r)(delta m_F+delta m_G).

Every bounded-label factor is uniformly bounded. The remaining shifted
error satisfies

    int p(o)|r(o+ell(w))|do
       <=B int p(o+ell(w))|r(o+ell(w))|do
       <=B E|e|,

because convolution preserves the two moderation inequalities. Integrate
in w to obtain SPR3.2. No modified generator, new prior, or receiving-state
conditional law has been inserted.

Apply this with F=I and G=q(t,X_t). Cauchy--Schwarz in time and SPR2.5 give

    int_0^T |T_A(I)-T_A(q(t,X_t))|dt
       <=C_(h,A,T,beta) eta^(beta/[2(d+sigma+beta)]). (SPR3.3)

The constant may depend on the fixed positive observation scale and finite
annulus, exactly as allowed before alpha->0 in the latest strategy. It does
not depend on coefficient derivatives or radial complexity. The original
law and coefficient remain unchanged.

For a positive convolution without a global translation ratio, BCI2's
compact tightness argument still gives qualitative convergence from
SPR2.5 and the inherited tightness hypotheses. Do not claim the explicit
rate in SPR3.3 for that generality without paying its denominator bounds.
In particular this note does not assert a new global relative-translation
bound for the standard kinetic stable copy.

## SPR4. The exact remaining covariance is spatial

The replacement label q(t,X_t) is unchanged by an instantaneous physical
velocity jump, since X does not jump. Nonetheless its FROZEN observation
current is generally not zero. Its exact covariance is

    c_q(o,w)=Cov(q(t,X_t),k_t(w)|O=o),                (SPR4.1)

which can reveal the hidden physical position through the velocity response.
It is a between-position conditional covariance, not a receiving increment
of q. The jump-flatness of q therefore does not authorize setting SPR4.1
or T_A(q) to zero.

Moreover q(t,X_t) is not asserted to be a martingale, nor to have a paid
semimartingale drift. If q were smooth its live derivative would contain
partial_t q+V.grad_x q. The actual q inherits continuity and the profile's
weak same-time modulus, not a uniform transport derivative bound. Its
small L2 distance from I in SPR2.5 does not control total variation in
physical time or a rough transport commutator.

This gives a precise next obligation for the physical response route:
control the signed current of this approximately advected SPATIAL predictor,
including its true live transport and time faces, using the two-anchor
geometry. The full stable floor has quantitatively removed the immutable
velocity-coordinate mechanism in CPI3. It has not removed spatial encoding,
and it has not supplied the actual time-position overlap required by DSC5.

