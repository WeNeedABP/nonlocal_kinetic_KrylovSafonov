# A forward height Bregman remainder pays a geometric posterior-test change

Date: 20 November 2026. Author: `/root/native_challenge`.
Identifier: **HBT34**.
Status: exact finite-channel inequality, a full-test counterdiagnostic,
and an arbitrary-test single-mark bound. This does not identify a
physical source with a residual operational source.

## 1. One observer, two height fields

Fix the SAME latent priors mu_i and positive observation K in both
experiments. Let u_i,m_i>0, F(u)=u^(-p), p>0, and define

    a_i=K[F(u_i)mu_i], b_i=K[F(m_i)mu_i],
    E(y)=sqrt(a0a1), E_b(y)=sqrt(b0b1),
    T_i(a)=E/(2a_i), T_i(b)=E_b/(2b_i).

The pointwise observed-height Bregman density is

    B(y)=E_b-E-sum_i T_i(a)K[F'(u_i)(m_i-u_i)mu_i].    (HBT1)

Its integral is the full positive entrance Bregman from SP/HC.
Begin at bounded positive heights, where every displayed derivative
is integrable; later positive/integrable limits retain their actual
hypotheses.

For 0<=theta<=1 define the geometric tests

    T_i^theta=T_i(a)^(1-theta)T_i(b)^theta,
    D_theta(y)=sum_i a_i T_i^theta-E>=0.               (HBT2)

Their product is exactly T_0^theta T_1^theta=1/4. The sign in HBT2
is AM--GM, since the product of a_i T_i^theta is E^2/4.

For the FULL power range p>0,

    (p+1)D_theta(y)<=B(y),
                   0<=theta<=1/(p+1).               (HBT3)

Thus the full base-frame height remainder pays a genuine change of
the nonlinear posterior test. For small p the admissible theta is
close to one. No root-capacity or unweighted source norm occurs.

## 2. Exact proof and a stronger intermediate bound

Let pi_i be the source posterior with weight F(u_i), and put

    beta_i=b_i/a_i=E_(pi_i)[(m_i/u_i)^(-p)],
    x_i=E_(pi_i)[m_i/u_i]>=beta_i^(-1/p).

The last inequality is Jensen. Set

    k=sqrt(beta0 beta1),
    t=sqrt(beta1/beta0), x=log t.

Since a_i T_i(a)=E/2, HBT1 gives

    B/E=k-(p+1)+(p/2)(x0+x1)
       >=k-(p+1)+p k^(-1/p)cosh(x/p).                (HBT4)

Minimizing the final expression in k>0 gives
k=cosh(x/p)^(p/(p+1)) and the sharper lower bound

    B/E>=(p+1)[cosh(x/p)^(p/(p+1))-1].               (HBT5)

Meanwhile D_theta/E=cosh(theta x)-1. Convexity of log cosh and its
value zero at zero imply

    cosh(x/(p+1))<=cosh(x/p)^(p/(p+1)).

Monotonicity in |theta x| proves HBT3. Also, from the power series
cosh(cz)-1<=c^2(cosh z-1) for 0<=c<=1, one obtains

    D_theta<=theta^2(p+1) B,
                   0<=theta<=1/(p+1).               (HBT6)

All identities are pointwise in the output. They can be multiplied
by any nonnegative output weight and integrated with the same source
and channel. That statement does not allow changing either prior or
the physical/operational carrier.

## 3. Full posterior replacement is not paid uniformly

No constant C_p can bound D_1 by C_p B for all positive heights,
even for a one-point latent source and one-point observation.
Here is an exact example satisfying u_i,m_i>=1.

For t>1 put

    k=cosh((log t)/p)^(p/(p+1)),
    u0=u1=(t k)^(1/p), m0=t^(2/p), m1=1.

Then a0=a1=(t k)^(-1), beta0=k/t, beta1=k t, and Jensen in HBT4
is equality. Thus

    B/E=(p+1)(k-1),
    D_1/E=cosh(log t)-1.

As t increases, k has order t^(1/(p+1)), whereas cosh(log t) has
order t. The ratio D_1/B tends to infinity as t^(p/(p+1)).
This refutes a GENERIC full-test transfer from the forward Bregman
alone. It is not a native sharp-height family or a target counterexample.
The geometrically interpolated transfer in HBT3 remains valid.

## 4. An exact arbitrary-test common Gaussian inequality

Let positive tests S_0(y),S_1(y) obey S_0S_1=1/4, without assuming
they are the first variations of the present populations a_i.
At one fixed common Gaussian physical mark define the source-subtracted
pairing A_G(S) by ULR9 with S in place of T. Its scalar PH4 lower bound
is

    (p+1)int dy G(dw) sum_i a_i(y)S_i(y)[c_i(y,w)-1],
    c_i=[S_i(y+D w)/S_i(y)]^(1/(p+1)).

Since c0c1=1 and (a0S0)(a1S1)=E^2/4,

    sum_i a_i S_i c_i>=E,

so

    A_G(S)>=-(p+1)int [sum_i a_i S_i-E]dy.            (HBT7)

For S=T^theta from HBT2--3,

    A_G(T^theta)>=-int B,  theta<=1/(p+1).            (HBT8)

The exact scalar LHG remainder may still be retained in this argument.
HBT7 is a SINGLE normalized mark statement. Multiplication by a finite
Q-band pays that band's ACTUAL rate. Applying its negative constant
bound over an infinite stable Q-rate is invalid: small-Q cancellation
in the unbounded-rate action must be retained before integration.

Moreover S is now an arbitrary test. It is not automatically the
derivative of the original physical entropy, and replacing an entropy
chain by it would create its own test/time derivative terms. HBT8 is
an estimate of a declared pairing, not a replacement signed rectangle.

## 5. Exact relevance and remaining source mismatch

The height Bregman can transport most of a posterior test when p is
small, provided the channel, latent centres and priors are held fixed.
That is a concrete source-sensitive alternative to bounding posterior
changes by a square root of an unweighted capacity.

At a finite height entrance the target test is T_i(K_C F(m)), in the
BASE observer C. It is not automatically the test in the enlarged
incoming covariance, nor the test at a later residual bridge fraction
with moved centres. The latter changes still need their own frame and
chronological argument. HBT3 also does not multiply an entrance source
by a missing inverse-age or independent Gaussian mark rate. Those
precise transfers remain the next mathematical obligation.
