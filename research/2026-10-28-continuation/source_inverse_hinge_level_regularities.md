# An inverse hinge coordinate with superquadratic tangential derivative

Date: 2026-10-28. Author: /root/audit_new.
Status: auxiliary coordinate and integrability calculation; boundary
lifting is explicitly not established. Independent audit requested.

## IHL1. Hypotheses and a general inverse-BV lemma

Let H belong to W1,1 on (a,b) times a bounded y interval, with

    r=H_t>=0,       p=H_y,       p=0 almost everywhere on {r=0}.

Use the absolutely continuous, nondecreasing representative on almost
every vertical line. Endpoints a,b may be chosen among its good trace
times. Define the clipped inverse on the whole h axis by

    T(h,y)=a+integral_a^b 1_{H(t,y)<h}dt.

It is bounded between a and b. Write G(t,y)=(H(t,y),y). Direct
distributional differentiation gives the exact signed-measure formulas

    D_h T=G_#(dt dy),             D_y T=-G_#(p dt dy).       (IHL1.1)

Here and below all statements are local in y, avoiding lateral boundary
terms. To check the second identity, for a smooth compactly supported
test psi(h,y), put Psi(s,y)=integral_s^infinity psi(h,y)dh. The ordinary
Sobolev chain rule for this smooth bounded-gradient Psi gives

    integral Psi_y(H(t,y),y)dy
       =integral psi(H(t,y),y) p(t,y)dy.

Integrating in t is exactly the distributional calculation for D_y T.
Differentiating the indicator in h proves the first identity. Their
total variations on compact sets are bounded by b-a and integral|p|,
so T is locally BV. No inverse chain rule for a current was used.

The one-dimensional area formula for the nondecreasing AC vertical
maps gives

    G_#(r dt dy)=1_Omega dh dy,
    Omega={(h,y):H(a,y)<h<H(b,y)}.                         (IHL1.2)

At almost every point of Omega the inverse is unique among points
with r>0. Values on plateaus and exceptional vertical images have
zero dh dy measure. Since p vanishes on {r=0}, (IHL1.1) consequently
implies

    D_y T = -1_Omega (p/r)(T(h,y),y) dh dy.               (IHL1.3)

In particular there is NO singular y derivative. The possible singular
part of D_h T is precisely the push-forward of 1_{r=0}dt dy; it is
singular with respect to dh dy because those vertical critical images
have zero one-dimensional measure. The ordinary part of D_h T is
1_Omega/r(T(h,y),y). The formulas include clipped endpoint plateaus.

## IHL2. The inverse hinge coordinate gains superquadratic integrability

Under the WHOLE-graph and spatial-occupation-AC assumptions of HHE,
in the moving coordinate y=x-ct,

    r=H_t=rho(b-c)^2,             p=H_y=rho(c-b).

The HHE hypotheses make these locally integrable and satisfy IHL1.
The terminal estimate below excludes b=c in occupation measure. For a full stable law use the
audited PTC estimate directly. For a bounded-jump law retaining the
stable lower bound on 0<|w|<R, the following local-clock extension
pays the same input rather than applying full-stable PTC outside its
scope. Set delta_*=(R/4)^sigma. In PTC's ratio-band induction restricted
to terminal elapsed times at most delta_*, every selected escape
interval has length delta<=t/2<=delta_*/2. Its selected mark scale
A=delta^(1/sigma) is below R/4, and the small mark balls of FCR2 lie
strictly inside the retained radius. Thus that exact escape probability
is unchanged. The original maximal upper tail estimate is unchanged
at every radius because the bounded-jump upper kernel is still bounded
by the full stable upper kernel. All parts of the same ratio induction
therefore apply for elapsed times at most delta_*. For an arbitrary
terminal time t, condition at t-L with L=min(t,delta_*) and apply this
local result on the final interval. It gives

    sup_c P(|V_t-c|<=z)<=min(1,C(z/L^(1/sigma))^beta),
    L=min(t,delta_*).                                    (IHL2.0)

The constants depend on the stable bounds, sigma, and the retained
radius through this clock; no lower bound outside R is invoked.
Either version gives, for every0<q<beta and every compact positive-time strip,

    integral rho(t,x)|b(t,x)-c|^(-q)dt dx < infinity.       (IHL2.1)

Indeed this is E integral|V_t-c|^(-q)dt. Layer cake applied to the
appropriate terminal velocity small-ball estimate bounds the expectation
by C t^(-q/sigma) in the full case and C min(t,delta_*)^(-q/sigma) in
the retained-radius case. Both are integrable on the stipulated strip.
The same calculation works with a past-known target and positive
elapsed time.

Combining the inverse formula and the exact Jacobian gives

    integral_Omega |T_y|^(2+q) dh dy
       =integral_a^b integral rho |b-c|^(-q)dt dy.          (IHL2.2)

The right side may be restricted to the physical y interval in IHL1.
The exponent gain comes from the factor r in dh dy: explicitly,
|p/r|^(2+q) r=rho |b-c|^(-q). Thus T_y belongs to L^(2+q), while
the h derivative need only be a measure. For almost every h the
level graph y->T(h,y) is locally W1,2+q and therefore AC and Holder
continuous with exponent 1-1/(2+q). This is an anisotropic statement,
not an assertion that T belongs to W1,2 in both variables.

## IHL3. The source and the exact restricted test identity

Suppose the finite original hinge identity of HHE holds, with density

    q_c=rho ell_c(t,y,b) dt dy,
    div C^+=q_c,       C^+=(p_+,-r 1_{p>0}).

Because q_c vanishes on {r=0}, its push-forward has an ordinary density

    G_#q_c = qtilde dh dy,
    qtilde=1_Omega [ell_c/(b-c)^2](T(h,y),y).             (IHL3.1)

Let theta=1_Omega 1_{p(T,y)>0}; equivalently theta=1_{T_y<0} on
the active inverse domain. For every smooth compactly supported
physical-coordinate test phi(t,y), the original divergence equation,
the vertical area formula, and the AC chain rule on almost every
inverse level give the exact identity

    integral theta partial_y[phi(T(h,y),y)] dh dy
       =integral phi(T(h,y),y) qtilde(h,y)dh dy.          (IHL3.2)

The derivative in this display is phi_y(T,y)+phi_t(T,y)T_y and is
integrable. This is a theorem for the displayed restricted test class.
It does NOT establish the same identity for every smooth psi(h,y).

For a fixed finite annulus of the original kernel, its hinge contribution
ell_(c,A) is uniformly bounded above. The pushed positive annular source
therefore satisfies

    0<=qtilde_A<=C_A |T_y|^2,
    qtilde_A belongs locally to L^(1+q/2)(dh dy).         (IHL3.3)

It also has the usual lower bound on the prescribed velocity window.
Only the full hinge source occurs in (IHL3.2); replacing it there by
the annular part would discard other nonnegative original sources.

## IHL4. The exact outstanding obligation

If (IHL3.2) extended to all compactly supported smooth functions of
(h,y), it would give -partial_y theta=qtilde. Since theta is binary
and qtilde is an L1 density, one-dimensional slicing would force theta
to be AC and constant on each connected y interval, and qtilde would
vanish. This would contradict the positive original annular source.

That extension of the test class is NOT proved. Superquadratic
integrability of T_y alone is not enough to infer it: existing generic
rank countertests already have inverse quantiles Lipschitz in their
time coordinate while their label chain rule fails. The special sign
theta=1_{T_y<0}, the positive hinge source, and the pressureless origin
would have to enter any additional density or boundary-lift argument.
The formulas above preserve this exact gap instead of calling an
unproved mass-coordinate change a chain rule.

Dependencies: HHE; PTC at b2e48bd3e2adf15c23fc469d1f9b6860b004ccca
and its independent audit; MFC's fixed velocity nonresidence.
