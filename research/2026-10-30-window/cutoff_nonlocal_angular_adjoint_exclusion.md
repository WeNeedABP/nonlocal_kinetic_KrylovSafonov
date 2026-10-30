# A positive-flux exclusion of high-degree nonlocal angular adjoint measures

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: complete auxiliary candidate for 1<sigma<2; independent audit
requested. No unrestricted Holder conclusion is claimed.

The concrete source of the angular equation is Appendix B of Loher,
Mooney and Mouhot, *From Doblin to Aleksandrov*, Hexagon 2610.00618v1,
https://hexagonmath.org/pdf/2610.00618v1, printed pages 59--61.
The landing page records version 1 on 29 October 2026; the PDF title
page itself is dated 2 October 2026. The source proves a local
second-order homogeneous degree gap. The proof below transfers its
angular positivity idea to a nonlocal row by a full-mark positive
Riesz flux. It does not invoke the local theorem as a nonlocal theorem.

## NAE1. Exact angular statement

Fix 1<sigma<2, p=1+sigma, and 0<lambda<=Lambda. Let F be a positive
Radon measure on R satisfying

    integral (1+|v|)^(1-sigma) F(dv)<infinity.          (NAE1.1)

Let a(v,w) be a Borel row with

    lambda<=a(v,w)<=Lambda,       a(v,w)=a(v,-w).

For smooth compactly supported phi define

    L_a phi(v)=1/2 integral
       [phi(v+w)+phi(v-w)-2phi(v)]
                       a(v,w)|w|^(-1-sigma)dw.        (NAE1.2)

Its pairing with F is absolutely integrable: on bounded v the usual
second-difference estimate applies, and outside a fixed large interval
|L_a phi(v)|<=C_phi |v|^(-1-sigma), which is controlled by (NAE1.1).

Suppose for some beta>=3 and every smooth compactly supported phi,

    integral L_a phi dF
       -(1/p) integral v^2 phi'(v) F(dv)
       +((beta-2)/p) integral v phi(v) F(dv)=0.        (NAE1.3)

Then F=0. The row is allowed to depend arbitrarily measurably on v and
the increment. No density of F, detailed balance or mark smoothness is
assumed.

## NAE2. Exact positive full-mark flux

The paired Taylor identity and evenness give, for every departure v,

    L_a phi(v)=integral j(v,y) phi''(y)dy,

where, for y!=v,

    j(v,y)=|y-v|^(1-sigma)
       integral_0^1 (1-theta)theta^(sigma-2)
                         a(v,(y-v)/theta)dtheta.     (NAE2.1)

The theta integral is finite precisely in the present order range:

    integral_0^1(1-theta)theta^(sigma-2)dtheta
                           =1/[sigma(sigma-1)].

Consequently

    c_sigma lambda |y-v|^(1-sigma)
       <=j(v,y)<=c_sigma Lambda |y-v|^(1-sigma),
    c_sigma=1/[sigma(sigma-1)].                       (NAE2.2)

Define the positive locally integrable function

    H(y)=integral j(v,y) F(dv).                       (NAE2.3)

Local integrability follows because 1-sigma>-1 at the kernel origin
and (NAE1.1) controls its tail. These facts also justify absolute Fubini
against phi'' and prove the distributional identity

    L_a^*F=H''.                                     (NAE2.4)

The diagonal value of j is irrelevant to the Lebesgue integration in y.
H may initially be infinite on a null set; its distributional
representative will be identified more precisely below.

## NAE3. The positive flux has vanishing dyadic means

For R>=1 put

    A_R(v)=(1/R) integral_R^(2R) |y-v|^(1-sigma)dy.

There is a constant depending only on sigma such that

    A_R(v)<=C_sigma(1+|v|)^(1-sigma).                (NAE3.1)

For |v|<=R/2, bound the kernel by C R^(1-sigma); for |v|>=4R, use
C|v|^(1-sigma); in the remaining region integrate the locally
integrable singularity over an interval of length R, obtaining again
C R^(1-sigma). Each bound is dominated by the right side of (NAE3.1).
For every fixed v, A_R(v) tends to zero because sigma>1.

The upper comparison (NAE2.2), (NAE1.1) and dominated convergence
therefore give

    (1/R) integral_R^(2R) H(y)dy ->0.                (NAE3.2)

The same statement holds on [-2R,-R], though the proof below only
needs the positive half-line. No pointwise decay of the merely
measurable row or of H is presumed.

## NAE4. Integrate the angular equation without assuming an angular density

Write

    c_beta=(beta-2)/p,       d_beta=(beta-3)/p.

Equation (NAE1.3) becomes, in distributions on all of R,

    H''+(1/p)(y^2F)'+c_beta yF=0.

Hence the distribution J=H'+y^2F/p has derivative

    J'=-c_beta yF.                                  (NAE4.1)

A distribution whose derivative is a locally finite measure has a
locally BV function representative. It follows first that J is locally
BV, and then that H'=J dy-y^2F/p is a locally finite measure. Thus H
itself has a locally BV representative. In particular its right limits
H_0=H(0+) and j_0=J(0+) are finite. Choose right-continuous versions;
nonnegativity of the original positive flux gives H(y)>=0 for these
versions. The atom of F at zero is multiplied by y or y^2 in (NAE4.1)
and causes no extra integration term.

For y>0 define

    I(y)=integral_(0,y] v F(dv),
    M(y)=integral_(0,y] v^2 F(dv).

Integrating (NAE4.1) and then H'=J dy-y^2F/p gives the exact formula

    H(y)=H_0+j_0y-c_beta y I(y)+d_beta M(y).          (NAE4.2)

It remains valid at atoms with the chosen right-continuous convention:
the jump of H at y is -y^2F{y}/p, exactly as encoded by this formula.

Since beta>=3, d_beta>=0 and 0<=M(y)<=yI(y). Positivity of H yields

    0<=H(y)/y<=H_0/y+j_0-I(y)/p.                    (NAE4.3)

Thus I(infinity)<infinity. Dominated convergence with respect to the
finite measure vF(dv) on the positive half-line gives M(y)/y->0.
Consequently (NAE4.2) implies

    H(y)/y -> j_0-c_beta I(infinity)>=0.             (NAE4.4)

A strictly positive limit would contradict the vanishing dyadic mean
(NAE3.2). Therefore j_0=c_beta I(infinity), and (NAE4.2) rewrites as

    H(y)=H_0+c_beta y[I(infinity)-I(y)]+d_beta M(y)
         >=H_0,                  y>0.

Using (NAE3.2) once more forces H_0=0.

## NAE5. Strict positivity of the flux eliminates every remaining measure

If F has positive mass on any bounded set at positive distance from
zero, the lower bound (NAE2.2) gives H(y)>=c>0 for almost every
sufficiently small positive y. This contradicts the BV right limit
H(0+)=H_0=0. By a countable exhaustion, F must be supported at zero.

If F=b delta_0 with b>0, (NAE2.2) gives

    H(y)>=c_sigma lambda b |y|^(1-sigma)

for almost every y!=0. It is unbounded on every neighborhood of zero,
contrary to H being locally BV. Thus b=0, completing the proof of NAE1.

The two genuinely nonlocal points are the exact full-mark positive
flux and its vanishing dyadic means. A comparison of F itself to H is
neither available nor used.

## NAE6. Consequence for homogeneous stationary kinetic adjoint measures

Let delta_r(x,v)=(r^p x,rv) and Q_hom=p+1=sigma+2. Suppose a positive
Radon measure mu on R^2 minus the origin satisfies

    mu(delta_r E)=r^(Q_hom-beta)mu(E),
    integral [v partial_x phi+L_k phi] dmu=0          (NAE6.1)

for compact smooth tests on the punctured plane, with beta>=3. Assume
the stable row is jointly homogeneous in the natural sense

    k(r^p x,rv,rw)=k(x,v,w),

up to the corresponding occupation-mark null sets. Equivalently one
may formulate homogeneity for the controlled collision measure
k(x,v,w)mu(dx,dv)|w|^(-1-sigma)dw. This joint homogeneity is explicit;
homogeneity of mu alone is not silently used to infer it.

On x>0 write x=s^p, v=sy. Homogeneity disintegrates the measure as

    dmu=s^(p-beta)ds F(dy),

up to a fixed normalization absorbed into F. The jointly homogeneous
row induces an even stable-comparable angular row a(y,z). Testing with
zeta(s)phi(y) gives (NAE1.3). Indeed

    v partial_x[zeta(s)phi(y)]
      =(y/p)s^(1-sigma)zeta'(s)phi(y)
         -(y^2/p)s^(-sigma)zeta(s)phi'(y),

and integrating s^(2-beta)zeta'(s) gives
(beta-2) integral s^(1-beta)zeta(s). The collision term has the same
s^(1-beta) radial weight by stable scaling.

Local finiteness on a rectangle meeting x=0 with 1<=v<=2 gives

    integral_(y>2) y^(beta-sigma-2)F(dy)<infinity,

because s ranges from 1/y to 2/y there. The analogous negative-velocity
rectangle pays the other tail. Since beta>=3, this implies (NAE1.1).
NAE1 therefore forces mu to vanish on x>0. Reflection (x,v)->(-x,-v)
gives the same conclusion on x<0.

A remaining measure would be supported on x=0, v!=0. Test with
phi(x,v)=chi(x)psi(v), where chi(0)=0, chi'(0)=1 and psi is compactly
supported away from zero. The collision term is zero and (NAE6.1)
forces integral v psi(v) mu({0},dv)=0. Such tests exhaust the remaining
support, so mu=0. Thus there is no nonzero jointly homogeneous
stationary adjoint measure of degree beta>=3 in this order range.

## NAE7. Scope and next exact obligation

The angular exclusion and its explicitly homogeneous kinetic
consequence are proved above. A UNIFORM strict gap below degree three
requires a normalized homogeneous-control compactness argument. A
universal positive Bellman barrier then requires separation on the
compact space of angular stable row profiles and a justified full-mark
radial Fubini step. Those two extensions are not asserted in this file;
they are the next concrete actions.

This mechanism presently uses 1<sigma<2 essentially. At sigma<=1 the
theta integral in (NAE2.1) diverges and the positive full-mark Riesz
flux has no vanishing-kernel tail. A Bessel or truncated replacement
would introduce terms not paid by the argument above. No all-order
extension is inferred from the earlier finite-cutoff BPF theorem.

Primary source checked: Loher--Mooney--Mouhot, Hexagon2610.00618v1,
Appendix B, printed pages 59--61, and Proposition 8.10 on printed
pages 38--39. Its local degree-gap/separation architecture is credited;
the arbitrary nonlocal row, measure-valued angular flux and dyadic-tail
replacement are the new argument here.
