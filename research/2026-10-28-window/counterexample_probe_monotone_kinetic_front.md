# A monotone degree-zero kinetic front cannot carry bounded forcing

Date: 2026-10-28. Author: `/root/counterexample_probe`.
Status: complete auxiliary proof. Root reconstructed MKF1–2 and found no
gap. MKF3–4 below are a subsequent author-checked strengthening submitted
for reconstruction. This excludes one genuinely spatial counterexample architecture,
not arbitrary kinetic solutions.

The tested architecture is a bounded stationary anisotropically
degree-zero front on the half-space x>0 in one spatial dimension:

       f(x,v)=F(v/x^(1/(1+sigma))),       0<sigma<2,

with F monotone. Its x/v transition can be arbitrarily sharp at the
kinetic origin, so it is a natural candidate for a fixed-contrast
disproof. The obstruction below works for every fixed ellipticity
pair, allows arbitrary measurable dependence of the physical kernel
on t,x,v, and already holds on the punctured half-space. No attempt to
smooth the kinetic origin can evade the stated obstruction while
preserving the exact profile and bounded forcing off that origin.

## MKF1. An elementary monotone superharmonic no-go lemma

For bounded C2 functions g on R define

       M^- g(z)=(1/2) integral
          [lambda (delta_w g(z))^+ - Lambda (delta_w g(z))^-]
                              |w|^(-1-sigma) dw,

where delta_w g(z)=g(z+w)+g(z-w)-2g(z). Let 0<lambda<=Lambda<infinity.
If a bounded nondecreasing C2 function F satisfies

       M^- F(z)<=0       for all z in R,                       (MKF1.1)

then F is constant.

This is proved directly below. It imports neither a kinetic Hölder
estimate nor any uniqueness assertion for measurable martingale laws.

### Proof

Let a=lim_(z->-infinity)F(z) and b=lim_(z->infinity)F(z). If a=b,
monotonicity proves the assertion. Suppose a<b. Set F_R(z)=F(Rz).
Scaling preserves (MKF1.1). On compact sets away from zero, F_R
converges uniformly to the step function S with value a on z<0 and
b on z>0. Its arbitrary value at zero has no effect on any integral.

Here is the lower-test argument at z=-1, with all small-jump passage
made explicit. Fix rho=1/4 and put

       epsilon_R = sup_(|z+1|<=rho) |F_R(z)-a| ->0,
       delta_R = sqrt(epsilon_R) + R^(-1) ->0.

For all large R, epsilon_R<delta_R rho^2. Therefore the minimum
of F_R(z)+delta_R(z+1)^2 on [-1-rho,-1+rho] is attained at an
interior point z_R. Comparing with z=-1 gives

       delta_R (z_R+1)^2<=epsilon_R,

so z_R->-1. Define the parabola

       phi_R(z)=F_R(z_R)
                   +delta_R[(z_R+1)^2-(z+1)^2].

It touches F_R from below at z_R and lies below it throughout the
interval. For large R the ball |z-z_R|<rho/2 is contained there.
Let G_R equal phi_R on that ball and F_R outside it. At the contact,
each centered increment of G_R is at most that of F_R. The scalar
map q -> lambda q^+ - Lambda q^- is increasing, and hence

       M^-G_R(z_R)<=M^-F_R(z_R)<=0.                           (MKF1.2)

For |w|<rho/2, delta_w G_R(z_R)=-2delta_R w^2, whose contribution
tends to zero since sigma<2. For |w|>=rho/2, both receivers use F_R.
Apart from w=+/-1, their centered difference converges to

       (b-a) 1_(|w|>1).

Boundedness gives an integrable dominant on this truncated increment
region. Dominated convergence and z_R->-1 show

       lim_R M^-G_R(z_R)
          =(lambda/2)(b-a) integral_(|w|>1)|w|^(-1-sigma)dw
          =lambda(b-a)/sigma >0,

contradicting (MKF1.2). This proves the lemma.

## MKF2. Application to a kinetic spatial front

Let a_sigma=1/(1+sigma), let F be bounded, C2, and monotone on R,
and suppose that on 0<x<x0, |v|<1 the stationary field

       f(x,v)=F(v/x^a_sigma)

is realized by an increment-even kernel between
lambda|w|^(-1-sigma) and Lambda|w|^(-1-sigma), with a source h
bounded uniformly on that region. The formula for f is assumed on
all receiving velocities for each such x. The coefficient may also
depend measurably on physical time; fix any time at which the stated
classical equation and source bound apply.

Then F is constant.

### Proof

It suffices to treat F nondecreasing, because replacing f,F,h by
their negatives leaves the kernel and equation class unchanged.
Put z=v/x^a_sigma. Direct differentiation gives

       v partial_x f = -a_sigma x^(-a_sigma sigma) z^2 F'(z).

After the change of increment w=x^a_sigma y, the collision operator
equals x^(-a_sigma sigma) L_(k_x) F(z), where k_x(z,y) remains even
and lies between lambda and Lambda. Consequently, for almost every
(t,x,z) with |x^a_sigma z|<1,

       L_(k_x) F(z)
         = -a_sigma z^2 F'(z) - x^(a_sigma sigma) h(x,x^a_sigma z).

With H the common essential source bound and the pointwise extremal inequality,

       M^- F(z)<=-a_sigma z^2 F'(z)+H x^(a_sigma sigma).

The change (x,z)->(x,v) has positive Jacobian x^a_sigma on x>0,
so it preserves null sets locally. Fubini gives, for almost every z,
arbitrarily small x along which the last bound holds. Let x decrease
to zero along those values. Since F'>=0,

       M^- F(z)<=-a_sigma z^2 F'(z)<=0      for almost every z.

For bounded globally C2 F, the centered stable integral defining
M^-F is continuous locally: use a uniform local Hessian bound for
small increments and boundedness for the remaining integrable tail.
Thus the inequality extends to every z. This step retains the
target's essential, rather than pointwise, norm convention for h.

MKF1 forces F to be constant.

The exponent identity a_sigma-1=-a_sigma sigma is essential: this is
the genuine kinetic homogeneous scaling, not an elliptic rescaling
that discards transport. The resulting nonlinear drift has one sign,
and monotonicity converts it into the one-sided elliptic inequality
whose two distinct end states MKF1 excludes.

## Scope and next obstruction

The theorem also covers a Galilean translate of this stationary
front, after expressing both velocity and position in that frame.
It does not treat nonmonotone degree-zero profiles, moving scales,
arbitrary coupled x/v oscillations, or merely source-state label
approximations. In particular it does not exclude an arbitrary Borel
spatial partition from the LSP reduction.

The next genuine counterexample attempt in this homogeneous class
must use a nonmonotone velocity profile, and must supply both signs
of the collision increments without producing a global extremal
fibre. Simply joining two monotone states across the kinetic origin
cannot produce an admissible fixed-contrast example.

## MKF3. The monotone superharmonic lemma also holds in viscosity form

The proof of MKF1 requires only that a bounded continuous nondecreasing
F satisfy M^-F<=0 in the following usual patched lower-test sense:
whenever phi is C2 and touches F from below at z, replacing F by phi
in a sufficiently small ball about z gives a function G with
M^-G(z)<=0. The rescaled F_R remains a viscosity supersolution by
the same change of increments. The parabola phi_R constructed in
MKF1 is exactly such a lower test, so (MKF1.2) follows directly from
the viscosity inequality. All remaining tail and small-jump steps
are unchanged. Thus every bounded continuous nondecreasing viscosity
supersolution of M^-F<=0 on R is constant.

## MKF4. Finite endpoint limits suffice; monotonicity is unnecessary

Let F be bounded and C2 on R, and suppose it has finite limits
ell_- and ell_+ at negative and positive infinity. Let b(z)>=0
be arbitrary. Assume the two pointwise extremal inequalities

       M^-F(z)<=-b(z)F'(z)<=M^+F(z)       for every z.        (MKF4.1)

Then F is constant.

This result in particular applies to b(z)=z^2/(1+sigma), the kinetic
degree-zero profile generator. It does not assume b is bounded or
continuous, and its proof does not construct a stochastic process.

### Proof

First, a nonconstant F cannot attain its global minimum or maximum
at a finite point. At a global minimum z*, F'(z*)=0, and the
centered increments are nonnegative. Since F is continuous and
nonconstant, they are strictly positive on a set of positive measure,
so M^-F(z*)>0, contradicting (MKF4.1). At a global maximum apply
the same argument to -F; the two inequalities in (MKF4.1) are
preserved by negation with M^- and M^+ interchanged.

If ell_-=ell_+, a nonconstant F necessarily attains one global
extremum at a finite point, which is impossible. After replacing F
by -F if needed, the only remaining case is ell_-<ell_+. The same
extremum argument shows

       ell_-<F(z)<ell_+       at every finite z.              (MKF4.2)

Define the future minimum envelope

       G(z)=inf_(y>=z) F(y).

For each finite z the infimum is attained at some finite y>=z,
since F(z)<ell_+ and F(y)->ell_+ as y->infinity. The function G
is nondecreasing. It is continuous: near any fixed z its minimizers
lie in one compact interval, because F(z)<ell_+ supplies a strict
gap at the right tail; minimization of a continuous function on
these moving compact intervals is continuous, either by subsequences
of minimizers or by shifting a minimizer at the left endpoint.
Moreover

       lim_(z->-infinity)G(z)=ell_-,
       lim_(z->infinity)G(z)=ell_+.

The first follows from ell_-<=G(z)<=F(z); the second follows from
the uniform definition of the positive-infinity limit of F.

We claim that G is a viscosity supersolution of M^-G<=0. Let phi
touch G from below at z, and choose a finite minimizing y>=z with
F(y)=G(z). Since G is nondecreasing, p=phi'(z)>=0: evaluate the
lower-test inequality for negative increments and divide by their
negative lengths. For all real w,

       G(z+w)<=F(y+w),

because y+w>=z+w. Hence the translated test s->phi(s+z-y)
touches F from below at y and F'(y)=p.

Patch phi into G on a small radius-r ball about z, and patch the
translated phi into F on the corresponding ball about y. The first
patched centered increments are at most the second, which are at
most the actual centered increments of F at y. Therefore

       M^-(patched G)(z)
           <= M^-(patched F)(y)
           <= M^-F(y)
           <= -b(y)p <=0.                                 (MKF4.3)

This is the claimed viscosity inequality, with all nonlocal
receiving values compared on the same increments. MKF3 now makes
G constant, contradicting its two distinct endpoint limits.

Thus every case forces F to be constant.

### Consequence for bounded-source kinetic profiles

The scaling/Fubini passage in MKF2, without a monotonicity assumption,
gives both inequalities (MKF4.1) with b(z)=z^2/(1+sigma). Therefore
MKF2's no-go conclusion extends to every bounded C2 F with finite
limits at both velocity infinities. A kinetic front joining two
possibly nonmonotone finite end states cannot be realized with a
fixed stable ellipticity pair and bounded source in the stated
half-space profile architecture.

The remaining homogeneous-profile possibility must have no finite
limit at at least one velocity infinity, with neither global extremum
attained at a finite point. This is a substantially narrower candidate
class, but it is not ruled out by the present argument.
