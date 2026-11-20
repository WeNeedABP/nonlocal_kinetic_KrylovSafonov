# What the Renyi action alone cannot control: heat gain and concentrated colour cores

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **RHL34**.
Status: proved auxiliary functional limitations. The optimized all-scale
profile was proposed by `/root` and independently checked here. These
examples do not satisfy the native receiving-height/source obligations
and do not contradict the kinetic target or AGR34.

## 1. Definitions and the exact endpoint eta=1 inequality

For positive integrable densities a_0,a_1 on R^d write

    a_0=e exp(h),    a_1=e exp(-h),    e=sqrt(a_0a_1),
    E=int e.

For a symmetric Gaussian probability kernel P_q of covariance q I,
put

    N_(eta,q)=(1/eta)int e(x)P_q[cosh(eta(h(.)-h(x)))-1](x)dx,
                      0<eta<=1.                         (RHL1)

This is the ULR/AGR action with eta=1/(p+1), up to the immaterial
choice of sign of h. It depends on odds and on e, not directly on
spatial derivatives of the common amplitude e.

At eta=1 there is an exact universal bound

    E(P_q a_0,P_q a_1)-E(a_0,a_1)<=N_(1,q).           (RHL2)

Indeed the dual formula `sqrt(AB)=inf_(t>0)(tA+t^(-1)B)/2`, tested
at `t(y)=exp(-h(y))`, gives

    sqrt(P_q a_0(y)P_q a_1(y))
      <=int P_q(y-dx)e(x)cosh(h(x)-h(y)).

Integrate and use symmetry of P_q. The eta=1 endpoint corresponds
to p=0 formally; it is not one of the positive inverse-power features.

## 2. No corresponding constant bound for any eta<1 at one heat scale

Fix two distinct centers x_0,x_1, q>0, and eta<1. Let A_L,B_L be
small disjoint balls centered there, each of volume v_L. Let rho be a
fixed strictly positive probability density. Define

    h_L=L on A_L,  h_L=-L on B_L,  h_L=0 elsewhere,
    e_L=exp(-L)v_L^(-1)(1_(A_L)+1_(B_L))+delta_L rho,
    a_(0,L)=e_L exp(h_L),  a_(1,L)=e_L exp(-h_L).       (RHL3)

Choose `v_L=exp(-kL)`, with `k>max(2eta-1,0)`, and
`delta_L=exp(-mL)`, with `m>max(2eta,1)`. The two density masses tend
to one, while E_L=2exp(-L)+delta_L tends to zero. After convolution
by P_q the populations converge in L1 to the two Gaussian densities
centered at x_0 and x_1. Therefore

    E(P_q a_(0,L),P_q a_(1,L))
          ->exp[-|x_0-x_1|^2/(8q)]>0.               (RHL4)

The Gaussian kernel has bounded density. From either colour core the
neutral outside costs at most C exp(eta L), while the opposite core
costs at most C v_L exp(2eta L). The background contribution is bounded
by C delta_L exp(2eta L). Thus

    N_(eta,q)<=C_eta[exp(-(1-eta)L)
                  +v_L exp((2eta-1)L)
                  +delta_L exp(2eta L)] ->0.        (RHL5)

Consequently no inequality of the form `heat gain<=C_eta N_(eta,q)`
holds for eta<1, even for uniformly bounded total masses.

This limitation also occurs along a sequence of genuine Gaussian
mixture densities. For each fixed L, convolve both a_(i,L) by an
arbitrarily small common Gaussian. Their ratio remains between
exp(-2L) and exp(2L), and the densities converge in L1 and almost
everywhere to RHL3. The Hellinger masses converge by the usual
square-root L2 inequality. In RHL1 the bounded odds ratio bounds its
cosh factor; replacing e_n by e costs its L1 difference, and dominated
convergence handles the remaining product measure `e(x)dx P_q(dw)`.
Thus N_(eta,q) converges as well. Choose the mollification scale for
each L sufficiently small to preserve RHL4--5. There is no fixed
positive lower bound on that initial Gaussian smoothing covariance.

## 3. An optimized all-scale ratio profile

Let the full Gaussian-clock mixture have fractional kernel
`c_(d,sigma)|w|^(-d-sigma)dw`, 0<sigma<2. Again fix distinct x_0,x_1.
Put

    k_i(z)=|z-x_i|^(-d-sigma),
    R>1, r_0=R^(-1/2), r_1=R^(1/2),
    A(z)=k_0(z)/r_0+k_1(z)/r_1,
    B(z)=k_0(z)r_0+k_1(z)r_1,
    r(z)=sqrt(B(z)/A(z)).                             (RHL6)

Define r(x_i)=r_i by continuity. This profile lies between r_0 and r_1
and tends to one at infinity. It minimizes, pointwise for z outside {x_0,x_1},

    k_0(r/r_0+r_0/r-2)+k_1(r/r_1+r_1/r-2).

The exact minimum is

    F_R(z)=2[sqrt((k_0+k_1)^2
                    +k_0k_1(R+R^(-1)-2))-(k_0+k_1)]. (RHL7)

This follows from minimizing `A r+B/r`. In particular

    0<=F_R(z)<=2sqrt(R+R^(-1)-2)sqrt(k_0k_1).        (RHL8)

If d>sigma, `sqrt(k_0k_1)` is integrable both near the anchors and at
infinity. Dominated convergence and a fixed region away from the
anchors give

    int F_R(z)dz ~ 2sqrt(R)int sqrt(k_0k_1)dz.         (RHL9)

For completeness, at the dimensional boundary and below it one has

    int F_R <=C sqrt(R)log(eR),          d=sigma,
    int F_R <=C R^(sigma/(d+sigma)),     d<sigma.     (RHL10)

To check these bounds, near x_0 split at
`|z-x_0|=R^(-1/(d+sigma))`. The inequality
`sqrt(A^2+B)-A<=min(sqrt(B),B/(2A))` gives a bound by CR on the inner
ball and by `C sqrt(R)|z-x_0|^(-(d+sigma)/2)` outside it. Integrate
radially and repeat near x_1; away from both anchors the bound is
C sqrt(R). This gives exactly RHL10 without a divergent untruncated
near-anchor integral.

## 4. Concentrate the amplitude while keeping this ratio profile

Take `R=exp(2eta L)` and set

    h(z)=-(1/eta)log r(z).

Then h(x_0)=L and h(x_1)=-L. Let the common amplitude e concentrate
mass exp(-L) near EACH anchor, with an arbitrarily small positive
background, and define a_i=e exp((-1)^i h). For each fixed L choose
the core radii and the background small enough that their masses and
action approximate those of these two point evaluations. This step is
legitimate: for fixed R the profile h is bounded, smooth away from
the anchors, and near either anchor its deviation from its limiting
value is O(|z-x_i|^(d+sigma)). Its fractional odds action is therefore
finite and continuous at each anchor. A smooth rapidly decreasing
background may be multiplied by an arbitrarily small constant.

The total density masses again tend to one and E tends to zero. The
all-scale action has the upper bound, up to an arbitrarily small
approximation error,

    N_(eta,all)<=C_eta exp(-L) int F_R.              (RHL11)

For d>sigma, RHL9 gives

    N_(eta,all)<=C_eta exp(-(1-eta)L) ->0.            (RHL12)

For d=sigma the additional factor is O(L), and the same conclusion
holds for every eta<1. For d<sigma, this construction still gives
vanishing action when

    eta<(d+sigma)/(2sigma).                          (RHL13)

No conclusion for the remaining d<sigma exponent range is asserted.
The fixed-q heat-smoothed overlap remains positive, since the density
masses concentrate at the two distinct anchors. Thus an all-scale
N-alone control of macroscopic heat communication is also false in
particular whenever d>=sigma, for every positive p.

## 5. What this does and does not rule out

These are auxiliary odds/amplitude examples. They do not exhibit a
native solution, an original full receiving-height law, the zero-birth
source budget, or the LHG remainder R_Q. A large native receiving height
outside a concentrated low-height core can make that remainder large;
it was deliberately absent from the N-alone construction. A proof
using the COMPLETE AGR physical action N_Q+R_Q and its original source
therefore remains viable.

The examples rule out replacing the required carrier/source comparison
by a universal Renyi-only reverse heat inequality, and explain why
SRC's coherent cross affinity cannot be silently upgraded to the
Hellinger overlap of convolved full densities. They do not rule out a
native, source-restricted concentration estimate or a signed inequality
that retains the true receiving heights.
