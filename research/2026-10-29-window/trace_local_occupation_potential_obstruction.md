# A universal degree-minus-one occupation potential already fails at some finite local contrast

Date: 2026-10-29. Author: /root/receiver_trace.
Status: written analytic auxiliary obstruction; independent audit requested.
This concerns the local sigma=2 calibration, outside the exact target's
open range 0<sigma<2. It does NOT refute the Holder estimate, spatial L2
on some patch, or all possible occupation arguments.

The numerical probe
trace_local_occupation_profile_probe.py motivated this argument. The
proof below uses elementary integral representations and ODE comparison;
it does not use any numerical threshold or shooting output.

## LOP1. The precise potential class being tested

Consider the local kinetic generator

    G_a=v partial_y+a(y,v)partial_vv,       lambda<=a<=1.

A time-independent nonnegative potential homogeneous of degree -1 under
(y,v)->(r^3 y,rv) has, on the two open halfplanes, the form

    U(y,v)= y^(-1/3)phi_+(v/y^(1/3)),                  y>0,
    U(y,v)=(-y)^(-1/3)phi_-(-v/(-y)^(1/3)),           y<0.

Assume phi_+,phi_- are nonnegative C2 functions and have finite
incoming/outgoing tails

    phi_±(z)=c_(±,out)/z+o(1/z),                     z->+infinity,
    phi_±(z)=c_(±,in)/|z|+o(1/|z|),                 z->-infinity,

with the corresponding first derivatives O(|z|^-2).
All four constants are nonnegative. The natural desired inequality is

    -G_a U >= delta_{y=0}

for every a in the ellipticity class, understood away from the phase
origin and with the spatial jump across y=0 retained as a distribution.

On either halfplane the homogeneous profile operator is

    L_a phi=a(z)phi''-(z/3)(phi+z phi').                       (LOP1.1)

The hyperplane source requires, for v>0 and v<0 respectively,

    c_(-,in)-c_(+,out)>=1,
    c_(+,in)-c_(-,out)>=1.                                   (LOP1.2)

The sign follows directly from v[U(0+,v)-U(0-,v)]delta_y.
No central-reflection symmetry between phi_+ and phi_- is imposed.

**Theorem.** There exists a fixed lambda_*>0 for which no such potential
can satisfy the displayed inequality for every lambda_*<=a<=1.
In fact there is one bounded Borel profile a_*(z) in [lambda_*,1]
such that every nonnegative profile satisfying L_(a_*)phi<=0 has

    c_in <= (1/2)c_out.                                      (LOP1.3)

Applying (LOP1.3) on both halfplanes contradicts (LOP1.2).

## LOP2. Two explicitly defined solutions of the unit-coefficient ODE

Write B(alpha,beta) and Gamma for the Euler beta and gamma integrals.
For z<=0 define

    F_0(z)= [1/B(1/3,1/3)] integral_0^1
                exp(z^3 t/9) t^(-2/3)(1-t)^(-2/3) dt,

    F_1(z)= [z/B(2/3,2/3)] integral_0^1
                exp(z^3 t/9) t^(-1/3)(1-t)^(-1/3) dt.         (LOP2.1)

Differentiation under the integral and one integration by parts in t
show that both solve

    f''=(z/3)(f+z f').                                      (LOP2.2)

For example the functions of x=z^3/9 solve
xM''+(b-x)M'-aM=0 with (a,b)=(1/3,2/3) and (2/3,4/3);
this equation follows by integrating the derivative of
exp(xt)t^a(1-t)^(b-a). No external special-function theorem is needed.
The chain rule then gives (LOP2.2) for F_0 and z times the second
integral. Their initial values are

    F_0(0)=1, F_0'(0)=0, F_1(0)=0, F_1'(0)=1.

The integrals show F_0>0 and F_1<0 on z<0. Their Wronskian is

    F_0 F_1'-F_1 F_0'=exp(z^3/9)>0.                         (LOP2.3)

Indeed its logarithmic derivative from (LOP2.2) is z^2/3 and its
value at zero is one. Thus F_1/F_0 is strictly increasing.

Laplace expansion at t=0 gives, with r=-z tending to infinity,

    F_0(z)=(C_0/r)[1+2/r^3+O(r^-6)],
    F_1(z)=-(C_1/r)[1+2/r^3+O(r^-6)],                       (LOP2.4)

where

    C_0=9^(1/3)Gamma(2/3)/Gamma(1/3),
    C_1=9^(2/3)Gamma(4/3)/Gamma(2/3).

The differentiated expansions hold as well. They can be checked
directly by expanding (1-t)^(a-1) to first order in the integrals,
rescaling t by r^-3, and bounding the remaining t interval
exponentially. In both cases the relative first correction is
9a(1-a)/r^3=2/r^3.

## LOP3. A positive outgoing solution and its exact zero data

For z>0 put

    h_+(z)= [9^(-1/3)/Gamma(1/3)] integral_0^infinity
          exp(-z^3 t/9)t^(-2/3)(1+t)^(-2/3) dt.              (LOP3.1)

Integration by parts in t shows that this solves (LOP2.2), and
the integrand shows positivity. Rescaling t at positive infinity gives

    h_+(z)=z^-1-2z^-4+O(z^-7).                             (LOP3.2)

At zero its value and derivative are

    A=h_+(0)=Gamma(1/3)/[9^(1/3)Gamma(2/3)]>0,
    B=h_+'(0)=-3Gamma(2/3)/[9^(2/3)Gamma(1/3)]<0.            (LOP3.3)

The value is the beta integral. For the derivative, the integrand
at large t is t^-4/3+O(t^-7/3). Consequently its integral difference
from the value at zero has leading term
(z^3/9)^(1/3) integral_0^infinity(e^-u-1)u^-4/3 du.
Integration by parts makes the last integral -3Gamma(2/3);
the remaining terms are O(z^3). This proves (LOP3.3).
The ODE then gives h_+''(0)=0 and the continuous C2 extension.

When continued with unit coefficient to negative z, this solution is

    A F_0(z)+B F_1(z).

Its incoming coefficient is exactly

    A C_0-B C_1=1+1=2.                                   (LOP3.4)

Thus the constant-coefficient calibration has outgoing coefficient
one and incoming coefficient two, as required for a unit hyperplane
source.

## LOP4. A thin low-diffusion interval changes the incoming coefficient

For 0<lambda<=1, solve on z<0 with diffusion coefficient lambda and
the same zero data (A,B):

    h_lambda(z)
       =A F_0(z/lambda^(1/3))
           +B lambda^(1/3)F_1(z/lambda^(1/3)).              (LOP4.1)

This function is positive because A>0, B<0, F_0>0 and F_1<0.
Put g_lambda=h_lambda+z h_lambda'. At zero g_lambda=A>0.
Its expansion at negative infinity, obtained from (LOP2.4), has
negative leading term of order |z|^-4. Hence g_lambda has a zero.

At any such zero z<0,

    h_lambda'=-h_lambda/z>0,
    h_lambda''=0,
    g_lambda'=2h_lambda'>0.                               (LOP4.2)

All zeros are therefore simple upward crossings, so there is exactly
one, denoted z_lambda<0. It depends continuously on lambda.

Use the coefficient

    a_lambda(z)=lambda,        z_lambda<z<0,
    a_lambda(z)=1,             otherwise.                  (LOP4.3)

Define H_lambda by h_+ on z>=0, h_lambda on [z_lambda,0],
and the unit-coefficient solution on z<=z_lambda matching its value
and first derivative there. It is C2 at both interfaces because the
second derivative is zero at each interface. It solves
L_(a_lambda)H_lambda=0 everywhere with the piecewise convention.

Write its negative outer branch as

    H_lambda(z)=A_lambda F_0(z)+B_lambda F_1(z),
    R_lambda=C_0 A_lambda-C_1 B_lambda.                    (LOP4.4)

R_lambda is its incoming coefficient. It is continuous for
0<lambda<=1 and R_1=2.

We now prove R_lambda tends to minus infinity as lambda tends to zero.
Let z_0<0 be the unique zero of F_0(z)+zF_0'(z). Existence and
uniqueness follow from the same sign/derivative argument, using
F_0>0 and (LOP2.4). In scaled coordinates the zero equation for
g_lambda is

    A[F_0+zF_0']+B lambda^(1/3)[F_1+zF_1']=0.

The simple-root argument gives

    z_lambda/lambda^(1/3)->z_0,
    h_lambda(z_lambda)->h_*=A F_0(z_0)>0,
    h_lambda'(z_lambda)=-h_lambda(z_lambda)/z_lambda
                                  tends to plus infinity.  (LOP4.5)

The initial expansions F_0(z)=1+O(z^3),
F_1(z)=z+O(z^4) now imply

    A_lambda->2h_*,
    B_lambda ~ -h_*/[z_0 lambda^(1/3)] ->+infinity.

Together with (LOP4.4), this proves R_lambda->-infinity.

By continuity choose a fixed lambda_*>0 for which R_(lambda_*)=1/2.
No numerical value or threshold is needed.

## LOP5. Positivity of the selected harmonic comparison profile

The positive and middle branches of H_(lambda_*) are positive.
For the negative outer branch divide by F_0>0:

    H_(lambda_*)/F_0
         =A_(lambda_*)+B_(lambda_*) F_1/F_0.

By (LOP2.3), F_1/F_0 runs monotonically between
-C_1/C_0 at negative infinity and its value at the matching point.
The displayed affine function is positive at both endpoints:
at negative infinity its limit is R_(lambda_*)/C_0>0;
at the matching point H_(lambda_*)>0. It is therefore positive
throughout the outer branch.

Write H=H_(lambda_*) and a_*=a_(lambda_*). We have constructed
a strictly positive C2 harmonic profile with

    H(z)~1/z at positive infinity,
    H(z)~(1/2)/|z| at negative infinity.                    (LOP5.1)

## LOP6. Positive-ground-state comparison proves the obstruction

Let phi be any profile in LOP1 with L_(a_*)phi<=0, and set Z=phi/H.
Define the positive integrating factor

    W(z)=H(z)^2 exp[-integral_0^z r^2/(3a_*(r)) dr].

A direct product-rule calculation gives

    (W Z')'= [W/(a_* H)] L_(a_*)phi <=0.                   (LOP6.1)

This also holds distributionally across the two coefficient interfaces:
H,phi and their first derivatives are continuous, so WZ' has no
unrecorded interface jump. The polynomial tail assumptions and the
exponential decay of W at positive infinity give
lim_(z->+infinity) W(z)Z'(z)=0.

Thus WZ' is nonincreasing with terminal limit zero, so WZ'>=0
at every finite z. Hence Z is nondecreasing. Its endpoint limits yield

    2 c_in =lim_(z->-infinity)Z(z)
                    <=lim_(z->+infinity)Z(z)=c_out.

This is (LOP1.3). Applying the inequality separately to the two
halfplane profiles gives

    c_(+,in)+c_(-,in)
                 <=(1/2)[c_(+,out)+c_(-,out)],

whereas (LOP1.2) makes the left side at least the bracketed
quantity plus two. Nonnegativity of the outgoing coefficients
makes this impossible. The theorem follows.

## LOP7. Research consequence and strict limitations

The direct proposed occupation estimate cannot be justified by a
universal nonnegative stationary homogeneous degree-minus-one
potential with these finite angular tails, even in the local
kinetic calibration. The obstruction allows different profiles
on the two spatial halfplanes; it is not an artifact of imposing
central symmetry.

This is not a nonexistence theorem for time-dependent potentials,
for potentials with a different growth class or additional boundary
terms, for estimates specific to the two-anchor sharp failure
family, or for one local L2 patch. It does not construct a kinetic
law with non-L2 occupation, and sigma=2 is outside the exact target.
No passage of this obstruction to sigma<2 is claimed.

The material numerical files are retained as exploratory diagnostics,
not certificates. The decisive analytic facts are the positive
comparison profile and inequality (LOP6.1), both proved above.

