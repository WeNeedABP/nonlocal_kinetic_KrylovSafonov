# Vector Riccati profiles: the two-halfspace interface

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: exact reduction and a proved conditional no-go statement;
angular stochastic representation is a separate investigation.

This follows MFO's all-order one-dimensional Riccati theorem. In
d>=2 the vector drift has an angular exit variable, so the scalar
argument cannot simply be reused. The interface below is required
before a halfspace construction could become an interior kinetic
counterexample.

## VPI1. Exact planar profile reduction

Let q=x_1, make f independent of t and of x_2,...,x_d, and set
a=1/(1+sigma). On the two halfspaces consider

       f(q,v)=F_+(v/q^a),             q>0;
       f(q,v)=F_-(v/(-q)^a),          q<0.

Writing z=v/|q|^a, direct differentiation gives

       v_1 partial_q f
          =-a q^(-a sigma) z_1 z.dot.grad F_+(z),   q>0;
       v_1 partial_q f
          =+a(-q)^(-a sigma) z_1 z.dot.grad F_-(z), q<0.

The velocity extremals scale by the same factor |q|^(-a sigma).
Thus a bounded source down to q=0 forces the exact sandwiches

       M^-F_+ <=-a z_1 z.dot.grad F_+<=M^+F_+,              (VPI1.1)
       M^-F_- <=+a z_1 z.dot.grad F_-<=M^+F_-.              (VPI1.2)

For an essentially bounded source, the passage is justified in
the (q,z) variables by the nonsingular Jacobian for q!=0 and Fubini,
then by continuity of the profile extremals. This is the same
full-receiving-variable argument as MKF2, now in d velocity dimensions.

Conversely, a measurable even multiplier selecting each sandwich
can be lifted as

       k(q,v,w)=k_sign(q)(v/|q|^a,w/|q|^a).

The physical kernel |w|^(-d-sigma)k(q,v,w) retains the exact original
ellipticity constants. This constructs a zero-source equation on
q!=0 only. It does not supply an equation or continuity at q=0.

The associated formal harmonic generators are

       A_+=L_k+a z_1 z.dot.grad,
       A_-=L_k-a z_1 z.dot.grad.                            (VPI1.3)

For A_+, the first coordinate has positive Riccati drift a Z_1^2;
for A_-, it has negative Riccati drift -a Z_1^2. Therefore their
outgoing angular hemispheres have respectively Z_1>0 and Z_1<0.
Unlike the scalar case, an angular variable Z'/Z_1 can remain.
An actual angular-limit law is not asserted by (VPI1.3) alone.

## VPI2. What continuous gluing requires

Suppose f extends continuously to every (q,v)=(0,v) with v!=0.
Define g(v)=f(0,v). Homogeneity gives g(rv)=g(v) for every r>0,
so g is a continuous function on the velocity unit sphere.
More strongly,

       F_+(rho theta)->g(theta),
       F_-(rho theta)->g(theta),
                     uniformly for |theta|=1 as rho->infinity. (VPI2.1)

To check uniformity, use compactness of {0}xS^(d-1) and continuity
of f on a neighborhood of that compact set. Evaluate
f(+/-rho^(-1/a),theta)=F_+/-(rho theta). No regularity at (0,0)
is assumed or used.

Thus two separately chosen hemisphere boundary data are insufficient.
Both full radial traces must be the SAME g, including at the grazing
set v_1=0. Any prospective scattering construction must check this
condition and the kinetic equation at that grazing interface.

## VPI3. Strict profile bounds

Assume F_+,F_- are bounded C2 functions satisfying (VPI1.1)--(VPI1.2)
and (VPI2.1). Put m=min_S g and S=max_S g. Then

       m<=F_+(z),F_-(z)<=S                       for every z. (VPI3.1)

For example, if sup F_+>S, uniform convergence at infinity implies
that F_+ attains its global maximum at a finite z_*. At that point
grad F_+(z_*)=0. All centered differences are nonpositive, and at
least one receiver region has a strictly negative difference if
F_+ is not constant. Hence M^+F_+(z_*)<0, contradicting the upper
inequality 0<=M^+F_+(z_*). The other three bounds follow in the
same way, using a finite global minimum and M^- where appropriate.
The sign of the vector drift is immaterial at the extremum.

## VPI4. The interface maximum principle forces constancy

In addition to the preceding hypotheses, require f to satisfy the
zero-source kinetic Pucci inequalities in a viscosity sense at
every (0,v) with v!=0. Ordinary classical satisfaction there is
more than enough. The value at the single point (0,0) need not be
specified for the nonlocal integral and is not used.

A uniformly bounded source gives the same needed zero-source
inequality at the maximum below, provided the bounded-source
viscosity/Pucci inequality holds ON the punctured interface too:
apply its inequality at
(0,epsilon theta_*), with the test patch scaled by epsilon.
The degree-zero trace and order-sigma velocity scaling multiply
the extremal by epsilon^(-sigma), while the source remains
bounded. Multiply by epsilon^sigma and send epsilon to zero.
Thus this statement also applies to the original bounded-source
architecture in a neighborhood of the singular origin.
An a.e. equation only off q=0 does not supply this premise by itself.
For a classical architecture across q=0, a compact receiving-velocity
cutoff first makes the extremal continuous; the a.e. bound then
passes to the interface, with its bounded-tail error. The global
maximum test and scaling let that error be included in the bounded
source before epsilon tends to zero.

Choose theta_* on the sphere with g(theta_*)=S. By (VPI3.1),
f(0,theta_*) is a global maximum of f on its defined punctured
domain. Use the constant upper test S near (0,theta_*). Its
transport derivative is zero. Patch it into the velocity slice
on a ball of radius r<|theta_*|/2. The subsolution inequality gives

       0<=M^+(patched g)(theta_*)
         =-(lambda/2) integral_(|w|>=r)
             [2S-g(theta_*+w)-g(theta_*-w)]
                          |w|^(-d-sigma)dw <=0.              (VPI4.1)

The terms involving the single receiver v=0 are irrelevant to
Lebesgue integration. The integrand is nonnegative. Equality and
continuity therefore force g=S on all nonzero receivers outside
the patch. Taking r arbitrarily small gives g identically S.

Now both profiles converge uniformly to the same constant S at
velocity infinity. If either differs from S, it has a finite
strict global maximum above S or minimum below S. The same strict
profile maximum principle used in VPI3 is a contradiction. Thus

       F_+=F_-=g=S.                                         (VPI4.2)

Consequently no bounded nonconstant planar degree-zero profile
can be continuous and solve the kinetic viscosity inequalities
away from the sole singular point (q,v)=(0,0).

## VPI5. Exact boundary of this no-go result

Halfspace angular profiles may still be nonconstant; VPI4 says
that they cannot be glued into the indicated punctured interior
solution. A proposed nonconstant pair must fail at least one of:

* common continuous radial trace, with its resulting uniformity;
* the kinetic viscosity inequality at q=0,v!=0;
* the two profile sandwiches or their full velocity tails.

Even a pair that only has a rough angular trace is not yet a
counterexample to the original classical estimate. It would need
classical approximations retaining fixed ellipticity, uniformly
bounded source on both sides and on the interface, and a persistent
interior oscillation. No such construction is provided here.

This note neither proves a structural trace modulus for a sequence
of profiles nor excludes its loss near grazing directions. Those
would be additional compactness statements. The argument also
does not settle genuinely time-dependent or multivariable spatial
counterexample architectures.
