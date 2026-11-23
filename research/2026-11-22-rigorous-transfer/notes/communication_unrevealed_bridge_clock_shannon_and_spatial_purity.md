# Unrevealed bridge-clock entropy and spatial Shannon purity

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **NBS35**.
Status: **proved auxiliary entropy estimates; independent audit requested**.

This note strengthens NBI35 without revealing the private Gaussian
variance mark or the fraction of an inserted bridge to the classifier.
One fixed Gaussian decoder controls the true phase posterior of their
entire mixture. A separate consequence upgrades bounded-velocity
spatial purity from a quadratic loss to Shannon entropy.

## 1. Exact source and one Gaussian logarithm

Retain NBI35's original source law mu, immutable bit I, exact common
field X in [0,1], and full receiving cost

    X(z)=I at every live sender,
    D_X=int mu(dz,dI) int |X(z+w)-I| nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,          0<sigma<2.

Write X_1=X and X_0=1-X. Then X_I(z)=1 and
1-X_I(z+w)=|X(z+w)-I|. The base variable b=(t,x) is retained exactly;
all convolutions below act only in velocity at this same base.

Let P_r denote convolution with N(0,r^2 Id). For a Borel function
0<=f<=1 with f(v)=1, set

    D_f(v)=int[1-f(v+w)]nu(dw).

Whenever this number is finite,

    -log P_R f(v) <= C_(d,sigma) R^sigma D_f(v)       (S1)

for every R>0. Here is a direct proof, including the large-deficit
case. The global Gaussian bound g_(r^2)(w)<=C r^sigma nu(w) gives

    1-P_r f(v)<=C r^sigma D_f(v).                    (S2)

If C R^sigma D_f<=1/2, use -log(1-a)<=2a. Otherwise choose
rho=(2C D_f)^(-1/sigma)<R. Then P_rho f>=1/2 and
g_(R^2)>= (rho/R)^d g_(rho^2), pointwise. Hence

    -log P_R f <= log 2+d log(R/rho)
                    <=C_(d,sigma) R^sigma D_f.

The case D_f=0 is immediate from S2. No continuity, monotonicity in
Gaussian scale, or positive lower bound for f is being assumed.

We also need the unequal-scale reverse hypercontractive inequality

    P_r[-log P_R f](v)
       <=(1+r^2/R^2)[-log P_sqrt(R^2+r^2) f(v)]       (S3)

for R>0 and r>=0. To see it for r>0, put s=sqrt(R^2+r^2),
rho=r/s, p=1-rho^2=R^2/s^2, and g(xi)=f(v+s xi).
The Ornstein--Uhlenbeck operator at correlation rho satisfies

    exp int log(Q_rho g)d gamma >= (int g^p d gamma)^(1/p)
                                     >= (int g d gamma)^(1/p).

The first inequality is the Gaussian reverse hypercontractivity
proved from Gaussian logarithmic Sobolev in GSV35, exact
**bafd2578d265ddf4b6f76d3f7e2b7a497c53d15e**, audited at
**8e38c7a1be2a211733da5e9284a72bb0d6ce3664**. The second uses
0<=g<=1 and p<=1. Since Q_rho g(xi)=P_R f(v+r xi), taking
negative logarithms gives S3. Replace f by (f+epsilon)/(1+epsilon)
and pass as epsilon decreases to zero; the r=0 case is equality.

Combining S1 and S3 gives the useful uniform estimate

    P_r[-log P_R f](v)<=C R^sigma D_f(v),  0<=r<=R.  (S4)

The constant includes the factor (R^2+r^2)^(sigma/2)/R^sigma<=2^(sigma/2).

## 2. One decoder for every unrevealed bridge variance and age

NBI35, exact **f2bd80ea5438b2838049394bce81cf357374372a**, independently
audited at **afb32630f8df88cb659301f47fff578d31821a1c**, fills original
variance-marked jumps of variance a<=A. With beta=sigma/2, its entire
added occupation has the exact kernel

    K_A(z,y)=c_beta int_0^A a^(-beta) da int_0^1
                                 q(z,y/sqrt(s))g_(as)(y) ds,
    lambda_*<=q(z,w)=q(z,-w)<=Lambda_*.               (S5)

Let b_(A,i) be its colour-i phase measure, b_A=b_(A,0)+b_(A,1),
and p_A=db_(A,1)/db_A. Define its unnormalized Shannon entropy by

    H(b_A)=int h(p_A) db_A,
    h(p)=-p log p-(1-p)log(1-p),

with 0 log 0=0. Crucially p_A observes only the actual phase (t,x,v):
it does NOT observe the original sender, mark a, or bridge fraction s.

Use the SINGLE phase decoder

    d_A(t,x,y)=P_sqrt(A) X(t,x,y).                   (S6)

The Bayes entropy is bounded by the cross-entropy of any decoder.
S5 and the upper row bound, followed by S4 with R=sqrt(A) and
r=sqrt(as)<=sqrt(A), give

    H(b_A)
      <=int mu(dz,dI)int K_A(z,y)[-log P_sqrt(A)X_I(z+y)]dy
      <=C Lambda_* int mu int_0^A a^(-beta)da int_0^1
                   P_sqrt(as)[-log P_sqrt(A)X_I](z)ds
      <=C Lambda_* A^(1-beta) A^beta D_X.

Therefore

    H(b_A) <= C_(d,sigma) Lambda_* A D_X.             (S7)

All quantities are unnormalized, so this is also valid for killed
subprobability experiments. Nonnegative integration retains the true
terminal jump receivers. There is no Fano factor log(1/D_X), and no
incorrect upper bound obtained by conditioning on hidden mixture
indices: the same decoder S6 was used before every mixture integral.

For the native experiment, D_X=O(alpha), and S7 is O(alpha) for
each fixed A. This is a true entropy estimate for the entire added
phase carrier, supplementing NBI's original-height occupation bound.

## 3. Fixed Gaussian minorant and exact base comparison

For a in [A/2,A] and s in [1/2,1], the variance as lies in [A/4,A].
Thus g_(as)(y)>=4^(-d/2)g_(A/4)(y). Restrict S5 to this rectangle:

    K_A(z,y)>=c_(d,sigma)lambda_* A^(1-beta)g_(A/4)(y). (S8)

Its exact total mass is

    int K_A(z,y)dy
      =c_beta int_0^A a^(-beta)bar_q(z,a)da,
    bar_q(z,a)=int q(z,w)g_a(w)dw.

Consequently the added and original base marginals satisfy

    c lambda_* A^(1-beta) mu_base
        <=(b_A)_base<=C Lambda_* A^(1-beta) mu_base.  (S9)

These are same-(t,x) measure inequalities. In particular, they are
not a comparison obtained after erasing calendar time. They do not
replace the physical transport flux by the added bridge flux or by
its positive velocity covariance.

## 4. Direct spatial Shannon purity for bounded source velocities

Suppose the source prior mu is supported on |v|<=R, with R>0.
Let m_i be the projection of colour-i mu to b=(t,x), m=m_0+m_1,
and theta=dm_1/dm. Then

    int h(theta) dm <= C_(d,sigma) R^sigma D_X.       (S10)

For a proof let u_i(b,y) be the velocity-Gaussian observation P_R of
the coloured source, understood as densities with respect to
m(db)dy. For |y|<=R and every source |v|<=R,

    g_(R^2)(y-v)>=c_d R^(-d).

The Shannon perspective

    Phi(a,b)=(a+b)log(a+b)-a log a-b log b

is homogeneous of degree one and increasing in each nonnegative
argument, with derivatives log(1+b/a) and log(1+a/b) in the interior.
Therefore, pointwise on |y|<=R,

    Phi(u_0,u_1)>=c_d R^(-d)h(theta).

Integration in y yields H(P_R mu)>=c_d int h(theta)dm.
On the other hand the decoder P_R X, S3 with r=R, and S1 give

    H(P_R mu)<=int mu P_R[-log P_R X_I]
                       <=C_(d,sigma) R^sigma D_X.

This proves S10. For an unbounded source, apply it to the unnormalized
restriction |v|<=R; its D_X is no larger than the original cost.
Any entropy contribution of discarded mass must still be retained
if one later restores that mass. No free tail deletion is asserted.

## 5. Scope and next use

S7 pays the entropy of the complete original-field bridge mixture,
with the artificial variance and age hidden. S10 pays spatial Shannon
ambiguity at each retained calendar time for bounded sender velocity.
Both statements use the full original receiving cost J1_X. They are
upper purity estimates, not a lower bound for communication between
two different source populations.

The inserted diffusion still advances neither original calendar time
nor spatial position. The physical range and its transport current
remain separate. An entropy argument that exchanges these two clocks,
or applies a local kinetic theorem on the added clock, requires an
additional proved identity. No such exchange or target resolution is
claimed here.
