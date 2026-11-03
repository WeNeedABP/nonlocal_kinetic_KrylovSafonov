# Time-dependent kinetic-radial profiles have a structural Hölder estimate

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete application of independently audited OSP; independent
audit of this application requested. Abbreviation: TRH.

The radial profile is now allowed arbitrary physical-time dependence.
The proof uses the scalar coordinate

    Y_r(x,v)=|x|^2+(|v|^2+r^2)^q-r^(2q),  q=1+sigma.

At zero velocity, Y_r=|x|^2. A receiving velocity jump adds the
source-independent positive amount
`J_r(w)=(r^2+|w|^2)^q-r^(2q)`. Its exact pushforward measure has
weak orders between sigma/(2q) and sigma/2, both below one. OSP
therefore applies with arbitrary measurable time/state rows after
the original source and complete exterior have been accounted for.

This is a proper-class theorem for the exact original kernel class.
It does not resolve nonradial kinetic solutions or the unrestricted
target. The fixed-r assumption is retained throughout this note.

## TRH1. Precise statement

Fix d>=1, 0<sigma=2s<2, q=1+sigma, and 0<lambda<=Lambda. Fix a
small structural R_0>0, for example R_0=1/16, and put

    rho_*=R_0/4,        0<r<=rho_*,        Y_0=rho_*^(2q).

Suppose f_r(t,x,v) is a bounded smooth classical solution of the
exact original equation, with its true complete velocity exterior,
and is kinetic-radial only inside this fixed core:

    f_r(t,x,v)=b_r(t,rho_r(x,v))
                    whenever rho_r(x,v)<=R_0,
    rho_r(x,v)=[|x|^2+(|v|^2+r^2)^q]^(1/(2q)).          (TRH1)

Here b_r is C1 in t and C2 in rho on its actual compact radial
intervals, including the regularized endpoint rho=r. Its individual
derivatives may depend arbitrarily on r and need not be uniformly
bounded. The original row may have every Borel dependence on
t,x,v,w allowed by the target. The physical-time dependence of b_r
is unrestricted by an amplitude/phase model.

Write M=||f_r||_(L^infty(D)) and H=||h_r||_(L^infty(Q)), with the
original essential norm for H. There are beta>0,C<infinity and a
fixed inner phase box, depending only on d,sigma,lambda,Lambda,R_0,
such that f_r has a uniform interior Euclidean C^beta estimate there
for 1/2<=t<=1, with bound C(M+H), independently of r and b_r.

The exponent can be chosen of order lambda/Lambda. More explicitly,
define

    a0=sigma/(2q),        a1=sigma/2,
    c0=2^(-a1)[1-(3/2)^(-a0)],
    C0=1/(1-a1)+2/a0,
    beta=min(a0/2, lambda c0/(4 Lambda C0)).             (TRH2)

These are OSP's exact constants. The norm constant can depend on
the fixed core and the absolute ellipticity constants; the displayed
exponent depends only on sigma and the contrast. All original data
norms and full receiving values are retained in the proof below.

## TRH2. Exact source-independent positive increment

For a scalar source y>=0 choose the actual zero-velocity position

    x_y=sqrt(y)e_1,        v=0.

Then rho_r(x_y,0)=(y+r^(2q))^(1/(2q)). Define within the true radial
core

    U_r(t,y)=b_r(t,(y+r^(2q))^(1/(2q))).                (TRH3)

The material derivative at this actual source is just partial_t U_r,
because v=0. A receiver v=w has

    Y_r(x_y,w)=y+J_r(w),
    J_r(w)=(r^2+|w|^2)^q-r^(2q)>=0.                   (TRH4)

The two receivers w and -w agree for the radial extension, so its
half centered second increment is precisely
`U_r(t,y+J_r(w))-U_r(t,y)`. There is no small-mark approximation,
source-dependent radius factor, or missing factor one-half.

The stable pushforward of |w|^(-d-sigma)dw under z=J_r(w) has tail

    N_r(z)=(|S^(d-1)|/sigma)
              [(r^(2q)+z)^(1/q)-r^2]^(-sigma/2),      (TRH5)

and density

    nu_r(z)=(|S^(d-1)|/(2q))(r^(2q)+z)^(1/q-1)
              [(r^(2q)+z)^(1/q)-r^2]^(-(sigma+2)/2).  (TRH6)

Indeed the corresponding mark radius squared is
`v(z)=(r^(2q)+z)^(1/q)-r^2`, and the stable tail beyond sqrt(v)
is |S^(d-1)|v^(-sigma/2)/sigma. Differentiating this exact tail
gives TRH6.

Both factors in TRH6 are positive and nonincreasing in z, since
q>1. Thus nu_r is nonincreasing. With h=r^2 and
F_h(v)=(h+v)^q-h^q, the exact identity z=F_h(v) and

    v(h+v)^(q-1)<=F_h(v)<=qv(h+v)^(q-1)

give

    a0<=z nu_r(z)/N_r(z)<=a1.                         (TRH7)

Integrating this logarithmic derivative proves the global exact
weak-scaling inequalities

    b^(-a1)<=N_r(bz)/N_r(z)<=b^(-a0)
                                    for all z>0,b>=1. (TRH8)

They hold at every scale, uniformly in r, without the extra
exponential factor present in the logarithmic-radius coordinate.

For r in [0,rho_*], N_r(1) is bounded above and below by structural
positive constants. This follows directly from TRH5; the denominator
is positive and continuous in r on that compact interval, with its
positive value at r=0. Consequently the entire family fits OSP1
with the same a0,a1 and uniform normalization bounds. In particular
the small-jump first moment is finite even when sigma>=1.

## TRH3. A bounded scalar extension using the actual macroscopic tail

For y<=3Y_0 and r<=rho_*,

    (y+r^(2q))^(1/(2q))<=4^(1/(2q))rho_*<=R_0/2.

Thus all these U_r values are attained at actual zero-velocity
sources inside the original core and are bounded by M. Choose a
fixed smooth scalar cutoff chi, equal to one on [0,2Y_0] and zero
on [3Y_0,infinity), with 0<=chi<=1. Multiply TRH3 by chi and
extend by zero beyond 3Y_0; denote the resulting complete function
by U(t,y). Then ||U||_infty<=M. On each compact time interval away
from zero, U has finite individual continuous derivatives in t,y,
including a right derivative at y=0. Their size is not structural.

We assert the scalar equation only at 0<=y<=Y_0. There U agrees
with the actual profile at the source. It also agrees at every
receiving mark with y+J_r(w)<=2Y_0. If they may differ, then
J_r(w)>Y_0. Since r<=rho_*, this implies

    |w|>rho_* sqrt(2^(1/q)-1)=:c_q rho_*.              (TRH9)

To verify the uniform lower bound, solve J_r(w)=Y_0 for |w|^2.
The inverse decreases as r increases, by the monotonicity of
(r^2+v)^q-r^(2q) in r at fixed v. Its smallest value on the allowed
r interval is therefore rho_*^2(2^(1/q)-1).

At any such source, and for every admissible original row, replacing
the actual full receiver by U(t,y+J_r(w)) changes the full generator
by at most

    2M Lambda integral_(|w|>c_q rho_*)|w|^(-d-sigma)dw
               <=C_(d,sigma,R_0)Lambda M=:E_tail.       (TRH10)

This is the direct comparison error once an actual pointwise row
is available. The essential-source localization below pays a
possibly larger fixed tail constant. The true exterior is not assumed
radial or set to zero in the original equation. The scalar extension
is a comparison device whose error is explicitly paid by the actual
global bound M.

## TRH4. Essential original source to a pointwise scalar equation

For the complete scalar extension define

    P(t,y)=integral_0^infinity[U(t,y+z)-U(t,y)]_+nu_r(z)dz,
    N(t,y)=integral_0^infinity[U(t,y+z)-U(t,y)]_-nu_r(z)dz,
    M^+=Lambda P-lambda N,        M^-=lambda P-Lambda N.

These are exactly the full velocity extremals of its radial lift
at (x_y,0), by TRH4--6. The original extremal inequalities, with
the local essential-source justification below, imply at every
0< t<=1, 0<=y<=Y_0,

    M^--H_*<=partial_t U<=M^++H_*,
    H_*=H+C_(d,sigma,R_0)Lambda M.                   (TRH11)

Here is the essential-source justification without any continuity
assumption on the true far exterior. Fix
0<delta_0<min(c_q rho_*,1/4), small enough that all receiving
points with |w|<=delta_0 near the selected sources lie in a fixed
compact subset of the original classical region. First truncate
the ORIGINAL paired extremals to these marks. The discarded true
tail is bounded absolutely by C Lambda M delta_0^(-sigma), so the
original equation implies the truncated extremal inequalities
almost everywhere in full spacetime with this enlarged source.
The inner extremals and the classical material derivative are
continuous, using only the local velocity Hessian for small marks
and local classical continuity for the remaining retained marks.
Consequently their inequalities extend to every interior source
before restricting to (t,x_y,0). At that fiber the retained
receiving values agree with the auxiliary radial lift by TRH9.
Restoring the auxiliary lift's own bounded tail costs another
C Lambda M delta_0^(-sigma), giving TRH11. No value of an arbitrary
h_r representative is sampled on a null source set, and no true
far-exterior continuity is used. The same local argument handles
y=0, whose actual spatial source is the interior origin.

Let G(t,y) be the closest point to partial_t U(t,y) in the interval
[M^-(t,y),M^+(t,y)]. By TRH11,

    |partial_t U-G|<=H_*.

Choose the maximizing scalar row to equal Lambda on nonnegative
increments and lambda on negative increments; choose the minimizing
row with the endpoint choices reversed. Their actions are M^+,M^-.
When M^+>M^-, take their convex combination with maximizing weight

    theta(t,y)=[G(t,y)-M^-(t,y)]/[M^+(t,y)-M^-(t,y)].

When the denominator is zero, use the constant lower row. If
lambda=Lambda it is the only row; otherwise P+N=0 and its action
is zero, as needed. This constructs a Borel coefficient
k_*(t,y,z) in [lambda,Lambda] and an actual pointwise scalar source
h_*=partial_t U-G with |h_*|<=H_* such that

    partial_t U(t,y)
      =integral_0^infinity[U(t,y+z)-U(t,y)]
                            k_*(t,y,z)nu_r(z)dz+h_*(t,y). (TRH12)

For fixed r the positive and negative integrals are continuous
on compact subsets: a finite individual y-derivative dominates the
small marks using a1<1, and boundedness dominates the remaining
tail. Thus the displayed selector is Borel. No coefficient or source
continuity is required. This row is an auxiliary scalar representation
of one function; it is not a claimed full kinetic Markov law.

## TRH5. Apply the audited scalar theorem and return to phase space

Apply OSP to TRH12, taking its spatial endpoint B=Y_0. To avoid
any endpoint derivative issue at physical time zero, apply the same
theorem after restricting to [1/4,1] and making a fixed affine
rescaling of time to [0,1]. Both scalar ellipticity bounds and
the source acquire the same positive structural time factor, so
the contrast and the exponent TRH2 are unchanged. Its constants
are uniform in r by TRH8 and the uniform bounds on N_r(1).

The output gives, for physical times in [1/2,1],

    |U(t,y)-U(t,y')|<=C(M+H)|y-y'|^beta
                                      for y,y'<=Y_0/2,
    |U(t,y)-U(t',y)|<=C(M+H)|t-t'|^(beta/a1)
                                      for y<=Y_0/4.   (TRH13)

The original data H appears here because H_*=H+C Lambda M and
the fixed absolute parameters are included in the norm constant.
The theorem uses only finite-cutoff coadapted chains. Its cutoff
and small-gap limits are taken for each fixed U,r after all
source/exit bounds have been written. No uniform derivative of b_r
and no limiting infinite-activity law are needed.

For a concrete common phase box, choose

    c=[64(1+q 2^(q-1))]^(-1/2),
    |x|<=c rho_*^q,          |v|<=c rho_*.

Since r<=rho_* and c<=1,

    Y_r(x,v)
       <=|x|^2+q(r^2+|v|^2)^(q-1)|v|^2
       <=[1+q2^(q-1)]c^2 rho_*^(2q)=Y_0/64.           (TRH14)

This fixed box lies inside the scalar output interval, independently
of r. The function Y_r is uniformly Lipschitz on it: its derivatives
are 2x and 2q(|v|^2+r^2)^(q-1)v, with fixed bounds for r<=rho_*.
Because U equals the original profile there,

    |f_r(t,x,v)-f_r(t',x',v')|
       <=C(M+H)[|(x,v)-(x',v')|^beta
                                      +|t-t'|^(beta/a1)]. (TRH15)

As a1<1, beta/a1>beta. On the fixed unit time range the second
term is bounded by a constant times |t-t'|^beta. This proves the
claimed Euclidean C^beta estimate in the fixed inner phase box.
No division of beta by q is necessary for this scalar coordinate:
Y_r, unlike rho_r, is uniformly Lipschitz.

## TRH6. Time-modulus check and contrast comparison

The OSP time estimate is particularly transparent here. The accepted
positive scalar increment is dominated by the entire proposed sum
with density Lambda nu_r, at each finite cutoff. Splitting proposals
at z/2 and using TRH8 yields

    P(S_h>z)<=min(1,C h N_r(z)).

Uniformly in r, N_r(z)<=Cz^(-a1) for z<=1 and <=Cz^(-a0) for
z>=1. Thus E S_h^beta<=C h^(beta/a1), since beta<a0. This is a
check on the actual chronological scalar comparison, not an assumed
kinetic endpoint density. The bounded-source and ambient-exit
contributions are O(h), which is smaller at short times because
beta/a1<1.

For fixed sigma, the explicit TRH2 exponent is bounded below by a
positive sigma-dependent constant times lambda/Lambda. At lambda=1,
FPL's complete actual radial families impose a matching O(1/Lambda)
upper restriction on possible uniform Euclidean Hölder exponents
for this class. Hence the inverse-contrast order is sharp up to
structural constants within this radial setting. No optimal numerical
constant or optimal exponent for the unrestricted kinetic class is
claimed.

## TRH7. Relation to earlier scope and remaining obligations

The inherited planar stationary theorem PSH already implies the
stationary radial conclusion by the exact trace reduction recorded
in counter_radial_scope_inherited_planar.md. It does not give TRH's
arbitrary physical-time-dependent radial theorem: the trace retains
that time dependence. Nor does the autonomous-coefficient theorem
apply to the selected row, which is allowed every measurable time
dependence inherited from U and partial_t U.

TRH is therefore a genuine new time-dependent proper class, with
an explicit sharp-order contrast exponent. The hypotheses of a
scalar kinetic-radial representation in a fixed core and a fixed
regularization parameter r remain. General time-dependent nonradial
profiles, arbitrary transport-active shapes, and the original full
target remain unresolved.

Exact dependency: OSP,
`root_one_sided_weak_scaling_parabolic_holder.md`, frozen Git blob
`f5ea4f2955ae9186970bf4deb3f6071b56526c0d`, independently audited
in `counter_audit_one_sided_parabolic_holder.md` at frozen blob
`3eeb41e29dcc0c9cfcea2665cb92fe000cef0162`. This application has
reconstructed its pushforward measure, complete source/extremal
interface, true exterior cost, time range, and coordinate transfer;
it imports no additional external theorem.
