# A square-integrable reversibility defect pays the adjoint overlap route

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: new proper-class extension candidate, self-checked; independent
full audit requested. The exact energy and logarithmic inequalities are
proved below. The evolution/overlap assembly uses the specified changes
to the already audited RWE/RWS/WRP arguments. No unrestricted theorem is
claimed: the finite square-sector budget is an additional hypothesis.

## SWA1. Exact additional premise

Keep the original increment-even stable-comparable row K. Let ONE fixed
velocity weight omega(v) satisfy 0<b0<=omega<=b1<infinity. It need not
symmetrize K. Set

 J(v,v')=omega(v)K(v,v'),
 J_s=(J+J^transpose)/2,  J_a=(J-J^transpose)/2,

with t,x suppressed. Assume the uniform row budget

 esssup_(t,x,v) integral J_a(v,v')^2/J_s(v,v') dv' <= M<infinity. (SWA1.1)

Both J and J^transpose are between fixed positive multiples of the
stable kernel. Hence J_s is comparable to it and

       J_s-|J_a| >=kappa J_s, kappa>0,             (SWA1.2)

with kappa depending only on lambda,Lambda,b0,b1. The constants in
this note may additionally depend on M. In particular no universal
bound for M follows from the saved target's hypotheses.

At a kinetic dilation by r<=1 the new row budget is at most r^sigma M,
where sigma=2s. A Galilean translation simply translates omega in v.
Thus the bounded-budget class is stable under the local Holder iteration.

## SWA2. The exact form bound and energy inequality

Define E_s(f)=1/2 integral J_s(v,v')|f(v')-f(v)|^2 dv dv'. Then

 <L_J f,phi>
  =-1/2 integral J_s delta f delta phi
      +1/2 integral J_a delta f (phi+phi').         (SWA2.1)

The first term is symmetric. For the second, J_a delta f is symmetric
under swapping the two velocities, which gives its displayed average.
The square-sector budget and Cauchy--Schwarz imply

 |antisymmetric term|<=sqrt(2M) E_s(f)^(1/2)||phi||_2. (SWA2.2)

Indeed integral (J_a^2/J_s)(phi+phi')^2<=4M||phi||_2^2.
Consequently

 -<L_J f,f> >=(1/2)E_s(f)-M||f||_2^2,              (SWA2.3)

and BOTH L_J and L_J^transpose map H^s continuously to H^{-s}, with
norm bounded by C(1+sqrt(M)). The latter assertion follows by duality
from (SWA2.1), not by assuming that the transposed row is increment even.

For the equation omega T f=L_J f, (SWA2.3) gives an L2 energy bound
with exponential growth exp(CMt), and an integrated H^s budget. Its
adjoint in the fixed measure omega dx dv has the opposite transport
sign and collision omega^{-1}L_J^transpose; it has the same quadratic
energy bound. Exact Lq contraction in the fixed weight is NOT asserted.

The original function evolution remains positive and Linfinity
contractive, because K is an actual nonnegative jump row. Interpolating
this contraction with its L2 growth gives, for q>=2,

 ||U(t,r)||_(Lq(mu)->Lq(mu))<=exp(CM(t-r)/q),        (SWA2.4)

after changing the harmless constant C. Here dmu=omega dx dv.

## SWA3. Actual evolution and the amount of smoothing needed

The finite-jump approximants retain exactly |w|>epsilon of the original
row. Their antisymmetric sector budget is at most M, because truncation
is symmetric in the two endpoints. They are actual bounded-rate jump
processes. Their forward and backward weighted L2 energy estimates are
uniform by SWA2, although the fixed measure is no longer invariant.

For fixed coefficients, pass to the full weak equation by the RWE
energy construction. The small symmetric band is paid by the smooth
test's delta^(1-s) factor. The antisymmetric small-band form is paid by
Cauchy--Schwarz and

 integral_(|w|<delta) (J_a^2/J_s)(phi+phi')^2 ->0

for a FIXED compact test, by dominated convergence and (SWA1.1).
No uniform modulus over different rows is required at this construction
step. The limit has full energy. Time-space mollification commutes
with the fixed weight; the bounded H^s-to-H^{-s} form in SWA2 pays the
same energy uniqueness and weak-trace adjoint-duality argument as RWE4.
All these statements apply to the nonsymmetric form and its transpose.

Actual Borel-row path identification also survives. With a bounded
compact initial density, the forward densities have a uniform L2
bound, rather than the RWE Linfinity bound. Therefore continuous
approximation of a bounded measurable test generator is made in
L2(dt dmu), and Cauchy--Schwarz pays its occupation error. Row-even
stable maximal estimates still give tightness, and the removed small
marks still change a smooth test generator by O(epsilon^(2-sigma)).
This identifies the original measurable-row martingale law. Bounded
past cylinder weights retain the same L2/energy control, so the weak-
trace duality argument identifies their future transitions as well.

Apply the RWS linear gain to the ORIGINAL function evolution. Its
source has the H^{-s} bound from SWA2; the energy and (SWA2.4) replace
the former contractions in the time-cutoff and interpolation argument.
Thus for some structural Gamma,C,

             ||U(t,r)||_(2->infinity)<=C(t-r)^(-Gamma) (SWA3.1)

on durations at most one. Duality gives the actual forward density
bound

             ||U(t,r)^transpose||_(1->2)
                                  <=C(t-r)^(-Gamma). (SWA3.2)

This is the bound needed below. An adjoint Linfinity contraction or a
whole L1-to-Linfinity kernel bound is not being assumed.

For killed laws use bounded absolutely continuous probability initial
laws. They are dominated by their full laws; consequently their L2
norms are uniformly bounded after positive age, independently of the
initial density norm. Each has its own finite energy from the cutoff
construction. Local Caccioppoli then gives a uniform interior energy
budget after positive age. To check the nonsymmetric error, apply
(SWA2.2) with f=p chi^2 and phi=p. The energy of p chi^2 is bounded by
C times the energy of p chi plus the smooth-cutoff L2 error. Young's
inequality absorbs its energy part. The remaining cost is
C(M+cutoff constants) times the positive-age L2 bound. The symmetric
part is the same exact cutoff identity as WRP5.

The adjoint source is H^{-s}-bounded by SWA2. Local RWS therefore also
gives a spacetime L^q bound for some q>2 on buffered patches. No global
boundary L^q bound is inferred from these local estimates. For the
later equation passage, the global positive-age L2 bound alone makes
L1 mass of a thin bounded-domain boundary layer uniformly small.

## SWA4. An edgewise logarithmic inequality for the adjoint

Let p>=0 be an actual adjoint energy density and write its equation as

        omega T_eps p=L_J^transpose p, eps=+/-1.   (SWA4.1)

For delta>0, at two velocities put

 a=p+delta, b=p'+delta, r=sqrt(b/a),
 xi=chi(v), eta=chi(v'), 0<=xi,eta<=1,
 D_chi=(r xi-r^{-1}eta)^2.

Pairing the adjoint equation with chi^2/(p+delta) produces, per
unordered edge, the collision expression

 1/2 [J_s(a-b)+J_a(a+b-2delta)](eta^2/b-xi^2/a).    (SWA4.2)

The symmetric part equals

       (J_s/2)[D_chi-(xi-eta)^2].

For the antisymmetric part use

 (a+b)(eta^2/b-xi^2/a)
     =(r^{-1}eta)^2-(r xi)^2+eta^2-xi^2.

Also min(r xi,r^{-1}eta)<=sqrt(xi eta), and
0<=(a+b-2delta)/(a+b)<=1. Hence its absolute value is at most

 (|J_a|/2)D_chi
   +|J_a|sqrt(D_chi) sqrt(xi eta)
   +( |J_a|/2)|xi-eta|(xi+eta).

Use (SWA1.2) and Young's inequality. For constants c,C depending only
on the stable ratio and the weight bounds, (SWA4.2) is bounded below by

 c J_s D_chi
       -C J_s(xi-eta)^2
       -C (J_a^2/J_s)(xi^2+eta^2).                 (SWA4.3)

This is uniform in delta and in the values of p. Finally,

 min(xi,eta)^2 |log(b/a)|^2
                    <=2D_chi+2(xi-eta)^2.          (SWA4.4)

For example, if xi<=eta and r>=1, subtract r^{-1}(eta-xi)
from r xi-r^{-1}eta; if r<1, its magnitude already bounds
xi(r^{-1}-r). Use |log(b/a)|<=|r-r^{-1}|. The other ordering follows
by swapping endpoints. This proves the log control without a ratio
bound on p'/p.

## SWA5. Normalized log energy pays the positivity indicator and its potential term

Take a smooth cutoff chi compactly supported in an interior
space-time-velocity patch and equal to one on a smaller patch. The
test in SWA4 is legitimate for each fixed delta, using the energy
renormalization and bounded derivative of z->1/(z+delta). Transport
integration gives only

       -integral omega log(p+delta) T_eps(chi^2).

Its absolute value is at most C(1+|log delta|+||p||_L1), because
log(p+delta)>=log delta and its positive part is at most p for
delta<=1. The cutoff energy in SWA4.3 is finite, and its sector term
is bounded by M times the cutoff volume. Thus on the smaller patch,

 integral J_s |log((p'+delta)/(p+delta))|^2
                        <=C(1+|log delta|).        (SWA5.1)

All norms here are spacetime integrals with the indicated buffered
velocity pairs. The constant uses the actual positive-age L1/L2
budgets and the fixed cutoffs; it is uniform in delta.

Let L=log(1/delta) and

 b_delta(p)=log(1+p/delta)/L, 0<delta<exp(-1).

It converges in local L2 to q=1_{p>0}, since b_delta(p)<=1+p and
p is locally L2. Its velocity H^s seminorm on each smaller patch is
O(L^{-1/2}) by SWA5.1. Consequently q is independent of velocity on
the connected interior velocity domain V:

                q=q(t,x) in {0,1}.                (SWA5.2)

There is a second term that must be paid in the ADJOINT equation. Let

 g=L_J^transpose 1,
 psi_delta(p)=p b_delta'(p)-b_delta(p).

The distribution g is locally H^{-s}, uniformly in t,x: symmetry
cancels the J_s part and

 <g,phi>=integral J_a delta phi

is bounded by the square-sector budget and the H^s norm of a test
supported in a fixed velocity compact. No pointwise boundedness of g
is asserted.

Now p b_delta'(p)=p/[(p+delta)L] tends uniformly to zero on bounded
velocity patches, with bound 1/L. Its velocity difference is bounded
by the corresponding log difference divided by L, because the map
log(p+delta)->p/(p+delta) has derivative delta/(p+delta)<=1.
Thus its local H^s norm tends to zero by SWA5.1. Combining this with
(SWA5.2), after multiplication by a fixed interior velocity cutoff,

            psi_delta(p) -> -q in H^s locally,    (SWA5.3)

with L2 integration in t,x. The convergence of b_delta to q is strong
in the same localized H^s norm. This is the payment which a mere
boundedness or pointwise convergence argument would not provide.

## SWA6. The adjoint positivity cone survives the nonsymmetric defect

For each fixed smooth concave beta, the exact adjoint renormalization is

 omega T_eps beta(p)
    =L_J^transpose beta(p)+D_beta^rev(p)
                   +(p beta'(p)-beta(p))g,         (SWA6.1)

where

 D_beta^rev(p)(v)=integral J(v',v)
   [beta'(p(v))(p(v')-p(v))-(beta(p(v'))-beta(p(v)))]dv' >=0.

For truncated jumps this is direct algebra. The full identity passes
through the sector form and the energy bound, with g acting on the
H^s product test. It does not replace the transpose by an even row.

Use beta=b_delta and (SWA5.3). In the limit of SWA6.1, the nonnegative
defect gives

 omega T_eps(q 1_V)-L_J^transpose(q 1_V)+q g>=0.     (SWA6.2)

Inside a compact velocity ball V0 subset V, the two adjoint terms
cancel exactly except for the killing tail:

 L_J^transpose(q 1_V)-q L_J^transpose1
       =-q integral_(v' outside V)J(v',v)dv'.

Therefore

               T_eps q>=-Cq on V0.                (SWA6.3)

The tail is uniformly bounded by stable comparability and the velocity
buffer. The passage to a fixed-v distribution uses nonnegative smooth
velocity localization as in WRP4: for each nonnegative time-space test,
localize its resulting measurable velocity inequality, divide only the
resulting scalar by omega(v), and then use continuity of T_eps q in
the fixed velocity parameter. No rough 1/omega velocity test is used.
This is precisely WRP4's genuine characteristic cone. Binary
q consequently propagates along all allowed straight characteristics.
An actual nonzero source-box mass forces the density to be positive
almost everywhere on the same common target box as in WRP.

## SWA7. Compactness, uniform overlap, and the proper-class conclusion

Consider a sequence with common lambda,Lambda,b0,b1,M and the actual
killed laws from SWA3. Positive-age L2, local energy, and RWS give
strong local L2 compactness by the fixed-weight reconstruction in
WRP5. The global positive-age L2 bound makes the L1 mass of a boundary
layer at most C times its volume to the power 1/2. Exhaustion therefore
gives strong L1 on a bounded stopped domain; a uniform global L2 or
Lq compactness assertion at its boundary is unnecessary. Initial source-box mass is retained by the original smooth
cutoff generator estimate, which still uses only increment evenness
and the stable bounds.

The adjoint equation passes under weak-star conductance convergence
without a uniform small-band modulus for (SWA1.1). Indeed it is tested
as <p_n,L_(J_n)phi>. The ORIGINAL J_n row is increment even, so its
smooth test's band |w|<eta has magnitude O(eta^(2-sigma)), uniformly
in n. The complement passes by strong p_n and weak-star J_n. The
limit retains row evenness and positivity. Its sector budget is at
most M: (a,s)->a^2/s is convex for s>0, so weak lower semicontinuity
against every nonnegative compact (t,x,v) test, followed by increasing
velocity-mark ranges, passes the row-integral bound.

The limiting density is an adjoint energy solution in the same class.
SWA4--SWA6 make each nonzero limit positive almost everywhere on the
common target box. Strong compactness then proves a uniform positive
overlap of any two surviving physical-time-space-velocity laws exactly
as in WRP7. Absolutely continuous initial laws suffice; their norms
may grow when they concentrate at the two eventual classical points.

The killed comparison and analytic exterior clipping argument of
WRP8 now give oscillation contraction and the ASH tail iteration.
Thus the candidate conclusion is the requested local Euclidean Holder
estimate on the class (SWA1.1), with exponent and constant depending
on d,s,lambda,Lambda,b0,b1,M. This extends exact detailed balance
(M=0), while retaining a quantitative extra premise. It is not the
unrestricted target with constants depending only on its original
parameters.

## SWA8. Local extension and examples of the extra premise

If only local velocity rows are given, assume the sector bound for
pairs whose two bases lie in B1 and keep omega bounded there. Choose
a smooth source-velocity cutoff chi equal to one on B_(1/2) and
supported strictly inside B1. Extend the conductance by

 J_ext(v,v+w)=chi(v)J(v,v+w)+(1-chi(v))J0(w),

where J0 is a fixed even stable baseline and the formula is J0 outside
B1. This keeps every original row at |v|<1/2, including all its exterior
receivers. It preserves row evenness. For pairs inside B1,

 (J_ext)_a=chi_average J_a
             +(chi(v)-chi(v'))(J_s-J0)/2.

The first part has the original sector budget; the second is paid by
integral min(|w|^2,1)|w|^(-d-sigma)dw. Pairs reaching outside B1
from the cutoff support have a fixed mark-size buffer and cost only
a finite stable tail. Thus the global sector budget is at most
C(M+1). Extend omega by any value in [b0,b1] outside B1 and divide
the extended conductance by it. Spatial/time extension by the baseline
has the same bounds. No false symmetric orbit extension is used here.

For instance, with omega=1, a uniform source-velocity Lipschitz bound
on an even stable-comparable row implies |J_a|<=C min(|w|,1)nu(w),
hence a finite budget for every sigma<2. Its constant depends on that
velocity regularity. In contrast, arbitrary measurable rows can have
|J_a| comparable to nu(w) at arbitrarily small marks, for which the
square-sector integral diverges. This is exactly the remaining
unrestricted asymmetry obstruction to this energy method.
