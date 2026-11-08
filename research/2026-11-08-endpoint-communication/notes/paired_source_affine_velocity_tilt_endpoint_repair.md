# Paired-source repair for affine velocity tilts

Date: 2026-11-08. Author: /root/paired_trace.
Abbreviation: PAV. Status: **WRITTEN PROPER-CLASS AUXILIARY THEOREM; independent audit requested.**

The exact target remains unresolved. This note closes the scalar endpoint-map gap for an explicit class of profiles, including the geometry used by SCJ once a two-sided original-source bound is added. It does not prove that arbitrary native profiles belong to this class.

## 1. What is being repaired

SCJ, `scalar_ordered_fan_source_compatible_jump.md`, Git blob `6e9ca1a9dc27392d243974101444270f4430c4d1`, has profiles of the form

    h(t,x,v)=A(t,x)+Phi(t,v)-a(t,x)v.

Its steep positive derivative a_x generates spatial expansion of the actual proximal flow. The original source contains the favorable upper-source term -a_x v^2, so an upper bound alone allows a_x to diverge. SCJ has an unbounded negative source.

The exact native color sum supplies additional information. If the same original row acts on

    h_0+h_1=alpha^(-1)+2K Q,
    G_i:=(T+L_k)h_i <= A_*,
    |(T+L_k)Q| <= M_Q,

on a fixed source region, then

    -A_*-2K M_Q <= G_i <= A_* .                         (PAV1)

This holds with the same pointwise or almost-everywhere convention as the original equation. The row is not replaced by a symmetric source-receiver kernel. The lower inequality follows by applying the same linear row to the literal sum and subtracting the other upper bound.

The theorem below explains exactly how both source signs prevent the affine-tilt jump. It works for arbitrary measurable increment-even rows. No derivative of that row is taken.

## 2. Full affine tilts, with all receiving tails

Work in one spatial and velocity dimension. Fix 1<sigma<2, b>0, a time strip [0,T], and an open spatial interval J. Let

    L_k h(t,x,v)
      =PV int_R [h(t,x,v+w)-h(t,x,v)]
                        k(t,x,v,w)|w|^(-1-sigma) dw,
    k(t,x,v,w)=k(t,x,v,-w),     lambda<=k<=Lambda.        (PAV2)

The profile is smooth and has the exact form

    h(t,x,v)=A(t,x)+Phi(t,v)-a(t,x)v.                    (PAV3)

No uniform bound on a_t or A_x is assumed. Assume the original full-tail integral is defined, for example by a uniform bound

    |Phi(t,v)| <= C(1+|v|)^beta,   beta<sigma,

together with the indicated local smoothness. The velocity-linear term has an absolutely integrable large-mark tail precisely because sigma>1. Its small-mark principal value vanishes by increment evenness. Consequently

    L_k h(t,x,v)=L_k Phi(t,v),                          (PAV4)

even when k depends arbitrarily on t,x,v and w.

Choose a fixed receiver triple v_* - r, v_*, v_* + r, r>0, inside an open velocity interval V_rec. On [0,T] x J x V_rec suppose

    |G(t,x,v)| <= S  almost everywhere,
    G=(partial_t+v partial_x+L_k)h.                    (PAV5)

On that receiver interval assume the uniform, original full-tail bounds

    |partial_t Phi(t,v)| <= M_t,
    int_R |delta_w^2 Phi(t,v)| |w|^(-1-sigma)dw <= M_2. (PAV6)

The same bound M_2 includes every receiving velocity. It is not a bound merely on a truncated collision operator or merely at selected proximal contacts. Define

    B_*=M_t+(Lambda/2)M_2,       F_*=S+B_*.

Then the affine spatial slope satisfies

    |partial_x a(t,x)| <= 2F_*/r^2                     (PAV7)

throughout the strip's interior. Bounds extend to a closed substrip by continuity whenever the profile does.

### Proof, including the essential-source issue

The original equation and (PAV4) give

    G=A_t+v(A_x-a_t)-a_x v^2+B(t,x,v),
    B=Phi_t+L_k Phi,       |B|<=B_* .                  (PAV8)

For almost every (t,x), Fubini yields

    |P(t,x,v)| <= F_* for almost every v in V_rec,
    P=A_t+v(A_x-a_t)-a_x v^2.

For that fixed (t,x), P is a polynomial in v. Continuity of this polynomial extends the inequality to every receiver in V_rec. Thus we do not evaluate an exceptional measurable source or row value on a prescribed velocity section.

Taking the symmetric second difference of this POLYNOMIAL, at the fixed receiver triple, gives

    delta_r^2 P(t,x,v_*)=-2r^2 a_x(t,x).

Since the absolute second difference is at most 4F_*, (PAV7) holds for almost every (t,x). Smoothness of a_x extends it to the full interior. The coefficients A_t and A_x-a_t cancel exactly. No bound on their individual sizes was used, and no collision row was commuted through a velocity difference.

If the original source happens to have a pointwise bound, one can instead write the formal identity

    2r^2 a_x=delta_r^2(Phi_t+L_k Phi)-delta_r^2 G.       (PAV9)

The three occurrences of L_k Phi in (PAV9) use their own original source rows. For an essentially bounded source, the polynomial argument above is the valid proof; (PAV9) must not be interpreted as permission to assign source values on an exceptional trace.

## 3. Quantitative endpoint bounds for the actual proximal law

Suppose in addition that the true proximal objective

    v -> h(t,x,v)+b(v-c)^2

has a unique global minimizer g(t,x,c), smooth on the source-center region considered. A sufficient full-affine assumption is that Phi(t,.) is globally convex, its subquadratic growth makes the objective coercive, and its second derivative is uniformly bounded on the selected velocity region. More generally, it is enough to have uniform strong convexity of the full proximal objective and the following bounds at its winners:

    0<m<=Phi_vv(t,g)+2b<=M<infinity.                   (PAV10)

All constants and required regions are fixed before a native or classical index. The stationarity equation is

    Phi_v(t,g)-a(t,x)+2b(g-c)=0.

Differentiation therefore gives exactly

    g_c=2b/(Phi_vv+2b),
    g_x=a_x/(Phi_vv+2b).                              (PAV11)

Set

    rho=2b/M,       Rho=2b/m,
    L=2F_*/(m r^2).

The source estimate supplies

    rho<=g_c<=Rho,          |g_x|<=L.                  (PAV12)

Now fix ANY continuous center history eta(t), a bounded offset interval I, and the actual family

    C_t^z=z+eta(t),
    (X^z)'(t)=g(t,X^z(t),C_t^z),     X^z(0)=x_0.       (PAV13)

The initial position is independent of z. Require that the family under consideration remains in the source region and its centers remain in the stipulated center region up to T. These are common localization conditions for the family, not independently frozen endpoints after distinct exits. One may instead impose the hypotheses globally, in which case no localization qualification is needed.

For each smooth finite field, the parameter derivative q=partial_z X^z satisfies

    q'=g_x q+g_c,        q(0)=0,
    q(t,z)=int_0^t g_c(s) exp(int_s^t g_x(u)du) ds.     (PAV14)

Hence

    rho int_0^t exp(-L(t-s)) ds
      <=partial_z X^z(t)
      <=Rho int_0^t exp(L(t-s)) ds.                    (PAV15)

At L=0, the integrals are t. In particular, for 0<T_0<=t<=T_1<=T,

    ell:=rho T_0 exp(-LT_1)
      <=partial_z X^z(t)
      <=U:=Rho T_1 exp(LT_1).                         (PAV16)

Both constants are positive and finite. Integrating in z makes the endpoint maps quantitatively bi-Lipschitz. These bounds are uniform over every continuous eta for which the common localization holds.

For eta=sqrt(2)B, (PAV13) is the actual Brownian-center proximal law. At each fixed smooth field, the original split-step Euler construction converges to this ODE on the common region. Its selectors use only the already revealed center history. Conditioning on the whole Brownian path is used only to prove the deterministic endpoint estimate; it changes no adapted choice.

For a family of profiles with the same constants, every retained rational-offset endpoint limit satisfies the same two-sided difference inequalities. Its monotone extension is therefore bi-Lipschitz and has zero singular Stieltjes derivative. No assertion that weak convergence preserves classical derivatives is needed.

## 4. The resulting common occupation, if the actual ranges overlap

Take two actual families satisfying (PAV16) with the same uniform upper constant U. Suppose their independently sampled initial offset densities obey p_i(z)>=p_*>0 on I. Let E be an event of probability p_E>0 on the retained residual probability space such that, throughout [T_0,T_1], both endpoint ranges contain a common spatial interval J_0 and the common localization used above is valid.

For each fixed residual outcome in E and each time, the inverse map is absolutely continuous, with derivative at least 1/U almost everywhere on J_0. Equivalently, for each Borel A subset J_0,

    int_I 1_A(X_i^z(t)) p_i(z)dz >= (p_*/U)|A|.        (PAV17)

This also follows directly from the upper Lipschitz bound: a map with Lipschitz constant U cannot cover A using a preimage of length less than |A|/U. Integrating in time and residual outcome yields the actual occupation lower bound

    nu_i >= (p_E p_*/U) dt dx
              on [T_0,T_1] x J_0,      i=0,1.         (PAV18)

Thus the two actual laws have a common nonzero component. The sampled laws, source bounds and range event must be the SAME ones. This is a proper-class completion of the SOF endpoint-map gate, not proof that unrestricted native fans satisfy (PAV3), (PAV6) and (PAV10).

Strictly positive offset densities without a numerical lower bound still give qualitative common occupation through the bi-Lipschitz map argument. The numerical bound (PAV18) uses the displayed p_* assumption.

## 5. A bounded cutoff-tilt extension for every stable order

The affine cancellation can also be used for 0<sigma<2 without a nonintegrable linear tail. Let psi be one fixed smooth compactly supported function, equal to v on a neighborhood of V_rec and of all selected velocities. Consider instead

    h=A(t,x)+Phi(t,v)-a(t,x)psi(v),       |a|<=A_0.      (PAV19)

Assume the same full-tail existence and Phi bounds as above, and define

    M_psi=sup_(v in V_rec)
             int_R |delta_w^2 psi(v)| |w|^(-1-sigma)dw.

This is finite for every 0<sigma<2 by the fixed smooth compact cutoff. At receivers in V_rec, the source decomposes as

    G=A_t+v(A_x-a_t)-a_x v^2+B,
    B=Phi_t+L_k Phi-a L_k psi,
    |B|<=M_t+(Lambda/2)(M_2+A_0 M_psi).                (PAV20)

The polynomial proof of (PAV7) is unchanged with this enlarged B_*. The literal full receiving values are used; the cutoff is part of the specified profile, not a truncation imposed on its operator.

For the endpoint conclusion, require the FULL objective to be globally strongly convex, and require all relevant winners to remain in the region where psi(v)=v. For example a sufficient uniform condition is

    Phi_vv(t,v)-a(t,x)psi''(v)+2b>=m>0

for all velocity values, together with coercivity and the fixed winner localization. At those winners psi'=1 and psi''=0, so (PAV11)--(PAV18) follow exactly. A bounded Phi and sufficiently large fixed b show that this cutoff proper class is nonempty even when sigma<=1.

The amplitude bound |a|<=A_0 is essential to this stated estimate: the cutoff creates the collision term -a L_k psi, which has not been declared zero. Its coefficient remains in B_*.

## 6. Relation to SCJ and the unresolved general native case

SCJ fits the full affine class with

    A=1+exp(-gamma t)(K+chi_delta(x)),
    Phi=exp(-gamma t)phi(v),
    a=exp(-gamma t)tanh(nx).

Its Phi time derivatives on the fixed receiver interval, full curvature, and proximal convexity bounds are uniform. Its slope a_x=exp(-gamma t)n sech^2(nx) diverges. PAV7 therefore confirms that a uniform two-sided original-source bound is precisely an assumption it cannot satisfy. SCJ's finite ordinary characteristic-variation budget does not replace (PAV5), because PAV uses off-contact receiving velocities.

For a general native profile the velocity curvature can depend on x. The polynomial P in (PAV8) then no longer contains all spatial dependence; the receiver source combination contains the additional characteristic derivative of that x-dependent curvature. Nor does the original selected-contact curvature budget bound the collision term at all three off-contact receivers. These are the exact missing premises in an attempted generalization.

The fixed-velocity commutator in `reselection_optimal_common_flight_cost.md`, frozen blob `b61e534c8fc9aa1c0be075c0771adaaf31e218bf`, equation OC14, records that extra term without suppressing it. A next useful step would pay that term with the native paired source and the same actual receiver laws, or control the weighted tie-surface local time in OC16. No such payment is obtained here.

This note changes no historical source and claims no unrestricted Hölder estimate or target counterexample. Its contribution is a complete source-sensitive repair of one explicit endpoint-failure mechanism, with an essential-source justification and all full-tail restrictions stated.
