# FQR35-R — Reconstructed actual forecast quadratic renewal

20 November 2026. Author: /root/duality_alternative.

**Recovery successor written after the local execution environment became
unavailable at approximately 18:18 UTC.** These are new bytes reconstructing
the previously reviewed FQR35 v2 theorem. They do not reproduce the unavailable
old blob ed110447bdee7c9a52a40ba39d4dd163e92b5de4 or its unavailable audit text
8fd4d944f8365bf6ed9f263b29fc8e355d7ae858. A fresh review is requested.

Input: FCM35-R, blob
5f4c3aaa681b6137d01300230ce7d7ea885caf12,
in alternative_forecast_conditional_matrix_source_recovered.md.
The theorem below is for an actual bounded-mark current. It does not quietly
truncate the full stable generator of RTM.

## Q1. The genuine bounded-mark law

Let (X_r,V_r), s<=r<=t, be a conservative kinetic martingale solution with

    dX_r=V_r dr,

and velocity generator, on its own predictable source history,

    L_r f(v)=(1/2) integral_(|w|<R)
             [f(v+w)+f(v-w)-2f(v)] k_r(w)|w|^(-d-sigma)dw,
    lambda<=k_r(w)=k_r(-w)<=Lambda.                    (Q1)

Here d>=1, 0<sigma<2, and R>0. The row may be measurable and history
dependent. The filtration and the martingale problem are part of the
hypothesis. No Markov selection, density or receiver-source symmetry is
assumed.

On a finite interval the bounded marks have finite quadratic variation.
For each finite entrance velocity, standard stopped second-moment estimates
give conditional finite second moments of V and X. The statements below
also hold after entrance localization if V_s is not integrable globally.

Condition only on the entrance sigma-field F_s. A cohort tag measurable
at time s can be included in that sigma-field. No future event, survival
event after s, or selected receiver history is conditioned upon.

## Q2. Forecast kernels and exact conditional equations

Fix the terminal time t and set, for s<=r<=t,

    tau_r=t-r,
    Xi_r=X_r+tau_r V_r,
    K_r=K_e(y-Xi_r),
    K_e(z)=c_(d,sigma)e^(-d)
             (1+|z/e|^2)^(-(d+sigma)/2),
    J(v)=(1,v) tensor (1,v),
    E0=diag(0,I_d).

The kinetic drift annihilates Xi. A velocity jump w sends
(Xi,V) to (Xi+tau_r w,V+w). Thus FCM35-R applies without a spatial
transport commutator.

Define conditional scalar and matrix functions

    m_r=E[K_r | F_s],
    Q_r=E[K_r J(V_r) | F_s].                          (Q2)

They are absolutely continuous in r, entrywise almost surely, and

    m'_r=E[L_r K_r | F_s],
    Q'_r=E[L_r(K_r J(V_r)) | F_s].                    (Q3)

For Q3 one first uses smooth quadratic velocity cutoffs and localization.
The bounded-mark second-moment estimate supplies the needed uniform
integrability; the source tests have growth bounded by C(1+|V|^2)
on the fixed time, e and R strip. This is a quadratic-moment extension
of the given martingale core, not a formal use of an unbounded test in
a full stable law.

Write beta=2-sigma and

    a_r=tau_r/e,
    r_*=min(R,1/a_r), with r_*=R at a_r=0,
    b_r=B_*r_*^beta,
    d_r=D_*a_r^2 r_*^beta.

The constants are the structural ones of FCM35-R. Its original-row
bounds yield

    |m'_r|<=d_r m_r,
    Q'_r>=b_r m_r E0-d_r Q_r.                         (Q4)

Every bounded mark in Q1 is included. Conditional expectations do not
alter the row bounds or the matrix order.

## Q3. The covariance reserve and full parent matrix

Let c solve

    c'+2dc=b/2,       c(s)=0,
    c(r)=(1/2) integral_s^r b_u
                      exp[-2 integral_u^r d_a da] du. (Q5)

It is nonnegative. Define G_r=Q_r-c(r)m_r E0. The exact subtraction
in FCM35-R gives

    G'_r+d_r G_r >= (b_r/2)m_r E0.                   (Q6)

Consequently, for every r in [s,t],

    Q_r >= exp[-integral_s^r d] Q_s
           +c(r)m_r E0
           +(1/2) integral_s^r exp[-integral_u^r d]
                                      b_u m_u du E0. (Q7)

The initial matrix is the actual entrance matrix

    Q_s=K_e(y-X_s-(t-s)V_s)J(V_s).                   (Q8)

All the terms in Q7 are positive semidefinite. In particular, the
last integral and the c(r)m_r term are both legitimate; they arise
from the exact equation for G. The second dc in Q5 is not omitted.

The scalar comparison is

    exp[-integral_s^r d] m_s <= m_r
                        <= exp[integral_s^r d] m_s.  (Q9)

Because the Student kernel is strictly positive, m_s and m_r are
strictly positive for every output y.

## Q4. Natural kinetic scale and an actual renewal inequality

Let Delta=t-s=epsilon^sigma and choose

    e=epsilon^(1+sigma),       2epsilon<R.           (Q10)

On this interval, r_*>=epsilon and

    integral_s^t d_r dr <= C,
    c(t)>=c_*epsilon^2.                              (Q11)

For completeness, on tau>=e/R,
d=D_*e^(-sigma)tau^sigma; its integral up to Delta is bounded.
On tau<=e/R the integral of
D_*R^(2-sigma)tau^2/e^2 is C e R^(-1-sigma), also bounded under Q10.
Moreover b>=B_*epsilon^(2-sigma); inserting this and the bounded
exponential in Q5 gives c(t)>=c epsilon^2.

It follows from Q7-Q11 that

    Q_t >= c_* K_e(y-X_s-Delta V_s)
                   [J(V_s)+epsilon^2 E0],            (Q12)

and

    c_* K_e(y-X_s-Delta V_s) <= m_t
                         <= C_* K_e(y-X_s-Delta V_s). (Q13)

Equivalently, for every direction l in R^d and every finite
F_s-measurable velocity target z,

    E[K_e(y-X_t)|l dot(V_t-z)|^2 | F_s]
       >= c_* K_e(y-X_s-Delta V_s)
                    (|l dot(V_s-z)|^2+epsilon^2|l|^2). (Q14)

To see this, test Q12 by the vector (-l dot z,l). A general
F_s-measurable z is obtained pointwise from the matrix inequality,
or by bounded localization. Constants depend only on d,sigma,lambda,
Lambda, not on the particular row or entrance point.

In the conditional posterior with weight K_e(y-X_t), the velocity
covariance therefore satisfies

    Cov(V_t | F_s, observed y at width e) >= c epsilon^2 I. (Q15)

Here the notation means the probability with density K_e(y-X_t)/m_t
relative to the conditional law given F_s. It is not conditioning on
the exact event X_t=y. To prove Q15, choose the posterior mean as z
in Q14 and use the upper comparison in Q13.

## Q5. Complete conditional currents with a shared center

There is a corresponding pathwise conditional-current statement.
Suppose an actual bounded-mark residual current mu_r is transported
relative to a shared kinetic center (X_c,V_c), and its complete weak
equation is valid for the quadratic forecast tests below. Put

    u=v-V_c,
    xi=(x-X_c)+(t-r)(v-V_c).

Common velocity jumps and the two kinetic drifts leave u and xi
unchanged. If the residual row has the bounded-mark form Q1, define

    m_r(y)=integral K_e(y-xi) mu_r(dx,dv),
    Q_r(y)=integral K_e(y-xi)J(u) mu_r(dx,dv).

The genuine complete-current identity makes these finite-variation
quantities satisfy Q4 and therefore Q6-Q7 along the center history.
The entrance measure need not be a Dirac; Q8 is replaced by its true
entrance matrix. A positive entrance parent matrix is retained.

This applies directly to a DMT bounded-mark residual current once
its quadratic moment/core extension is proved. It does not apply
directly to a full-tail RTM residual merely because RTM has a
complete family of bounded test coordinates. Full stable marks have
additional receiving terms and may have infinite second moments.
They require a separate full-tail argument, such as an independently
proved bounded-test renewal or an explicitly recorded tail likelihood.
This is the scope correction already made in the unavailable FQR v2.

## Q6. What the estimate does and does not resolve

The result is an actual original-source, positive-age conditional
renewal estimate. It retains the entrance velocity and the new
epsilon^2 covariance reserve in one matrix inequality. It has no
source differentiability assumption and no hidden density hypothesis.

The observation width is epsilon^(1+sigma), and the lower covariance
is only epsilon^2. This tends to zero at fine observation. A merely
measurable monokinetic graph at an exact spatial point is not ruled
out by this estimate alone. No exact-x conditional rank, spatial
absolute continuity, same-carrier overlap, or native Holder estimate
is asserted.

The useful next interface is a separately justified physical current
or native source argument that retains Q12 across observations and
pays all large receiving marks. The unrestricted target remains open.
