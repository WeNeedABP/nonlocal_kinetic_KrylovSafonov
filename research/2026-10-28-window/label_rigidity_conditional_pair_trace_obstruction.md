# The needed pair estimate is conditional on the whole first path

Date: 2026-10-28. Author: `/root/label_rigidity`.
Status: exact sufficient trace criterion and explicit free-law obstruction
to an averaged substitute. No actual stable-law trace bound is claimed.

## CPT1. A concrete sufficient estimate for the actual law

Use the bounded-jump one-dimensional actual law of PCT/PFA, with its
finite moments, and an independent copy (X',V'). Write Y=X-X', W=V-V'.
For a smooth even spatial mollifier phi_r define on the FIRST path space

    q_r(t,omega)=E'[phi_r(X_t(omega)-X'_t)
                                      (V_t(omega)-V'_t)],
    R_r(t,omega)=E'[phi_r(X_t(omega)-X'_t)
                                     |V_t(omega)-V'_t|].

The smoothed rank M_r=F_(t,r)(X_t) has derivative q_r for almost every
time, pathwise. Bounded-jump moments justify differentiation under the
independent-copy expectation. Moreover |q_r|<=R_r. The audited PFA
spatial-concentration estimate implies M_r->M=F_t(X_t) in L1(P dt)
on every compact interior time interval J.

A sufficient NEW ESTIMATE to close the rank trace would be uniform
integrability of {R_r:0<r<r_0} on the PRODUCT space (Omega x J,P dt),
or just uniform integrability of the signed derivatives q_r. Indeed,
Dunford--Pettis gives a subsequence q_r converging weakly in L1 to g.
Testing the time derivative identity against a bounded path variable
and a compact smooth time test passes to

    partial_t M=g in distributions on Omega x J.

A countable determining family of time tests and Fubini imply that for
almost every path, M has a W1,1(J) representative with derivative g.
The actual rank is already continuous by terminal nonatomicity and
continuous X, so it equals that representative everywhere. Also
E int_J |M'|<=liminf E int_J R_r<infinity. This supplies precisely the
intrinsic rank-trace hypothesis RTB, and hence excludes the immutable
spatial tag under the remaining already stated RTB actual-law inputs.

This is a criterion, not a proved uniform-integrability estimate. PFA's
fractional bounds have a divergent r-dependent Rice bound and do not
imply it. Even a bounded density of the AVERAGED limiting Rice measure
in physical time is insufficient, as the following exact example shows.

## CPT2. Complementary singular digit laws

Let independent Bernoulli(1/2) variables define

    A=sum_(n>=1) 2*4^(-n) a_n,
    B=sum_(n>=1)   4^(-n) b_n.

Their laws are continuous and singular: at stage n each support is
covered by 2^n intervals of length O(4^(-n)), so its Lebesgue measure
is zero. Their sum has independent fair binary digits in every position,
and is uniform on [0,1]. Also 2/3-A has the same law as A by bit
complementation. Consequently A-B is uniform on [-1/3,2/3].

Choose an enumeration {q_k} of the rationals and strictly positive weights
w_k proportional to 2^(-k) exp(-q_k^2). Let R_A,R_B be independent
rational-valued variables with those weights, independent of the digits.
Put nu_A=Law(R_A+A), nu_B=Law(R_B+B). Both laws are nonatomic, singular,
have full topological support, and have every finite moment. Each is
carried by a countable union of translated null compact digit sets.

The difference of independent samples has density

    g(y)=sum_(k,l) w_k w_l
                       1_([-1/3,2/3]+q_k-q_l)(y).       (CPT2.1)

Thus 0<=g<=1. Every y lies in the INTERIOR of at least one displayed
interval, since the rational differences are dense and all weights are
positive. Hence g(y)>0 for every y, up to irrelevant endpoint choices.
The two singular laws have a bounded, everywhere positive cross-difference
density. This is elementary and uses no projection theorem.

## CPT3. Bounded averaged Rice density, singular rank on every path

Let I be fair binary. Conditional on I=0 choose X_0 with law nu_A;
conditional on I=1 choose X_0 with law nu_B. Set

    V_t=I,       X_t=X_0+tI.

This is a continuous kinetic law with a bounded constant velocity
martingale. Every tagged spatial law is nonatomic and has full support.
If S_A is the null carrier of nu_A, define chi(t,x)=1_(x notin S_A).
Tag zero stays in S_A. For tag one, Tonelli gives
int_J P(X_0+t in S_A|I=1)dt=0, because every translate of S_A is null.
Thus I=chi(t,X_t) for dt times probability-almost every point.

Write F_A,F_B for the singular continuous, strictly increasing CDFs.
The mixed CDF is F_t(x)=(F_A(x)+F_B(x-t))/2. Along each tag-zero path,

    M_t=[F_A(X_0)+F_B(X_0-t)]/2,

and along each tag-one path,

    M_t=[F_A(X_0+t)+F_B(X_0)]/2.

Each is continuous, strictly monotone on every nonempty time interval,
and has derivative zero almost everywhere. Thus every rank path is
singular BV and is not absolutely continuous.

For two independent copies, equal tags have W=0 and contribute no Rice
measure. Opposite tags cross at most once and have |W|=W^2=1. By
(CPT2.1), their combined AVERAGED crossing measure on time is

    E_pair sum_(crossings) delta_(crossing time)(dt)
                                      =(1/2)g(t)dt.     (CPT3.1)

It has a bounded, strictly positive density. Equivalently the averaged
weighted collision measure obtained from E phi_r(Y)W^2 dt has that same
bounded limit, and G(t)=E|Y_t| has distributional second derivative
G''(t)=g(t)dt. Even C^(1,1) regularity of this convex pair potential
therefore does not imply pathwise rank AC.

In fact the stronger PRELIMIT bound holds for every r and t:

    E R_r(t)=(1/2)(phi_r*g)(t)<=1/2.                    (CPT3.2)

Thus even uniform L_infinity control of the averaged smoothed Rice
densities does not give uniform integrability on the first-path/time
product space.

Conditional on a fixed first path, however, the opposite-tag crossing
time is a translate or reflection of nu_A or nu_B. That conditional
measure is singular. Averaging over the first path turns it into the
bounded density (CPT3.1), losing exactly the information needed by CPT1.

## CPT4. Exact actual-law debt

The example has ZERO quadratic velocity production and does not satisfy
the stable lower jump bound. It is not a counterexample to the target or
to a prospective estimate using the full actual compensator. It does
show that improving the existing UNCONDITIONAL pair trace all the way
to an L_infinity time density would still not by itself close the rank
argument.

The missing estimate must control the joint crossing current relative
to P(domega)dt, conditional on the first path, or supply an equivalent
actual chain rule. Conditioning on the ENTIRE first path also destroys
the simple martingale description of W relative to that conditional law:
the first velocity path becomes a prescribed cadlag signal. One cannot
apply the original predictable stable-martingale estimate under that
conditioning without paying this change. The exact stable source remains
the available additional structure, but no estimate in this note converts
it into CPT1's product-space uniform integrability.
