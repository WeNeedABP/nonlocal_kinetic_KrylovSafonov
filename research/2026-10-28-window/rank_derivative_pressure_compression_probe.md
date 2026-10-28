# Rank-derivative entropy retains a genuine compression term

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: exact identities and an actual stable initial-time diagnostic;
independent reconstruction requested. This does not settle product-space
uniform integrability of the rank derivatives.

Input read in full: `label_rigidity_rank_derivative_martingale_identity.md`,
source `44de08565167a9b9ad3ebf804bc8cf0089fb15b7`, including
dq_r=p_r(X)dV+partial_x a_r(X,V)dt and its true quadratic source.

## RPC1. Exact pair symmetrization of the nonlinear drift

Let Z,Z' be independent copies at the same physical time, Y=X-X',
W=V-V', and q(z)=p_r(x)v-j_r(x). For a smooth Phi for which the
displayed expressions are integrable, the nonlinear RDM drift equals

    D_Phi=E[Phi'(q(Z)) phi_r'(Y) W^2]
          =(1/2)E[(Phi'(q(Z))-Phi'(q(Z')))
                                      phi_r'(Y) W^2].   (RPC1.1)

The identity follows by swapping the two copies. For the quadratic
Phi, q(Z)-q(Z') is the exact independent-third-copy expression

    E''[phi_r(X-X'')(V-V'')
                    -phi_r(X'-X'')(V'-V'')].           (RPC1.2)

Neither the sign of that difference nor monotonicity of Phi' determines
its sign relative to Y. Thus the linear odd-pair cancellation is not a
nonlinear cancellation. The next calculation makes the loss quantitative
on an actual law with strictly positive stable quadratic production.

## RPC2. A compact actual stable law with entropy drift of order 1/r

Fix positive constants a,b,theta0 with 0<b<theta0. For each positive
integer k let X_0 be uniform on [0,2pi], with density c0=1/(2pi).
Conditionally on X_0=x, choose the two velocities

    V_0=u(x)+S sqrt(theta(x)),
    u(x)=a sin(kx),   theta(x)=theta0+b cos(kx),

where S is an independent fair sign. Initial phase support is uniformly
compact. Add an independent symmetric truncated stable Levy velocity
noise with density lambda 1_(|w|<1)|w|^(-1-sigma), and put X'=V on
the real line. This is a conservative actual bounded-jump law with

    a_2=int_(|w|<1) w^2 lambda|w|^(-1-sigma)dw>0

independent of k. There is no singular source or altered transport.

Use a Gaussian spatial mollifier at r=eta/k, with eta>0 fixed. Let
A=exp(-eta^2/2) and B=exp(-2eta^2). First compute with the periodic
extensions of the initial moment fields. They are exactly

    p_r=c0,
    j_r=c0 a A sin(kx),
    P_r=c0[theta0+a^2/2+b A cos(kx)
                                      -(a^2/2)B cos(2kx)].

For Phi(q)=q^2/2, conditional averaging of q=p_r V-j_r gives

    E[q|x]=c0 a(1-A) sin(kx),
    E[q V|x]=c0[theta(x)+a^2(1-A)sin^2(kx)].

Since partial_x a_r=P_(r,x)-2V j_(r,x) in this periodic computation,
integration over [0,2pi] yields exactly

    D_Phi^per=-pi c0^3 a b A(3-A) k.                  (RPC2.1)

The trigonometric terms containing sin(kx)sin(2kx), cos(kx), or
cos(kx)sin^2(kx) integrate to zero; the two remaining square terms
give the coefficient displayed above.

This computation transfers to the actual REAL-LINE initial law with
only O(1) error, uniformly in k. To check the boundary issue, let f be
any of the uniformly bounded periodic moment fields 1,u,u^2+theta.
Inside [0,2pi], replacing its periodic extension by f 1_[0,2pi] changes
its Gaussian convolution in L1 by at most C r ||f||_infinity, and
changes its differentiated convolution in L1 by at most C||f||_infinity.
These estimates follow by integrating the omitted Gaussian tails across
the two endpoints; respectively they use
int_0^infinity y phi_r(y)dy=O(r) and
int_0^infinity y |phi_r'(y)|dy=O(1).
The undifferentiated moment fields and initial velocities are uniformly
bounded; their periodic differentiated fields are O(k). Consequently
the product error in D_Phi is O(1)+O(kr)=O(1). Thus on the real law,

    E[Phi'(q_r) partial_x a_r] at t=0
          =-pi c0^3 a b A(3-A) k+O(1).               (RPC2.2)

The jump contribution is exactly (a_2/2)E[p_r(X_0)^2], hence is bounded
uniformly in k. If globally bounded derivatives of Phi are desired,
choose one smooth convex Phi equal to q^2/2 on a fixed interval containing
all initial q_r and q_r+p_r w, |w|<1, and linear outside a larger interval.
This does not change either initial term. All the required generator
and time derivatives exist at the initial instant; the finite smooth
moment fields and bounded initial velocities justify the right derivative.

Therefore the actual initial entropy derivative is negative of order
k=eta/r, despite a fixed strictly positive stable quadratic production.
Changing the sign of b (still keeping theta positive) reverses the leading
transport sign. There is neither a universal sign nor a scale-uniform
absolute payment of the nonlinear drift by that fresh production alone.

This is an INITIAL-TIME diagnostic. It does not imply that the adverse
rate persists for a fixed macroscopic interval. Its rapid compression
can be compensated by subsequent evolution or endpoint terms; no
failure of the desired integrated rank-trace estimate is inferred.

## RPC3. The full local pressure family and its exact cancellation condition

The following identities use the smooth spatially convolved moment
fields, so they are legitimate for an actual measure-valued phase law.
Write p,j,P,Q for those fields, let a denote the convolved actual
quadratic production measure, and put

    u=j/p,   theta=P/p-u^2,
    C3=Q-3uP+2u^3 p.

The unweighted moment equations give exactly

    (partial_t+u partial_x)p=-p u_x,
    (partial_t+u partial_x)theta
                    =a/p-2theta u_x-(C3)_x/p.         (RPC3.1)

On a region where p,theta are positive, set H=p^b theta^aExp. Direct
differentiation yields the conservative identity

    partial_t H+partial_x(uH)
      =aExp p^(b-1)theta^(aExp-1) a
       -(b+2aExp-1)H u_x
       -aExp p^(b-1)theta^(aExp-1)(C3)_x.              (RPC3.2)

Compact cutoffs or suitable decay justify integration. After integration,
the last term becomes
aExp int partial_x[p^(b-1)theta^(aExp-1)] C3. It is a genuine higher-
moment flux, with no sign supplied by the stable lower bound.

The leading mean-compression term cancels precisely when

    b+2aExp=1.                                        (RPC3.3)

These quantities are functions of the adiabatic ratio theta/p^2:
H=p(theta/p^2)^aExp. In contrast, a local rank-derivative moment of
degree ell has the density homogeneity p^(ell+1)theta^(ell/2), in the
quadratic case exactly and for other degrees as a moment-scale proxy.
Its coefficient b+2aExp-1 is 2ell, not zero. For ell=2 the compression
coefficient is four, agreeing with twice the quadratic drift in the
zero-blur smooth-density version of RPC2.

Thus the elementary pressure combination that cancels compression has
the wrong density homogeneity to control a positive moment of the rank
derivative; it also retains the C3 flux. This is an exact obstruction
to that particular cancellation strategy, not a theorem ruling out
all possible nonlinear or nonlocal pressure corrections.

## RPC4. Remaining estimate

The actual source is still valuable, but RPC2 shows that it cannot
provide a pointwise-in-time entropy sign, and RPC3 displays the precise
compression and higher-moment terms left by the natural local pressure
family. A closing argument must control their time-integrated effect
on the first-path/time product space, or find a different coercive
quantity. Averaged pair curvature, positive quadratic production,
and the formal cancellation of unweighted odd pair terms do not yet
supply CPT's conditional uniform-integrability estimate.
