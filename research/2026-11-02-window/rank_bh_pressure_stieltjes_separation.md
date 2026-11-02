# The actual pressure and full quantile Stieltjes measure are disjoint

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary theorem and a precise regularization consequence;
independent reconstruction requested. The target remains unresolved.

## BHS1. Scope and exact conclusion

Use the actual scalar kinetic law in WCP1 of
`rank_universal_weighted_crossing_pressure.md`, including its explicit
pure-jump and true H^p, p>1, hypotheses. The local bounded-Hessian
argument below only needs MAP's moment identities and nonatomic spatial
laws; the stable lower row enters when WCP/FDC is invoked.

On the interior time--mass strip let

    H(t,m)=integral_0^m Q(t,r)dr,
    A=H_t=integral_0^m u(t,r)dr,
    u(t,m)=E[V_t | X_t=Q(t,m)],
    Pi=-H_tt >=0,              Z=H_mm=D_m Q >=0.

Here Z is the full positive spacetime Stieltjes measure, including the
part singular in the mass variable; it is not merely q(t,m)dt dm. Write
Lebesgue decompositions with respect to ell=dt dm:

    Pi=p ell+Pi_s,          Z=q ell+Z_s.               (BHS1)

The ordinary derivative q agrees ell-almost everywhere with the
specified representative in WCP/FDC (finite ordinary derivative where
it exists, set to zero elsewhere).

Without any graph hypothesis,

    Pi_s is mutually singular with Z_s.               (BHS2)

With a WHOLE ordinary graph, WCP5 additionally yields

    Pi is mutually singular with the FULL Z.           (BHS3)

These are statements about measures on spacetime. They do not assert a
fiberwise product with a continuous pressure primitive, or the missing
normal-cone/entropy chain rule in QHI.

## BHS2. Local bounded Hessian and the singular rank-one argument

Fix a compact buffered rectangle in interior time and 0<m<1. Uniform
first position moments bound every quantile on this rectangle. Uniform
first velocity moments bound |A| by E|V_t|. MAP14--16 therefore give
H in W^(1,infinity)_loc, with weak gradient (A,Q).

The mixed derivative is

    H_tm=H_mt=u ell.                                  (BHS4)

Indeed A_m=u by its cumulative definition, and distributional mixed
derivatives commute. Its density is locally L2 even in MAP8's weaker
true-H^p scope: all quantiles on the fixed compact mass strip lie in a
fixed spatial interval [-R,R], and conditional Jensen gives

    integral_(mass strip) |u(t,m)|^2 dm
       <= E[V_t^2 1_(|X_t|<=R)].                     (BHS5)

MAP8's bounded-hinge product formula pays the time integral on the
right. No global second velocity moment is used here.

The diagonal second derivatives are the positive locally finite
measures -Pi and Z. Consequently grad H=(A,Q) belongs to BV_loc and

    D(grad H) = [[-Pi, u ell], [u ell, Z]].            (BHS6)

Its singular part is exactly diag(-Pi_s,Z_s). Apply Alberti's rank-one
theorem to the BV vector field grad H. With lambda=Pi_s+Z_s, set
a=dPi_s/dlambda, b=dZ_s/dlambda. The polar matrix with respect to lambda
is diag(-a,b), with a,b>=0 and a+b=1. It has rank at most one
lambda-almost everywhere. Thus a b=0 lambda-almost everywhere, which
is equivalent to BHS2.

For the final implication, whole graph plus WCP5 gives Pi({q>0})=0,
so p q=0 ell-almost everywhere. The absolutely continuous parts are
therefore mutually singular; the singular parts are disjoint by BHS2;
each cross pair (absolutely continuous, singular) is automatically
disjoint. This proves BHS3.

The external theorem was checked in the original primary source:
Giovanni Alberti, *Rank one property for derivatives of functions with
bounded variation*, Proceedings of the Royal Society of Edinburgh,
123A (1993), 239--274, Corollary 4.6 and local extension Remark 4.7.
Author-hosted full text:
<https://web.dm.unipi.it/alberti/ricerca/1989-91/rangouno.pdf>.
DOI: <https://doi.org/10.1017/S030821050002566X>.
The theorem is applied to grad H; no stronger unverified Hessian or
slice version is needed.

## BHS3. A paid harmonic-overlap limit for direct H mollification

If two finite positive measures mu and nu are mutually singular, and
rho_e is a common nonnegative approximate identity, then

    integral (mu*rho_e)(nu*rho_e)
                /[(mu*rho_e)+(nu*rho_e)] ->0,          (BHS7)

with the ratio set to zero where the denominator vanishes. To see this,
the integrand is at most min(mu*rho_e,nu*rho_e), whose integral equals

    [mu(total)+nu(total)-||(mu-nu)*rho_e||_L1]/2.

Weak-* convergence and lower semicontinuity of total variation give
liminf ||(mu-nu)*rho_e||_1 >= ||mu-nu||=mu(total)+nu(total),
and convolution gives the reverse upper bound. Thus the last display
tends to zero. The same conclusion holds locally by multiplying both
measures by a common compact cutoff equal to one on a buffer.

Use a compactly supported nonnegative smooth TWO-DIMENSIONAL mollifier
on H, inside a buffered rectangle. Put

    H_e=rho_e*H,
    pi_e=-H_(e),tt=rho_e*Pi,
    q_e=H_(e),mm=rho_e*Z,
    u_e=H_(e),tm=rho_e*u.

For every compact interior K, BHS3 and BHS7 imply

    integral_K pi_e q_e/(pi_e+q_e) ->0.               (BHS8)

This is a direct mollification of the saddle potential H. It is NOT an
assertion about the different pressure/quantile pair obtained by first
spatially smoothing the original phase law and then taking a partial
Legendre transform.

## BHS4. A normalized Minty-coordinate consequence

On a convex buffered rectangle where H_e is smooth define

    S_e(t,m)=(t-H_(e),t, m+H_(e),m).

Its derivative and determinant are

    DS_e=[[1+pi_e,-u_e],[u_e,1+q_e]],
    D_e=(1+pi_e)(1+q_e)+u_e^2 >=1.                  (BHS9)

The symmetric part of DS_e is at least the identity. Integrating along
segments shows

    (S_e(z)-S_e(w)) dot (z-w) >= |z-w|^2.

Hence S_e is injective, is a smooth local diffeomorphism onto its image,
and its inverse z_e=(t_e,m_e) is 1-Lipschitz. Write, on that image,

    Dz_e=[[alpha_e,beta_e],[-beta_e,delta_e]],
    alpha_e=(1+q_e)/D_e,
    beta_e=u_e/D_e,
    delta_e=(1+pi_e)/D_e,
    J_e=det Dz_e=1/D_e,                              (BHS10)

where the quantities on the right are evaluated at z_e. In particular

    alpha_e-J_e=q_e/D_e >=0,
    delta_e-J_e=pi_e/D_e >=0.

Changing variables back to (t,m), for compact K in the rectangle,

    integral_(S_e(K)) (alpha_e-J_e)(delta_e-J_e)
      =integral_K pi_e q_e/D_e
      <=integral_K pi_e q_e/(pi_e+q_e) ->0.            (BHS11)

Thus direct H regularization has a vanishing nonnegative mixed-diagonal
overlap in a uniformly Lipschitz inverse chart. This is an exact
consequence of full measure separation, with no raw product of singular
measures.

## BHS5. What has and has not been closed

BHS3 is strictly stronger bookkeeping than ordinary critical support
Pi({q>0})=0: it also separates Pi from the singular Stieltjes part of Q.
BHS11 provides a bounded, normalized version of this separation.

The next passage is not automatic. Uniformly Lipschitz inverse maps give
weak-* compactness of derivatives, but products of those derivatives
need a separate compensated-compactness or strong-convergence argument.
No limiting product in BHS11 is silently asserted. Nor does disjointness
alone identify Pi with a continuous mass primitive in the normal cone.

In particular, abstract saddle potentials can have disjoint Pi and Z
while their mixed-derivative energy grows. A growing spatial vacuum can
carry such a defect. The actual law retains the stronger physical
identity U_tt=P with P absolutely continuous with respect to
U_xx=dt mu_t (as spacetime measures), and all genuine velocity-source
constraints. Any rigidity conclusion must retain these facts; BHS3
alone is insufficient.

Next concrete action: analyze the completed inverse chart and its
possible collapsed fibers, while retaining the physical moment
domination and the true jump-source identities. This is the remaining
research step, not a claimed closure of the graph contradiction.
