# Same-prior padded channels can have arbitrarily large signed cross derivatives

Date: 2026-11-17 UTC. Author: /root/receiving_exit.
Identifier: **PCJ28**, version 1.
Status: exact auxiliary first-derivative diagnostic; independent audit
requested. It is not a realization of the full FND28 flow, an actual
zero-deficit color graph, or a target counterexample.

## 1. Question and conclusion

FND28 shows that generic positive finite-channel potentials do not close
the all-fine corner. A possible repair would be an extra identity or
estimate forced by the SAME prior and commuting observation channels.

There is indeed a common-prior representation of all coefficient
potentials, but it does not imply that their diagonal derivatives are
nonnegative or their cross derivatives commute. More strongly, even
after the positive RPS28 padding, no estimate of the form

    |partial_(eta_k)L_j|
       <=C [E+sum_l |partial_(eta_l)E|]                 (PCJ1)

can hold uniformly over positive Gaussian floors, for a structural C.
The same failure holds for the absolute curl
|partial_(eta_2)L_1-partial_(eta_1)L_2|.

We construct, from one positive smooth prior and one admissible full
even row, two disjoint finite mark channels for which

    E -> A^p>0,
    partial_(eta_j)E ->0,          j=1,2,
    partial_(eta_j)L_1 ->-infinity, j=1,2,
    L_2=p lambda E.                                    (PCJ2)

The evaluation points are in the INTERIOR of the positive auxiliary
parameter quadrant, not merely at its boundary. All label priors are
fixed before these auxiliary parameters vary.

This rules out particular simple cross-channel repairs. It does not
exclude a global cross-channel constraint using additional actual
physical-time identities, native color separation, or paid boundaries.

## 2. One smooth prior, one row and two actual finite mark cells

It suffices to use d=1 and free phase y=(x,v) in R^2, at physical time
s=0 so the kinetic mark is (0,z). Fix

    0<lambda<Lambda, 0<sigma<2, 0<p<1,
    epsilon in (0,1], tau>0, theta_1>0, theta_2>0.

The p may additionally satisfy the full WFD restriction
p<=2lambda/(lambda+Lambda); nothing below violates that restriction.
Fix a normalized Student density

    rho(y)=c_m(1+|y|^2)^(-m), m>1,
    w(y)=rho(y)^(1-p).

All derivatives of rho divided by rho are bounded; all derivatives
are integrable. The weight has a fixed lower logarithmic Hessian bound.
Neither rho nor the weight depends on the large integer k.

Set

    D_1={z:1<=|z|<=2}, D_2={z:3<=|z|<=4},
    E_(j,k)=k^(-1)D_j,
    A_(j,k)f(y)
       =int_(E_(j,k)) [f(y+(0,z))+f(y-(0,z))-2f(y)]/2
                                                 |z|^(-1-sigma)dz.

These are bounded finite-rate convolution generators and commute.
Define their strictly positive Fourier multipliers

    m_j=int_(D_j) (1-cos z)|z|^(-1-sigma)dz>0.

Thus A_(j,k)cos(kv)=-m_j k^sigma cos(kv).

Let

    qbar=(lambda+Lambda)/2, c=(Lambda-lambda)/4,
    q_1(y)=qbar-c cos(kv), q_2(y)=lambda.

These lie in [lambda,Lambda]. They are the EXACT cell labels of the
single full row

    q(y,z)=q_1(y) on E_(1,k), and lambda elsewhere.      (PCJ3)

The row is even in z and satisfies the same fixed ellipticity interval.
Its entire complement, including all small and large marks, is retained
at lambda. No new law with omitted tails is being used.

Choose an exponent b with sigma/2<b<sigma and put delta_k=k^(-b).
The original uncolored prior is the probability

    mu_k(dy)=rho(y)[1+delta_k cos(kv)]dy/Z_k,
    Z_k=1+delta_k int rho(y)cos(kv)dy.                   (PCJ4)

Take original colors mu_(0,k)=mu_(1,k)=mu_k/2, which can be obtained
from an immutable fair initial bit independent of the initial phase.
This particular color choice is intentional: the counterdiagnostic
tests general same-prior channel structure, not a separated native bit.

For every fixed k, PCJ3 and PCJ4 can also be realized at initial time by
a genuine kinetic law. Start with mu_k and an independent isotropic
stable process with multiplier lambda; interlace the additional
state-dependent jumps in E_(1,k) by a finite-rate proposal Poisson
process and thinning. Its proposal rate is finite for each k.
Then set X'=V and retain the original bit. This gives exactly PCJ3;
no existence theorem with uniform coefficient derivatives is needed.

## 3. Literal reference padding and common observation family

Use the positive Gaussian floor

    C_k=tau k^(-2) Id,  g_(2C_k),

and the commuting observation semigroup

    S_eta=g_(2C_k)*exp(eta_1 A_(1,k)+eta_2 A_(2,k)).

All arrays below use this SAME S_eta, original priors, and fixed labels.
Put

    P=S_eta mu_k, R=S_eta rho,
    P_0^epsilon=P_1^epsilon=U=B P+epsilon R,
    A=1/2+2epsilon, B=1/2+epsilon.

This is exactly RPS padding
P_i^epsilon=P_i+epsilon(P+R). Define the padded coefficient arrays by

    M_j=B S_eta(q_j mu_k)+epsilon lambda R,
    N_(0,j)^epsilon=N_(1,j)^epsilon=M_j.

Consequently lambda U<=M_j<=Lambda U, and the weighted affinity and
coefficient potentials become

    E=int w U^p,
    L_j=p int w M_j U^(p-1).                            (PCJ5)

For j=2, M_2=lambda U, so L_2=p lambda E identically.
In particular 0<=L_j<=pLambda E, with the usual lower bound as well.

Evaluate all first auxiliary derivatives at

    eta_(j,k)=theta_j k^(-sigma)>0.                     (PCJ6)

Although the evaluation point changes with k, for each k every label
and reference prior is fixed over the whole auxiliary family.

The added reference is convolved under the auxiliary flow exactly like
every other array. If a physical-time current is later attached, its
RPS static-reference compensator must still be included. No such
compensator is removed by this auxiliary derivative calculation.

## 4. Uniform elementary convolution estimates

At PCJ6 abbreviate S_k=S_eta, R_k=S_k rho,
H_k=S_k(rho cos(kv)), and

    a_*=exp[-tau-theta_1 m_1-theta_2 m_2]>0.

The convolution kernel of S_k is the law of k^(-1)W for an even
random vector W whose distribution is independent of k and has all
polynomial moments. It is a fixed Gaussian plus two finite compound
Poisson sums. Its characteristic function at the v frequency one
is exactly a_*.

Taylor expansion of the smooth Student amplitude, with its global
bounded relative derivatives and polynomial shift ratios, gives

    R_k=rho+O(k^(-2)rho),
    H_k=a_* rho cos(kv)+O(k^(-1)rho).                    (PCJ7)

The O constants are uniform in y. Evenness cancels the first Taylor
term in R_k. The same argument for the bounded cells gives

    A_(j,k)R_k=O(k^(sigma-2)rho),
    A_(j,k)H_k
       =-m_j k^sigma a_* rho cos(kv)
                                  +O(k^(sigma-1)rho).  (PCJ8)

In particular R_k and rho are uniformly comparable. Derivatives of
R_k of any fixed order have the same uniform relative bounds.
If a smooth function G_k has uniformly bounded derivatives through
order two, then |A_(j,k)G_k|<=C k^(sigma-2). This fact will be used
after self-adjointness to avoid treating a rapid oscillation in
absolute value against a smooth background.

Since every derivative of rho is integrable, integration by parts
gives, for every fixed M,

    int rho cos(kv)=O_M(k^(-M)),
    int rho cos(kv)^2 ->1/2.                            (PCJ9)

Thus the normalization Z_k changes the subsequent expansions by
arbitrarily high inverse powers of k. It remains part of the exact
definition PCJ4.

## 5. Affinity derivatives vanish

For brevity put D_j=A_(j,k). Commutation and the ordinary chain rule
give the exact formula

    partial_(eta_j)E=p int w U^(p-1)D_j U.              (PCJ10)

First temporarily regard delta in PCJ4 as a variable near zero.
At delta=0,

    U=A R_k.

The integral PCJ10 is O(k^(sigma-2)) by PCJ8 and the relative bounds.
Its first derivative in delta is also O(k^(sigma-2)).
For the term where D_j hits H_k, use self-adjointness to move D_j
onto the smooth bounded factor w(A R_k)^(p-1). Its first two
derivatives are uniformly bounded, so PCJ8's smooth bound applies.
The remaining first-variation term contains D_j R_k directly.

The second delta derivative of PCJ10 is bounded by C k^sigma.
Indeed U is uniformly comparable with rho, its delta derivative is
bounded by C rho, and the finite-rate operator D_j applied to any
of the involved density arrays is bounded by C k^sigma rho.
Weighted products then integrate to a structural constant.

Taylor's theorem, including the harmless Z_k normalization, proves

    |partial_(eta_j)E|
       <=C[k^(sigma-2)+delta_k^2 k^sigma].              (PCJ11)

Since sigma<2 and 2b>sigma, both terms tend to zero.
Also U/rho tends pointwise uniformly to A, so E tends to A^p.

## 6. A coefficient-potential derivative diverges negatively

The exact formula for the first potential is

    partial_(eta_j)L_1
       =p int w [(D_j M_1)U^(p-1)
                     +(p-1)M_1 U^(p-2)D_j U].         (PCJ12)

At delta=0, let D=B qbar+epsilon lambda. Then

    U=A R_k,  M_1=D R_k-B c H_k.                       (PCJ13)

The value of PCJ12 at delta=0 is O(k^(sigma-2)).
For its first term, move D_j onto the smooth background
w(A R_k)^(p-1); the second term already contains D_j R_k.
This step is important: the high-frequency part of M_1 is not
mistakenly charged its absolute k^sigma rate against a constant.

Differentiate PCJ12 with respect to delta at zero. Up to the
arbitrarily small normalization correction,

    partial_delta U=B H_k.

Terms involving D_j R_k cost O(k^(sigma-2)). The term containing
D_j(partial_delta M_1) paired with w(A R_k)^(p-1) has the same bound
by self-adjointness, regardless of its constant and cos(2kv) parts.
The only leading terms are therefore

    p(p-1) int w (A R_k)^(p-2)
           [(D_j M_1) B H_k+M_1 D_j(B H_k)].

Substitute the oscillatory component -B c H_k from PCJ13.
PCJ7--9 show that the leading coefficient is

    -K_j k^sigma+o(k^sigma),
    K_j=p(1-p)B^2 c A^(p-2) m_j a_*^2>0.              (PCJ14)

There are two equal cosine-square contributions. Their factor two
is canceled by int rho cos(kv)^2 ->1/2.

As in Section 5, the second delta derivative of PCJ12 is bounded
by C k^sigma, using U comparable with rho and the finite-rate
bound on all density arrays. Hence

    partial_(eta_j)L_1
       =-K_j delta_k k^sigma
         +o(delta_k k^sigma)
         +O(k^(sigma-2)+delta_k^2 k^sigma).             (PCJ15)

The displayed errors are lower order than delta_k k^sigma because
b<sigma<2 and delta_k tends to zero. Since b<sigma,

    partial_(eta_j)L_1 ->-infinity, j=1,2.

Together with L_2=p lambda E and PCJ11, this proves PCJ2.
In particular

    partial_(eta_2)L_1-partial_(eta_1)L_2 ->-infinity,

and PCJ1 cannot hold with a structural constant.

## 7. Exact common-prior representation and limits of the diagnostic

For any positive two-color arrays obtained from one prior, write
R(P)=(P_0P_1)^(p/2) and E=int wR(P).
The measure on (i,latent state,y) with density

    [w(y)R(P(y))/(2E)] * P_i(y)^(-1)
                        S_eta(y,dzeta)mu_i(dzeta)dy

has total mass one. The exact coefficient potential satisfies

    L_j=p E times its expectation of the fixed label q_j.   (PCJ16)

Thus all labels are averaged under the SAME escort measure.
For padded arrays, include the two added priors and their reference
label lambda in this same statement. This is a real compatibility
constraint; it is not independent choices of posterior laws.

PCJ3--15 satisfy that constraint and show that its derivatives can
nevertheless vary rapidly as the observation floor decreases.
Bounded first variations in RPS28 control specified SIGNED SOURCES,
not the derivative of every latent coefficient expectation with
respect to each observation channel.

This does not prove the whole FND28 vector field is realizable.
It does not provide a family stationary under the physical kinetic
evolution, a separated original bit with vanishing native deficit,
or failure of the target Holder estimate. The initial fair bit here
has maximal overlap. Native bit separation or actual physical-time
relations might impose a stronger global condition; this calculation
does not test such an additional premise.

What is excluded is a proposed closure based only on diagonal
monotonicity, vanishing curl, or an observation-floor-uniform
first-derivative bound by E and its first derivatives, even when
the finite channels and the RPS reference are derived from one prior.

## Dependencies and next question

WFD28 v1, blob 545381dd1254d0f655763ce4c9d4eab0ecba59da,
supplies the definitions of E and L. RPS28 v1, blob
2c59307f40489142159437438eb8b049ea892435, supplies the exact
positive common reference convention. FND28 v1 motivates the
question but is not used as a premise of this construction.

The next useful additional condition must retain genuine physical
evolution or native color separation, or directly price a partially
fine boundary. Generic bounded label expectations do not suffice.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
