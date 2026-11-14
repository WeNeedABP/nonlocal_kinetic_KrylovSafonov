# A local angular adjoint profile and the strong-norm warning

Date: 2026-11-14 UTC. Author: /root/repo_setup.
Abbreviation: **LAP**, version 1.
Status: exact auxiliary calculation at the LOCAL endpoint sigma=2.
This is not a counterexample to the repository's strict nonlocal target,
nor an actual native source-law counterexample.

The two-copy proposal would control a source of the form
delta(x)|v|^(-beta) by an all-row kinetic potential. Before treating
that L2-strength premise as plausible at arbitrary contrast, the
following one-dimensional angular calculation is useful.

## 1. One genuinely position-dependent local row

Let 0<lambda<Lambda, R=Lambda/lambda, and

    a(x,v)=Lambda if x v>0,       a(x,v)=lambda if x v<0,
    D=v partial_x+a(x,v)partial_vv.                    (LAP1)

Values on the axes may be assigned arbitrarily in [lambda,Lambda].
The row is homogeneous under (x,v)->(r^3 x,r v), and is unchanged
under simultaneous reflection (x,v)->(-x,-v).

For 0<alpha<2 consider a reflected homogeneous function

    H(x,v)=x^(-alpha/3)phi(v/x^(1/3)),  x>0,
    H(-x,-v)=H(x,v).                                  (LAP2)

The equation D H=0 off x=0 reduces to

    3a phi''-y^2 phi'-alpha y phi=0.                   (LAP3)

On y>0 use the positive polynomially decaying solution, normalized
by phi(0)=1. Its coefficient a is Lambda. It is

    phi(y)=U(alpha/3,2/3,y^3/(9Lambda)) / U(alpha/3,2/3,0).

Here U(A,B,z) can be defined, for A>0,z>0, by the integral

    U(A,B,z)=Gamma(A)^(-1)
       int_0^infinity exp(-z t)t^(A-1)(1+t)^(B-A-1)dt.

Differentiation and one integration by parts verify its differential
equation. The integral and beta identity give

    phi'(0)=Gamma(-1/3)Gamma((alpha+1)/3)
          /[Gamma(alpha/3)Gamma(1/3)(9Lambda)^(1/3)],

    C_out=lim_(y->infinity)y^alpha phi(y)
          =(9Lambda)^(alpha/3)Gamma((alpha+1)/3)/Gamma(1/3).

The first formula also follows directly by subtracting U(A,B,0)
and rescaling the t^(-4/3) tail of its defining integral.

On y=-z<0 solve the corresponding equation with coefficient lambda,
matching phi and phi' at zero. With k=-phi'(0)>0,

    phi(-z)=M(alpha/3,2/3,-z^3/(9lambda))
       +k z M((alpha+1)/3,4/3,-z^3/(9lambda)),           (LAP4)

where M(A,B,-r) is the regular solution with M(A,B,0)=1.
In the parameter ranges used here, its beta-integral formula is

    M(A,B,-r)=Gamma(B)/[Gamma(A)Gamma(B-A)]
        int_0^1 exp(-r t)t^(A-1)(1-t)^(B-A-1)dt.

Thus LAP4 is positive. Scaling t by r in this integral gives its
polynomial asymptotic, with no unproved tail estimate. Simplifying
the resulting gamma factors by the reflection identity gives

    C_in/C_out = R_alpha(R)
      :=(2/sqrt(3))R^(-alpha/3)
          [sin(pi(alpha+1)/3)+R^(-1/3)sin(pi alpha/3)]. (LAP5)

## 2. The sign of the spatial point-source face

For v>0 the right x-trace of H is C_out v^(-alpha), and the left
trace is C_in v^(-alpha). For v<0 reflection exchanges the traces.
Consequently the full distributional identity is

    D H=(C_out-C_in)delta(x)|v|^(1-alpha).             (LAP6)

The source is locally integrable on the velocity axis because
alpha<2. There is no additional origin source: off the origin the
identity follows from LAP3 and the literal trace; the remaining
distribution is supported at the origin and homogeneous of degree
-(alpha+2) under kinetic dilations. This degree is strictly larger
than the degree -4 of a point mass, so that distribution is zero.

For alpha=1, write z=R^(-1/3). Then

    R_1(R)=z+z^2.

It is less than one once R>((1+sqrt(5))/2)^3. The canonical positive
homogeneous function then has a POSITIVE delta(x) source, whereas
an upper occupation potential requires the opposite sign. This
calculation excludes using this particular all-row potential as a
uniform supersolution. It is not a statement that every possible
barrier, every finite-horizon potential, or every projected Lp
estimate fails.

## 3. An exact positive local adjoint profile

The same angular calculation gives a stronger analytic diagnostic.
Choose R=1000. By LAP5 and continuity there is alpha_* in (-1,-1/2)
with R_(alpha_*)(R)=1: at alpha=-1 the formula equals -1, while at
alpha=-1/2 it equals

    (R^(1/6)-R^(-1/6))/sqrt(3)>1.

Fix such a root and put m=2-alpha_* in (5/2,3). A numerical value,
used only to describe the scale and not as proof, is

    alpha_* about -0.7952869964,       m about 2.7952869964.

For x>0 seek h=a f in the form

    h(x,v)=x^(-m/3)psi(v/x^(1/3)).

The stationary adjoint equation is

    -v partial_x f+partial_vv(a f)=0.                 (LAP7)

Its profile equation is

    3a psi''+y^2 psi'+m y psi=0.                      (LAP8)

On y<0 choose the normalized decaying U branch with coefficient
lambda. On y>0 extend its value and derivative at zero using the
regular M basis with coefficient Lambda. Thus psi(0)=1,
psi'(0)>0, psi''(0)=0, and

    psi'''(0+)=-m/(3Lambda),
    psi'''(0-)=-m/(3lambda).                          (LAP9)

The tail coefficients C_+,C_- satisfy

    C_+/C_-=R_m(1/R)=R R_(2-m)(R)=R.                 (LAP10)

This is exactly the condition C_+/Lambda=C_-/lambda, so f=h/a
has equal x-traces at x=0 for every nonzero v.

The first M term's tail coefficient when m>2 can be checked without
extending its beta integral outside its hypotheses. The identity

    M(A,B,z)=M(A,B+1,z)
               +A z/[B(B+1)] M(A+1,B+2,z)

follows by comparing its power series. Both functions on the right
have valid beta integrals for A=m/3,B=2/3. Their tails combine to
Gamma(B)/Gamma(B-A), including its negative sign. This verifies
LAP10 in the range actually used here.

For completeness, positivity on y>0 does not follow by citing a
beta integral for the first M term, since m>2. Let A(y) be that
regular first basis function, B(y) the second basis function with
B(0)=0,B'(0)=1. The second beta integral remains positive because
m<3. The Wronskian gives

    (A/B)'=-exp[-y^3/(9Lambda)]/B^2<0.

The coefficient of the positive polynomial tail of A+kB is positive
by LAP10. Therefore A/B+k stays above its positive limiting value,
and A+kB>0 for every y>0. The negative U branch is positive by its
integral. This proves psi>0 on the entire line.

Reflect h and f by (x,v)->(-x,-v). The resulting f is positive and
locally integrable. It solves LAP7 off the origin: h and h_v match
at v=0, while LAP10 removes the spatial trace source. Any remaining
distribution at the origin would have kinetic degree -(m+2),
strictly between -5 and -4. A distribution supported at one point
is a finite sum of derivatives of its delta mass; their kinetic
degrees are -4-3j-k for nonnegative integers j,k. None lies in
this interval. Thus LAP7 holds globally in distributions.

The full velocity marginal is finite and exactly homogeneous:

    int_R f(x,v)dv=C |x|^((1-m)/3),       C>0.         (LAP11)

It is locally integrable in x, but is not locally in L2 because
m>5/2. This is a positive stationary adjoint PDE solution with an
unbounded spatial density. It is not a finite invariant probability
or a proved bounded-source actual population.

## 4. Scope for the present investigation

LAP6 explains why the proposed strong pair-potential route cannot
be justified by a naive homogeneity argument at arbitrary contrast.
LAP11 separately shows that general positive adjoint solutions need
not have L2 spatial marginals even in the local endpoint problem.
The profile still has some L^(1+epsilon) spatial integrability.

The exact target requires sigma<2 and concerns bounded classical
backward solutions. Neither statement above refutes that target,
the native fixed-reward package, or an upper projected occupation
estimate with exponent sufficiently close to one. Actual source-law
realization and initial-density hypotheses must be checked separately.

