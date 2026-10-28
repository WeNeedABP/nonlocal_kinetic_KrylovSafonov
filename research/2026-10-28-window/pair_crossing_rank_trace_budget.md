# Actual pair-crossing budgets and the missing conditional time trace

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: exact pair identities, a stable small-velocity estimate, and a
scoped obstruction. The latter has K=0 and is not a target counterexample.

## PCT1. The actual independent-pair law

Take two independent copies of a one-dimensional bounded-jump kinetic
martingale with compact initial phase support. The copies may instead be
independent laws obtained by conditioning on two positive-probability
initial tags. In their product filtration put

    Y=X-X',                 W=V-V'.

Then Y'=W and W is a square-integrable martingale. The two jump measures
have no simultaneous jumps almost surely: conditioning on the path of
one copy leaves a countable collection of deterministic times for the
independent copy, each having zero jump probability. The jump density
of W is therefore

    K_pair(t,w)=K_t(w)+K'_t(-w).

It is even, remains predictable in the product filtration, and lies
between 2lambda and 2Lambda times the retained stable density. This
argument does not condition either residual process on a future jump
skeleton or replace its actual predictable coefficient.

Let phi be a nonnegative smooth compactly supported even probability
density, phi_r(y)=r^(-1)phi(y/r), H_r'=phi_r, and

    F_r(t,x)=E' H_r(x-X'_t).

For a copy drawn from the same untagged law, F_r is the spatially
mollified actual CDF. Along the first actual path,

    dF_r(t,X_t)/dt
       =E'[phi_r(Y_t)(V_t-V'_t)].                     (PCT1.1)

Thus the expected total variation of the smoothed rank satisfies

    E TV_J(F_r(t,X_t))
       <=E_pair int_J phi_r(Y_t)|W_t|dt.              (PCT1.2)

All these identities follow by differentiating smooth bounded spatial
tests; finite velocity moments justify the expectations.

## PCT2. A uniformly finite velocity-squared collision measure

Let f_r=|.|*phi_r, so |f_r'|<=1 and f_r''=2phi_r. Set
G_r(t)=E_pair f_r(Y_t). The actual martingale identities give

    G_r'=E_pair[f_r'(Y_t)W_t],
    G_r''=2E_pair[phi_r(Y_t)W_t^2]>=0.                (PCT2.1)

The second formula uses that the velocity generator annihilates
W f_r'(Y), which is affine in W at a fixed Y. Consequently, on any compact
time interval J=[c,d],

    int_J E_pair[phi_r(Y)W^2]dt
       <=(E|W_c|+E|W_d|)/2 <=C_J,                    (PCT2.2)

uniformly in r. Also |G_r-E|Y_t||<=C r uniformly in t. Therefore
G(t)=E|Y_t| is convex and the nonnegative measures in (PCT2.2) converge
distributionally to (1/2)G''. This finite measure need not be absolutely
continuous in time merely because each approximating measure is.

## PCT3. What the actual stable source adds near small relative velocity

Suppose 1<sigma<2. For 0<a<R_0/8, the convex test
f_a(w)=sqrt(w^2+a^2) has centered jump second differences at least c a
when |w|<=a and 4a<=|jump|<=8a. Its full generator is nonnegative, and
the stable lower bound gives

    L_pair f_a(w)>=c a^(1-sigma) 1_(|w|<=a).

The bounded-jump martingale formula and finite first moments therefore
imply

    int_J P(|W_t|<=a)dt <= C_J a^(sigma-1).           (PCT3.1)

The unbounded convex test is legitimate by bounded-jump localization:
its first derivative is bounded, its small-jump compensated increments
are square integrable, and its expectation is finite. Equivalently use
smooth concave truncations and then the finite first-moment limit.

Split the Rice-type expression in (PCT1.2) at |W|=a. The fast part is
bounded by C_J/a using (PCT2.2); the slow part is bounded by
C_J a^sigma/r using phi_r<=C/r and (PCT3.1). Hence, for small r,

    E_pair int_J phi_r(Y_t)|W_t|dt
       <=C_J r^[-1/(1+sigma)],                       (PCT3.2)

by taking a=r^[1/(1+sigma)]. This is an actual stable-class estimate, but
it diverges as the observation scale shrinks. It does not establish a
finite limiting crossing count or uniform integrability of the rank
derivatives. For sigma<=1 the displayed convex-test estimate supplies no
decaying small-velocity probability, and (PCT3.2) is not claimed.

## PCT4. Even finite transverse crossing count would not imply AC rank

Here is a simple exact free-law diagnostic. Let nu be a nonatomic,
Lebesgue-singular probability with full support on R and finite moments.
For example, take a positive countable mixture of translates of one
nonatomic compact Cantor probability by a dense sequence of shifts,
with weights decreasing fast enough to pay every desired moment. Let
A be the countable union of its translated null carriers.

Choose an initial binary tag I with equal probabilities, choose X_0~nu
independently of I, and let

    V_t=I,                 X_t=X_0+t I,       t>0.

Both tagged spatial laws have full support at every time. Their
spacetime occupations are mutually singular: stationary particles lie
in A, moving particles lie in A+t, and Tonelli gives

    int nu(dx) int_J 1_A(x+t)dt=0,
    int nu(dx) int_J 1_A(x-t)dt=0.

Thus one Borel spatial label chi(t,x) agrees with I for dt times
probability almost every point on every positive-time interval.

For every independent pair with distinct velocities, the position
difference is affine in time with nonzero slope and crosses zero at
most once. Pairs with equal velocities never cross, almost surely,
because nu is nonatomic. The expected number of transverse pair
crossings is therefore at most one on the entire positive half-line.

Nevertheless, writing F_nu for the continuous strictly increasing
singular CDF, the actual untagged CDF is

    F(t,x)=[F_nu(x)+F_nu(x-t)]/2.

Along a stationary path with X_0=x the rank is

    F(t,X_t)=[F_nu(x)+F_nu(x-t)]/2,

and along a moving path it is

    F(t,X_t)=[F_nu(x+t)+F_nu(x)]/2.

Each path is continuous and strictly monotone on every time interval,
yet has derivative zero almost everywhere. It is singular BV, not AC.
Conditioned on a stationary path x, the crossing time with a moving
copy is x-X'_0; its law is a translated/reflected singular nu. Finite
crossing count does not make that conditional time trace absolutely
continuous. The same example also shows that the tagged rank measures
need not be frozen without the CDF commutator payment.

The example has K=0. It does not meet the stable lower bound and does
not disprove a stronger consequence of the actual compensator. It does
prove that a bound on total crossing mass, even with transverse
crossings and tagged spatial full support, is not enough to invoke CBL's
AC/Lusin-N rank argument.

## PCT5. Exact remaining obligation

A useful extension of CBL would need a conditional crossing-time trace
that is absolutely continuous, or another property forcing the rank
paths to map time-null sets to rank-null sets. One may instead seek
uniform integrability of the smoothed rank derivatives, together with
a justified limit in the tagged CDF continuity equation. Neither a
finite total Rice mass nor the weaker bound (PCT3.2) supplies those
properties. The original stable compensator has been retained in every
positive estimate here; the missing step is precisely its stronger
time-trace consequence.
