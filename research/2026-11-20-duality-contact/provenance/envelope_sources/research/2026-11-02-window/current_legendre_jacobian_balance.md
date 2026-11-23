# The common Legendre coordinate has an exact phase Jacobian balance

Date: 2026-11-02. Author: /root/signed_current.
Status: smooth nondegenerate coordinate identities and a paid jump-map
comparison; independent reconstruction requested. The original Holder
problem is not resolved.

The phase identity was independently obtained by /root/direct_contact.
This note owns its writeup, retains the actual nonlinear jumps, and
separates it from QDC's special quadratic, center-independent spatial
coordinate.

## LJB1. A common coordinate for one potential

Let B>0 and let F(t,x,v) be smooth on the region being used. Assume

    D_v(t,x,v):=2B I-F_vv(t,x,v)
                       has d0 I<=D_v<=d1 I, 0<d0<=d1.       (LJB1)

Use a region on which all maps below are diffeomorphisms and all jumps
and paths used remain in that region. A convenient sufficient global
hypothesis is LJB1 on all velocities. Then

    Psi(t,x,v)=v-F_v(t,x,v)/(2B)

is a globally invertible, uniformly bi-Lipschitz gradient map. Its
inverse is beta(t,x,z). It is the original quadratic-envelope maximizer
when the global attainment condition is satisfied. Define

    D(t,x,z)=D_v(t,x,beta(t,x,z)),
    rho(t,x,z)=det(beta_z)=(2B)^d/det D,
    q(t,x,v)=(partial_t+v.grad_x)F(t,x,v),
    A(t,x,z)=[F_x-q_v](t,x,beta)/(2B).                    (LJB2)

All derivatives in q_v are derivatives of the smooth function q; no
derivative of a merely measurable kernel is taken. In particular a
bound on q alone does not bound A.

Since q_v=(partial_t+v.grad_x)F_v+F_x,

    (partial_t+v.grad_x)Psi=[F_x-q_v]/(2B).              (LJB3)

Thus actual free trajectories X'=V, V'=0 transform to

    X'=beta(t,X,Z), Z'=A(t,X,Z).

The center drift A is part of this statement. Dropping it would replace
the actual common-potential flow by a different one.

## LJB2. Exact weighted phase-volume conservation

The density rho satisfies

    partial_t rho+div_x(rho beta)+div_z(rho A)=0.         (LJB4)

This is most directly proved without expanding any third derivatives.
The coordinate change (x,v)->(x,Psi(t,x,v)) has inverse volume element
dx dv=rho(t,x,z) dx dz. For a compactly supported smooth test phi,
pull phi(t,x,Psi(t,x,v)) back to the original variables. Its free
transport derivative is

    phi_t+beta.grad_x phi+A.grad_z phi.

Original free transport preserves dx dv. Integrating, with the actual
time endpoints if the test does not vanish there, gives LJB4 in weak
form. This proof also shows what a future lower-regularity extension
would need to preserve: the common map, its Jacobian, the center drift,
and both time faces.

For comparison, in one dimension

    beta_z=2B/D,
    A_z=beta_x-q_vv/D,
    (partial_t+beta partial_x+A partial_z)D
                                  =2D beta_x-q_vv.      (LJB5)

Consequently the separate q_vv and F_vvv terms of a calculation that
holds z fixed combine into the divergence identity for rho=2B/D.
The harmless constant 2B can be omitted in this scalar identity.
This is distinct from QDC's spatial density D^(-1/2): that density
is independent of z only for the exact quadratic-velocity class.

LJB4 does not itself bound the spatial flow with a prescribed additive
center path. It describes the joint (x,z) flow with its specific A.

## LJB3. Physical jumps form a conjugated translation group

A physical velocity mark w produces the actual center jump

    Xi_w(t,x,z)=Psi(t,x,beta(t,x,z)+w).                   (LJB6)

For fixed (t,x), these maps obey

    Xi_w composed with Xi_u=Xi_(w+u), Xi_(-w)=Xi_w^(-1),
    rho(Xi_w(z)) det[D_z Xi_w(z)]=rho(z).                (LJB7)

Indeed

    D_z Xi_w=D_v(t,x,beta+w) D_v(t,x,beta)^(-1),

and the determinants cancel. Thus each physical translation preserves
the weighted center volume, exactly. A constant source-independent
even physical row would therefore be symmetric in this weighted
volume. General increment-even rows depend on the departure velocity,
so that conclusion does NOT follow for the target class.

Writing the transformed increment as zeta=Xi_w(z)-z gives

    w=beta(z+zeta)-beta(z),
    K_tilde(z,zeta)=K(t,x,beta(z),w) rho(z+zeta).         (LJB8)

The uniform D bounds preserve two-sided stable comparability, with
constants depending additionally on B,d0,d1. But physical evenness
relates Xi_w to Xi_(-w), not generally zeta to -zeta. In particular
the new kernel must not be declared increment-even. The identity

 rho(z)K_tilde(z,z'-z)
   =rho(z)rho(z')K(t,x,beta(z),beta(z')-beta(z))

makes the remaining departure-state dependence explicit.

## LJB4. The exact stochastic drift must also be retained

Take an even physical cutoff chi(w), equal to one near zero and
compactly supported. The compensated center jump operator is

 int [phi(Xi_w(z))-phi(z)
                     -chi(w) grad_z phi(z).(Xi_w(z)-z)] K(dw).

Because physical increment evenness cancels the linear odd term,
the center drift accompanying it is

    epsilon A+b_chi,
    b_chi=int chi(w)[Xi_w(z)-z-Psi_v(t,x,beta)w]K(dw),   (LJB9)

where physical time and position run with signs
dt/dr=epsilon, dX/dr=epsilon V, epsilon in {+1,-1}.
The small-mark integrand is O(|w|^2), so this formula is legitimate
under the usual smoothness and stable order sigma<2. It is an exact
coordinate transformation of the original path and keeps its source
labels and history; it creates no independent additive channel.

If all physical marks have finite first tail moment and one uses full
compensation, b_chi becomes L_v Psi=-(L_v F_v)/(2B). In particular for
the actual bounded-mark reduction and backward physical time,

    center drift=[q_v-F_x-L_v F_v](t,x,beta)/(2B).        (LJB10)

For the full stable tail with sigma<=1, full compensation is not an
absolutely convergent convention in general; LJB9 is the safe formula.
No large-mark compensation is silently inserted.

Even for a linear potential equation q=L_v F+h, the difference
q_v-L_v F_v is formally [partial_v,L_v]F+h_v. Measurable original
rows do not pay this expression by differentiation. For a logarithmic
potential an additional differentiated exponential dissipation is
present. LJB10 records these terms; it does not bound them.

## LJB5. The actual receiving energy pays the nonlinear jump mismatch

Assume now that F is globally bounded with oscillation at most L,
that its global quadratic envelope has the maximizer beta, and that
the same uniform Hessian bounds LJB1 hold. Let

    g(z)=sup_v {F(v)-B|v-z|^2}, v=beta(z),
    R_self(z,w)=exp(F(v)-F(v+w))-exp(g(z)-g(z+w)),
    E(z)=int R_self(z,w) K(t,x,v,dw).

The actual envelope comparison gives R_self>=0. The exact Fenchel-gap
identity RMM5, applied to H(v)=B|v|^2-F(v), and d0-strong convexity give

    r(z,w):=g(z+w)-g(z)-F(v+w)+F(v)
       >=(d0/2)|v+w-beta(z+w)|^2.

Since Psi is d1/(2B)-Lipschitz and Psi(beta(z+w))=z+w,

    |Xi_w(z)-z-w|^2
       <=[d1^2/(2B^2 d0)] r(z,w).

Finally R_self=exp(g(z)-g(z+w))(exp(r)-1)>=exp(-L)r.
Therefore the actual, source-history-preserving estimate is

    int |Xi_w(z)-z-w|^2 K(t,x,beta(z),dw)
       <=[exp(L)d1^2/(2B^2 d0)] E(z).                    (LJB11)

This measures the difference between the true transformed physical
jump and the independent additive jump that a center surrogate would
like to use. It is a genuine squared-jump payment from the original
receiving residual, not an assumption about an arbitrary drift field.

It does not bound the compensated drift b_chi by Cauchy--Schwarz with
the total small-mark mass: that mass is infinite. Nor does a quadratic
coupling cost alone imply a density minorization on arbitrary Borel
sets. Those two unsupported inferences would lose the actual issue.

## LJB6. Exact remaining use

One may try a weak joint-Jacobian argument using LJB4 and the paid
mismatch LJB11. Such an argument must still handle the actual drift
LJB9, the non-additive jump maps, the departure-state row dependence,
and buffered geometry. In the quadratic class D has no center
dependence and QDC already supplies a simpler spatial coordinate.
For the unrestricted potential these identities organize the missing
terms; they do not replace their payment.

## LJB7. Stronger jump payment without invertibility or a positive lower Hessian

/root/direct_contact observed that the Fenchel gap can instead pay a
gradient mismatch by the smooth-convex descent inequality. In fact its
descent proof does not require convexity. Here is the precise stronger
statement, independent of the nondegenerate coordinate assumptions in
LJB1--4.

Let F be smooth, globally bounded with oscillation at most L, and assume
only the global upper Hessian bound

    H(v)=B|v|^2-F(v), Hess H(v)<=d1 I, d1>0.            (LJB12)

Let v be an actual global envelope maximizer at c. Define the physical
center map Psi(a)=grad H(a)/(2B), without assuming it is invertible,
and retain the actual residual R_self(c,w) and E(c) of LJB5. Then

    int |Psi(v+w)-c-w|^2 K(t,x,v,dw)
                          <=exp(L)d1 E(c)/(2B^2).       (LJB13)

Proof. For any a,p put f_p(y)=H(y)-p.y. The global upper Hessian bound
gives the legitimate trial-point estimate

 f_p(a-grad f_p(a)/d1)
       <=f_p(a)-|grad f_p(a)|^2/(2d1).

Since bounded F makes H coercive, inf f_p is finite and H*(p)=-inf f_p.
Consequently

    H(a)+H*(p)-p.a>=|grad H(a)-p|^2/(2d1).             (LJB14)

Set a=v+w and p=2B(c+w). The left side is the exact receiving gap r,
and the right side is 2B^2|Psi(v+w)-c-w|^2/d1. Combine with
R_self>=exp(-L)r and integrate against the actual departure row.
The source first-order condition also gives Psi(v)=c.

Thus LJB13 survives degeneration of D from below and even allows
nonconvex H. Its additional hypothesis is an upper bound for Hess H,
equivalently a lower Hessian bound for the ORIGINAL F. This hypothesis
is not inferred from a paid residual or from the hard envelope's own
semiconvexity. Applying it to an envelope in place of the original F
would require that envelope's exact PDE and receiving residual anew.

With only a local Hessian bound, the displayed descent trial must lie
in the controlled source region for every mark used. Otherwise one
must shorten the descent step and retain the resulting linear/quadratic
truncated gap bound; the global quadratic estimate cannot simply be
asserted on an unbuffered local patch.

This strengthens the mismatch payment only. The actual transformed
drift, failure of additive jump structure, and common-state versus
separate-path issues remain as in LJB4--6 and CDC3.
