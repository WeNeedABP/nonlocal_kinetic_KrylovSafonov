# Terminal anti-concentration around nonlinear velocity graphs

Version TNG1, written by root on 2026-10-24. Complete full-class auxiliary
candidate; separate review requested. This concerns actual cutoff processes
and does not establish arbitrary-set occupation or the target Hölder estimate.

The input is TAB1–TAB6 in `terminal_affine_barrier.md`, frozen Git blob
`6ce31f4d13be04ac1ae7a2e307a9ce9f924656f9`, reviewed in
`terminal_affine_barrier_audit.md`,
`529d2f51b0a15b689ec3491a262a765b19c80666`. In particular TAB5 proves,
with structural C and alpha>0, for every duration delta>0 and every
deterministic matrix A and vector b,

    P(|e dot (V_delta-A X_delta-b)|<r)
        <=C min(1,(r^sigma/delta)^alpha),              (TNG0.1)

uniformly in A,b, every unit e, every starting state and every admissible
kernel. Its proof uses only predictable increment-even characteristics,
not closure or independence of the affine projected process.

## TNG1 — Precise graph classes and conclusion

Fix d>=1, 0<sigma<2, lambda,Lambda, and 0<tau<=1. Let (X,V) be any
of the actual global cutoff laws with dX=Vdt, full lambda-stable
baseline and bounded-rate accepted residual proposals, on [0,1].
The original coefficient can depend arbitrarily measurably on all
base and increment variables. Every estimate below is uniform in the
microscopic cutoff and in the initial state.

Let u(t,x) be a deterministic Borel R^d-valued function. Fix one exponent
p in one of the following two ranges and assume its corresponding
condition holds for every t, with the same H:

1. for some 1/(1+sigma)<p<=1, u(t,.) is globally Hölder with
   |u(t,x+y)-u(t,x)|<=H|y|^p for every x,y; or
2. for some 1<p<=2, u(t,.) is C1 and satisfies the uniform Taylor bound

       |u(t,x+y)-u(t,x)-D_x u(t,x)y|<=H|y|^p          (TNG1.1)

   for all x,y. No bound on D_x u itself is imposed in this case.

No continuity or bounded variation in t is required. Fix the structural
alpha from TAB and define

    b0=sigma(alpha+1/p)/(1+sigma+alpha),
    zeta=sigma alpha(1+sigma-1/p)/(1+sigma+alpha)>0.

There is C depending only on d,sigma,lambda,Lambda,tau,p,H such that,
for every tau<=t<=1 and 0<r<=1,

    P(|V_t-u(t,X_t)|<r)<=C r^zeta.                    (TNG1.2)

The constant in the C1 Taylor class is independent of the size of the
gradient, the affine part of u, and all temporal oscillations. The same
bound controls occupation on any time interval contained in [tau,1]
after multiplication by that interval's length. Killing can only reduce
that occupation. These are graph-tube bounds, not estimates for general
small receiving sets.

## TNG2 — A uniform last-window displacement bound

Condition at any deterministic time s and consider a remaining duration
delta<=1. For every R>0 the stable upper bound and evenness imply

    P(sup_(s<=r<=s+delta)|V_r-V_s|>R | F_s)
        <=C min(1,delta R^(-sigma)).                 (TNG2.1)

To verify it, split increments at R/4 (with a harmless dimension-dependent
change of the constant). The chance of any larger jump is at most
C delta R^(-sigma) by its compensator. The centered smaller-jump sum
is a square-integrable martingale; evenness removes its compensation
drift, and its conditional second moment is at most
C delta R^(2-sigma). The L2 maximal inequality gives the same tail
bound. The argument concerns the actual upper proposal construction
and is uniform in its lower physical cutoff. It requires no moment of
the untruncated large jumps.

The exact transport then gives

    Delta X=X_(s+delta)-X_s-delta V_s
            =integral_s^(s+delta)(V_r-V_s)dr,

and hence

    P(|Delta X|>R | F_s)
        <=C min(1,delta^(1+sigma)R^(-sigma)).          (TNG2.2)

Both bounds hold conditionally on every starting phase point. A random
past-dependent choice of an affine comparison below is therefore allowed
after conditioning; it does not change the future coefficient hypothesis.

## TNG3 — Freeze an affine approximation, not the coefficient

Fix t>=tau and choose 0<delta<=t. Condition on F_(t-delta), and put

    x_c=X_(t-delta)+delta V_(t-delta).

In the Hölder case take A=0, b=u(t,x_c). In the Taylor case take

    A=D_x u(t,x_c),   b=u(t,x_c)-A x_c.

These values are fixed under the conditioning. They satisfy

    |u(t,X_t)-A X_t-b|<=H |X_t-x_c|^p.

If H>0, set R=(r/H)^(1/p). On |Delta X|<=R, the event
|V_t-u(t,X_t)|<r implies |e dot(V_t-A X_t-b)|<2r for any one fixed
unit vector e. Apply TNG0.1 conditionally, then TNG2.2 and average:

    P(|V_t-u(t,X_t)|<r)
      <=C r^(sigma alpha)delta^(-alpha)
             +C H^(sigma/p)delta^(1+sigma)r^(-sigma/p).
                                                               (TNG3.1)

The right side may exceed one, which causes no difficulty. When H=0
the graph is affine on each time slice, and TNG0.1 proves the conclusion
directly; the second term in TNG3.1 may then be set to zero. For a
measurable-in-time Hölder function, evaluating it at the random x_c
is measurable. In the C1 case its spatial derivative is Borel by
pointwise difference quotients. No derivatives of the kernel or of u
in time have been introduced.

## TNG4 — Optimization and uniformity

For r sufficiently small that r^b0<=tau, choose delta=r^b0. The two
powers of r in TNG3.1 are equal, because

    sigma alpha-alpha b0
      =(1+sigma)b0-sigma/p
      =zeta.

This proves TNG1.2 in that range. For the remaining r in(0,1), the
trivial probability bound one is at most tau^(-zeta/b0)r^zeta.
Thus all constants have exactly the stated dependencies. In particular
no bound on the Taylor-class affine slope appears, because TAB5 was
uniform over every matrix A.

For example, for an arbitrary Lipschitz graph the exponent is

    zeta=sigma^2 alpha/(1+sigma+alpha)>0,

The Hölder case has a positive exponent precisely above the kinetic
threshold p=1/(1+sigma); no estimate is asserted at that threshold.
A globally bounded second derivative permits p=2 and gives
the larger exponent sigma alpha(sigma+1/2)/(1+sigma+alpha), with no
bound on the first derivative. Integrating the pointwise bound in t
uses Tonelli and requires no measurable choice of an optimizing affine
map across times beyond the Borel values already specified.

Letting r tend to zero also excludes mass on the graph itself. For each
fixed t>0 the same zero-mass conclusion holds for any locally Lipschitz
u(t,.): multiply it by a smooth compact cutoff equal to one on B_R,
apply the globally Lipschitz statement, and then let the integer R
increase. This is a statement about each fixed graph; it gives no
uniform modulus over all merely measurable graphs. It remains compatible
with singular weak limits supported on sufficiently irregular sets.

## TNG5 — Exact limitation

The same localization argument excludes each fixed locally Hölder
graph whose exponent is strictly above that threshold.

The conditional mean velocity of a possibly singular projected law is
only measurable in the existing moment-interaction argument. It is not
known to satisfy the Hölder or Taylor hypotheses here. Consequently
TNG cannot be substituted for that missing regularity or used to infer
uniform integrability of the projected occupation. The full target
permits all such unresolved conditional structures. This note preserves
the exact kinetic transport and gives a new full-kernel graph estimate,
but neither establishes nor refutes the requested Hölder theorem.
