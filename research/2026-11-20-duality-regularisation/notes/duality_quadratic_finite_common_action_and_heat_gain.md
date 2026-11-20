# Quadratic overlap: finite native height action and full common heat gain

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **QFC34**.
Status: complete finite common-channel theorem, quantitative capped
heat-gain comparison, and its original all-scale Gaussian consequence.
No state-dependent residual-row sign or complete kinetic rectangle is
claimed.

Sources read completely: the independent-exponent height note PH,
**d5609347bbddf7baef85ad219a5af987d42c9116**, especially PH8--13;
FCH34 **1ca0462642aaafe0772c3341afc44a5672f9162f**;
FCI34 **9e2ed469c5f29797b93a8f265f149d08d5ff6035**; and the native
quadratic fine-face note QFF34
**949ea65754b77b3dd9e5481fa1a77b6ed45585e1**. PH already proves the
joint convexity used below when its overlap parameter is k=1 and
0<p<=1. The new finite-channel formula and exact heat comparison are
derived here, rather than inferred from that infinitesimal statement.

## Q1. The original carrier, source, and finite jump

Let mu be a finite positive incoming measure in phase space. Let K be
a common positive convolution probability density. Gaussianity is
unnecessary; the deterministic stable and triangular stable observers
are also permitted. Fix bounded actual height fields

    1<=u_i(z)<=U,       F_p(u)=u^(-p),       0<p<=1,

and use the quadratic overlap

    M(a_0,a_1)=a_0a_1/(a_0+a_1),
    n_i(y)=int K(y-z)F_p(u_i(z))mu(dz),
    J_K(u)=int M(n_0,n_1)dy.                         (Q1)

At the actual pre-output let

    s_0=n_1/(n_0+n_1),   s_1=n_0/(n_0+n_1),
    T_i=s_i^2,          s_0+s_1=1,
    sum_i n_i T_i=M(n_0,n_1).                       (Q2)

These tests are bounded by one, without a colour floor.

Let G be ANY state-independent probability law of an original common
increment Dw. Define the genuine post-jump populations and receiving
height means by

    n_i^+(y)=int mu(dz)int G(dw)
                  F_p(u_i(z+Dw))K(y-z-Dw),
    E^+=int M(n_0^+,n_1^+),
    m_i(z)=int G(dw)u_i(z+Dw).                      (Q3)

The source pairing and full finite action are

    D_G=DJ_K(u)[m-u]
       =sum_i int F_p'(u_i)(m_i-u_i)K^*T_i dmu,
    A_G=E^+-J_K(u)-D_G.                            (Q4)

This is the genuine finite entropy jump with its ORIGINAL signed
height mean subtracted. It is not the larger population tangent.
The receiving field and common mark remain exactly those in Q3.

## Q2. Joint convexity and the complete height Bregman remainder

The quadratic variational formula is

    M(a_0,a_1)=min_(s_0+s_1=1) [a_0s_0^2+a_1s_1^2]. (Q5)

The minimum may be restricted to s_i in [0,1]. For 0<p<=1,
(u,s)->u^(-p)s^2 is jointly convex on u>0. Indeed its Hessian has
positive diagonal entries and determinant

    2p(1-p)s^2 u^(-2p-2)>=0.                       (Q6)

The integral before minimization in Q5 is therefore jointly convex
in both height fields and the output classifier. Partial minimization
over the affine classifier constraint proves convexity of J_K.
This independently reconstructs the k=1 case of PH11--13; it is not
a new claim that concavity of M alone preserves convex height inputs.

The finite common jump satisfies

    E^+>=J_K(m).                                   (Q7)

To prove it, take the actual post-optimal classifier s_i^+(y), put
S_i=(s_i^+)^2, and pull the output back by Dw. Let eta=1/(p+1).
The same Holder step as in FCH gives, at every original z,y,

    P_G[F_p(u_i(z+Dw))S_i(y+Dw)]
       >=F_p(m_i(z)) [P_G S_i^eta(y)]^(1/eta).      (Q8)

The square roots of the latter tests are

    t_i(y)=[P_G(s_i^+)^(2eta)(y)]^(1/(2eta)).

Since 2eta>=1, Minkowski and s_0^++s_1^+=1 give t_0+t_1>=1.
Normalize by their sum and use Q5; this proves Q7 under the SAME
incoming observation. No residual state-dependent row has been
renamed G.

Consequently there is the exact nonnegative decomposition

    A_G=B_G+C_G,
    B_G=J_K(m)-J_K(u)-DJ_K(u)[m-u]>=0,
    C_G=E^+-J_K(m)>=0.                             (Q9)

Both pieces use the actual native receiving means. The comparison
below spends their sum, not a second independent copy of the action.

## Q3. A finite tempered-overlap formula

Assume now 0<p<1 and set

    eta=1/(p+1),      r=2eta-1=(1-p)/(1+p) in (0,1),
    M_r(c_0,c_1)=(c_0^(-1/r)+c_1^(-1/r))^(-r),
    c_i(y)=n_i(y)s_i(y)^(1-r).                      (Q10)

Here M_1=M. The limiting M_0 is min(c_0,c_1). The elementary
minimization identity is

    M_r(c)=min_(t_0+t_1=1,t_i>=0)
                               sum_i c_i t_i^(1+r). (Q11)

Put e=M(n_0,n_1). Since n_i s_i=e,

    c_i=e s_i^(-r),       M_r(c_0,c_1)=e.           (Q12)

Every c_i is at most n_i and thus integrable. If G_* is forward
convolution in the same direction D, then

    A_G>=(p+1)[int M_r(G_*c_0,G_*c_1)-int M_r(c_0,c_1)]
        >=0.                                      (Q13)

For the first inequality, at one original sender, output and mark,
put v=u_i(z+Dw)/u_i(z). The actual source-subtracted integrand is

    F_p(u_i)[v^(-p)S_i(y+Dw)+p T_i(y)v-(p+1)T_i(y)].

Minimization in v>0 gives the lower bound

    (p+1)F_p(u_i)
              [T_i(y)^(1-eta)S_i(y+Dw)^eta-T_i(y)]. (Q14)

The true receiver remains in the action; scalar minimization only
provides a lower bound. Integrating the original carrier produces
n_i T_i^(1-eta)=c_i, because 2(1-eta)=1-r. Push G to c_i and
use (s_i^+)^(2eta)=(s_i^+)^(1+r) in Q11. This proves Q13.
Its second inequality is ordinary concave data processing for M_r.

At p=1, r=0, Q12 has c_0=c_1=e, so this particular heat reserve
degenerates to zero. Q7--9 still hold. A positive quantitative heat
gain must not be asserted from Q13 at that endpoint.

## Q4. The complete untempered heat gain is controlled at a native cap

Define the ordinary frozen-feature common-channel gain

    H_G(n)=int M(G_*n_0,G_*n_1)-int M(n_0,n_1)>=0.   (Q15)

Because BOTH populations in Q1 use the same mu and 1<=u_i<=U,

    s_i(y)>=beta:=1/(1+U^p).                       (Q16)

Then the full action satisfies

    A_G>=chi_(p,U) H_G(n),
    chi_(p,U)=r beta^(1-r)
       =(1-p)/(1+p) (1+U^p)^(-2p/(1+p)).            (Q17)

Here is a channelwise proof with no output-density comparison. Fix
an output y with E=G_*e(y)>0 and use its actual probability measure

    dnu_y(w)=e(y-Dw)G(dw)/E,

with each pre-output s_i evaluated at y-Dw. This is a probability
even when the translation channel is supported on a proper phase
subspace. Formula Q12 and the variational identity Q11 show

    [M_r(G_*c)(y)-E]/E
      =inf_(t_0+t_1=1) E_nu sum_i s_i
                                   phi_(1+r)(t_i/s_i),
    phi_q(t)=t^q-q t+q-1.                         (Q18)

For r=1 this same formula is exactly
[M(G_*n)(y)-E]/E, with phi_2(t)=(t-1)^2.
The affine terms disappear because sum_i t_i=sum_i s_i=1.
Since 0<=t_i/s_i<=beta^(-1),

    phi_(1+r)''(t)=r(1+r)t^(r-1)
                  >=r(1+r)beta^(1-r).

Taylor's integral formula about t=1, including its continuous value
at zero, therefore gives

    phi_(1+r)(t)>=r(1+r)/2 beta^(1-r)(t-1)^2.       (Q19)

Take the infimum in Q18, multiply by E, and integrate. Combining
with Q13 uses (p+1)(1+r)/2=1 and proves Q17 exactly.

The cap in Q16 is the ACTUAL height cap, not an added colour floor.
Its effect is visible in chi. An arbitrary uncapped pair does not
have the same uniform positive comparison. Distinct carriers alone
do not imply Q16 even if each native height is bounded.

## Q5. Native small-power diagonal and original all-scale regularisation

If p tends to zero and p^2 log U tends to zero, then chi_(p,U) tends
to one, because

    -log chi=log((1+p)/(1-p))
                      +(2p/(1+p))log(1+U^p)
              <=C p+C p^2 log U.                 (Q20)

For the established native choice

    L=log(1/alpha),       p=c_p log L/L,
    M_cap=alpha^(-K), K>1,       U=1+tau M_cap,

Q20 applies while U^(-p) tends to zero. Thus the intrinsic cap
simultaneously permits the sharp native fine face and an asymptotic
unit coefficient in Q17. QFF supplies the corresponding physical
fine face with bounded tests and no square-root loss. The actual
classical j limit still precedes every native parameter passage.

For the common Gaussian branch G_Q=N(0,c_-Q I), let P_l have actual
increment covariance l DD^T and put

    a_l=P_l(n_0+n_1),       pi_l=P_l n_1/a_l.

The exact quadratic heat identity is

    d/dl int M(P_l n_0,P_l n_1)
                       =int a_l|D^T grad pi_l|^2.    (Q21)

The coefficient is one when l denotes actual covariance. It follows
by differentiating the quadratic perspective under (1/2)Delta_D.
Positive-channel regularization, compact cutoffs and nonnegative
limits justify it for finite input measures/densities at positive
observer age; it does not require an unsmoothed physical density.

With the ORIGINAL stable clock nu_a(dQ)=c_a Q^(-1-a)dQ,
a=sigma/2, Tonelli and Q17 give

    int A_(G_Q) nu_a(dQ)
      >=chi_(p,U) c_a c_-^a/a
          int_0^infinity l^(-a)
                     int a_l|D^T grad pi_l|^2 dy dl. (Q22)

The actual physical common-branch coefficient multiplies both sides
once. At finite classical cap/positive observation age, use the same
even-compensated signed means and finite-band passage as FCH. The
favorable gains pass monotonically. Q22 does not supply a second
birth/source reserve independent of Q9.

## Q6. Exact scope for the present duality route

QFC provides the finite source-sensitive common action for the SAME
quadratic overlap now used by SDP, DPW, RCP and QFF. Its observer may
be the genuine triangular stable channel, so no Gaussian-to-stable
observer identification is needed. The classical incoming carrier,
receiving heights, source tests, original marks and native cap all
remain explicit. One may allocate fixed fractions of A_G to Q9 and
Q17, but may not spend the whole action twice.

The theorem applies to a state-independent common physical branch.
It neither assigns a favorable sign to the rough residual branch
nor changes its law. The actual residual small-flux approximation,
coefficient-colour covariance, finite tail, physical transport and
all age/time faces still need one compatible signed rectangle. No
complete target resolution or generic adjoint phase Lq estimate is
asserted by these finite-channel inequalities.
