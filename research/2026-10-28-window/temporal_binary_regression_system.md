# The exact temporal binary-regression system and its fresh quadratic source

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: new auxiliary identities and quantitative closing probe; independent
audit requested. The positive quadratic production is actual and unconditional.
The transport remainder is retained, and no full target resolution is claimed.

Inputs: the bounded-jump reduction and actual-law conditional estimates in
`natural_scale_weighted_covariance_coercivity.md` (NVC), and the covariance
current structure in `binary_tensor_current_relative_budget.md` (BTC).

## TBR1. Actual unweighted moments after legitimate truncation

Work in d=1 with an existing conservative predictable even law, bounded jumps
|w|<=R, and compact initial phase support. The jump multiplier is between
lambda and Lambda on the retained stable kernel, with 0<sigma<2. Every
finite-horizon velocity moment is finite. The exact initial binary label I
is retained in the filtration. It need not be Markovian, and no receiving
kernel is frozen when conditioning on I.

Let phi_r be a smooth positive normalized spatial kernel whose score obeys
`|phi_r'|<=C_phi phi_r/r`. For the quantitative logarithmic estimates below,
use the polynomial kernel of NVC with 1<p_tail<sigma, requiring sigma>1.
Physical time is observed exactly. At a fixed (t,x), write

    <F>=E[phi_r(x-X_t)F],
    p=<1>,       j=<V>,       P=<V^2>,       Q=<V^3>,
    p_i=<1_(I=i)>,   j_i=<1_(I=i)V>, etc.

Let A_t=int w^2 K_t(w)dw and

    a=<A_t>,        a_i=<1_(I=i) A_t>.

Then

    a_*<=A_t<=a^*,
    a_*=2lambda R^(2-sigma)/(2-sigma),
    a^*=2Lambda R^(2-sigma)/(2-sigma).                       (TBR1.1)

Evenness and the true generator give EXACTLY

    p_t+j_x=0,
    j_t+P_x=0,
    P_t+Q_x=a,                                              (TBR1.2)

and the same equations for each tag, with source a_i in the third one.
Indeed L1=LV=0 and L(V^2)=A_t. All integrations use the original predictable
kernel on the bounded-jump law, not a label-frozen surrogate. Higher moments
justify differentiation and localization. In particular the unweighted
matrix [[p,j],[j,P]] has zero row divergence, while its next moment has the
strictly positive source in (TBR1.1).

## TBR2. Centered color hierarchy

Define

    u=j/p,       theta=P/p-u^2,       q=p theta,
    J_3=< (V-u)^3 >,
    h=p_1/p,       c=j_1-hj,
    e=< (I-h)(V-u)^2 >,
    f_3=< (I-h)(V-u)^3 >,
    D_t=partial_t+u partial_x.

Here c=< (I-h)(V-u) >. The exact centered equations are

    D_t p=-p u_x,
    D_t u=-q_x/p,
    p D_t h=-c_x,                                          (TBR2.1)

    D_t c+2u_x c+e_x=-q h_x,                               (TBR2.2)

    D_t q+3u_x q+(J_3)_x=a,                               (TBR2.3)

    D_t e+3u_x e+(f_3)_x
       =theta c_x-J_3 h_x+2c q_x/p+(a_1-ha).               (TBR2.4)

The last source is the ACTUAL posterior covariance of I and the predictable
quadratic jump rate. It obeys

    |a_1-ha|<= (a^*-a_*) p h(1-h).                          (TBR2.5)

This follows from the exact binary covariance formula, because the two
conditional expectations of A_t both lie in [a_*,a^*]. No common conditional
rate is assumed after spatial observation.

One way to check all centered signs is to define
`B_n=<(I-h)(V-u)^n>`, `mu_n=<(V-u)^n>`. Product differentiation gives

    D_t B_n+(n+1)u_x B_n+(B_(n+1))_x
       =mu_n c_x/p-mu_(n+1)h_x+n B_(n-1)q_x/p+S_n,

where S_n is the true collision source. Taking n=1,2 yields (TBR2.2)--(TBR2.4),
using B_0=mu_1=0, mu_2=q, S_1=0 and S_2=a_1-ha.

The ordinary binary observation risk

    R_r(t)=int p h(1-h) dx

therefore satisfies

    R_r'(t)=-2 int c h_x dx.                               (TBR2.6)

This identity has no definite sign.

## TBR3. Linear velocity regression exposes a positive jump-production term

At positive times q>0. Define the best affine predictor of I from V under
the spatial observation posterior by

    z=c/q,
    Pi(V)=h+z(V-u),
    L=I-Pi(V),
    f=<L^2>=p h(1-h)-c^2/q,
    F_r(t)=int f dx.                                       (TBR3.1)

The regression orthogonality is

    <L>=0,                   <L(V-u)>=0.                   (TBR3.2)

Thus 0<=F_r<=R_r. The exact entropy identity is

    F_r'(t)=int a z^2 dx-2 int z_x D_2 dx,
    D_2=<L(V-u)^2>=e-zJ_3.                                (TBR3.3)

This can be derived directly by the moving-predictor envelope calculation:
coefficient time derivatives are orthogonal to L, while the transport
remainder is only the highest affine coefficient derivative. The collision
term is exactly z^2 A_t, since L_K v=0 for the true velocity coordinate and
the initial color never jumps. The state dependence and color dependence of
K therefore introduce NO extra collision covariance term at this affine
degree.

An independent algebraic check starts from E_r=int c^2/q. Equations
(TBR2.2)--(TBR2.3) give

    E_r'=R_r'-2 int(c/q)e_x
                         +int(c^2/q^2)[(J_3)_x-a].

Subtracting this from R_r' and integrating the two spatial derivatives by
parts gives precisely (TBR3.3). In a spatially homogeneous example c is
constant while q grows at rate a, so F_r'=a c^2/q^2>0, confirming the sign.

## TBR4. Bounded score pays the transport error by the regression residual

Let s_x=phi_r'(x-X_t)/phi_r(x-X_t), so |s_x|<=C_phi/r. When differentiating
c and q, the derivatives of h and u disappear by centering. Consequently

    q z_x=c_x-zq_x=<L(V-u)s_x>.                             (TBR4.1)

If M_4=<(V-u)^4>, Cauchy gives

    |z_x|<=(C_phi/r)sqrt(f/q),
    |D_2|<=sqrt(f M_4),
    |2z_xD_2|<=(2C_phi/r) f sqrt(M_4/q).                    (TBR4.2)

This is an actual residual-dependent bound; estimating z_x independently
would lose it. The remaining factor is a conditional fourth-to-second
central moment ratio.

For sigma>1 and the polynomial observation of NVC, on each time interval
[t_0,T] with t_0>0 one has, for sufficiently small r,

    M_4/q<=C[1+log(1/r)]^2                                (TBR4.3)

uniformly in x. Here is a complete justification of the useful global-in-x
version. The NVC quadratic comparison also works with velocity weight W=1:
the upper comparison uses only the p_tail moment of the increment, while
the selected-sign lower comparison is unchanged. With compact initial data,
the required unweighted moments are finite. Thus

    theta_r=q/p>=c r^[2/(1+sigma)].                        (TBR4.4)

Bounded jumps and compact initial data give joint exponential moments of
(X_t,V_t), uniformly in t<=T. For the polynomial observation, translation
ratios and one compact positive-probability phase event imply, for every x,

    p_r(t,x)>=c r^(p_tail) phi_r(x),

    E[phi_r(x-X_t)|V_t|^k 1_(|V_t|>L)]
          <=C_k r^(-p_tail) phi_r(x) exp(-cL).              (TBR4.5)

The second inequality follows by Cauchy from the joint exponential moments;
the factor (1+|X_t|)^p_tail is harmless. Dividing the two inequalities bounds
every posterior velocity tail by `C r^(-2p_tail)exp(-cL)`. It follows first
that |u_r|<=C[1+log(1/r)]. Choose L=C_0[1+log(1/r)] much larger than this
mean, with C_0 also large enough that the fourth central tail on
`{|V-u_r|>L}` is
at most `c r^[2/(1+sigma)]`. On the complementary event,
`(V-u)^4<=L^2(V-u)^2`. The tail is bounded by theta_r using (TBR4.4).
Hence `M_4/p<=L^2 theta_r+theta_r`, proving (TBR4.3).

Combining the exact identity with (TBR4.2)--(TBR4.3) yields

    F_r'(t)>=a_* int p z^2 dx
                      -C[1+log(1/r)] F_r(t)/r.             (TBR4.6)

In particular, for t_0<t_1,

    a_* int_(t_0)^(t_1) int p z^2 dxdt
       <=F_r(t_1)-F_r(t_0)
                   +C[1+log(1/r)]/r int_(t_0)^(t_1)F_r(t)dt.
                                                               (TBR4.7)

The exact positive fresh-variance production is retained. The coefficient
of F_r still diverges at least like an inverse observation scale, so LSP's
available logarithmic risk decay does not make the right side vanish as
r->0. Thus this estimate alone does not close the target.

## TBR5. Higher polynomial predictors: actual coefficient covariance is payable

There is a useful finite-dimensional extension. Let Pi_N(t,x,v) be the
least-squares polynomial predictor of I in v of degree at most N under the
spatial observation posterior, with leading coefficient b_N. Write

    L_N=I-Pi_N(V),        f_N=<L_N^2>,        F_N=int f_N.

For t>0 the conditional velocity moment Gram matrix is positive definite
at every finite degree: the positive observation kernel makes its velocity
law equivalent to the actual V_t marginal, which has full support by the
retained stable-channel packet construction in NVC7. A nonzero polynomial
cannot vanish on that support. Thus q_N>0 and the local Gram inverse and
coefficient derivatives used below are legitimate.

The normal equations annihilate <L_N V^k> for k=0,...,N. The exact LOCAL
envelope identity is

    partial_t f_N+partial_x <V L_N^2>
      =E[phi_r {Gamma_K Pi_N-2L_N L_K Pi_N}]
                       -2(b_N)_x <L_N V^(N+1)>.           (TBR5.1)

It may be integrated against a compact spatial cutoff, retaining its flux
term. A global identity for F_N additionally requires the flux limit to be
justified; no such general degree-N limit is assumed here.

All collision quantities use the true predictable K at the actual state.
For N>=2 the mixed coefficient term is present and must not be discarded.
It can nevertheless be absorbed for each FIXED N:

    |L_K P(v)|^2<=C_N Gamma_K P(v)
        for every polynomial P of degree<=N.              (TBR5.2)

To prove this, write `P(v+w)-P(v)=sum_(k=1)^N a_k w^k`.
The stable-lower quadratic form

    lambda int_(|w|<=R) (sum a_k w^k)^2 |w|^(-1-sigma)dw

is a positive definite finite-dimensional form in (a_1,...,a_N). It is finite
because every polynomial difference vanishes at least linearly at zero.
Evenness makes L_K P a linear combination only of the even coefficients
a_k, k>=2, with uniformly bounded coefficients
`int w^k K_t(w)dw`. Finite-dimensional norm equivalence proves (TBR5.2),
uniformly in v and in the actual admissible predictable kernel.

Young's inequality now gives pointwise

    Gamma_K Pi_N-2L_N L_K Pi_N
                   >=(1/2)Gamma_K Pi_N-2C_N L_N^2.         (TBR5.3)

Thus the actual kernel-covariance term is paid by full original-jump energy
plus a fixed-degree residual error. No coefficient continuity or label-frozen
jump process is used. Constants may grow with N; no estimate uniform in
polynomial degree is claimed.

The transport term still remains. If H_N is the monic orthogonal polynomial
of degree N for the observation posterior and q_N=<H_N^2>, then differentiation
of the normal equations gives

    q_N (b_N)_x=<L_N H_N s_x>.

Since <L_N V^(N+1)>=<L_N H_(N+1)>, one obtains

    |2(b_N)_x <L_N V^(N+1)>|
                      <=(2C_phi/r)f_N sqrt(q_(N+1)/q_N).   (TBR5.4)

This identifies the next precise issue: control the orthogonal-polynomial
transport ratio and degree-dependent collision constants in a regime where
the full jump energy produces actual label communication. No such uniform
degree/scale estimate is supplied here.

## TBR6. Justification and current conclusion

For fixed positive r, all moments and their spatial derivatives are finite;
the moment equations give locally absolutely continuous time versions.
Positive conditional variance at positive times permits the quotients in
TBR3. Identities can first be derived on compact spatial intervals, then
passed to the line with smooth cutoffs. The bounded-score estimates,
exponential moment tails, and 0<=f<=p/4 pay the affine identity's fluxes and
remainders. For the degree-N identity, compact localization is sufficient
unless its coefficient and polynomial-norm ratios are also controlled; no
unjustified global high-degree integrability is used.

The new usable results are the exact temporal color hierarchy, the affine
regression entropy with strictly positive actual jump production, and the
fixed-degree absorption of genuine coefficient covariance by Gamma_K.
The unresolved transport remainder is explicit. The free-law SOC obstruction
has a=0 and therefore does not invalidate this stronger source-retaining
system, but nothing here yet excludes an admissible stable-law LSP failure.
