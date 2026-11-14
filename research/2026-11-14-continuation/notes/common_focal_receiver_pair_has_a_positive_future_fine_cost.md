# A common focal receiver pair has a positive future fine cost

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **PCL**, version 1.
Status: proved actual original-q future-cost lower bound and exact
consequence for MCF's accepted source. Independent audit requested.
This is not a counterexample to the mathematical target.

A pair of opposite-bit physical receivers on one raw focal manifold
cannot both have small COMPLETE future fine cost. The full displacement
term in MCF is essential: it removes any initial-velocity restriction.
The resulting lower bound makes the rejected reaction quantitative.
In particular MCF's gate necessarily accepts no pairs in most of a
long prefix on horizons with bounded initial cost.

## 1. Exact objects and numerical exponent condition

Use MCF v1, including its original-q future costs K_i^T, complete
instantaneous classifier costs b_i^T, terminal prefix M, and the
same original spatial decoder theta_alpha. Let the level-separation
scale satisfy

    d_z>=c_d exp(-c_sep z),  0<c_sep<1,                 (PCL1)

and choose its structural factor so that the two good level sets
are separated by at least 3d_z. MCF's complete cost is

    b_i^T(t,x,v)=m_tau 1_{|theta_alpha(t,x)-i|>b alpha z}
             +int C_tau(y)1_{|tau(v+y)|>d_z}dy.         (PCL2)

All statements are within the original valid alpha z range. Empty
good level sets cause no problem: the corresponding bad indicator
is identically one.

Write kappa_kin=1+1/sigma. Fix any b_*>1 with

    c_sep b_*<kappa_kin.                              (PCL3)

At the native LFB/PBF choice c_sep=1/4, one may take b_*=3;
in particular the genuinely positive-age band [2z_b,3z_b] is
legal because 3/4<1+1/sigma. For a generic c_sep<1, no assertion
that [2z_b,3z_b] is legal is made without PCL3. One can choose
1<a_*<b_*<kappa_kin/c_sep instead.

Fix a birth time t_b, horizon T, and tau_b=T-t_b with
z_b=log(tau_*/tau_b). Let two actual physical receiver states obey

    x_0+tau_b w_0=x_1+tau_b w_1=f.                    (PCL4)

There is NO bound on w_0,w_1 and no equality of x_0,x_1 assumed.
The two bits are 0 and 1 respectively. Each state is continued
under the same original even stable-comparable q family used
in MCF3, with independent copies if a joint coupling is needed.

## 2. A uniform full-tail event for the actual continuation

For an original-even q process over an interval of length h,

    P_(t,x,w){sup_(0<=s<=h)|V_(t+s)-w|>r}
                                            <=C h r^(-sigma). (PCL5)

This elementary maximal estimate is uniform in the starting phase
and in the adapted coefficients. To verify it, split marks at
r/2. Their large part has rate at most C r^(-sigma), while the
truncated compensated martingale has quadratic variation at most
C h r^(2-sigma). Doob's inequality pays its maximum. Original
evenness cancels each annular compensation drift. No large mark
is deleted from the process; its event is included in PCL5.

Take h=tau_b and r=R tau_b^(1/sigma). Choose R structurally large
so that the two independent copies jointly satisfy

    E_b={sup_(t_b<=s<=T)|V_s^i-w_i|
                         <=R tau_b^(1/sigma), i=0,1}  (PCL6)

with probability at least 7/8. For sufficiently large structural
z_b, R tau_b^(1/sigma)<=1. The Student ground has bounded relative
logarithmic derivative, and hence on E_b

    g(V_s^i)/g(w_i)>=c_g>0,  i=0,1,                  (PCL7)

uniformly even for arbitrarily large initial velocities. This is
the actual endpoint ground ratio in MCF3, not a changed future
law or an omitted Feynman--Kac factor.

The raw focal coordinate of either actual descendant is

    F_s^i=X_s^i+(T-s)V_s^i.

Integration by parts, or the exact kinetic integral equation,
gives the pathwise identity

    F_s^i-f
       =(T-s)(V_s^i-w_i)+int_(t_b)^s(V_r^i-w_i)dr.     (PCL8)

Consequently |F_s^i-f|<=R tau_b^(1+1/sigma) on E_b.
This bound is independent of w_i. It uses actual trajectories,
not a free-flight replacement of the dynamics.

## 3. The complete classifier cost has a positive pair value

Fix a future z_s with

    z_b<=z_s<=min(b_*z_b,M).                          (PCL9)

By PCL1 and PCL3, after increasing the structural starting z_b,

    R tau_b^(1+1/sigma)<=d_(z_s)/16.                  (PCL10)

Independently sample Y_s^i from the probability density
C_(tau_s)/m_(tau_s), for each of the two copies. The centered
reference has a uniformly bounded positive moment, with all
tails retained. Since c_sep<1,

    P{|tau_s Y_s^i|>d_(z_s)/16}
                 <=C exp[-p(1-c_sep)z_s],             (PCL11)

for some fixed p>0. At all sufficiently large structural z_b,
both these reference events and E_b therefore hold with joint
probability at least 3/4.

On this joint event the two full reference outputs

    O_s^i=F_s^i+tau_s Y_s^i

are within d_(z_s)/4 of one another. If both paths had zero bad-
level indicators in PCL2 and zero displacement indicators
1_{|tau_s(V_s^i+Y_s^i)|>d_(z_s)}, then

    |X_s^0-X_s^1|<=2d_(z_s)+d_(z_s)/4<3d_(z_s),

contradicting separation of the opposite good theta level sets.
Thus at least one of these FOUR nonnegative indicators is one.

Using m_(tau_s)>=m_->0 and the lower endpoint ground ratios on
the SAME event gives the uniform bound

    sum_(i=0,1) E^q_(t_b,x_i,w_i)
        [g(V_s^i)/g(w_i) b_i^T(s,X_s^i,V_s^i)]>=c_*>0. (PCL12)

For clarity, couple the two paths and reference draws only to
prove this sum inequality. Its left side is exactly the sum of
the two original one-particle expectations. If G_i=g(V_s^i)/g(w_i)
and e_i is the sum of that path's two indicators, then
G_0 e_0+G_1 e_1>=min(G_0,G_1)(e_0+e_1). This proves PCL12
without assuming independence of the ground weights and errors.

The full displacement cost is decisive here. If initial |w_i|
is huge, one cannot assert X_s^i is close to f. Instead the
displacement alternative in PCL2 is retained and pays the pair
inequality. No initial-velocity tail has been discarded.

## 4. Positive future fine cost of every common-focal pair

Integrate PCL12 over the interval PCL9 using ds/(T-s)=dz_s.
The exact MCF3 definitions give

    K_0^T(t_b,x_0,w_0)+K_1^T(t_b,x_1,w_1)
       >=c_* min((b_*-1)z_b,M-z_b)
       >=c_*' min(z_b,M-z_b).                        (PCL13)

Constants may depend on the fixed b_* and the structural data,
but not on alpha,M,the receiver pair, or its velocities. At
c_sep=1/4 and 3z_b<=M, restricting the integral to the strictly
positive-age band [2z_b,3z_b] also gives the simpler

    K_0^T+K_1^T>=c z_b.                              (PCL14)

This is an actual future two-receiver lower bound. It differs
from PBF15's present-time classifier tradeoff and from TWR's
future curvature/transport potential: it uses MCF's COMPLETE
fine-classifier cost and the true original q continuation.
No missing curvature source boundary from TWR is removed.

## 5. Exact consequence for MCF's cost gate

MCF accepts a pair only where

    K_i^T(t_b,x_i,w_i)<=e_i(t_b,T)+epsilon, i=0,1.

Thus if

    e_0(t_b,T)+e_1(t_b,T)+2epsilon
                        <c_*' min(z_b,M-z_b),         (PCL15)

there is NO acceptable opposite-bit pair on ANY raw focal
manifold f. The conditional acceptance factors satisfy
a_0(f)a_1(f)=0 a.e., and consequently

    T_acc=0,   T_rej=T_chi.                           (PCL16)

This is stronger than a small-acceptance probability. Renormalizing
accepted conditional receivers by 1/a_i cannot restore raw balance
when PCL15 holds, since there is no common output with two positive
acceptance masses. The same conclusion holds for any coupled
selection whose two receiver costs have the stated pointwise caps.

MCF14 also bounds its mean costs at every time, not just their
integrated running cost. MCF13 and epsilon log M<=C give

    e_0(t,T)+e_1(t,T)
       <=C [E_initial(T)/P+1],                        (PCL17)

where E_initial=sum_i int K_i^T(t_0)dmu_i^0. Its horizon integral
is bounded by MCF6. For any L>0, outside a horizon set of measure
at most C/L one has E_initial(T)/P<=L. On these horizons, for a
structural C_1 and all z in the central interval

    C_1(L+1)<=z<=M-C_1(L+1),                          (PCL18)

the accepted source is identically zero, provided the interval
is nonempty and lies after the structural start. Thus most of
a sufficiently long fine prefix rejects the ENTIRE reaction
on this large set of horizons.

This does not say that T_chi is large enough to obstruct every
other closing argument. It says precisely that MCF's gate cannot
be treated as retaining the full reaction-canceling source while
also retaining its fine budget.

## 6. A general raw-balance work inequality

More generally let a physical paired source have identical raw
focal color marginals of mass density b(f), and let its receivers
be continued under the same original q used in K. Any coupling
of the two conditional receiver laws at each common f obeys
PCL13. Hence its total receiving-g future-cost work satisfies

    sum_i int g(W)K_i^T(t,x,W)dB_i
       >=c_*' min(z,M-z) int b(f)df.                  (PCL19)

For the full RWB candidate b=beta a_post lambda, this is

    W_birth(K)>=c_*' beta min(z,M-z) T_chi.             (PCL20)

In the bulk z<=M/2 it is c beta z T_chi. Uniform per-color
deaths subtract exactly beta T_chi(e_0+e_1). Thus the full NET
future-cost work is bounded BELOW by

    beta T_chi[c_*' min(z,M-z)-e_0-e_1].               (PCL21)

This gives a quantitative actual-work interpretation of the
selected receiver term. It is not an upper bound on rejected
reaction, and does not establish a completed native contradiction.

Exact dependencies read: MCF `6089f1d8d659daccad4dc4132495015b6910bfac`;
PBF `c65ed5b181a2645abd1972f3d22c02e31f07d820`;
RWB `f1dcea6c868fc8876b22889db10fe117d922fe9a`;
TWR v2 `4b2132a1ae924d5887b398cfcce46e04a8762d51`;
and LFB v2 `c70dd6a3dca90da8b3718f11048982872a779bbe`.

Provenance: /root proposed a positive future-cost test for two
common-focal receivers. The full-displacement completion, uniform
unbounded-velocity treatment, endpoint-sensitive min(z,M-z) bound,
and zero-acceptance consequence were derived here. Root checked
the separation/noise exponent and requested its explicit statement.
No deterministic free-flight or zero-age trace is substituted for
the actual future laws in this proof.
