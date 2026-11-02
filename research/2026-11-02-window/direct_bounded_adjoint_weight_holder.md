# A common bounded adjoint weight: actual laws and interior Holder regularity

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: complete proper-class candidate, independent audit requested.
The form lemma is `current_invariant_weight_dyadic_form.md` (IWS),
independently reconstructed and audited in this window. The construction
below pays its hard-truncation issue explicitly. No fixed reversible or
finite square-sector premise is imposed here.

## BAW1. Exact global-velocity additional hypothesis

Keep the target's increment-even stable-comparable kernel. Assume ONE
weight omega(v), independent of t,x, satisfies

 0<b0<=omega(v)<=b1<infinity,
 g(t,x,v)=L_(t,x)^* omega(v),
 |g(t,x,v)|<=M omega(v)                              (BAW1.1)

in distributions in v, with g represented by a measurable function.
These conditions are assumed on ALL velocity space, uniformly over
the needed t,x region. Set J(t,x,v,v')=omega(v)K(t,x,v,v'). Equivalently,

           L_J^transpose 1=g.                      (BAW1.2)

The invariant case is g=0. Neither detailed balance nor a principal
value expression or uniform truncation bound for g is assumed. The
constants below may depend on d,s,lambda,Lambda,b0,b1,M. The original
unrestricted problem supplies neither omega nor this bounded defect.

The global-velocity scope is deliberate. A smooth source cutoff of a
nonsymmetric conductance introduces L_J^transpose chi, which need not
be bounded merely from (BAW1.1). No symmetric orbit extension is
borrowed for this class. Outside the needed t,x region, extending J by
a fixed symmetric stable baseline is harmless for the same global
weight and gives g=0 there, with controlled stable constants.

## BAW2. The paid full form and energy

IWS proves directly from row evenness, the pointwise stable upper bound,
and (BAW1.2) that

       L_J,L_J^transpose : H^s -> H^{-s}            (BAW2.1)

are uniformly bounded, where sigma=2s. Its full product identity gives

 2<L_J f,f>=integral g f^2
                  -integral J(v,v')|f'-f|^2.       (BAW2.2)

This is a coercive energy bound up to the bounded potential g. It holds
for the FULL operator. Hard jump truncations of J need not retain it
with a uniform bounded potential, so the next construction does not
truncate the original row first.

## BAW3. Simultaneous endpoint convolution preserves the defect

Let eta_epsilon be a nonnegative smooth velocity approximate identity.
Define

 omega_epsilon=eta_epsilon *_v omega,
 J_epsilon(v,v+w)=integral eta_epsilon(z)J(v-z,v-z+w)dz. (BAW3.1)

The t,x parameters are left unchanged. The new row is still even in w.
It obeys exactly

 lambda omega_epsilon(v)nu(w)<=J_epsilon(v,v+w)
                         <=Lambda omega_epsilon(v)nu(w),

where nu(w)=|w|^{-d-sigma}. Thus K_epsilon=J_epsilon/omega_epsilon
retains the original stable constants and row evenness. Simultaneous
translation of both endpoints commutes with the distributional adjoint,
so

 g_epsilon=L_(J_epsilon)^transpose1=eta_epsilon*g,
              |g_epsilon|<=M omega_epsilon.        (BAW3.2)

This statement is distributional initially. It also has a classical
paired-integral realization: source-velocity derivatives at fixed w
satisfy |D_v^2 J_epsilon(v,v+w)|<=C epsilon^{-2}nu(w). By row evenness,

 g_epsilon(v)=1/2 integral [J_epsilon(v+w,w)
                 +J_epsilon(v-w,w)-2J_epsilon(v,w)]dw,        (BAW3.3)

where the shortened notation J_epsilon(v,w) means J_epsilon(v,v+w).
The paired integral is absolutely convergent at zero and at infinity.
Its distributional value is (BAW3.2), hence the two agree almost
everywhere.

For the finite cutoff |w|>delta let g_(epsilon,delta) denote its
adjoint defect. Then

 ||g_(epsilon,delta)-g_epsilon||_infinity
                     <=C epsilon^{-2}delta^(2-sigma). (BAW3.4)

Choose a deterministic diagonal delta=delta(epsilon) decreasing to
zero such that epsilon^{-2}delta^(2-sigma) tends to zero. For example
one may decrease delta faster than epsilon^(3/(2-sigma)), adjusting a
fixed constant if needed. After division by omega_epsilon>=b0,

        |g_(epsilon,delta)|<= (M+o(1))omega_epsilon. (BAW3.5)

These are ACTUAL finite-rate processes for the explicitly regularized
rows. Their endpoint limit will be identified with the original row;
the approximants are not mislabeled as the original physical process.

## BAW4. Uniform finite-rate bounds and passage to the full equation

For each diagonal approximant, positivity and the actual finite-jump
construction give Linfinity contraction of the function evolution.
The finite product identity with (BAW3.5) gives, in the measure
mu_epsilon=omega_epsilon dx dv,

 ||U_epsilon(t,r)||_(Lq->Lq)<=exp(CM_1(t-r)/q),
 ||U_epsilon(t,r)^transpose||_(Lq->Lq)
                             <=exp(CM_1(t-r)(1-1/q)),          (BAW4.1)

where M_1=M+1 and 1<=q<=infinity. The adjoint conserves mass, while
its constant-density barrier grows at rate at most M_1. These claims
are for finite rates, so they follow directly from the nonnegative
jump generator and its bounded defect; no limiting maximum principle
is inserted.

Both function and density evolutions have a uniform weighted L2 bound
and integrated TRUNCATED collision energy. For every fixed larger mark
cutoff, weak lower semicontinuity and then monotone convergence give
full H^s energy to a limit, exactly as in RWE3. The weight converges
almost everywhere and strongly locally, with the same bounds, so these
weak limits use the correct limiting measure omega dx dv.

Here is the nontrivial weak-equation passage for a function solution
f_epsilon. For a smooth compact test phi use the FULL finite-cutoff
product identity

 <L_(J_epsilon,delta)f_epsilon,phi>
  =-<f_epsilon,L_(J_epsilon,delta)phi>
       -integral J_(epsilon,delta)delta f_epsilon delta phi
       +integral g_(epsilon,delta)f_epsilon phi.    (BAW4.2)

The smooth test generators converge strongly in local L2 to L_J phi:
first restrict to a finite mark annulus and use ordinary convolution
convergence of the bounded coefficient, then use the uniform paired
second-difference bound on the small band and the stable tail bound.
The g terms converge strongly locally, by (BAW3.2)--(BAW3.4). The
cross-difference term passes on each fixed band by the same strong
coefficient/weak-solution pairing; its remaining small band is at most
C delta_0^(1-s) times the energy bound. Thus (BAW4.2) converges to the
full weak equation.

The adjoint equation is simpler: it is tested as
<f_epsilon,L_(J_epsilon,delta)phi>, so the original row-even smooth
test estimate directly pays its small band. No transposed first
velocity moment is used. Testwise equicontinuity gives the initial
weak traces. The uniform per-time energy bounds give the strong
initial trace for the fixed-data construction.

After passage, IWS's bounded form and the fixed weight allow the same
time-space mollification energy identity and uniqueness proof as RWE4.
The backward-adjoint bilinear argument also gives uniqueness with a
weak initial L2 trace. It follows that the full evolutions compose,
are positive, and satisfy (BAW4.1) with controlled constants. Their
bounded potential and exact energy are those of the ORIGINAL operator.

## BAW5. Actual original-row path identification and classical comparison

Take a fixed bounded compactly supported physical initial density
rho_0 dx dv, and use rho_0/omega_epsilon as its relative initial
density. Equation (BAW4.1) gives a uniform bound on every forward
physical density on finite time intervals. Thus the occupation
measures of the actual approximating paths are uniformly dominated
by ordinary dt dx dv on compacts.

Uniform row-even stable maximal estimates and Aldous bounds give
path tightness; integrated position stays continuous. For a compact
smooth phase test, its regularized generator converges in local L1
to the original bounded measurable generator. This follows from
source-velocity convolution convergence on finite mark annuli and
uniform small-band second-difference and tail bounds. Approximate
the original generator in local L1 by continuous functions. The
occupation domination pays BOTH that approximation and the generator
regularization error. Consequently any selected path limit solves the
original measurable-row martingale problem. Its energy densities are
identified by BAW4 uniqueness.

Bounded past cylinder weights retain uniform L2/energy budgets; weak-
trace adjoint duality gives the corresponding conditional transitions.
Only ordinary absolutely continuous initial laws are needed. No source-
Palm or exceptional-state Markov property is asserted.

The same actual laws can be stopped in buffered phase domains. For a
bounded classical solution of the original equation, its regularized
operator error tends to zero in local L1 on the stopped equation
compact. Its OWN compact velocity Hessian pays the small marks, and
bounded exterior values plus coefficient convolution convergence pay
the remaining marks. Occupation domination passes its stopped
comparison, with the real bounded source h. This is done for each
fixed bounded initial density before those densities are concentrated
at eventual classical evaluation points.

## BAW6. Smoothing and a localization commutator with the correct direction

The full energy, (BAW2.1), and (BAW4.1) pay the RWS time-cutoff gain
and interpolation iteration for both the original function evolution
and its time-reversed adjoint. Hence the whole kernels have a uniform
positive-age L1-to-Linfinity bound. Killed densities are dominated by
those full laws and have the same bound after positive age, independent
of the initial probability density's Linfinity or L2 norm.

Uniform interior energy after positive age does not require a global
hard-killed restart theorem. There is an elementary commutator payment.
For a smooth bounded velocity cutoff chi,

 [L_J,chi]phi=phi L_J chi
                         +integral delta chi delta phi J.    (BAW6.1)

Original row evenness bounds L_J chi in Linfinity. Also
integral |delta chi|^2 J is uniformly bounded, so Cauchy--Schwarz gives

             [L_J,chi]:H^s -> L2,                 (BAW6.2)

with a controlled norm. Taking the adjoint gives

             [L_J^transpose,chi]:L2 -> H^{-s}.    (BAW6.3)

These are different directions and must not be interchanged.
If p is an actual killed density, chi p satisfies the local adjoint
equation with the commutator source in (BAW6.3), whose norm is bounded
by the L2 norm of p. A time-space cutoff adds only bounded transport
terms on the compact velocity support. Testing with chi p and using
(BAW2.2), Young's inequality absorbs the commutator energy. The
remaining cost depends only on the positive-age L2 bound. Each
individual killed density already has finite energy from its own
bounded initial law; this estimate improves that bound uniformly.
No pointwise Linfinity bound for a fractional cutoff commutator of
an arbitrary bounded solution is claimed.

## BAW7. Renormalized adjoint positivity with bounded defect

Let p>=0 be a bounded positive-age adjoint energy density, killed
outside a velocity ball V. Its exact renormalization is

 omega T_eps beta(p)=L_J^transpose beta(p)
           +D_beta^rev(p)+(p beta'(p)-beta(p))g,    (BAW7.1)

with the nonnegative concave remainder D_beta^rev from SWA6. The
identity is justified directly by the fixed-weight energy chain rule
and IWS form, or by the paid approximants above. The transposed row
is never declared increment even.

First take beta_delta(z)=delta log(1+z/delta). Both beta_delta(p)
and p beta_delta'(p)-beta_delta(p) tend to zero in local L1. Moving
L_J^transpose onto the smooth test invokes the ORIGINAL row-even
J. The bounded g term vanishes. Fatou's lemma on the nonnegative
remainder therefore gives

 1_(p(v)=0) integral p(v')J(v',v)dv'=0.

Stable positivity makes 1_(p>0)=q(t,x) independent of v inside V.
Next use b_delta(z)=log(1+z/delta)/log(1/delta). It tends to q and
p b_delta'(p)-b_delta(p) tends to -q. Boundedness of g and the smooth
original-row test generator allow passage directly. The result is

 omega T_eps(q1_V)-L_J^transpose(q1_V)+qg>=0.

Since g=L_J^transpose1, the two adjoint terms cancel except for
-q integral_(v' outside V)J(v',v)dv'. Thus on V0 compactly inside V,

                     T_eps q>=-Cq.                (BAW7.2)

As in WRP4, use smooth velocity localization and then the affine
continuity in the fixed velocity parameter to obtain this inequality;
no rough reciprocal-weight test is used. The binary positivity
indicator propagates along the full allowed straight-velocity cone.

## BAW8. Compactness, common physical overlap, and Holder conclusion

For a sequence in the displayed class, the common positive-age kernel
bound, BAW6 local energy, and weighted velocity averaging give strong
local L2 compactness of actual surviving densities, exactly as WRP5.
The fixed weights may vary with the sequence but remain functions of
velocity only; their weighted cell denominators are bounded scalars.

Under weak-star coefficient and defect convergence, the identity
L_J^transpose1=g passes by original row-even smooth tests. Its bound
|g|<=M omega also passes, as do stable comparability and row evenness.
The adjoint density equation passes by strong density convergence on
fixed mark bands and the uniform small-band second-difference estimate
on a smooth test. The limit retains its actual nonzero source-box mass
from a compact cutoff generator estimate.

BAW7 makes each such nonzero limit positive almost everywhere on the
same common earlier PHYSICAL time-space-velocity box. Strong density
compactness therefore yields uniform overlap of any two actual
surviving laws from the chosen inner starting compact. Averaging
classical stopped comparison over that common physical-time strip,
then concentrating the two absolutely continuous initial laws at the
two desired points, gives the same oscillation contraction as WRP8.

The analytic exterior clipping source estimate and ASH's nested-
interval tail iteration then give the local Euclidean Holder estimate

 ||f||_(C^alpha(interior))
       <=C [||f||_infinity+||h||_infinity],         (BAW8.1)

for some alpha>0, with C,alpha depending only on
(d,s,lambda,Lambda,b0,b1,M). The weight and its defect scale as

 omega_r(v)=omega(v0+rv),
 g_r(t,x,v)=r^sigma g(transformed t,x,v0+rv),

so |g_r|<=r^sigma M omega_r and the constants remain uniform through
iteration. The global-velocity additional premise in BAW1 is retained.

This is a proper-class conclusion beyond exact detailed balance and
beyond a finite square-sector error. It does not construct a common
bounded adjoint weight for arbitrary t,x-dependent rows, and therefore
does not settle the saved unrestricted target.
