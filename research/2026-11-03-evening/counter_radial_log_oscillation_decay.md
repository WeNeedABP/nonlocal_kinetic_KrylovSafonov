# Uniform oscillation decay for arbitrary stationary kinetic-radial profiles

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete written application of LOG; independent audit requested.
Abbreviation: ROD.

This result removes the power-envelope, periodicity, fixed-shape, and
bounded-transition-width assumptions from the radial center-oscillation
obstruction. It uses the actual original equation at zero velocity,
retains the macroscopic exterior as a bounded forcing contribution,
and uses only finite-rate Borel chains. No infinite-activity rough law
is assumed or obtained by passage to a limit.

The conclusion is uniform oscillation decay toward the radial core.
It is not, by itself, a full local Hölder estimate at every pair of
nearby points of a regularized profile. That distinction is explicit
in ROD7.

## ROD1. Proper-class statement

Fix d>=1, 0<sigma<2, q=1+sigma, and 0<lambda<=Lambda. Fix a small
structural core radius R_0>0, for example R_0=1/16. Let

    rho_r(x,v)=[|x|^2+(|v|^2+r^2)^q]^(1/(2q)),
    0<r<=R_0/4.

Suppose f_r(x,v) is a bounded smooth stationary classical solution of
the exact repository equation, for some admissible increment-even
row in [lambda,Lambda], with

    M=||f_r||_(L^infty(D)),        H=||h_r||_(L^infty(Q)).

Assume only that within the fixed kinetic-radial core it has the form

    f_r(x,v)=b_r(rho_r(x,v))       when rho_r(x,v)<=R_0, (ROD1)

where b_r is C2 on its actual interval [r,R_0]. Its shape and
derivatives may depend arbitrarily on r. Outside this core the
complete actual profile may be arbitrary, subject to its bounded
smoothness and the original equation. In particular no artificial
velocity exterior values are imposed.

There are beta>0 and C<infinity depending only on d,sigma,lambda,
Lambda and R_0 such that, for every r<=R<=R_0/4,

    osc_(rho in [r,R]) b_r(rho) <= C(M+H) R^beta.       (ROD2)

No derivative of b_r or of the row enters C or beta. The estimate
holds separately for every actual profile and source; uniform data
bounds across a family therefore give uniform radial-core decay.

For r=0 the same argument on successively finite logarithmic domains
shows that a bounded smooth-away-from-the-origin stationary radial
profile b(rho_0) has a limit b(0) and

    |b(rho)-b(0)|<=C(M+H)rho^beta.                      (ROD3)

If the original profile is continuous at the origin, that limit is
its actual value there. This r=0 assertion uses no differentiability
at the singular center.

## ROD2. A purely logarithmic consequence of LOG

First consider a bounded function u on (-infinity,T], with
||u||_infty<=M and a finite individual Lipschitz constant U_1 there.
Let n(z,tau) obey LOG1, and suppose its full one-sided generator

    L u(z)=integral_0^infinity [u(z-tau)-u(z)]n(z,tau)d tau

satisfies

    |L u(z)|<=B e^(-gamma z)             for 0<=z<=T,  (ROD4)

where gamma>0. The integral exists absolutely because alpha<1.
No uniform bound on U_1 is required. Then there are constants
C,beta>0, depending only on the LOG parameters and gamma, such that

    osc_(z in [Z,T]) u(z) <=C(M+B)e^(-beta Z)
                                                for 0<=Z<=T. (ROD5)

We prove this entirely with the finite-cutoff chains from LOG.

Fix epsilon>0. Omission of the marks below epsilon changes the
generator by at most

    e_epsilon=C_dom U_1 epsilon^(1-alpha)/(1-alpha),

uniformly on [0,T]. Thus the truncated generator g_epsilon satisfies
`|g_epsilon(z)|<=B e^(-gamma z)+e_epsilon` there. Extend the kernel
outside this interval by any coefficient satisfying the same LOG
bounds; those values will not be used in a stopped generator identity.

Let L be the fixed layer width of LOG, and compare two points z_1,z_2
in [0,T] with |z_1-z_2|<=L. Set

    N=ceil(max(z_1,z_2)/L),        e_i=NL-z_i.

Unless both points are zero, N>=1 and 0<=e_i<=2L. Run the two
overshoot chains from layer N to layer 0 and couple them by LOG.
Their actual positions never increase, so they never use the equation
at a point above their respective initial z_i, even if NL>T.

For the transition from layer j to j-1 define the expected source
reward

    R_j(e)=E_(jL-e) integral_0^(T_((j-1)L))g_epsilon(X_s)ds

if e<L, and put R_j(e)=0 if e>=L. Before a nontrivial crossing,
X_s>(j-1)L>=0, and LOG3 gives

    |R_j(e)|<=H_L[B e^(-gamma(j-1)L)+e_epsilon],
    H_L=(L+2)/ell_0.                                   (ROD6)

This bound is asserted for visited states, which are all <=T.
The bounded function u and the integrable stopping time allow the
finite-chain Dynkin identity, first stopped at a finite auxiliary
time and then by dominated convergence:

    u(jL-e)=E[u((j-1)L-E')]-R_j(e).                     (ROD7)

It is also an exact identity in the deterministic e>=L branch,
since the physical position is then unchanged.

## ROD3. Coupling cancels both terminal values and late rewards

Iterating ROD7 to layer zero and comparing the two coupled chains
gives a terminal difference and a sum of reward differences. Once
their overshoots agree at a layer, their physical positions agree
and the same deterministic reward function R_j is evaluated on
both copies; all subsequent differences vanish. LOG2 therefore
yields, with a constant uniform for e_i<=2L,

    |u(z_1)-u(z_2)|
      <= C M kappa^(-N)
       + C H_L B sum_(j=1)^N e^(-gamma(j-1)L)kappa^(-(N-j))
       + C H_L e_epsilon sum_(j=1)^N kappa^(-(N-j)).   (ROD8)

This comparison uses one common arbitrary sequence of future layer
kernels, as required by permanent coalescence in LOG. It does not
compare two unrelated coefficients or two distinct equations.

Put c_log=(log kappa)/L and choose

    beta=min(gamma/2,c_log/2)>0.                        (ROD9)

The final sum in ROD8 is uniformly bounded by 1/(1-kappa^(-1)).
For the middle sum, factor e^(-beta(N-1)L); the remaining factors
are at most e^(-(gamma-beta)(j-1)L), since c_log>=beta. Summing
that geometric series gives at most C e^(-beta NL). The terminal
term obeys the same bound. Letting epsilon decrease to zero for
this fixed u,T proves

    |u(z_1)-u(z_2)|<=C(M+B)e^(-beta min(z_1,z_2))
                                           if |z_1-z_2|<=L. (ROD10)

The individual derivative U_1 appears only in e_epsilon, which has
now vanished. There is no uniform derivative assumption and no
passage to an infinite-activity process. The elementary N=0 case
has identical points; short initial layers are also covered by the
same estimate after enlarging the constant.

For arbitrary z_1<z_2, insert finitely many intermediate points at
spacing at most L. ROD10 and the geometric sum of
e^(-beta(z_1+jL)) prove ROD5, uniformly in T. This completes the
purely logarithmic estimate.

## ROD4. Exact radial receiving measure and uniform LOG hypotheses

At an actual source with v=0 and rho>=r, choose

    x=sqrt(rho^(2q)-r^(2q))e_1.

The complete receiving radius after w=rho y is rho Phi_a(y), where

    a=r/rho,
    Phi_a(y)=[1-a^(2q)+(a^2+|y|^2)^q]^(1/(2q)).

For tau=log Phi_a, the stable radial measure is
`|S^(d-1)| W_a(tau)d tau`, with W_a exactly as in UPD/LSB:

    B_a=e^(2q tau)-1+a^(2q),
    W_a=e^(2q tau)B_a^(1/q-1)
                       [B_a^(1/q)-a^2]^(-(sigma+2)/2). (ROD11)

Uniformly in 0<=a<=1 and tau>=1, LSB proves
`c e^(-sigma tau)<=W_a(tau)<=C e^(-sigma tau)`.
For completeness the needed near-zero upper bound is

    W_a(tau)<=C tau^(-1-sigma/2)           for 0<tau<=1. (ROD12)

Here is a direct proof. Write h=a^2 and v=|y|^2. Then

    e^(2q tau)-1=(h+v)^q-h^q,
    v(h+v)^(q-1)<= (h+v)^q-h^q <=q v(h+v)^(q-1).

On tau<=1, h+v is structurally bounded. Consequently v>=c tau,
while the exact Jacobian is comparable to
`tau^(-1)v^(-sigma/2)`. This gives ROD12. The comparison follows
by substituting the displayed two-sided bound into
`W_a=e^(2q tau)(h+v)^(1-q)v^(-(sigma+2)/2)`.

Thus any scalar row k(z,tau) in [lambda,Lambda] times
`|S^(d-1)|W_a(tau)` satisfies LOG1 with

    alpha=sigma/2<1,
    C_dom=C_(d,sigma)Lambda,
    c_tail=c_(d,sigma)lambda.                           (ROD13)

All constants are uniform in r and in the source radius. The proof
does not assume that an actual original kernel is angularly radial;
the extremal reduction below constructs only the auxiliary scalar
row needed for this one function.

## ROD5. Macroscopic exterior and essential source norm

Put rho_*=R_0/4 and T=log(rho_*/r). Extend b_r from the core to a
bounded function tilde_b on [r,infinity) by multiplying its values
on [r,R_0] by a smooth cutoff equal to one on [r,R_0/2] and zero
near R_0, and then extending by zero. All these b_r values are
bounded by M: each is attained at an actual zero-velocity source
in the original spatial interior. Thus ||tilde_b||_infty<=M.
The extension has a finite individual derivative on its actual
compact interval, without a uniform bound being asserted.

For a source rho<=rho_*, the actual profile and the radial extension
agree at every receiver with rho_r(x,w)<=R_0/2. At any receiver
where they might differ, the 1-Lipschitz dependence of rho_r on
velocity gives |w|>=R_0/4. Their values differ by at most 2M.
Therefore their full generator actions differ, for every admissible
row, by at most

    C_(d,sigma)Lambda M R_0^(-sigma).                   (ROD14)

This is an actual far-tail estimate, not a deletion of exterior data.
No derivatives of the exterior are used in its numerical bound.

At v=0 the stationary material derivative is zero. To transfer the
essential H to every such source WITHOUT a true-exterior continuity
premise, fix delta_0=R_0/8 (decrease it by a fixed structural factor
if necessary to stay inside the original classical region).
First discard original marks |w|>delta_0. Their absolute action
costs at most C Lambda M R_0^(-sigma). The retained inner paired
extremals and the original material derivative are continuous,
using only local classical regularity and velocity-Hessian
domination. Their almost-everywhere inequalities therefore extend
to each actual zero-velocity source. On |w|<=delta_0 the receiving
values agree with the bounded radial lift tilde_b, by the preceding
radius comparison. Restoring that lift's full tail costs another
C Lambda M R_0^(-sigma). Thus the full AUXILIARY radial extremal
inequalities hold pointwise with bound
H+C Lambda M R_0^(-sigma). No regularity of the actual row, of h_r,
or of the true far exterior is required. This enlarges only the
harmless structural constant in ROD15.

Define

    u(z)=tilde_b(rho_*e^(-z)),           -infinity<z<=T.

This function is bounded by M and has a finite individual global
Lipschitz constant on this fixed domain. Its exact radial positive
and negative receiving masses are

    P(z)=|S^(d-1)|integral [u(z-tau)-u(z)]_+ W_(a(z))(tau)d tau,
    N(z)=|S^(d-1)|integral [u(z-tau)-u(z)]_- W_(a(z))(tau)d tau,
    a(z)=(r/rho_*)e^z in (0,1].

The full stable scaling contributes rho^(-sigma). Consequently
the localized pointwise auxiliary inequalities just proved give

    M^-(z)=lambda P-Lambda N <= B e^(-sigma z),
    M^+(z)=Lambda P-lambda N >=-B e^(-sigma z),
    B=rho_*^sigma[H+C_(d,sigma)Lambda M R_0^(-sigma)].  (ROD15)

The normalized interval [M^-,M^+] therefore intersects
[-B e^(-sigma z),B e^(-sigma z)] at every z in [0,T].

## ROD6. A Borel auxiliary row and conclusion

Let g(z) be the closest point to zero in [M^-(z),M^+(z)]. Then
|g(z)|<=B e^(-sigma z). Define the maximizing row to equal Lambda
on nonnegative increments u(z-tau)-u(z), and lambda on negative
ones; define the minimizing row with those choices reversed.
Their generator actions are exactly M^+ and M^-.

If M^+>M^-, take their convex combination with maximizing weight

    theta(z)=[g(z)-M^-(z)]/[M^+(z)-M^-(z)] in [0,1].

If the denominator is zero, use the constant lower row. This latter
case is correct: either lambda=Lambda, when there is only that row,
or P+N=0, when every row has zero action. The resulting scalar
k(z,tau) is Borel, stays in [lambda,Lambda], and has generator
action exactly g(z) on this u. P,N are continuous for this fixed
Lipschitz u by the uniform integrable majorants in ROD11--12;
Borel measurability would already suffice.

The auxiliary full density n=k|S^(d-1)|W_(a(z)) meets LOG1 by
ROD13. Extend it arbitrarily within the same bounds outside [0,T].
Apply the purely logarithmic result ROD5 with gamma=sigma. This
constructs only finite-rate cutoffs of a Borel scalar row, not a
representation of the original kinetic solution or an infinite
rough process. Its small-mark error vanishes for each fixed u,T
exactly as proved in ROD2--3.

For r<=R<=rho_*, put Z=log(rho_*/R). The interval [Z,T] corresponds
exactly to physical radii [r,R], where tilde_b=b_r. Therefore

    osc_[r,R] b_r <=C(M+B)(R/rho_*)^beta.

Using ROD15 and the fixed structural R_0 gives ROD2. For r=0,
the same construction uses a=0 and can be applied on every finite
log domain. Constants are independent of its endpoint, so the
Cauchy estimate ROD5 gives a unique limiting value and proves ROD3.

## ROD7. Consequences and precise remaining scope

The estimate applies to arbitrary changing radial shapes and actual
bounded forcings. It does not require a power envelope, periodicity,
opposite extrema at comparable radii, a fixed sign-block width, or
a limiting homogeneous tangent. It therefore closes substantially
more of the stationary radial mechanism than FSO/FPL/UPD/CED/LSB
individually did. The exponent supplied by this renewal proof is
positive and explicit through LOG, but is not claimed to have the
sharp linear dependence on lambda/Lambda.

For r>0, ROD2 controls the oscillation on each entire radial core
[r,R]. It does not by itself bound the difference between two radii
that are much closer to one another than their distance to the
origin. In particular it must not be restated as the full target
C^alpha estimate for all regularized radial profiles without an
additional local logarithmic regularity argument. The bounded-domain
LOG assumptions alone allow no such inference, since they impose
only a small-jump upper bound. The actual radial measure has further
small-jump lower structure that has not been used here.

For the unregularized radius, ROD3 is a genuine center estimate:
rho_0(x,v)<=C|(x,v)|^(1/q) near the origin, so continuity there gives
`|f(x,v)-f(0,0)|<=C(M+H)|(x,v)|^(beta/q)` within this radial class.
This is still a proper-class statement about the exact original
equation. The unrestricted measurable nonlocal kinetic regularity
target remains unresolved.

Dependencies: LOG, frozen Git blob
`4b93ff0dbfb766990d28cbdd9ac4a773b9bf067c`; the exact radial
Jacobian from UPD and the exponential-tail computation in LSB,
all reconstructed where used above. No external theorem, presumed
heat-kernel density, action budget, or full kinetic law is imported.
