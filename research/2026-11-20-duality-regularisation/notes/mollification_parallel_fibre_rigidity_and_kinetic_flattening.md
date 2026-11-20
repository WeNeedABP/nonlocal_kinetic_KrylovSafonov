# Exact parallel fibres, exceptional centres, and a kinetic flattening bound

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **PFR34**.
Status: exact functional corollary and a deterministic solution-dependent
Hörmander estimate under an explicitly stronger full-fibre hypothesis.
No weighted near-null or changing-native-carrier transfer is claimed.

Complete inputs read: BCR34
**2f29eb2ea46a39aad421848336542c2231ced53c**, independently audited
at **393a9501bd0234c1f597ed0759c640f6aaac7e75**; GST34
**fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**; TDP34
**301a78ee51cf9631920dd14fe1927989dab99e2d**; and UNW34
**aee5cd5dae00e0bbf3cce3dd8be775817bd58e06**. The elementary
exceptional-centre argument was also identified independently by
`/root/native_challenge`.

## 1. A bounded nonconstant profile has almost no full odd-reflection centres

Let V be bounded, continuous and nonconstant on R^d. Define

    E={x: V(x+w)+V(x-w)=2V(x) for every w}.       (P1)

Then E has Lebesgue measure zero. It is closed, since the defining
equalities can be tested on countably many rational increments.

For x1,x2 in E, composing the two exact reflections gives

    V(y+2(x2-x1))-V(y)=2[V(x2)-V(x1)]

for every y. Iterating this translation and using boundedness shows
V(x2)=V(x1). Thus every vector in 2(E-E) is a period of V.

If E had positive measure, some bounded subset E0 would have finite
positive measure. Translation continuity of its L1 indicator gives

    ||1_(E0+h)-1_E0||_1 ->0 as h->0.

For all sufficiently small h this is less than |E0|, so E0 and E0+h
intersect in positive measure. Hence a neighbourhood of zero lies
in E0-E0. Every sufficiently small vector would be a period of V;
iteration and continuity would make V constant, a contradiction.
This supplies the elementary measure argument in full, rather than
invoking an unstated rigidity theorem.

Consequently, in BCR's global identity

    delta_w^2 U(x)=a(x)delta_w^2 V(x),
    U=A V+B,

if V is nonconstant then a=A almost everywhere. This conclusion
also applies when U is constant and A=0. The case V constant is
the genuine degenerate exception, since then both profiles are
constant and their multiplier is unconstrained.

## 2. The exact full-current null class has velocity-constant posterior

Use BCR's exact notation at a fixed physical time and spatial fibre:

    Abar(v)=int_age K_h^* pi_h(v)dh,
    Bbar(v)=int_age K_h^* pi_h^2(v)dh,
    s(v)=1-2r(v),

    delta^2 Bbar-2r delta^2 Abar
                    =tau chi(t)s delta^2 W_j.    (P2)

Here every positive age is retained, the current is FULL and
unmasked, tau is finite, and chi is the declared global time weight.
The PTS/GST construction can be rerun for this separately declared
full-current objective using RDI's absolute kernel envelope. An
optimizer of the masked Tail alone is not an optimizer of P2, and
its mark-dependent tail mask cannot be dropped from the identity.
Put

    U=Bbar-Abar,       V=Abar-tau chi W_j.

BCR turns P2 into the exact global relation `U=A_* V+B_*`.
If V is nonconstant, Section 1 shows

    r(v)=(1+A_*)/2 for almost every v.            (P3)

Thus the raw physical posterior is constant along that whole velocity
fibre. If U is constant but V is nonconstant, P3 says r=1/2.
If V is constant, both U and V are constant and no posterior
conclusion follows. Nevertheless that last branch directly flattens
W, as recorded below. These cases are not interchangeable.

The assertion concerns a full-centre, full-increment exact relation.
An L1 residual under a varying native source law does not meet this
hypothesis. Neither does the live carrier of one bounded killed box.

## 3. A bounded Jensen defect controls the whole velocity oscillation

The following elementary estimate is useful because its constant
does NOT depend on the bound for the function. If f is bounded on
R^d and

    |delta_w^2 f(v)|<=K for every v,w,

then

    |f(v+w)-f(v)|<=K for every v,w.               (P4)

Indeed, with d(w)=f(v+w)-f(v),

    d(w)=2^(-N)d(2^N w)
       -sum_(k=0)^(N-1)2^(-k-1)
                         delta_(2^k w)^2 f(v+2^k w).

The first term tends to zero for each bounded f and the sum is at
most K. Thus the finite-stage bound for W_j may depend on j without
entering P4's constant. This is an estimate for the complete increment
family, not merely small receiving increments.

## 4. Exact null plus a nonambiguous fibre flattens the native field

Suppose P2 holds at all centres/increments of a fixed fibre and

    |s(v)|>=epsilon>0 for almost every v.         (P5)

The same conclusions below follow from an almost-everywhere relation
by continuity of the classical receiving differences. No regularity
of s is needed. Let L_age be the length of its age interval, at most H,
and suppose tau chi(t)>0. Since

    0<=Abar<=L_age,
    -L_age/4<=U=Bbar-Abar<=0,

the exact rewrite gives

    tau chi delta^2 W_j=delta^2 Abar+(delta^2 U)/s,
    |delta^2 W_j|<=C H/[tau chi epsilon].         (P6)

Applying P4 yields the global fibre estimate

    osc_v W_j(t,x,.)<=C H/[tau chi(t) epsilon].   (P7)

For the material derivative retain the actual positive lower age e.
TDP's complete receiving estimate implies, uniformly in every source,

    int |delta_w^2 Abar|nu(dw)
       +int |delta_w^2 U|nu(dw)<=C log(H/e).

It follows from the pointwise identity before integration that

    int |delta_w^2 W_j(t,x,v)|nu(dw)
                <=C log(H/e)/[tau chi(t) epsilon].           (P8)

Where the original classical source equation is valid,
`|T W_j+L_(k_*)W_j|<=h_j`, and the row has its original upper bound,

    |T W_j(t,x,v)|
       <=h_j+C log(H/e)/[tau chi(t) epsilon].     (P9)

This is a concrete solution-dependent regularization estimate. The
material derivative is obtained from the ORIGINAL equation at the
same source; no time derivative of the posterior, its affine slope,
or the age backprojections is assumed.

The apparently degenerate V-constant branch is ALSO covered by the
flattening conclusion, without P5. Indeed in that branch

    tau chi W_j=Abar-a spatial-fibre constant.

Thus `osc_v W_j<=H/(tau chi)` and its full stable absolute curvature
is at most `C log(H/e)/(tau chi)` directly. The same original-equation
bound follows. This observation was pointed out by `/root` and does
not impose a posterior condition on that branch. The only remaining
exact-null bad fibres for these estimates have NONCONSTANT V and
small |s|; BCR/P3 makes that s velocity-constant on each such fibre.

## 5. Two velocity changes and forward flights expose the bracket

Here is an exact kinetic consequence of P7--9 under stated path
coverage. Take the two native anchors `(x_i,v_i)` at time zero and
choose 0<l<=T_*/2, with chi(t)=T_*-t. Put

    v_star=v_0+(x_0-x_1)/l,
    x_A(t)=x_0+t v_0,
    x_B(t)=x_1+t v_star.

Their spatial positions agree at time l. Assume that the full-fibre
null holds along these two flight curves for 0<t<l and at the required
endpoint fibres. Assume each such fibre either has constant V or
satisfies the nonambiguity hypothesis P5 with the SAME epsilon.
Assume the original equation is valid along the curves. At every
finite classical stage large enough these curves lie in a fixed
source compact, since the native anchors and l are fixed.

First change the second anchor's velocity from v_1 to v_star, follow
both free flights forward for time l, and change v_star to v_0 at
their common endpoint. Integrating T W along the flights and using
the whole-fibre oscillation for the two velocity changes gives

    |W_j(0,z_1)-W_j(0,z_0)|
       <=C[H+l log(H/e)]/[tau epsilon(T_*-l)]
                                                 +2l h_j.  (P10)

Bounds available only for t>0 extend to time zero by the classical
continuity of W_j; no relation is assumed on an atomic initial law.
The mechanism is the elementary kinetic commutator: changing velocity
before a free flight changes position, and a second velocity change
returns to the common final phase.

Since the native initial gap tends to one, P10 gives, for small
classical errors and l=T_*/2,

    tau <= C_(epsilon,T_*)[H+log(H/e)].           (P11)

This upper bound is only logarithmic in the fine scale. It needs no
uniform bound on ||W_j||_infinity, no velocity first moment, and no
generic adjoint phase density estimate. It is conditional on the
explicit full-fibre/path-coverage hypotheses. If they held uniformly
on a slow native fine-age sequence, P11 would make tau*alpha tend
to zero and would eliminate the large positive-multiplier scenario.

## 6. The precise missing native transfer

For the separately declared FULL-current variant of GST, its dual
controls a residual in the original space-time/source/mark L1
measure. The currently masked tail objective does not itself supply
P2 without an exact recombination. The full-current dual supplies neither a pointwise
full-fibre residual bound nor the path coverage in Section 5.
Small raw-posterior risk bounds the mass of ambiguous sources, but
does not by itself say that every fibre crossed by these two
deterministic connecting flights is nonambiguous. The exact BCR
rigidity does not upgrade that weighted residual to an exact
full-centre identity under changing source laws.

The next executable interface is therefore specific: transfer the
global dual residual to full receiving fibres on enough actual
sources, or construct connecting flights with a quantitatively paid
ambiguous-fibre cost. P7--10 identify the estimate such a transfer
would need to supply; they do not presume it.
