# A Gaussian negative-power-mean inequality and its actual source weight

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **HGM37**.
Status: proved Gaussian mixed-mean inequality and exact same-prior source
weight bounds. A complete nonlinear receiving/copy estimate is not
asserted.

## 1. Primary theorem and notation

The Gaussian reverse-hypercontractive theorem was checked in the primary
paper by F. Barthe and P. Wolff, *Positivity improvement and Gaussian
kernels*, C. R. Math. 352 (2014), 1017--1021, Examples on page 1018:

<https://www.numdam.org/item/CRMATH_2014__352_12_1017_0.pdf>

For the Gaussian Ornstein--Uhlenbeck operator T_rho and exponents
`b<a<1`, including negative exponents, its stated inequality is

    ||T_rho F||_b >= ||F||_a
             when rho^2 <= (1-a)/(1-b), F>0.          (H1)

Here `||F||_q=(E F^q)^(1/q)` for q!=0 and the q=0 value is
`exp(E log F)`. The following applications use functions bounded
above and away from zero, so every norm is finite. Limits at exponent
zero follow by ordinary continuity. The sharp coefficient in H1, rather
than a discrete-semigroup time constant, is used below.

This note also uses RFL37, exact
`2f0a36352b2ee34a4eaaac2ff5a16298b63aa257`, with audit
`499dd302c3f638b0bd07a35ee587777856ead0ec`, and PJB37, exact
`9e6ca541c5405f4faa8a78d8ba0c87ffe84b59e1`, with audit
`8065e3180dd401802d07fc6f751b1baa73341a6e`. Their full texts were
read. The amplified-source bounds in section 4 were proposed in parallel
by `/root/proof_frontier` and are proved explicitly here.

## 2. An exact Gaussian mixed-mean inequality

Let Y and W be independent centered Gaussian vectors with covariances
sI and rI, where s>0 and r>=0. Fix q<0 and a positive bounded function
v bounded away from zero. Define

    q_r=(q s+r)/(s+r)=1-(1-q)s/(s+r).

Then

    E_W[(E_Y v(z+Y+W)^q)^(1/q)]
       <=[E_(Y+W) v(z+Y+W)^(q_r)]^(1/q_r).           (H2)

The right side is its geometric-mean limit when q_r=0. The Gaussian
mean z is arbitrary, and the same unmodified Gaussian Y occurs inside
every receiving mean on the left.

For r>0, standardize X=(Y+W)/sqrt(s+r) and Z=W/sqrt(r). Their
correlation is rho=sqrt(r/(s+r)). Apply H1 to

    F(X)=v(z+sqrt(s+r)X)^q,
    b=1/q, a=q_r/q.

One has b<a<1 and exactly

    (1-a)/(1-b)=r/(s+r)=rho^2.

The left norm in H1 is the q-th power of the left side of H2;
the right norm is the q-th power of its right side. Since q<0,
taking the 1/q power reverses the inequality, proving H2 in the
displayed direction. The case r=0 is an identity.

The exponent relation is sharp. For v(x)=exp(a.x), both sides equal
`exp(a.z+(q s+r)|a|^2/2)`. These exponential tests can be approximated
by functions bounded above and away from zero under all the finite
Gaussian moments in H2. Thus replacing q_r by a smaller exponent is
not a valid general strengthening.

For the power decision, put

    m=k-1, q=-m,
    alpha=(k-1)p/(1-p)>1.

If `0<=r<=s(k/alpha-1)`, then q_r<=1-alpha. Monotonicity of power
means gives the useful weaker right side

    E_W[(E_Y v(z+Y+W)^(1-k))^(-1/(k-1))]
       <=[E_(Y+W)v(z+Y+W)^(1-alpha)]^(1/(1-alpha)).    (H3)

At the endpoint r=s(k/alpha-1), H3 is H2 itself. For fixed c=kp>1,
this additional Gaussian variance is of order s/p. The full stable
mass of a fixed-ratio band at that variance scale is consequently of
order p^(sigma/2) s^(-sigma/2). This observation gives a scale, not
a quantitative current/copy comparison.

## 3. Its exact place in a source-completed power scalar

For one unfloored slot write the PJB decision loss as

    ell(u,v)=p u^k v^(1-k)+(1-p)v^alpha.

At a fixed physical source z, its old height u is constant with respect
to the Gaussian output. Put

    B(z)=E_Y v(z+Y)^(1-k),
    B_w(z)=E_Y v(z+Y+w)^(1-k).

If only the receiving height is relaxed to u'>=0, with no mean constraint
or individual cap, its exact colored tangent minimum is

    inf_(u'>=0) p[B_w u'^k-k u^(k-1)B u'+(k-1)u^k B]
      =p(k-1)u^k B
               [1-B^(1/(k-1))B_w^(-1/(k-1))].        (H4)

The true receiver cap and paired delta J reserve can only increase this
relaxed minimum. H3 bounds the negative averaged receiving term in H4
from below, in the correct direction. The literal factor left over is

                       u^k B(z)^(k/(k-1)).          (H5)

It must not be replaced by an unweighted source measure or by the old
entropy pointwise. The original base current, all source terms, and the
mean-changing branches must still be kept. For the intrinsic floor the
e-part is a passive contribution as in CFM37; it cannot be treated as
an independently controlled physical height in H4.

Equivalently, the joint perspective Bregman in PJB has the following
exact minimum. Set `dnu_z=K(y-z)v(y)^(1-k)dy/B(z)` and
`R(y)=v(y+w)/v(y)`. Minimizing its true-output average over u'>=0 gives

    p(k-1)u^k B(z)
         [E_(nu_z)R-(E_(nu_z)R^(1-k))^(-1/(k-1))].     (H6)

This is nonnegative by the power-mean inequality. It is an arithmetic
minus negative-power mean under the ACTUAL Euler-tilted Gaussian.
H2 is a statement about the original Gaussian backprojection before
that tilt; it does not authorize applying GFI's unweighted Gaussian
variance theorem directly to nu_z.

## 4. Honest global and low-feature bounds for the amplified source

Now return to the actual unweighted RFL prior and use

    P=Kmu, a_i=K(u_i^k mu), rho_i=a_i/P, R_i=rho_i+e,
    B_i(z)=K^*[R_i^(p-1)](z),
    Q=k/(k-1), Delta=(kp-1)/(k-1), 0<=Delta<p<1.       (H7)

The case Delta=p is only a limiting notation; the actual finite k
has Delta<p. Since Q>1, Jensen under the SAME Gaussian gives

    B_i^Q <= K^*[R_i^((p-1)Q)]
             =K^*[R_i^(Delta-1)].                   (H8)

Multiplication by the original source weight u_i^k and integration
therefore proves

    int u_i^k B_i^Q dmu
       <=int a_i R_i^(Delta-1)dy
       <=int P R_i^Delta dy <=(1+e)^Delta M.          (H9)

The floor need not be small for this bound; for 0<e<=1 its constant
is structural. This is an absolute same-prior integral bound, not a
pointwise estimate or a new physical law.

For fixed c=kp>1, let

    s_*=Delta/p=(c-1)/(c-p) in (0,1).

For x in [0,1], `x^(s_*)-x<=1-s_*`; for x>=1 the difference is
nonpositive. Taking x=R_i^p yields the sharper comparison

    int u_i^k B_i^Q dmu
       <=int P R_i^p dy+[(1-p)/(c-p)]M.              (H10)

The first term is the actual UNSUBTRACTED floored entropy slot.
No factor of order c may be omitted when using the O(M/c) error.

There is also full low-feature localization. For 0<theta<=1,

    int_(u_i<=theta) u_i^k B_i^Q dmu
                                  <=theta^(k Delta) M.        (H11)

Indeed, with `a_low=K[1_(u_i<=theta)u_i^k mu]`, Holder gives

    a_low<=theta^(kDelta)K(u_i^(k(1-Delta))mu)
          <=theta^(kDelta)a_i^(1-Delta)P^Delta.

Multiply by R_i^(Delta-1), use a_i=P rho_i<=P R_i, and integrate.
This proves H11, including Delta=0, when the bound is just M.
Since k Delta tends to c-1 as p decreases, the amplified source
factor has the same useful large-c low-feature suppression as the
other source/copy interfaces. It remains evaluated on the original
prior and old Gaussian observation.

## 5. Scope and the missing comparison

H2--H3 have no exponential-in-1/p comparison constant and use the
literal original Gaussian noise. H9--H11 control the amplified source
weight produced by the relaxed power minimum without replacing it by
a fictitious law. These are exact additions to the current calculation.

They do not yet pay the full base/source expression left after H4,
nor the complete changed-decision covariance copy. In particular,
averaging a relaxed individual receiver is not the same as retaining
the source's central paired mean. An additional Jensen step on that
pair can discard the reflection resource identified in CME/CFM. Any
further argument must retain the complete actual scalar, its paired
delta J term, the original cap, and one common selected law. No full
current theorem or regularity conclusion is made here.
