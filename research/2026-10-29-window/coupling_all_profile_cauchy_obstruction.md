# An all-profile obstruction to the safe Cauchy coupling criterion at large contrast

Date: 2026-10-29. Author: /root/coupling.
Status: new analytic theorem written below; independent audit requested.
No numerical premise or paired-process existence assertion is used.

## ACO1. Statement and exact scope

Fix sigma=1 and the PCS/PSR safe generator class in
`../2026-10-28-continuation/coupling_pair_strict_log_power_equivalence.md`.
There is a finite universal constant C_* such that, whenever

    Lambda/lambda > 1+C_*,                         (ACO1.1)

NO periodic C2 angular profile psi satisfies the strict safe log
criterion, even with arbitrary state-dependent selected targets,
favorable reflection of the unused common floor, the reflection-only
action, and the synchronous action. Thus changing shape, arbitrarily
large amplitude, and arbitrarily large curvature cannot repair this
safe class at every contrast. By SLP's power-to-log implication, no
strict positive homogeneous power barrier in its smooth profile class
works there either.

One admissible finite constant is

    C_*=(12/pi) sqrt(M_0 M_2),
    M_0=||u||_infinity,  M_2=||u''||_infinity,       (ACO1.2)

where u is the explicit positive Cauchy potential profile constructed
below with b=3/4 and q=2b-1=1/2. Both norms are proved finite; no
unverified numerical value is substituted for them. The threshold is
not claimed optimal.

This is an obstruction to the displayed SAFE universal-row barrier
criterion. It is not an obstruction to the exact Holder target, to
all couplings of the same operator, or to a different use of the full
two unequal rows. In particular the proof uses a fixed unequal-row
residual as a lower test of the safe positive-part bound. It does not
claim that one fixed original kernel realizes those two constant rows
at every pair state.

## ACO2. A positive homogeneous Cauchy potential

Write

    I_1 h(v)=integral_R
            [h(v+w)+h(v-w)-2h(v)]/(2|w|^2)dw,
    C h=(1/pi) I_1 h.

Then C has Fourier multiplier -|xi|. Let 1/2<b<1, put q=2b-1 in
(0,1), and define the Cauchy Poisson extension of |x|^(-b) by

    P(a,x)=sec(pi b/2) Re(a+i x)^(-b),  a>0.       (ACO2.1)

The principal power on the right half-plane is understood. Its
boundary value is |x|^(-b), it is positive, and it equals convolution
with the probability density a/[pi(a^2+x^2)]. The last identity
follows either directly from the Poisson formula or by checking its
positive harmonic extension and boundary value. In particular

    partial_a P=C_x P,
    |partial_a^j partial_x^k P(a,x)|
       <=c_(j+k)(a^2+x^2)^(-(b+j+k)/2).           (ACO2.2)

Define, away from the phase origin,

    U(x,v)=integral_0^infinity P(t^2/2,x+vt)dt.   (ACO2.3)

This is the potential of |x|^(-b) for the free kinetic Cauchy process
whose generator is L_0=v partial_x+C_v. The formula, rather than any
external regularity theorem for that process, will supply all needed
properties.

It is positive and finite. At infinity the integrand is O(t^(-2b)),
which is integrable because 2b>1. If x!=0 it is bounded near t=0.
If x=0 and v!=0 it is O(t^(-b)) near zero, which is integrable because
b<1. A change of variable t=r tau shows exactly

    U(r^2 x,rv)=r^(-q)U(x,v),
    U(-x,-v)=U(x,v).                              (ACO2.4)

Put u(z)=U(1,z). For x!=0 this gives

    U(x,v)=|x|^(-q/2)
                      u(sign(x)v/sqrt(|x|)).     (ACO2.5)

## ACO3. Continuity, bounded angular C2 norms, and the axial cusp

The following estimates are included because a merely formal potential
does not suffice for the comparison argument.

For epsilon in {1,-1}, U(x,epsilon) is uniformly bounded and continuous
for |x|<=1/4. Indeed, on 0<t<1 use

    0<P(t^2/2,x+epsilon t)<=c |x+epsilon t|^(-b).

The integral of the right side over any interval of length delta is
at most C delta^(1-b), uniformly in x. On t>=1 use Ct^(-2b).
This proves uniform integrability at small t and dominated convergence
on its complement. In particular

    U(0,1)=U(0,-1)=:c_0>0.                       (ACO3.1)

At each fixed x!=0 the integral may be differentiated in x and twice
in v, locally uniformly in phase. The small-time source then stays
away from zero; finite positive times have t^2/2>0; and at large times
the velocity second derivative is bounded by Ct^(-2b-2).

For a quantitative bound near the spatial axis, differentiate in time:

    d/dt P(t^2/2,x+epsilon t)
          =t P_a(t^2/2,x+epsilon t)
                              +epsilon P_x(t^2/2,x+epsilon t).

Integration and then differentiation in x give, for x!=0,

    U_x(x,epsilon)
       =-epsilon |x|^(-b)
          -epsilon integral_0^infinity t P_a(t^2/2,x+epsilon t)dt,

    |U_x(x,epsilon)+epsilon |x|^(-b)|
                             <=C(1+|x|^(-q)),
    |U_xx(x,epsilon)|<=C |x|^(-2b-1), 0<|x|<=1/4. (ACO3.2)

Here is a direct verification of the integral estimates. If the
ballistic center x+epsilon t has a positive zero, it is at t=|x|.
In the interval |t-|x||<=|x|/2, one has t comparable to |x| and
t^2/2>=|x|^2/8. The bound (ACO2.2), integrated after scaling the
distance to this zero by |x|^2, gives respectively

    C |x| (|x|^2)^(-b)=C|x|^(1-2b)=C|x|^(-q),
    C |x| (|x|^2)^(-b-1)=C|x|^(-2b-1)

for the integrals with t P_a and t P_ax. Off that interval and below
time one, |x+epsilon t| is bounded below by a constant times either
|x| or t; direct power integration is no larger. Above time one
(ACO2.2) gives finite constants. If there is no positive zero the
same bounds hold without this central interval. This proves ACO3.2.

For |z|>=2, homogeneity gives

    u(z)=|z|^(-q) U(|z|^(-2),sign(z)).             (ACO3.3)

Differentiating this identity twice and using ACO3.2 shows

    |u''(z)|<=C[|z|^(-q-2)+|z|^(-3)+|z|^(q-2)]. (ACO3.4)

All exponents are negative because 0<q<1. On compact intervals u is
C2 by the differentiated integral. Therefore M_0 and M_2 in ACO1.2
are finite. The first derivative is bounded as well. Equations
ACO3.1 and ACO3.3 also show

    u(z)~c_0 |z|^(-q) as z tends to either infinity. (ACO3.5)

Positivity on compact sets and these two tails give positive global
two-sided comparison U(x,v) with (x^2+v^4)^(-q/4).

Finally integrate ACO3.2 from zero to x. Since q<b<1 and U is
continuous there,

    U(x,epsilon)=c_0
       -epsilon sign(x)|x|^(1-b)/(1-b)
                              +O(|x|^(1-q)).     (ACO3.6)

Thus U has an ODD leading cusp across x=0 at each nonzero velocity.
Its exponent 1-b is less than one. This is essential below: a smooth
log cost cannot cancel that cusp, so the glued axis cannot be an
extremum of their projective difference.

## ACO4. Exact potential equation

For fixed t>0, Cauchy scaling and ACO2.2 give

    (v partial_x+C_v)P(t^2/2,x+vt)
                     =partial_t P(t^2/2,x+vt).

Integrate first over delta<t<T. Then let delta decrease to zero and
T increase to infinity. On compact subsets of x!=0 the convergence
holds in C1 in x and C2 in v, by the estimates above. At any fixed
x!=0, all truncated potentials are bounded by U(x,.) and this function
is bounded by M_0 |x|^(-q/2); hence the large-mark part of the Cauchy
generator passes by domination. The local C2 convergence pays its
small-mark part. The time endpoints give exactly

    (v partial_x+C_v)U(x,v)=-|x|^(-b), x!=0.     (ACO4.1)

No equation on x=0 is needed for the contact comparison. The cusp is
used only to move that contact away from the axis.

## ACO5. One negative-degree barrier works against every floor action

Set A=Lambda-lambda>0 and kappa=pi A. Define

    U_kappa(Y,W)=U(kappa Y,W).

For the constant unmatched residual A I_1, equation ACO4.1 yields

    (W partial_Y+A I_1)U_kappa
                =-kappa |kappa Y|^(-b), Y!=0.   (ACO5.1)

Fix such a state and put r=sqrt(|kappa Y|). Its velocity profile is
r^(-q)u, up to the harmless reflected argument in ACO2.5. For the
centered increment q_u(z,h)=[u(z+h)+u(z-h)-2u(z)]/2,

    |q_u(z,h)|<=min(2M_0,M_2 h^2/2).

Splitting at h=2 sqrt(M_0/M_2) gives

    sup_(z,h!=0) |q_u(z,h)|/|h|<=sqrt(M_0 M_2),
    sup_z integral_R |q_u(z,h)| |h|^(-2)dh
                                  <=4sqrt(M_0 M_2). (ACO5.2)

If M_2 were zero, boundedness would make u constant, contradicting its
positive decaying tails, so the displayed split is legitimate.

For sigma=1 a selected PCS pair has rate 2lambda/|d| at each of its
two symmetric destinations W-d and W+d. Its contribution on U_kappa
is therefore at most

    4lambda sqrt(M_0 M_2) r^(-q-1).

Whatever favorable-reflection set was chosen for the CANDIDATE log
cost, its actual density acting on U_kappa is bounded above by
2lambda |h|^(-2). Its contribution is at most

    8lambda sqrt(M_0 M_2) r^(-q-1).

The remaining common channel is synchronous and contributes zero.
The same bound covers reflection-only and synchronous actions. Since
r^(-q-1)=|kappa Y|^(-b), every admitted actual floor action obeys

    L_action U_kappa
      <=-[kappa-12lambda sqrt(M_0 M_2)] |kappa Y|^(-b), (ACO5.3)

where L_action includes transport and the FIXED constant residual
A I_1. Under ACO1.1 this is strictly negative at every Y!=0,
uniformly over all selected targets and all candidate-dependent
favorable-reflection choices. The selected rate can be arbitrarily
large; ACO5.2 pays it directly, without constructing any process.

## ACO6. Projective comparison contradicts every smooth strict log cost

Let Phi(Y,W)=log R+psi(theta) be a hypothetical strict safe log cost
from SLP, with sigma=1. In both charts it is C1 in Y and C2 in W
away from the phase origin, including C1 matching across Y=0. Its
homogeneity is Phi(r^2Y,rW)=log r+Phi(Y,W).

At every nonzero state the criterion provides an admitted action
whose safe generator is strictly negative. For that same actual
floor action, replace its safe residual A integral(q_Phi)_+ by the
constant residual A I_1 Phi. This only decreases the generator, so

    L_action Phi<0.                              (ACO6.1)

Put B_kappa=-(1/q)log U_kappa. The map t->-(1/q)log t is convex.
Its tangent inequality for every jump, and the ordinary chain rule
for transport, imply from ACO5.3

    L_action B_kappa
        >=-(1/(q U_kappa)) L_action U_kappa>0     (ACO6.2)

for EVERY admitted actual floor action at Y!=0. The jump integrals
are finite there: U_kappa is positive, bounded and C2 in velocity,
while B_kappa has only logarithmic growth at large velocity.

Both B_kappa and Phi have logarithmic homogeneity of degree one.
Their difference therefore descends to a continuous function on the
compact projective circle. It has a global maximum. That maximum
cannot lie on Y=0. Indeed, in the chart W=1, ACO3.6 gives

    B_kappa(Y,1)=B_kappa(0,1)
        +c sign(Y)|Y|^(1-b)+o(|Y|^(1-b)), c>0,

whereas Phi(Y,1)=Phi(0,1)+O(|Y|). Their difference takes values both
above and below its axial value arbitrarily nearby. At W=-1 the
leading cusp reverses sign and gives the same exclusion.

Choose a maximizing state with Y!=0, and choose its action from
ACO6.1. The difference B_kappa-Phi is globally maximal there in
phase, because it is homogeneous of degree zero. Its transport
derivative is zero, and every jump increment is nonpositive. Thus

    L_action B_kappa<=L_action Phi<0,

contradicting ACO6.2. This proves ACO1.

## Research consequence

At Cauchy order, sufficiently large contrast rules out the ENTIRE
smooth strict PCS/PSR safe log/power class, not only fixed shapes,
fixed amplitudes, isolated bumps, or finite numerical bases. A
profile solver in this class cannot yield a full-contrast theorem.
The constant is conservative and no exact contrast threshold has
been computed. The argument leaves open lower contrasts and other
couplings or PDE mechanisms that use the unequal rows more sharply
than this safe residual decomposition.
