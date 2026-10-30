# A renormalized angular adjoint exclusion at orders at most one

Date: 2026-10-30. Author: /root/scalar_defect.
Status: complete auxiliary candidate; independent audit requested.
The angular BV identity is inherited from NAE. The new point is a
signed, fully renormalized Taylor flux whose negative dyadic means
replace NAE's positive decaying Riesz flux when 0<sigma<=1.

This proves a standalone finite-measure angular theorem. The resulting
homogeneous kinetic degree-three exclusion at these orders is already
covered by HDE's origin-influx argument; it is not relabeled as a new
homogeneous kinetic consequence. No unrestricted Holder conclusion is
claimed.

## RAE1. Exact finite-measure angular statement

Fix 0<sigma<=1, p=1+sigma, 0<lambda<=Lambda, and beta>=3. Let F be a
finite positive Radon measure on R. Let a(v,w) be Borel with

    lambda<=a(v,w)<=Lambda,       a(v,w)=a(v,-w).

Use the original paired generator

    L_a phi(v)=1/2 integral
       [phi(v+w)+phi(v-w)-2phi(v)]
                         a(v,w)|w|^(-1-sigma)dw.

Suppose for every smooth compactly supported phi,

    integral L_a phi dF
      -(1/p) integral v^2 phi'(v) F(dv)
      +((beta-2)/p) integral v phi(v) F(dv)=0.       (RAE1.1)

Then F=0. All terms are absolutely defined: L_a phi is globally
bounded by its smooth second-difference and large-mark bounds, F is
finite, and the transport/potential tests are compactly supported.
No density, detailed balance, mark continuity, or moment beyond total
mass is assumed.

Together with NAE's weighted-tail theorem for 1<sigma<2, this gives
an angular exclusion at every original order. The finite-F hypothesis
here differs from NAE's weaker weighted tail hypothesis at sigma>1.

## RAE2. The renormalized full-mark second primitive

For r>0 define the positive decreasing tail

    K_v(r)=integral_r^infinity a(v,w)w^(-1-sigma)dw,
    (lambda/sigma)r^(-sigma)<=K_v(r)
                              <=(Lambda/sigma)r^(-sigma),

and the signed radial primitive

    P_v(r)=-integral_1^r K_v(u)du.                  (RAE2.1)

Its derivative is -K_v. When sigma<1 it has a finite value at r=0;
when sigma=1 it has the usual positive logarithmic singularity there.
It tends to negative infinity at large r at either of the present
orders. It is NOT the positive Riesz flux used for sigma>1.

Fix a nonnegative smooth eta supported in [-1,1], with integral one.
For almost every y put

    h_v(y)=P_v(|y-v|)
                    -integral eta(z)P_v(|z-v|)dz,
    H(y)=integral h_v(y)F(dv).                      (RAE2.2)

The subtracted quantity is constant in y. Averaging the reference is
essential at sigma=1: evaluating the primitive at a single reference
point could insert a logarithmic singularity against an arbitrary F.
The estimates below show H is a well-defined locally integrable
function, with absolute Fubini in the integrated formulation.

For 0<sigma<1, integration of the tail bound gives

    |P_v(r)-P_v(s)|
       <=C_sigma,Lambda |r^(1-sigma)-s^(1-sigma)|
       <=C_sigma,Lambda |r-s|^(1-sigma).            (RAE2.3)

Thus, uniformly in v,

    |h_v(y)|<=C(1+|y|)^(1-sigma).                  (RAE2.4)

For sigma=1 the corresponding difference bound is

    |P_v(r)-P_v(s)|<=Lambda |log(r/s)|,             (RAE2.5)

for r,s>0. For every bounded interval I,

    sup_v integral_I integral eta(z)
           |log(|y-v|/|z-v|)| dz dy <infinity.      (RAE2.6)

If v is far from I and [-1,1], both distances are comparable and their
ratio is bounded. For v in a fixed bounded set, the two logarithmic
singularities have uniformly bounded local Lebesgue integrals; eta is
bounded. This proves (RAE2.6), hence local integrability of H even when
F has atoms. Diagonal point values have no role in the distribution.

## RAE3. Full-mark identification H''=L_a^*F

For R>=2 define the genuine positive truncated Taylor kernel

    j_R(v,y)=integral_0^R
          (w-|y-v|)_+ a(v,w)w^(-1-sigma)dw.

The paired Taylor identity gives

    L_a^(R) phi(v)=integral j_R(v,y)phi''(y)dy,

where L_a^(R) retains exactly the marks |w|<=R. Subtract the fixed
reference average and write

    h_(v,R)(y)=j_R(v,y)-integral eta(z)j_R(v,z)dz.

The subtraction vanishes against phi'', so

    integral L_a^(R)phi dF
             =integral phi''(y) integral h_(v,R)(y)F(dv)dy.
                                                            (RAE3.1)

All finite-R interchanges are absolute. The possible logarithmic
diagonal is locally integrable in y and in the eta reference variable,
uniformly in v; F has finite total mass.

The radial derivative of j_R is

    -K_(v,R)(r),
    K_(v,R)(r)=1_(r<R) integral_r^R a(v,w)w^(-1-sigma)dw.

It is bounded by K_v(r) and increases to K_v(r) as R increases. Hence
the differences h_(v,R) converge to h_v, and the SAME bounds
(RAE2.3)--(RAE2.6) dominate their local integrated absolute values.
Dominated convergence, first in the reference/base variables and then
against finite F, gives local L^1 convergence of the integrated flux.
On the generator side,

    sup_v |(L_a-L_a^(R))phi(v)|<=C ||phi||_infinity R^(-sigma).

Thus (RAE3.1) passes to the full original generator and proves

    H''=L_a^*F                                    (RAE3.2)

in distributions. There is no finite-cutoff remainder or Bessel source.
The renormalization is a spatial constant for each departure row and
therefore does not alter this second derivative.

## RAE4. The dyadic mean is sublinear but tends to negative infinity

Assume F is nonzero, and let M=F(all)>0. For R>=2 put

    B_R(v)=(1/R)integral_R^(2R)|h_v(y)|dy.

If sigma<1, (RAE2.4) gives

    B_R(v)<=C R^(1-sigma)                          (RAE4.1)

uniformly in v. For every fixed m<infinity, the lower tail bound in
(RAE2.1) gives, uniformly for |v|<=m and sufficiently large R,

    (1/R)integral_R^(2R) h_v(y)dy
                     <=-c R^(1-sigma)+C_m.         (RAE4.2)

Indeed |y-v| is comparable to R, P_v(|y-v|) is at most
-lambda[(|y-v|)^(1-sigma)-1]/[sigma(1-sigma)], and the reference
average is uniformly bounded for |v|<=m.

Choose m so large that the finite tail F{|v|>m} is sufficiently small
compared with the positive head mass F{|v|<=m}, using the constants
c,C in (RAE4.1)--(RAE4.2). The tail can contribute either sign, but
its absolute mean is bounded by (RAE4.1). Therefore

    (1/R)integral_R^(2R) H(y)dy
                           <=-c_F R^(1-sigma)+C_F ->-infinity,
    (1/R^2)integral_R^(2R)|H(y)|dy ->0.             (RAE4.3)

For sigma=1, the needed uniform bound is an AVERAGED logarithmic bound,
not a false pointwise bound at y=v:

    B_R(v)<=C(1+log R),       R>=2.                 (RAE4.4)

To check it using (RAE2.5), when |v|>4R+2 both distances in the logarithmic
ratio are comparable and the bound is constant. When |v|<=4R+2,

    (1/R)integral_R^(2R)|log|y-v||dy <=log(1+6R)+C/R,
    integral eta(z)|log|z-v||dz <=C_eta+log(2+|v|).

The first estimate uses the integrable negative part of log near zero;
the second uses bounded eta. They prove (RAE4.4). For |v|<=m,
P_v(|y-v|)<=-lambda log(R-m), while its eta reference average is
uniformly bounded. Hence the head mean is at most -lambda log R+C_m.
Choose the finite-F tail small relative to the head as above. This gives

    (1/R)integral_R^(2R)H(y)dy <=-c_F log R+C_F ->-infinity,
    (1/R^2)integral_R^(2R)|H(y)|dy ->0.             (RAE4.5)

The compact-head/small-tail split is indispensable. Pointwise negative
divergence for each fixed departure would not alone justify the sign
after integrating over all departures.

## RAE5. The angular BV identity contradicts those means

Write c_beta=(beta-2)/p and d_beta=(beta-3)/p>=0. By (RAE1.1) and
(RAE3.2),

    H''+(1/p)(y^2F)'+c_beta yF=0.

As in NAE, J=H'+y^2F/p has derivative -c_beta yF, a locally finite
measure. Thus J has a locally BV representative, and
H'=J dy-y^2F/p implies that H also has a locally BV representative.
Its right limits H_0=H(0+) and j_0=J(0+) are finite. For y>0 set

    I(y)=integral_(0,y] v F(dv),
    M_2(y)=integral_(0,y] v^2 F(dv).

The same exact right-continuous integration formula is

    H(y)=H_0+j_0y-c_beta y I(y)+d_beta M_2(y).       (RAE5.1)

Atoms cause exactly the jump -y^2F{y}/p in H; an atom at zero is
annihilated by y and y^2 and causes no additional term.

Since 0<=M_2(y)<=y I(y) and d_beta>=0,

    H(y)/y<=H_0/y+j_0-I(y)/p.                      (RAE5.2)

Unlike NAE's positive-flux proof, no lower sign for H is used.
Equations (RAE4.3) or (RAE4.5) imply

    (1/R)integral_R^(2R) H(y)/y dy ->0.

Average (RAE5.2) on [R,2R] and use monotonicity of I to obtain

    I(R)/p <=j_0+|H_0|/R
                  -(1/R)integral_R^(2R)H(y)/y dy.

Thus I(infinity)<infinity. Dominated convergence with respect to the
finite measure vF(dv) on the positive half-line gives M_2(y)/y->0.
Equation (RAE5.1) then has the pointwise limit

    H(y)/y ->j_0-c_beta I(infinity).

Its averaged limit is zero, so j_0=c_beta I(infinity). Substitution
back into the exact formula yields

    H(y)=H_0+c_beta y[I(infinity)-I(y)]+d_beta M_2(y)
         >=H_0,                 y>0.               (RAE5.3)

This contradicts the dyadic means tending to negative infinity. The
assumption F!=0 was false, proving RAE1 at all 0<sigma<=1.

## RAE6. Inheritance and precise kinetic scope

NAE, cutoff_nonlocal_angular_adjoint_exclusion.md,
de94b4b5e03aa17171988dd6d7b3f8d36cb6eb44, was read in full. It proves
the sigma>1 theorem with positive full-mark Riesz flux and vanishing
dyadic means, and supplies the exact angular BV formula used above.
Its source is Appendix B of Loher--Mooney--Mouhot's local companion;
the present note uses the explicitly stated nonlocal angular problem,
not an unproved transfer of that local theorem.

For a jointly homogeneous stationary kinetic adjoint measure in d=1,
NAE6's disintegration and tests produce the same angular equation.
At beta>=3 and sigma<=1, its local finiteness condition gives

    integral_(|y|>2)|y|^(beta-sigma-2)F(dy)<infinity.

Since beta-sigma-2>=1-sigma>=0, F is finite and RAE applies. However,
Q=sigma+2<=3 in this range, so beta>=3 already implies beta>=Q.
The full nonlocal origin-influx exclusion in HDE3 already rules out
those kinetic homogeneous measures, without this angular argument.

HDE, cutoff_all_dimensional_homogeneous_adjoint_gap.md,
8457bfc28e351506ce26332735520b76936ec851, was read in full. It supplies
a stronger all-dimensional uniform homogeneous degree gap from DKB,
under explicit joint controlled-measure homogeneity and absolute
generator pairing. The present standalone finite-F angular theorem
does not replace those assumptions, manufacture homogeneous tangents
of arbitrary occupation laws, or solve the unrestricted Holder problem.

The new mechanism is the renormalized signed full-mark flux, its exact
absolute limiting identification, and its negative dyadic mean. The
scale/source and communication obligations for the original problem
remain open.
