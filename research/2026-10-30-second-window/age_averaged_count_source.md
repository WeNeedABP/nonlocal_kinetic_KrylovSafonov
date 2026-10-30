# An averaged counting source with a uniform observed entropy budget

Date: 2026-10-30. Author: /root/age_entropy.
Status: complete auxiliary derivation; independent reconstruction requested.
The exact unrestricted Holder target remains unresolved.

The new ingredient is to average the EBS/USP counting weight over every
starting time. The underlying paths, controls, labels and postbirth
histories are unchanged. Unlike the single-start weight 2^(-N_t), the
resulting source does not disappear after a time of order 1/q. A uniform
exponential moment of q A_t then pays the observed source entropy, with
constants independent of a matched small receiver/observation scale.
Every age equation below uses ONE FIXED marked channel. A channel whose
radius is chosen as a function of age is a different population and is
not substituted into that equation.

## ACS1. Fixed actual marked channel and the averaged path weight

Work on a finite physical-time interval [0,T]. The actual law has
X'=V and a predictable increment-even row. It may be the full stable
law or the bounded-jump GMS law. Fix an even probability density Gamma
and q>0 such that q Gamma(w)dw is dominated by the actual row at every
state and history. Select this channel with fresh independent marks of
the actual jumps. Its count N has deterministic compensator q dt, and
is a rate-q Poisson process relative to the enlarged filtration. Its
future increments are independent of that filtration's past; no
independence between N and the entire kinetic path is asserted.

For 0<=t<=T set

    A_t = integral_0^t 2^(-(N_t-N_u)) du,
    b_t = t-A_t,
    c_t = 1+b_t.                                      (ACS1)

The values of the integrand at the finitely many selected jump times
do not affect the time integral. Directly between and at selected jumps,

    dA_t=dt-(A_(t-)/2)dN_t,
    db_t=(A_(t-)/2)dN_t,
    0<=A_t<=t,   0<=b_t<=t,   1<=c_t<=1+T.            (ACS2)

Thus b is nondecreasing, initially zero, and is exactly the cumulative
sum of the nonnegative birth weights A_(tau-)/2 at selected times tau.
Define the unchanged-path populations

    rho_t=E delta_(Z_t),
    beta_t=E[b_t delta_(Z_t)],
    mu_t=E[c_t delta_(Z_t)]=rho_t+beta_t.               (ACS3)

Then rho_t<=mu_t<=(1+T)rho_t, with mu_0=rho_0. In
particular all tagged null sets and fixed-prior Bayes-risk estimates
transfer with this fixed factor. There is no loss of either initial
color merely from introducing the new weight.

## ACS2. Exact source, initial edge and retained histories

At a selected jump the weight increment is A_(t-)/2. The product
formula uses the POSTjump receiving test:

    d[c_t phi(t,Z_t)]
       =c_(t-) d phi(t,Z_t)+phi(t,Z_t) dc_t.           (ACS4)

Consequently the positive source is precisely

    S(dt,dx,dv')
      =(q/2) E[A_t delta_(X_t)(dx) Gamma(v'-V_t)dv']dt.
                                                              (ACS5)

Pre/post representatives agree in dt occupation; the receiving mark
in (ACS5) is not replaced by the departure velocity. Write

    lambda(dt,dx)=(q/2)E[A_t delta_(X_t)(dx)]dt,
    S=lambda B,   B_(t,x)=pi^A_(t,x)*Gamma.            (ACS6)

Here pi^A is the conditional incoming velocity probability for the
A-weighted occupation. With m the base projection of mu, the exact
weighted conditional row k_mu gives

    (partial_t+v.grad_x-L_(k_mu)^*)mu=S,
    mu_0=rho_0,
    0<d lambda/dm<=qT/2  on (0,T] occupation.         (ACS7)

The lower positivity follows from A_t>0 for every deterministic t>0
almost surely. If I is an actual immutable bit readable from (t,X_t),
the two colors share this k_mu, source coefficient and conditional
receiver, by the same restriction argument as USP. No equality between
k_mu and a recent cohort's history-conditioned row is inferred.

Disintegrating the weighted selected births keeps their ORIGINAL future
paths and their past/control. Thus beta is their exact conservative
postbirth population. Conditional martingale identities and all actual
future estimates apply on the admitted source inputs, without creating
a common spatial semigroup. At a positive restart s the retained old
population is E[c_s delta_(Z_t)], t>=s, and later births have cumulative
weight b_t-b_s. This accounts for the nonzero restart edge.

Taking expectation in (ACS2) gives

    E A_t=(2/q)(1-exp(-qt/2)),
    lambda(dt,R^d)=(1-exp(-qt/2))dt,
    E b_T=T-(2/q)(1-exp(-qT/2))<=T.                  (ACS8)

The total birth mass is finite and uniformly bounded by T, independently
of q. The source has order-one mass after the short initial ramp, unlike
the single-start counting source.

## ACS3. Uniform exponential moment of the source weight

Extend the marginal Poisson count to an independent two-sided stationary
Poisson process before time zero. At a deterministic time t, the complete
backward gaps, including the age of the most recent point, have the law
of independent rate-q exponential random variables. Adding the omitted
past to the nonnegative integral yields stochastic domination

    q A_t <=_law S_*:=sum_(j=0)^infinity 2^(-j) E_j,
    E_j independent Exp(1).                          (ACS9)

This argument concerns only the marginal count and does not require
independence from V or a history-conditioned source law. For 0<=theta<1,

    sup_(q>0,t>=0) E exp(theta q A_t)
       <=P(theta):=product_(j=0)^infinity
                         (1-theta 2^(-j))^(-1)<infinity.       (ACS10)

The product converges because the logarithmic tail is bounded by a
constant times sum 2^(-j). In particular all fixed moments of q A_t
are bounded uniformly; E S_*=2 and E S_*^2=16/3. This is a deterministic-
time estimate, not a claim of a q-uniform exponential maximum over a
fixed physical-time interval.

For reference, if 0<epsilon<qt then

    P(q A_t<epsilon)<=1-exp(-epsilon)<=epsilon.       (ACS11)

Indeed A_t is at least the elapsed time since the last selected jump,
or t if no such jump occurred. A_t<epsilon/q therefore requires a
selected jump in (t-epsilon/q,t]. This useful lower-tail estimate also
does not condition on the kinetic position.

## ACS4. A matched observation pays the full phase-source entropy

Let p_R be a strictly positive velocity observation density, and suppose
the FIXED receiver Gamma_R satisfies the uniform pointwise comparison

    (Gamma_R*p_R)(y)<=C_* p_R(y),                    (ACS12)

where C_* is independent of R. Compact Gamma_R supported in |w|<=R and
either the product FVO kernel or its isotropic extension have this
property: their scale-one shift ratios are uniformly bounded for
|w|<=1. The same statement permits any additional common positive base
observation. Let m_R and s_R be the resulting full observed densities
of mu and S, and put a_R=s_R/m_R.

First ignore the receiver displacement and define

    s_R^0 = observation of E[(q A_t/2)delta_(Z_t)]dt.

Under the finite latent measure c_t dt dP and its observation kernel,

    s_R^0/m_R
      =E_mu[q A_t/(2c_t) | observed variables].      (ACS13)

Comparison (ACS12) gives 0<=a_R<=C_* s_R^0/m_R. Conditional Jensen,
c_t>=1, c_t<=1+T, and (ACS10) now prove, for 0<=theta<2/C_*,

    integral m_R exp(theta a_R)
       <=(1+T)T P(theta C_*/2).                     (ACS14)

This is uniform in q,R and in the common base observation, provided
the same C_* in (ACS12) is available. It holds also for a source
restriction 0<=S_0<=S by domination. No phase density of the raw prior
and no phase source Radon--Nikodym cap is required.

In particular, with constants depending only on T,C_* and one fixed
theta in this range,

    integral m_R [a_R log_+ a_R+|a_R log a_R|]
       <=C,                                        (ACS15)

where the negative part is bounded by m_R/e. The observed source has
uniform relative entropy with respect to its observed prior. This is
stronger than the fixed-receiver OBE estimate with its log(1/R) loss,
but it is a statement for a FAMILY of matched channels and populations.

For any nonnegative observed cohort density n_R with total mass at most
L, put r=n_R/m_R. The elementary entropy Young inequality applied to
a_R and max(1,r) gives

    integral s_R log_+ r
       <=integral m_R(a_R log a_R-a_R)
                               +integral m_R max(1,r)
       <=C+L.                                      (ACS16)

Thus the positive numerator source in the exact age identity costs at
most (C+L)/h. The nonnegative denominator source is still favorable for
the usual truncated perspective entropy. The constants are independent
of q,R,h and base smoothing, under the fixed-channel qualification.

## ACS5. Uniform source mass on fixed positive-mass base sets

Let E lie in a physical-time strip [t0,T] with t0>0. Write

    p=integral_(t0)^T P((t,X_t) in E)dt,
    H=T-t0.

For any 0<epsilon<qt0, (ACS11) implies

    lambda(E)=(1/2)integral q A_t 1_E dt dP
        >=(epsilon/2)(p-H epsilon).                 (ACS17)

If p>0 and q t0>p/(2H), take epsilon=p/(2H) to obtain

    lambda(E)>=p^2/(8H).                            (ACS18)

If H=0 there is no occupation mass and no assertion is needed. This
estimate is uniform over the channel scale whenever q grows. It does
not assert a uniform pointwise lower density of lambda relative to m.

For compact initial data and bounded jumps, the GMS velocity moments,
together with (ACS10) and Cauchy--Schwarz, also give uniform source
moments and uniform velocity-tail control for compact receivers. These
are actual weighted source estimates; independence of A_t and V_t is
not assumed. For example

    integral |v'|^p S
      <=C_p integral_0^T (E(qA_t)^2)^(1/2)
                                  (E|V_t|^(2p))^(1/2)dt
          +C_p T integral |w|^p Gamma_R(w)dw.       (ACS19)

## ACS6. Exact recent weights and their raw entropy diagnostic

For the unrestricted births in (ACS5), at a physical time t>=h the
actual normalized recent cohort has path weight

    w_(q,h)(t)=(b_t-b_(t-h))/h
              =1+(A_(t-h)-A_t)/h>=0.               (ACS20)

For t<h replace t-h by zero, so w=b_t/h<=1. In every case h w<=b_t,
and hence h C_h<=beta<=mu. In particular the familiar inverse-age cap
is exact. If a birth restriction is used, its recent weight is bounded
above by this unrestricted weight.

The simple bound w<=1+A_(t-h)/h and (ACS10) already give uniformly
bounded raw cohort entropy whenever qh is bounded below. A sharper
estimate shows the entire dependence. Conditional on the past at t-h,

    E[w|F_(t-h)]
       =1+[(1-exp(-qh/2))/h](A_(t-h)-2/q)
       <=1+q A_(t-h)/2,                             (ACS21)

and E w<=1 by (ACS8). Since

    log(1+A/h)
       <=log_+(1/(qh))+log(1+q A),

one obtains from w log_+w<=w log(1+A_(t-h)/h),

    E[w log_+w]<=log_+(1/(qh))+C,                   (ACS22)

where C is numerical, uniformly in q,h,t. The last term is bounded
using (ACS21) and the uniform exponential moment in (ACS10).

Convex perspective Jensen under the latent measure c_t dt dP, followed
by c_t>=1, therefore yields for RAW phase densities and for every
common observation, including base projection alone,

    integral n_h log_+(n_h/m)
       <=T[log_+(1/(qh))+C].                         (ACS23)

There is no density assumption here: n_h<=mu/h provides the required
Radon--Nikodym derivative, and conditional expectation implements the
projection. Source restrictions only decrease the nonnegative
perspective. This exact diagonal bound explains why taking qh of
order one cannot itself force the fixed-source RSE entropy divergence.

## ACS7. Scope, scale issue and next obligation

For compact increment channels Gamma_R(w)=R^(-d)Gamma(w/R), a fixed
stable lower bound allows q_R=c R^(-sigma), with c independent of small
R. The GMS large-jump cutoff is held fixed and R is chosen below it.
Equations (ACS14)--(ACS19) are then uniform in R, and FVO supplies
finite-variance, convolution-ordered observation at that same scale.
This removes a crude logarithmic birth-entropy loss in this precisely
specified family.

For EACH FIXED R, the source receiving matrix is full rank as in GMS,
so the fixed-source RSE implication remains valid if its premise holds.
Its transverse quadratic moment on a prevelocity hyperplane is,
however, of order R^2; it is not uniformly positive as R tends to zero.
In addition mu_R, S_R and C_(R,h) themselves change with R. An age
substitution R=R(h) introduces their parameter derivatives, not just the
favorable FVO observation derivative. They have not been canceled or
bounded here. Equation (ACS23) makes the resulting nonuniformity
explicit when q_R h is of order one.

The unresolved step is therefore a valid fixed-source transport/base
estimate, or a genuinely uniform source-trace/transversality argument
that keeps all parameter terms. No diagonal observation estimate is
converted into raw recent-base uniform integrability by this note.

Provenance: EBS/USP provide the actual marking/product interface;
GMS provides bounded-jump moments and compact increment receivers;
CVR/RAD provide actual history-preserving cohorts and the age identity;
FVO supplies the matched observation. The averaged weight (ACS1),
uniform qA estimate (ACS10), and its source/cohort consequences are the
new calculations.
