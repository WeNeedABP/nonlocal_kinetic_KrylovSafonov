# Independent full audit of the local occupation-potential obstruction

Date: 2026-10-29. Reviewer: `/root/binary_current`.

**Candidate:** `trace_local_occupation_potential_obstruction.md`, exact Git
blob `cea8adbf9181af8bf62ef55ab8eefe55a5bf572e`.

**Status:** written independent mathematical reconstruction; no gap found
in LOP1--6 under the candidate's stated classical profile and finite-tail
assumptions. This is neither formal verification nor external certification.
The earlier coupling audit was visible during this review; the ODE,
normalization, matching, comparison, and source calculations below were
recomputed directly. No numerical shooting output is used.

**Scope:** the result is a method obstruction for a stationary nonnegative
degree-minus-one potential at the local endpoint sigma=2. It does not
produce an actual occupation counterexample and has no established
transfer to the exact problem's range 0<sigma<2.

## BLA1. Profile reduction and the boundary source

Put r=|y|^(1/3). On y>0 use z=v/r and U=r^-1 phi_+(z); on
y<0 use z=-v/r and U=r^-1 phi_-(z). Direct differentiation gives,
on either open halfplane,

    (v partial_y+a partial_vv)U
      =r^-3 [a phi''-(z^2/3)phi'-(z/3)phi].

Thus the profile operator and its inequality have the stated signs.
For v>0 the one-sided limits at y=0 are c_(+,out)/v and
c_(-,in)/v. For v<0 they are c_(+,in)/|v| and
c_(-,out)/|v|. The coefficient of delta_y in v partial_y U is
therefore respectively

    c_(+,out)-c_(-,in),       c_(-,out)-c_(+,in).

Consequently a unit positive source for -G requires exactly

    c_(-,in)-c_(+,out)>=1,
    c_(+,in)-c_(-,out)>=1.                         (BLA1.1)

There is no source at y=0 from a velocity derivative. In particular,
for the coefficient eventually constructed below, a=1 in a neighborhood
of y=0 around each fixed v!=0: its nonconstant part lies in a bounded
z interval. Thus no multiplication of a singular velocity distribution
by a merely measurable coefficient is needed near that interface. The
argument is explicitly away from the phase origin.

## BLA2. Reconstruction of both beta-integral solutions

Let M_a(x) be the normalized integral of exp(xt)
t^(a-1)(1-t)^(a-1) over (0,1). Integration of
the derivative of exp(xt)t^a(1-t)^a gives

    x M_a''+(2a-x)M_a'-a M_a=0.

The boundary terms vanish because a>0. With x=z^3/9,
F0=M_(1/3)(x) and F1=z M_(2/3)(x) therefore both solve

    f''-(z^2/3)f'-(z/3)f=0.                      (BLA2.1)

For example the first substitution produces
xM''+(2/3-x)M'-(1/3)M=0, and the second produces
xM''+(4/3-x)M'-(2/3)M=0. At zero their data are
(1,0) and (0,1), respectively. Their Wronskian W0 satisfies
W0'=(z^2/3)W0, hence W0=exp(z^3/9)>0.

For z=-r, r tending to infinity, expand
(1-t)^(a-1)=1+(1-a)t+O(t^2) at t=0. After the
substitution u=r^3t/9 the leading gamma integral gives

    F0(-r)=C0 r^-1(1+2r^-3+O(r^-6)),
    F1(-r)=-C1 r^-1(1+2r^-3+O(r^-6)),

    C0=9^(1/3)Gamma(2/3)/Gamma(1/3),
    C1=9^(2/3)Gamma(4/3)/Gamma(2/3).

The first relative correction is 9a(1-a)=2 in both cases.
The interval t>=1/2 contributes exponentially, including after the
differentiations used here; on t<=1/2 Taylor remainders have integrable
gamma majorants after rescaling. This also justifies the differentiated
tail expansions, rather than differentiating an arbitrary big-O term.

## BLA3. Outgoing solution and its zero derivative

For q=z^3/9>0, set

    h(z)=9^(-1/3)/Gamma(1/3)
      integral_0^infinity exp(-qt)t^(-2/3)(1+t)^(-2/3)dt.

Integration by parts gives the same transformed Kummer equation and
hence (BLA2.1). Positivity is immediate. Expanding (1+t)^(-2/3)
at zero and rescaling by q gives h(z)=z^-1-2z^-4+O(z^-7).
The value at zero is the beta integral

    A=Gamma(1/3)/(9^(1/3)Gamma(2/3)).

The derivative can be checked directly, without inferring a derivative
limit from a function-value remainder:

    h'(z)=-9^(-1/3)z^2/[3Gamma(1/3)]
      integral_0^infinity exp(-qt)t^(1/3)(1+t)^(-2/3)dt.

The integral is asymptotic to Gamma(2/3)q^(-2/3), since its
integrand before the exponential is t^(-1/3)(1+O(t^-1)) at
infinity. This yields

    B=h'(0+)=-3Gamma(2/3)/(9^(2/3)Gamma(1/3)).

The ODE and these finite limits give h''(0+)=0. Thus the outgoing
solution has the claimed C2 extension. Its unit-coefficient continuation
to z<0 is A F0+B F1. Its incoming tail is

    A C0-B C1=1+1=2,

where Gamma(4/3)=Gamma(1/3)/3 was used in the second term.

## BLA4. The low-diffusion zero and matching limit

Write epsilon=lambda^(1/3). The negative-side solution with data
(A,B) and coefficient lambda is exactly

    h_lambda(z)=A F0(z/epsilon)+B epsilon F1(z/epsilon).

It is positive: F0>0, F1<0 on z<0, A>0 and B<0.
Its incoming tail coefficient before the second gluing is
D_lambda=A C0 epsilon-B C1 epsilon^2>0. In particular

    h_lambda+z h_lambda'
       =-6lambda D_lambda |z|^-4+O(|z|^-7)<0

at sufficiently negative z, whereas its value at zero is A>0.
At any zero of g=h_lambda+z h_lambda' one has

    h_lambda'=-h_lambda/z>0,
    h_lambda''=0,
    g'=2h_lambda'>0.

Every zero is an upward simple crossing. Existence follows by continuity;
two such crossings are impossible because they would require an intervening
zero with a nonpositive crossing direction. There is therefore a unique
z_lambda<0. The same argument proves a unique simple zero z0<0 for
F0+zF0'. The implicit function theorem in scaled coordinates, together
with uniqueness, gives

    z_lambda/epsilon -> z0,
    h_lambda(z_lambda) -> h_*=A F0(z0)>0,
    h_lambda'(z_lambda)=-h_lambda(z_lambda)/z_lambda ->+infinity.

At the matching point zeta=z_lambda, the unit-coefficient coefficients
on the outer negative branch are, by the positive Wronskian,

    A_lambda=(h_lambda F1'-h_lambda' F1)/W0,
    B_lambda=(h_lambda' F0-h_lambda F0')/W0.

Use F0(zeta)=1+O(zeta^3), F0'(zeta)=O(zeta^2),
F1(zeta)=zeta+O(zeta^4), F1'(zeta)=1+O(zeta^3), and
h_lambda'=-h_lambda/zeta. They give

    A_lambda ->2h_*,
    B_lambda ~-h_*/(epsilon z0) ->+infinity.

It follows that R_lambda=C0 A_lambda-C1 B_lambda tends to
minus infinity. All quantities depend continuously on lambda>0 because
the root is simple. At lambda=1 the entire solution is the original
unit-coefficient continuation, so R_1=2. The intermediate value theorem
therefore supplies a fixed lambda_* in (0,1) with R_(lambda_*)=1/2.

At zero and z_lambda the second derivative is zero on both adjoining
sides. The glued H is consequently C2, not merely C1, and solves the
piecewise coefficient equation without an unrecorded derivative jump.

## BLA5. Positivity and the comparison direction

The first two branches are positive. On the negative outer branch,

    H/F0=A_(lambda_*)+B_(lambda_*) F1/F0.

The ratio F1/F0 is strictly increasing by the positive Wronskian.
This affine function has positive values both at the matching point
and at negative infinity, the latter being R_(lambda_*)/C0.
Thus H>0 globally, irrespective of the sign of B_(lambda_*).

For an admissible superharmonic profile phi write Z=phi/H. The product
rule, using L_a H=0, gives

    L_a(HZ)=aH Z''+[2aH'-(z^2/3)H]Z'.

With W=H^2 exp(-integral_0^z r^2/[3a_*(r)]dr), this becomes

    (WZ')'=W/(a_*H) L_(a_*)phi <=0.                (BLA5.1)

WZ'=exp(-integral ...)(H phi'-phi H') is continuous at both
coefficient interfaces. Hence (BLA5.1) holds distributionally without
extra atomic terms; no derivative of a_* is taken.

At positive infinity, H and phi are O(z^-1) with first derivatives
O(z^-2). The exponential factor decays as a constant times exp(-z^3/9),
so WZ' tends to zero there. A nonincreasing function with terminal
limit zero is nonnegative. Thus Z is nondecreasing, and its tail limits
give

    2 c_in <= c_out.                                (BLA5.2)

The inequality direction is essential and is correct.

## BLA6. Global coefficient and final contradiction

Use a_*(v/y^(1/3)) on y>0 and a_*(-v/(-y)^(1/3)) on y<0,
with any admissible value on y=0. This is one bounded Borel coefficient
in the same ellipticity class. The universal-potential premise must
hold for it. Equation (BLA5.2) applies separately to phi_+ and phi_-,
without imposing reflection symmetry on the candidate potential.

Summing (BLA1.1) forces incoming_sum>=outgoing_sum+2. Summing
(BLA5.2) gives incoming_sum<=outgoing_sum/2. Since outgoing_sum>=0,
these are incompatible. This proves the advertised auxiliary obstruction.

No additional mathematical obligation was found for this stated
potential class. Time dependence, other tail/growth classes, additional
boundary terms, estimates specific to the actual sharp two-anchor law,
and every transfer to sigma<2 remain outside the conclusion.
