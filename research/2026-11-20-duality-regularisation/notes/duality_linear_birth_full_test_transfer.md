# Small inverse powers: a complete linearized birth pays the full posterior test

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **LBT34**.
Status: exact finite-channel inequality. The two required positive
reserves must actually occur on the same declared carrier in an
application. No physical-to-operational transfer is implicit.

This builds on HBT34,
`challenge_height_bregman_interpolated_test_transfer.md`, exact blob
**ac689516dd45eeec3d54fef49c1499d058e94a05**, independently audited in
**530c5ec3582b1839b594c2c0e3571193749c10a2**. HBT shows that the forward
height Bregman alone pays a tempered test, but cannot pay the full test.
Adding the actual population-concavity remainder changes that conclusion
for precisely the useful small-power range.

## 1. Exact decomposition at one common observer

Fix the SAME positive observation K and latent priors mu_i for two
positive height fields u_i,m_i. Let F(u)=u^(-p), p>0, and put

    a_i=K[F(u_i)mu_i],     b_i=K[F(m_i)mu_i],
    E=sqrt(a_0a_1),       E_b=sqrt(b_0b_1),
    T_i(a)=E/(2a_i),      T_i(b)=E_b/(2b_i).

All expressions below are pointwise in the output. Define

    B_height=E_b-E-sum_i T_i(a)K[F'(u_i)(m_i-u_i)mu_i],
    D_pop=sum_i T_i(a)b_i-E_b,
    A_lin=sum_i T_i(a)K[D_F(m_i,u_i)mu_i].            (LBT1)

Then, exactly,

    A_lin=B_height+D_pop.                            (LBT2)

Both terms on the right are nonnegative. B_height is the joint-height
Bregman, while D_pop is the concavity/dual remainder of the population
Hellinger functional. They are different reserves, not two names for
the same scalar curvature. A_lin is a source tested by the OLD actual
first variation T(a).

The desired FULL forward posterior-test mismatch is

    D_full=sum_i a_i T_i(b)-E>=0.                    (LBT3)

For 0<p<=1 it satisfies

    A_lin >=(p+1)E[(1+D_full/E)^(2/(p+1))-1]
            >=2D_full.                               (LBT4)

The first inequality supplies a superlinear improvement when p<1.
It is homogeneous in the populations and does not require bounded
likelihood ratios or an unweighted source budget.

## 2. Proof and exact power threshold

Write beta_i=b_i/a_i, use the source posterior weighted by F(u_i),
and let r_i=m_i/u_i. Jensen gives

    E_(pi_i)r_i >= beta_i^(-1/p).

Put `k=sqrt(beta_0 beta_1)` and
`x=(1/2)log(beta_1/beta_0)`. Since a_i T_i(a)=E/2,

    A_lin/E
      >=k cosh x-(p+1)+p k^(-1/p)cosh(x/p).          (LBT5)

The minimizer in k>0 is

    k=[cosh(x/p)/cosh x]^(p/(p+1)),

and the minimum equals

    (p+1)[cosh(x)^(1/(p+1))
                    cosh(x/p)^(p/(p+1))-1].         (LBT6)

For 0<p<=1, convexity of log cosh and its value zero at zero imply

    cosh(x/p)^p>=cosh x.

Thus LBT6 is at least `(p+1)[cosh(x)^(2/(p+1))-1]`.
Finally `D_full/E=cosh x-1`. This proves the first part of LBT4;
its second part is the tangent-line inequality
`(1+z)^r-1>=r z` with r=2/(p+1)>=1.

The range cannot be extended to p>1 by a uniform constant. Take
one-point priors and choose positive scalar height ratios that realize
beta_0=k exp(-x), beta_1=k exp(x), with k the minimizer above. Multiplying
all initial and final heights by one large common factor makes them
at least one without changing any of these homogeneous ratios.
Jensen is then equality. As x increases, A_lin/E has order
exp(2x/(p+1)), while D_full/E has order exp(x). Their ratio tends to
zero for p>1. This is only a finite-channel diagnostic, not a native
height counterexample.

## 3. A tunable Young consequence

For 0<p<1 put r=2/(p+1)>1. LBT4 gives an actual source moment for the
full test mismatch. In particular, for any delta>0 and any nonnegative
output weight w, scalar Young's inequality yields a bound of the form

    int w D_full
      <=delta int w A_lin+C_(p,delta)int w E.        (LBT7)

The constant can be read from the one-variable inequality
`z<=delta(p+1)[(1+z)^r-1]+C_(p,delta)` for z>=0.
No change of the weight or the source carrier occurs. If a direct
linear payment is sufficient, the sharper simple inequality
`int w D_full<=int w A_lin/2` already follows from LBT4.

## 4. Where the additional remainder can arise

For one common physical jump, concavity of Hellinger gives

    <T_pre,n_post-n_pre>-(E_post-E_pre)
       =sum_i T_i(pre)n_i,post-E_post>=0.            (LBT8)

Thus the UNREVEALED linear physical action exceeds its finite entropy
increment by precisely a population dual remainder. This is relevant
to AGR's complete N+R action and to root's finite common-kernel height
inequality.

However LBT2 needs D_pop for b=K F(m), under the SAME K and priors as
a=K F(u). In a Gaussian physical jump the actual postpopulation has
shifted centers and actual receiver heights, whereas the finite-height
Bregman uses the mean-height population K F(P_G u). These are generally
different populations. LBT8 cannot be silently substituted for the
D_pop in LBT2. A real kernel/frame comparison, or an exact matching
of these populations, is still needed.

Similarly, applying this lemma to an interior bridge with frozen
incoming heights is algebraically valid on that interior channel, but
one must prove that its A_lin is paid by the retained native source.
The lemma itself neither moves a center nor changes a physical time
measure into a filled-clock Palm measure. Its contribution is the
precise small-power full-test coercivity once that matching is supplied.
