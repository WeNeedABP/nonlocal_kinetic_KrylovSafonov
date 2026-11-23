# LTL35 — The long-time ledger for signed raw normal duality

20 November 2026. Author: `/root/envelope`.
**Auxiliary estimate and scale diagnostic; independent review requested.**
Input: SRD35 `bb6255911310755104b0321499c154c5bac368fb`
and its scoped audit `138a4724d806f78db4d69e0c8579a66b11132d3b`.
No target resolution follows here.

## 1. Why the long-time endpoint price is logarithmic

Use either actual native own-anchor law from MAP29. Let

    D_T=sup_(s<=T)|V_s-V_0|.

Splitting actual marks at A, using the predictable upper kernel bound for
the large-mark count, and the compensated small-mark L2 maximal inequality
gives, for every A>0,

    P(D_T>A)<=min(1,C T A^(-sigma)).                       (L1)

The small-mark quadratic variation is at most C T A^(2-sigma), and the
even original row gives zero symmetric-truncation drift. Thus the argument
uses full stable tails and introduces no source-receiver symmetry.

For 0<beta<sigma, integrating L1 gives
E D_T^beta<=C_beta T^(beta/sigma). The original flight identity gives
|X_t-X_0-tV_0|<=tD_T and
|X_t-tV_t|<=|X_0|+2tD_T. These bounds hold uniformly for t<=T.

There is also a direct native lower bound with sharp logarithmic structure.
At any time t, compare U(t,z) with U(t,Z_t^1), use the coefficient-one
same-time modulus, and take the actual own expectation E U(t,Z_t^1)=1.
The other color uses its own anchor of value zero. For alpha<beta,

    R_i(t,z)>=[1-E d_0(z,Z_t^(1-i))^alpha]/alpha
             >=-L_alpha((E d_0(z,Z_t^(1-i))^beta)^(1/beta)), (L2)

with an innocuous enlargement of the scale to at least one. The stable
moment and kinetic gauge give a scale polynomial in (1+t) and |z|.
Consequently the lower bound is logarithmic after alpha->0 at each
fixed horizon. The coarser but fully classical exterior bound needed below
comes directly from LPB, so no passage of the original source equation to
an unproved native classical limit is used.

## 2. A transported quadratic with the correct long-time geometry

Fix T>=2 and put

    R_v=T^(1/sigma),       R_x=T R_v,
    A_t z=((x-tv)/R_x, v/R_v),
    qbar_T(t,z)=|A_t z|^2/2.                              (L3)

Here t is SRD's FORWARD PDE convention, in which YR-LR is the small
source. To relate it to the actual own law used in section 1, whose native
calendar is s and whose equation is (partial_s+v dot grad_x+L)R=0, set

    t=T-s,       x_forward=-x_native,
    R_forward(t,x,v)=R_native(T-t,-x,v).

Then YR_forward-LR_forward is the reflected raw source with its sign
reversed. Every own-law expectation used below is at the true native time
s=T-t; it supplies the marginal witness (-X_s,V_s). We do not claim that
this reversed family is a new forward kinetic martingale law.

The matrix Qbar_T=A_t^T A_t is transported exactly:

    Qbar_T'+B^T Qbar_T+Qbar_T B=0,
    (Qbar_T)_vv=(R_v^(-2)+t^2 R_x^(-2))I
                                  <=2T^(-2/sigma)I.       (L4)

This is a time-dependent linear change of coordinates. It does not modify
the original velocity jump operator. A physical velocity mark w changes
A_t z by (-tw/R_x,w/R_v).

Let

    r_y(t,z)=[1+|A_t z|^2]^(1/2),       L_T=1+log T.

For gamma=2alpha satisfying gamma L_T<=theta, the literal LPB lower bound
implies, uniformly on 0<=t<=T,

    R_i,j(t,z)>=-C L_T-K L_gamma(r_y(t,z)).                 (L5)

The constants C,K are structural, once theta and the exponent ceiling are
fixed. To check this in the reflected coordinates, LPB's phase gauge is
rhat=[1+|(-x-(T-t)v)/(1+T-t)|^2+|v|^2]^(1/2). Since
(-x-(T-t)v)=-(x-tv)-Tv, it satisfies

    rhat<=C T^(1+1/sigma) r_y,
    L_gamma(a r)=a^gamma L_gamma(r)+L_gamma(a).

The factor T^((1+1/sigma)gamma) is bounded under the declared restriction,
and L_gamma(C T^(1+1/sigma))<=C L_T. Its explicit time term is also O(L_T).
The NCI/LPB classical index is selected after this finite horizon and the
full required exterior radius. All original receiving values remain intact.

The order used throughout is: fix T and c, make the original classical
source epsilon_j tend to zero at fixed alpha, then alpha->0, and only then
let T grow. One may use a diagonal that satisfies the displayed restrictions,
but no simultaneous limit is taken without these bounds.

## 3. A uniformly bounded raw witness, with an explicit radius

The reflected native own-law marginals in the coordinates L3 satisfy,
for R>=R0,

    sup_(t<=T) P(r_y(t,(-X_(T-t)^i,V_(T-t)^i))>R)
                                            <=C R^(-sigma). (L6)

Indeed, with s=T-t, the numerator of the first component is
-X_s-tV_s=-(X_s-sV_s)-T V_s. L1 and the original flight identity therefore
bound both components by C+D_T/R_v. Normalized anchors are in a fixed
physical compact. The mean-zero raw expectation is preserved by this
fixed-time reflection, which is the only probabilistic use of these
reflected marginals.

Combining L5 and L6, integration of the decreasing tail gives

    E[R_i^- 1_(r_y>R)]
       <=C R^(-sigma) [
             L_T+L_gamma(R)+R^gamma/(sigma-gamma) ].        (L7)

For the logarithmic part, use
E[L_gamma(r_y)1_(r_y>R)]
=L_gamma(R)P(r_y>R)+integral_R^infinity u^(gamma-1)P(r_y>u)du.
The original mean-zero identity for the RAW deficit is essential.

Choose

    R_w(T)=C_w L_T^(1/sigma),                             (L8)

with a sufficiently large structural C_w. Under gamma L_T<=theta, the
right side of L7 is at most one, and P(r_y<=R_w)>=1/2. Since E R_i=0,

    E[R_i 1_(r_y<=R_w)]<=E[R_i^- 1_(r_y>R_w)]<=1.

There is therefore a witness with

    r_y(t,z_w)<=R_w(T),       R_i(t,z_w)<=2                (L9)

at every t. Fixed-horizon classical approximation transfers the height
bound with two replaced by three. No witness measurability is needed.

This improves the crude O(log T) height witness: the RAW height in L9 is
uniformly bounded. Its normalized phase radius grows like a power of log T,
and its physical velocity radius grows like T^(1/sigma) times that factor.

## 4. Choice of curvature and the exact co-moving normal identity

Choose a fixed sufficiently small kappa>0 and set

    c_T=kappa L_T^(-2/sigma).
    Gamma=conv(c_T qbar_T+Rhat),
    Kenv=Gamma-c_T qbar_T,
    Phi(t,p)=Gamma(t,.)^*(p).                              (L10)

Rhat is SRD's legal continuous minorant, equal to the original raw field near
all used contacts. Its full receiving comparison is R_original-Kenv>=0.

For a fixed normal patch |P|<=P0, parametrize physical normals by

    p(t,P)=c_T A_t^T P,
    Phitilde(t,P)=Phi(t,p(t,P))
                =sup_y[c_T P dot y-c_T|y|^2/2
                                    -Rhat(t,A_t^(-1)y)].  (L11)

This is exactly a transported physical normal patch:
p_t=-B^T p. Its physical spatial-normal width is c_T/R_x and its
velocity-normal width is of order c_T/R_v. These shrinking widths are part
of the ledger.

L8–L9 pay the quadratic witness cost:
c_T r_y(z_w)^2<=C kappa. Therefore

    Phitilde(t,P)>=-C,
    R_i,j(t,z_contact)<=C,                               (L12)

with C independent of T, after fixed P0 and kappa are chosen.
The second inequality is the same completed-square argument as SRD S13.

The version of SRD's contact-radius proof with the additive C L_T in L5
gives, for all maximizers,

    r_y(t,z_contact)<=rho_T
          :=C sqrt(L_T/c_T)
           =C kappa^(-1/2)L_T^(1/2+1/sigma).              (L13)

The complete dual level obeys

    -C<=Phitilde(t,P)<=C L_T.                             (L14)

At differentiability points,

    grad_P Phitilde=c_T A_t z_contact,
    |grad_P Phitilde|<=C sqrt(c_T L_T)
                    =C sqrt(kappa)L_T^(1/2-1/sigma).      (L15)

Since sigma<2, the last quantity tends to zero. This is flatness in the
DECLARED scaled normal coordinates.

Because (A_t^(-1))'=B A_t^(-1), the fixed-P Danskin derivative is exactly

    partial_t Phitilde(t,P)=-Y R_i,j(t,z_contact).         (L16)

The transport has disappeared from this coordinate identity because it has
been put into p(t,P); it has not been discarded.

## 5. The full original curvature and gap price

Let P_K,N_K,D be SRD's actual-row full integrals at this contact. The convex
radial minorant now gives

    Kenv>=-C L_T-K L_gamma(max(r_y,r_*)),
    r_*=max(1,(K/c_T)^(1/(2-gamma))).                      (L17)

At a contact, the inner negative curvature is at most
c_T(R_v^(-2)+t^2R_x^(-2))|w|^2. Split actual physical velocity marks at
|w|=R_v rho_T. For the outer marks, L12–L13 and L17 bound the negative
second increment by
C[L_T+L_gamma(C|w|/R_v)]. The exact tail identity S24 therefore yields

    N_K<=C R_v^(-sigma)c_T^(sigma/2)L_T^(1-sigma/2)
        <=C kappa^(sigma/2) T^(-1)L_T^(-sigma/2)
        =:n_T.                                           (L18)

The factor R_v^(-sigma)=T^(-1) is the actual stable scaling factor.
No receiving truncation or new row is used.

Writing the original raw source as s_j with |s_j|<=epsilon_j, the exact
dual equation and its favorable inequality are

    partial_t Phitilde+P_K+D=N_K-s_j,
    partial_t Phitilde+P_K+D<=n_T+epsilon_j.               (L19)

For a fixed compactly supported normal probability rho(P), let
m_T(t)=integral rho Phitilde. Integrating on [0,T] gives

    integral_0^T integral rho(P)(P_K+D)dPdt
       <=m_T(0)-m_T(T)+T(n_T+epsilon_j)
       <=C L_T+C kappa^(sigma/2)L_T^(-sigma/2)
                                                     +T epsilon_j. (L20)

In particular the average positive original curvature/gap price tends to
zero:

    (1/T)integral_0^T integral rho(P)(P_K+D)
                     <=C log T/T+epsilon_j+o(1/T).        (L21)

Also N_R<=N_K and P_R<=P_K+D. Since
Y R=P_K-N_K+D+s_j, this controls the time-average absolute ORIGINAL
material derivative on this particular canonical normal carrier:

    (1/T)integral_0^T integral rho |Y R|
                                     <=C log T/T+o(1).   (L22)

This is a real source-free long-time gain with a uniform raw contact upper
height. It does not yet compare two physical spatial contact images.

## 6. The physical-scale losses cannot be removed by the average alone

The physical bounds from L13 are

    |v_contact|<=R_v rho_T,
    |x_contact-tv_contact|<=R_x rho_T.                    (L23)

They grow like the kinetic spreading scales times powers of log T.
Consequently L15 does not imply that two physical contacts approach one
another. It says only that c_T A_t times their difference tends to zero.
Native separation at a fixed physical distance is compatible with that fact.

There is a corresponding exact loss for full velocity receivers. On a
physical receiving range of radius R_v, the stable jump measure rescales by
R_v^(-sigma)=T^(-1). Thus a per-unit-physical-time curvature budget of order
log T/T becomes a budget of order log T on one unit of rescaled time/velocity.
Even the logarithmic contact-radius factor in L23 must then be paid when
matching the two contacts to a common receiving velocity. It cannot be
suppressed by saying that the original average tends to zero.

The weak normal-gradient equation records the same issue. Let
S(t,P)=Y R(t,z_contact). Differentiating L16 in distributions gives

    c_T partial_t(A_t z_contact)=-grad_P S.               (L24)

This is an exact identity for the canonical gradient, not an ordinary
physical kinetic pushforward equation. To convert it to physical contact
coordinates one multiplies by A_t^(-1)/c_T. Its spatial factor is R_x/c_T.
Multiplying the average bound log T/T by that factor gives

    (R_x/c_T)(log T/T)
       =kappa^(-1) T^(1/sigma)L_T^(1+2/sigma),             (L25)

which grows. There is no bound on a derivative of S available to cancel it.
Thus L22 alone does not show that the physical canonical contact map follows
the kinetic flow.

These losses are not a counterexample to a stronger argument. They identify
the exact missing estimate: some source-paid hypoelliptic regularization or
normal-image control must work at the ORIGINAL spatial separation scale.
Merely taking T large and subtracting the common dual mean leaves that
obligation unpaid.

## 7. Remaining use of the native complementary pair

The uniform raw contact upper bound L12 is useful. At same-time contacts
z_0,z_1, the coefficient-one native modulus gives

    R_0(z_0)+R_1(z_1)>=[1-d_0(z_0,z_1)^alpha]/alpha.

After alpha->0 at fixed T, the bounded upper heights force a fixed positive
PHASE separation, independent of T. To turn it into spatial separation one
still has to compare finite raw heights at a COMMON receiving velocity.
L20 is the actual receiver resource; L23 and the stable scaling in section 6
give its current price. No common receiver has been obtained at a uniformly
bounded height.

The next concrete mathematical obligation is therefore a quantitative
spatial/normal-map regularization estimate that uses L19 before it loses
the original spatial scale, or a way to retain a common receiving velocity
without the growing mark cost. The target remains open.
