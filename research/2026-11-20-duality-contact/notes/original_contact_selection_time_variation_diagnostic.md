# CST35 — Contact resources do not prescribe contact transport

20 November 2026. Author: `/root/original_law`.
Status: **written auxiliary identity and method diagnostic; independent
review requested.** This is not a native two-colour example and is not a
counterexample to the target theorem.

Exact sources read: RCH35 `95081ce2870df75dfa007ca4adc87be926b4dd1c`;
ECR35 `932eab201fe6a245074b3dbfcb6f5496917ce173`; DCP35
`271ca78869e7893ef6941388e94f48e041c06dee`; SPT34
`7c8ee5e27f5de05fdfca4a1d5bf7dc3017af0320`; RSP34
`b9f2b34579eeefcb9d961eb77d5a1f7b506b0e87`; and literal ZBU32
`13364903477669cc33c67f721b252a011b191c57`.

## 1. What the new receiver budget does transfer

At each physical time, let pi_i be RCH's nonnegative reference-to-contact
coupling for native height F_i. Restrict to a declared compact contact set
and project its contact end onto position, obtaining rho_i. RCH proves

    sum_i integral dt integral rho_i(t,dx) Hbar_i(t,x) <= C,
    Hbar_i(t,x)=average_(u in B_V) F_i(t,x,u).                 (C1)

The common receiver velocity is ordinary Lebesgue measure. Thus the literal
native pair barrier can be integrated at the SAME receiving u, exactly as
in SPT34. For every fixed M the sets

    A_i(t,M)={x:Hbar_i(t,x)<=M}

are separated by a positive distance r_M of order exp(-C M), once the
native parameter is sufficiently small. The deleted contact occupation
costs at most C/M. This conclusion is on these rho_i, not an original-prefix
law or another optimizer.

What does not transfer is SPT's equation

    partial_t rho_i+div_x j_i=-Xi_i,     |j_i|<=V rho_i.       (C2)

For SPT the rho_i are projections of ACTUAL kinetic paths with continuous
position, bounded live velocity and true exit measure Xi_i. An active
barycentric contact kernel has no such temporal premise. ECR differentiates
the envelope VALUE without differentiating the selected contact points or
weights. It does not assert a contact-path equation.

## 2. Exact weak difference of a barycentric contact law

For any phase coupling pi(dz,da) with conditional barycenter E[a|z]=z, write
mu and nu for its two marginals. For every C2 test phi,

    <nu-mu,phi>
      = integral pi(dz,da) integral_0^1 (1-u)
          (a-z)^T D^2 phi(z+u(a-z)) (a-z) du.                (C3)

This is Taylor's formula; the first-order term vanishes at each original
sender. Equivalently, nu-mu is the second distributional divergence of a
positive semidefinite matrix measure whose trace mass is at most
`(1/2) integral |a-z|^2 dpi`. Consequently

    |<nu-mu,phi>| <= (1/2)||D^2 phi||_infinity
                                  integral |a-z|^2 dpi.     (C4)

The RCH/DCP displacement resource therefore has a useful signed second-order
weak interpretation. It gives no bound for a time derivative of that matrix
measure. Differentiating C3 would introduce precisely the uncontrolled
contact-reselection current. No positive occupation-density conclusion
follows from C3 either.

## 3. A smooth transported obstacle with two legal contact representations

Work in d=1 and any fixed 0<sigma<2 with a CONSTANT original row k=lambda.
All constructions below are smooth; no rough coefficient is used.

Choose a smooth function B on the real line such that

* B>=10, with equality in [-2,2] exactly at -2,-1,1,2;
* B(y)=10+(y^2-1)^2(y^2-4)^2 on [-2,2];
* B is convex outside [-2,2], B'(2)=0 and B'(-2)=0;
* B(y)=y^2/2+C_infinity for |y|>=3;
* H(y):=B(y)-y^2/2 is bounded, smooth and nonnegative.

Such B is elementary to construct. On [2,3], choose a smooth nonnegative
second derivative J agreeing with the displayed polynomial's second
derivative near 2, agreeing with 1 near 3, and satisfying integral_2^3 J=3.
First confine the fixed near-2 germ to a sufficiently short interval, then
add a nonnegative interior bump to obtain that integral. Integrate from
B(2)=10, B'(2)=0, and continue with second derivative 1 beyond 3. Reflect
evenly to the left. On [2,3], B>=10 and y^2/2<=9/2, so H>=11/2. At infinity
H is the positive constant B(3)-9/2. The central H is also nonnegative.
The construction matches all derivatives by keeping the required germs
near the endpoints.

Its convex envelope is exactly

    Bconv(y)=10 for |y|<=2,       Bconv(y)=B(y) for |y|>=2.   (C5)

Indeed the right side is convex, lies below B and is forced to have value
10 on [-2,2] by the two endpoint contacts and the lower constant minorant.

Let y=x-tv, 0<=t<=1, and choose epsilon>0 so small that
epsilon ||H||_infinity<=1/2. Define

    f_epsilon(t,x,v)=1-epsilon H(y),
    q_epsilon(t,x,v)=(epsilon/2)(y^2+v^2).                   (C6)

Then 1/2<=f_epsilon<=1, and the quadratic is transported by
Y=partial_t+v partial_x. The phase change (x,v)->(y,v) is linear. Hence

    Gamma_epsilon=-1+epsilon[Bconv(y)+v^2/2],
    U_epsilon=1-epsilon[Bconv(y)-y^2/2].                    (C7)

The envelope deficit is uniformly O(epsilon) everywhere, not merely on a
selected reference law. Its actual receiver gap is

    U_epsilon-f_epsilon=epsilon[B(y)-Bconv(y)]>=0.           (C8)

At every center with |y|<1, there are two different attained barycentric
contact representations. For a in {1,2}, use the contacts

    z_+=(a+tv,v),       z_-=(-a+tv,v),
    theta_+=(1+y/a)/2,  theta_-=(1-y/a)/2.                  (C9)

They have barycenter (x,v), and all four points lie on the same supporting
plane of Gamma. They are genuine active contacts of the smooth ORIGINAL
obstacle. No artificial contact is introduced.

## 4. All source and receiving resources remain bounded

Since Yf_epsilon=0 and H is bounded with bounded second derivative,

    |L_lambda f_epsilon(t,x,v)|
      <= C epsilon integral min(|tw|^2,1) nu(dw)
      <= C epsilon,       0<=t<=1.                         (C10)

Thus ECR's source bound holds with A=epsilon A0 for one fixed A0. Every
source point is globally legal. There is no exterior regularization issue.

If an original exponential height is desired, set

    F_epsilon=-(2/epsilon)log(1-epsilon H(y)).                (C11)

It is nonnegative and uniformly bounded. Its first two derivatives in y
are uniformly bounded because 1-epsilon H>=1/2. Therefore its full original
generator source is bounded uniformly, with YF_epsilon=0. Formula C11 is
exactly the exponential convention of RCH, not a replacement of its height.

At every contact in C9, B-Bconv has a zero with zero first derivative, so
the full gap D_a is finite and O(epsilon), uniformly for a=1,2 and t in
[0,1]. The same is true at other legal contacts. Globally bounded H and
C11 give structural own-height and full fixed-ball receiver-height bounds
on EVERY contact carrier. In particular all RCH conclusions (R2, R10 and
R11) hold with fixed constants on any fixed bounded stopped-reference
experiment. The pointwise deficit and source estimates show this directly;
DCP supplies the same stopped accounting with genuine exits.

Use a constant stable kinetic reference, a fixed large bounded sender box,
and a positive interior age band. The box can be chosen as in RCH's
four-jump construction to retain its killed-density lower bound on the
required fixed contact and receiver compacts. On the interior center set
S_t={|x-tv|<1/2, |v|<V}, the live reference mass is bounded below by a fixed
positive number throughout a smaller positive age band. This also follows
from the same killed-density lemma. All constants are independent of the
contact selection below.

## 5. Arbitrarily large contact time variation

Outside S_t use a fixed active representation: the outer pair a=2 where
|y|<=2, and the single original contact elsewhere. Inside S_t choose either
the inner pair a=1 or the outer pair a=2 according to an arbitrary Borel
function of physical time. This is an admissible active Borel kernel of
exactly the type allowed by ECR.

For a common center (x,v), C9 gives

    sum theta_i (x_i)^2 = a^2+2tvy+t^2 v^2.                 (C12)

Thus switching from a=1 to a=2 changes the second spatial moment by EXACTLY
3 on S_t, with no change in center, barycenter, obstacle, original row,
source, or envelope. Take one compactly supported smooth phase test equal
to x^2 on all contact phases arising from the stopped sender box. The
difference of its two contact-law expectations at time t is

    3 P(R_t is live and belongs to S_t).                    (C13)

The mass in C13 is positive and continuous on the chosen age band. To check
continuity, use stochastic continuity of the constant reference and its
positive-age density; the finitely many defining boundaries of S_t have
zero mass. The true exit time has no atom at such an interior deterministic
time, since a continuous exit would put the phase on the box boundary,
which has zero endpoint mass, and a jump at one fixed time has probability
zero. The fixed outer representation has a continuous second-moment
formula at |y|=2; the inner/outer difference is supported on S_t.

Choose N switching times in this age band. The selected contact expectation
then has N jumps whose absolute sizes are bounded below by one fixed
positive number. Its total variation is at least cN. The source, deficit,
gap, height and displacement constants above are unchanged. A countable
switching sequence with an interior accumulation point gives infinite
variation. Only the active contact selection changes.

This refutes a generic deduction of SPT's temporal-BV estimate from the
RCH resources for an arbitrary active selection. It does NOT refute the
existence of a better canonical or dynamically selected contact kernel.
Nor does it supply complementary native profiles, a sharp unit modulus, or
a target counterexample.

## 6. Exact remaining obligation

The next useful theorem must specify a contact law with its own kinetic
transport identity, or estimate the actual reselection/current term for a
particular canonical selection. Alternatively a contact-image argument may
avoid time variation altogether. A smooth reference density, a structural
receiver-height budget and barycentric second moments alone do not supply
the missing law. Any such future construction must keep C1's receiver
resource on the SAME selected coupling.
