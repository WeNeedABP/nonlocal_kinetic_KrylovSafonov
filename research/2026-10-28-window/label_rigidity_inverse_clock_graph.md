# A one-dimensional inverse clock excludes temporally critical velocity graphs

Date: 2026-10-28. Author: `/root/label_rigidity`.
Status: complete auxiliary candidate; independent reconstruction requested.
This gives a second direction of regularity for graph exclusion: arbitrary
Borel spatial dependence is allowed, but a critical temporal Hölder modulus
is added. It does not resolve arbitrary Borel conditional graphs.

## ICG1. Statement

Let d=1, 0<sigma<2, and let the actual conservative kinetic law (X,V) have

    X'=V,
    lambda |w|^(-1-sigma)<=K_t(w)<=Lambda |w|^(-1-sigma),
    K_t(w)=K_t(-w),

zero symmetric-truncation drift and no continuous velocity martingale, as
in CHX. Let b(t,x) be a finite jointly Borel scalar field. Suppose that on
every compact product box J x K in (0,T) x R there is H_(J,K)<infinity with

    |b(t,x)-b(s,x)|<=H_(J,K)|t-s|^(1/(1+sigma))
                      for t,s in J and x in K.                (ICG1.1)

No continuity in x is assumed. Then

    E integral_0^T 1_{V_t=b(t,X_t)}dt=0.                       (ICG1.2)

Thus any d=1 singular projected component whose monokinetic graph from PSH
admits a countable local cover by fields with (ICG1.1) is absent. This is
complementary to CHX's spatial critical regularity: neither assumption is
asserted for the target's general Borel conditional velocity field.

## ICG2. CHX survives the small transformed drift

The conditional escape proof CHX2--CHX4 remains valid for a one-dimensional
pure-jump velocity U with stable-comparable jump density J_r(z), not assumed
even, provided its decomposition at every sufficiently small cutoff a is

    U_(r+h)-U_r
      = M^a_(r+h)-M^a_r + sum_(r<u<=r+h, |Delta U_u|>a) Delta U_u
          +integral_r^(r+h) B^a_u du,
    |B^a_u|<=C a^(2-sigma).                                  (ICG2.1)

All constants are deterministic and uniform on the law being considered.
Here M^a is the compensated small-jump martingale. Transport is Y'=U.

Indeed choose the same rare-jump amplitude A=M h^(1/sigma) and cutoff
a=epsilon A as in CHX2. Its drift on the last interval has magnitude at most
C h a^(2-sigma), and

    C h a^(2-sigma)/A
      =C epsilon^(2-sigma) M^(1-sigma) h^(1/sigma)->0.          (ICG2.2)

For sufficiently small h this is at most A/16 in unnormalized magnitude.
Use threshold A/16 for the small martingale in Doob's estimate and retain
the jump-mark ball of radius A/8. Choose epsilon first to pay the changed
Doob constant, and M next as in CHX. Small martingale plus drift is at most
A/8; the conditional escape probability stays c M^(-sigma)>0. The same
critical field-freezing argument and upward conditional expectation theorem
therefore exclude any critical spatial graph U=g(r,Y).

The statement also permits a random field g measurable at the initial time,
with the same deterministic modulus bound. In the escape proof, the frozen
field value is then still measurable in the current filtration. The limiting
exact-graph event remains measurable at the terminal left sigma-algebra.
No independence of that initial field from the initial state is required.

## ICG3. Smooth velocity coordinates retain stable bounds and cutoff control

Fix a compact positive velocity strip 0<m<v<M. Choose a global C^2
strictly decreasing diffeomorphism F:R->R which agrees with 1/v on a
neighborhood of [m,M], is affine outside a larger compact interval, and has

    0<l<=|F'(v)|<=L<infinity,  |F''(v)|<=L.

Such a function is obtained by smoothly extending its negative derivative
from that interval to negative constants and integrating. It is globally
bi-Lipschitz. Before exit from the strip, use spatial distance as the clock:

    r=X_t-X_a,  T_r=t,  U_r=F(V_(T_r))=1/V_(T_r).             (ICG3.1)

The clock is continuous and strictly increasing while m<V<M. Its inverse
satisfies

    dT_r/dr=1/V_(T_r)=U_r.                                   (ICG3.2)

The time-changed transformed jump density, at a pre-jump live velocity v,
is

    J_r(z)= (1/v) K_(T_r)(F^(-1)(F(v)+z)-v)
                         |(F^(-1))'(F(v)+z)|.                (ICG3.3)

The factor 1/v is the time change dt/dr. Global bi-Lipschitzness and
m<=v<=M give two-sided stable bounds for J_r with constants depending only
on the strip, F, and lambda,Lambda. This includes jumps that cause exit;
the actual transformed overshoot is kept. Evenness is generally lost.

The cutoff drift of U in its new clock is

    B^a_r=(1/v) PV integral_{|F(v+w)-F(v)|<=a}
                                  [F(v+w)-F(v)] K_(T_r)(w)dw. (ICG3.4)

This formula follows either from the jump Itô formula and the standard
change of truncation, or by applying the original symmetric cutoff and
letting that cutoff decrease to zero. The original linear compensation
has zero principal value because K is even. Large jumps are left as their
actual finite jump sum; no first absolute moment at infinity is assumed.

For completeness, (ICG3.4) has the bound in (ICG2.1). Taylor expansion gives

    F(v+w)-F(v)=F'(v)w+O(w^2),

uniformly on the live strip. For small a, its cutoff domain is an interval
whose positive and negative endpoints have absolute sizes

    a/|F'(v)|+O(a^2).

On the symmetric part of that interval, the linear term cancels exactly
against the even kernel. The quadratic remainder contributes at most

    C integral_0^(C a) w^(1-sigma)dw<=C a^(2-sigma).

The nonsymmetric boundary remainder has width O(a^2), lies at |w| comparable
to a, and contributes at most

    C a * a^2 * a^(-1-sigma)=C a^(2-sigma).

The bounded clock factor 1/v preserves this estimate. Thus the cutoff drift
is uniformly O(a^(2-sigma)), for every 0<sigma<2, including sigma=1. This
is stronger than treating the transformed law as an arbitrary nonsymmetric
stable kernel, which could lose cancellation at sigma=1.

For sigma<1 the original and transformed velocity paths also have finite
variation on compact intervals after the finite large-jump sum is retained.
The argument above does not rely on that extra fact and treats all orders
in the same way.

## ICG4. Stopping, extension, and graph transformation

Fix a deterministic initial time a, a bounded spatial interval K, and a
physical terminal cap b>a inside (0,T). Condition on any initial event in
F_a on which X_a lies in K and m<V_a<M. Stop at the first exit of V from
(m,M), exit of X from K, or physical time b. Call this tau. Before tau,
(ICG3.1) defines the new clock up to

    rho=X_tau-X_a<=M(b-a).

At the endpoint retain the actual velocity overshoot and transformed value
F(V_tau). Extend the new-clock process after rho by an independent symmetric
stable velocity motion, setting its new position to evolve by Y'=U, with
Y_r=T_r before rho. No new jump is inserted at the gluing time. The resulting
law on any fixed new-clock horizon larger than M(b-a) has the stable bounds
and cutoff estimate of ICG2 globally, after enlarging constants. Before rho
these follow from (ICG3.3)--(ICG3.4); afterward they are those of the independent
stable extension. No property of the extension is used to infer a statement
about an original path after tau.

The inverse of the continuous increasing clock is a family of stopping times
in the physical filtration up to tau. Standard stopped compensator substitution
therefore gives (ICG3.3) in the time-changed filtration. It does not assume a
Markov law or independence of future original coefficients.

On the live interval, the original graph constraint V_t=b(t,X_t) is exactly

    U_r=g(r,T_r),
    g(r,y)=F(b(y,X_a+r)).                                    (ICG4.1)

The random parameter X_a is known at new-clock time zero. Clamp the x
argument to the chosen compact spatial interval and clamp y to a slightly
larger physical time interval where (ICG1.1) holds. These clamping operations
leave g unchanged on the live set and provide a Borel field on the entire
new-clock domain. Since F is Lipschitz, (ICG1.1) implies

    |g(r,y)-g(r,y')|<=L H |y-y'|^(1/(1+sigma)),                (ICG4.2)

uniformly in r and in the initially known X_a. There is no requirement of
regularity in r: original spatial measurability has become Borel dependence
in the NEW clock, which CHX allows.

Apply ICG2 and CHX to this new kinetic law and field. The new position T_r
and velocity U_r stay in a fixed compact set before rho. Its occupation on
U=g(r,T) is zero. Changing clocks back gives

    E integral_a^tau 1_{V_t=b(t,X_t)} V_t dt=0.

Since V_t>=m on the live interval, the same unweighted graph occupation
there is zero.

For a negative velocity strip -M<V<-m, use instead r=-(X_t-X_a) and choose
a global increasing bi-Lipschitz C^2 extension F(v)=-1/v on the strip.
Then T'=U=-1/V, the clock factor is 1/|V|, and
g(r,y)=F(b(y,X_a-r)). The proof is otherwise identical.

## ICG5. Countable localization and the zero-velocity set

Use rational initial times, rational spatial intervals, rational physical
time caps, and rational positive or negative velocity strips bounded away
from zero. At every nonjump physical time where V_t is nonzero, cadlag
continuity and continuity of X provide a preceding small interval on which
one of these localizations is live. Thus this countable collection covers
dt tensor P-almost every point with V_t!=0. ICG4 shows that graph occupation
vanishes there.

The remaining set V_t=0 itself has zero occupation by CHX applied to the
constant hyperplane n=1,c=0 (H=0), or directly by its conditional rare-jump
argument. Combining the two parts proves (ICG1.2).

## ICG6. What is and is not gained

This proof permits an arbitrary Borel spatial field b(t,x); no spatial
Lusin extension or regularity is used. It excludes all occupation on the
graph, not just a law which is globally monokinetic. Its additional assumption
is instead a locally uniform critical modulus in physical time. Through PSH
it excludes singular projected components whose conditional velocity has
such a temporal regularity cover in dimension one.

For a fully arbitrary Borel b(t,x), neither its original spatial field nor
the inverse-clock field has a critical position modulus. The coordinate
change does not manufacture one. Therefore ICG is a proper-class advance,
not a proof of unrestricted projected absolute continuity or of the target.

Dependencies inspected: the exact target and PSH source; the complete CHX
candidate in this window; and the actual predictable-law conventions in LSP.
The new work consists of (ICG3.4)'s cancellation estimate, the inverse spatial
clock with true overshoots, and the countable localization back to physical
occupation. These steps need their own independent audit before promotion.
