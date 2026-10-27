# The recent-reset entropy premise is a conditional information-rate estimate

Date: 2026-10-27. Author: `/root`.
Status: complete elementary identity and conditional criterion. The actual
stable-characteristic estimate identified below remains OPEN. This sharpens
RPT's next executable test; it is not a new target resolution.

## RIC1. Normalize one fixed actual law and physical observation interval

Use ONE fixed finite-q actual reset law from RPT. Let U be independent
uniform time in [t0,T], t0>0, and restrict 0<h<t0. Write

    B_h=1_(age at U<h),       Y=(U,X_U),       mu=Law(Y),
    p_h=P(B_h=1)=1-exp(-qh),   m_h=p_h/h,
    a_h(y)=P(B_h=1|Y=y),      f_h(y)=a_h(y)/h.

The deterministic Poisson reset compensator gives the stated probability
on every interval (t-h,t], t>=t0. Before-first-reset exclusion is automatic
in this event. U is observed exactly, and P(B_h=1|U)=p_h is constant, so
I(B_h;Y)=I(B_h;X_U|U). Here I denotes ordinary mutual information, not the
immutable binary tag used elsewhere in the repository.

This mu is a probability normalization of the restricted projected
occupation. Relative to it, the conditional laws mu_1=Law(Y|B_h=1) and
mu_0=Law(Y|B_h=0) have densities a_h/p_h and (1-a_h)/(1-p_h).

## RIC2. Exact entropy identities and quantitative equivalence

Use natural logarithms and relative entropy D. Direct substitution gives

    int f_h log(f_h/m_h) dmu =m_h D(mu_1||mu).          (RIC2.1)

All identities use 0 log0=0. They are valid as extended nonnegative
relative-entropies; for each fixed h the densities are bounded, so the
quantities here are in fact finite. Binary mutual information decomposes as

    I(B_h;Y)=p_h D(mu_1||mu)+(1-p_h)D(mu_0||mu).       (RIC2.2)

Since dmu_0/dmu<=1/(1-p_h),

    0<=(1-p_h)D(mu_0||mu)
       <=-(1-p_h)log(1-p_h)<=p_h.                     (RIC2.3)

Therefore

    p_h D(mu_1||mu)<=I(B_h;Y)
                  <=p_h[D(mu_1||mu)+1].             (RIC2.4)

As h decreases to zero, m_h tends to q>0. It follows that a uniform
bound on (RIC2.1) is EQUIVALENT to the law-dependent information estimate

    I(B_h;X_U|U)<=C_q p_h=O_q(h).                    (RIC2.5)

It is also equivalent to a uniform bound on int f_h log_+(f_h)dmu:
int f_h log f_h =m_h D(mu_1||mu)+m_h log m_h, and the negative
part of z log z is at most1/e pointwise. The bounded mass m_h and its
positive limit justify both implications, including q<1.

A bound in (RIC2.5) therefore implies uniform integrability of f_h by the
superlinear entropy criterion. RPT then pays Borel base tests in its weak
Palm limit. On this positive-time interval it yields full conditional
velocity support and, under PSH's bounded-test hypotheses, projected
absolute continuity. Uniform entropy is sufficient for RPT's UI premise;
no converse from arbitrary UI to entropy is asserted.

## RIC3. The precise gap in the elementary bound

Without using any retained stable dynamics, binary entropy only gives

    I(B_h;Y)<=-p_h log p_h-(1-p_h)log(1-p_h)
                    =O_q(h log(1/h)).                (RIC3.1)

After division by p_h, this loses log(1/h), and hence does NOT prove
(RIC2.5), the projected entropy bound, or RPT's UI. RPT's free-reset example
with a singular initial spatial law shows that finite genuine Gaussian
resets and strong spatial Frostman bounds alone cannot pay the premise.
That example omits the original stable lower bound.

The next concrete estimate to attempt is (RIC2.5) using that original
nondegenerate predictable stable component: show that the present position
reveals at most O(h) information about whether a reset happened in its last
h units of physical time. The rate constant may depend on the fixed q and
law at this auxiliary stage. Even success here yields only fixed-law
projected absolute continuity; the separate spatial-label overlap or
changing-q trace in FRTC/CPO remains to be proved.
