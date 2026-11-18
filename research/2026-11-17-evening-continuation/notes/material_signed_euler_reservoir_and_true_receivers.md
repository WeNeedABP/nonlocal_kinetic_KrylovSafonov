# A signed Euler reservoir can retain the full stopped population

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **SER28**, version 1.
Status: exact finite-removal and native-reservoir input; independent audit
requested. The signed functional's propagation current is NOT proved.

## 1. A finite receiving secant, with its actual derivative

For 0<p<=1/2 let

    R(P_0,P_1)=(P_0+P_1)^(1-2p)(P_0P_1)^p,
    beta_i(P)=partial_(P_i)R(P).

For P_i>0 and arbitrary 0<=nu_i<=P_i,

    R(P)-R(P-nu) <=p^(-1) sum_i beta_i(P)nu_i.       (SER1)

The derivatives are taken at the full population P, not at the
post-removal population. This includes a complete removal of either
coordinate, where the latter derivative could be singular.

Proof. Put alpha_i=nu_i/P_i and m=max(alpha_0,alpha_1).
Monotonicity and degree-one homogeneity give

    R(P-nu)>=(1-m)R(P).

With u_i=P_i/(P_0+P_1), the exact Euler formula gives

    sum_i beta_i nu_i/R
       =(1-2p)sum_i u_i alpha_i+p(alpha_0+alpha_1)
       >=p m.

This proves SER1. Cases with a zero coordinate follow by the finite
inequality's natural monotone limit; no infinite derivative is used as
a finite number.

## 2. The entire actual stopped output measure may be kept

At a declared terminal observation let P_i be the densities of the
ENTIRE stopped color populations, including every true receiver. Write

    P_i=P_i^alive+P_i^dead.

Let J_i be a nonnegative path feature, and let N_i be its actual
output-weighted density. Suppose J_i>=1 on every dead receiver. Then

    N_i>=P_i^dead,

and the signed Euler functional

    S(P,N)=R(P)-p^(-1)sum_i beta_i(P)N_i              (SER2)

obeys the pointwise bound

    S(P,N)<=R(P^alive).                              (SER3)

Indeed apply SER1 with nu=P^dead and use beta_i>=0.
The signed functional may be negative. No positive part is silently
inserted into its evolution.

This is an exact way to keep the actual stopped terminal measure in the
Euler normalization. EGE28's entropy and critical-moment estimates
therefore apply to beta_i(P) under this full output population. They do
not have to be applied to a live-risk density while evaluating the test
on omitted receivers.

The algebra permits arbitrary positive output kernels, including a
mixture of Gaussian covariances indexed by true stop time. If a PKC test
is itself stopped, its covariance and clock must stop with it. Replacing
that observation afterwards by a common final covariance is a separate
operation and is not authorized by SER3.

## 3. A native power-deficit reservoir and its exact cross structure

Let 0<=u<=1 be an actual bounded native submartingale, with continuous
increasing compensator K. Put d=1-u, a nonnegative supermartingale.
For 0<theta<1 and a declared near-cap threshold eta in (0,1), define

    J=(d/eta)^theta.

Then J is a nonnegative supermartingale. Stop at the first true entry
d>=eta (or any equivalent crossing convention with the actual limiting
receiver retained). At that receiver J>=1; the same statement holds
when an initially bad point is stopped at time zero.

If E d_0<=epsilon, concavity yields

    E J_0<= (epsilon/eta)^theta.                     (SER4)

The singular endpoint d=0 is legal by monotone regularization of the
concave function; a nonnegative supermartingale started at zero remains
zero. Its full jump concavity remainder is favorable. The exact native
power chain rule also gives

    theta E int d_(s-)^(theta-1) dK_s
                                      <=E d_0^theta, (SER5)

whenever the integral is interpreted through positive regularization.
All nonnegative concavity-remainder terms have been retained or dropped
only in the favorable direction.

On d>0 the infinitesimal curvature ratio is

    (J')^2/(-J'')=theta J/(1-theta).                  (SER6)

This is the potential benefit of this reservoir: it is a relative
small-theta ratio. Its unweighted initial mass is weaker than that of a
linear deficit or 1-u^k, and that weakness is not concealed.

For a nonnegative scalar kernel ratio G and a receiver ratio x=d'/d,
the exact unrestricted Young envelope is

    sup_(x>=0) [G x^theta-1-theta(x-1)]
                =(1-theta)[G^(1/(1-theta))-1].       (SER7)

The maximum is attained at x=G^(1/(1-theta)).
Formula SER7 is finite-edge algebra, not a Gaussian upper-clock theorem.
For full stable marks a Gaussian ratio can be arbitrarily large;
there is no pointwise global upper Gaussian comparison here. A useful
application must retain the genuine signed receiving value or another
full-tail mechanism.

## 4. Coarse and fine implications, with their precise conditions

If at an initial observation one has the pointwise density domination

    N_i<=r P_i,

then Euler homogeneity gives

    S(P,N)>=(1-r/p)R(P).                             (SER8)

Thus r=o(p) preserves a positive coarse face. A bound only on the total
mass int N_i does NOT imply SER8 pointwise and is not substituted for it.

If near-cap killing leaves original colors with the proven raw spatial
separation, SER3 bounds the terminal signed functional above by the
actual live Gaussian fine face. Its true dead contribution has already
been paid by the reservoir in this algebraic comparison.

For a final fixed dual gradient beta^*, concavity and homogeneity also
give

    sum_i beta_i^*(y) P_i^initial(y)>=R(P^initial(y)).

Together with pointwise initial N domination this gives the analogous
coarse lower bound for that fixed signed test. It does not prove a
current inequality for the fixed test.

## 5. The remaining dynamic obligation

Differentiating S(P,N) creates derivatives of beta(P), including genuine
mixed current terms. EGE terminal entropy does not remove them.
Alternatively, freezing a final beta gives a genuine PKC phase test,
but its elementary linear kernel clock is not automatically GFC's
small-p entropy clock.

There is also no claim that multiplying a fixed phase test by J or by a
live coordinate preserves a submartingale property. SER6--7 identify the
exact relative curvature and full-mark envelope that such an argument
would have to use.

Consequently SER1--8 repair a receiving/normalization interface only.
They do not establish the missing native signed propagation theorem or
the authoritative Holder conclusion.

Sources: BSH/SBR bounded native coordinates; NTE28 v1
`2e852ea208ba6e584b5c29e85033314994668c4b`; EGE28 v1
`32b8f595131a6c3a2f670c681406d44cdedff045`.
All finite secants and scalar envelopes are derived above.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
