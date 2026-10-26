# Why the relative quadrant potential loses an essential zero mode

Date: 2026-10-25. Author: `/root/signed_transport`, with the retained-zero-mode
repair identified by `/root`.
Status: proved obstruction to QEC3's stated relative-potential premise;
this does not obstruct the full local-entropy plus Hilbert primitive.

## QZM1. A smooth centered family with unbounded relative negative part

Let a be on the circle of length 2pi. Fix an even smooth probability bump
g supported in (-1/10,1/10), and put g_e(v)=e^(-1)g(v/e). For the three
centers c_j=-1,0,1 let r_j=-1/2,1,-1/2, respectively, and choose
0<delta<1/6. Define

    p_j(a)=1/3+delta r_j cos(a),
    pi_a^e(v)=sum_j p_j(a)g_e(v-c_j).

These are smooth centered probabilities supported in a fixed compact
interval, with all moments uniformly bounded. Their global weights are
bar p_j=1/3. For v=c_j+e z in the jth component,

    L_a(v)-Lbar(v)
      =delta r_j cos(a) log(1/e)+O(1).             (QZM1.1)

Here L_a=-integral log|v-w|pi_a(dw). The remainder is uniform for z in
the support of g, since its self-component is the continuous bounded
potential -integral g(y)log|z-y|dy and all cross-component distances stay
bounded away from zero. The posterior CDF has the form

    F_a(v)=Fbar(v)+delta cos(a)R_e(v),
    R_e(v)=sum_j r_j integral_(-infinity)^v g_e(w-c_j)dw.

Since R_e is uniformly bounded, H_a F_a=delta sin(a)R_e(v) is uniformly
bounded. Thus QEC3's relative potential obeys

    U_rel(a,c_j+e z)
      =(delta r_j cos(a)/pi)log(1/e)+O(1).         (QZM1.2)

The negative-part map is 1-Lipschitz. Integrating against pi_a^e gives

    integral pi_a^e (U_rel)_- da dv
      = [log(1/e)/pi]
          integral_a sum_j p_j(a)[-delta r_j cos(a)]_+ da +O(1).

The coefficient is strictly positive. Consequently no bound depending
only on mass and fixed velocity moments can hold for the original-pi
weighted negative part stated as the open premise in QEC3.

## QZM2. Source-dependent rates can exploit this relative defect

Let a0=(lambda+Lambda)/2 and choose 0<kappa<=
(Lambda-lambda)/2. Choose a smooth even function r(v), bounded by one,
equal to r_j on a fixed neighborhood of c_j. The admissible scalar source
rate

    a(a,v)=a0-kappa cos(a)r(v)

is between lambda and Lambda. For sufficiently small e it is constant in
v on each bump support. Equation QZM1.2 gives

    integral a(a,v)pi_a^e(v)U_rel(a,v) da dv
      =log(1/e) sum_j r_j^2
          [a0 delta^2-kappa delta/3]+O(1).        (QZM2.1)

Indeed the terms with cos(a) and cos(a)^3 integrate to zero, and
integral_0^(2pi)cos(a)^2 da=pi. For
0<delta<kappa/(3a0), the coefficient is negative. Therefore the relative
quadrant collision derivative of QEC3 can be positive and logarithmically
unbounded at these smooth fixed-moment configurations, for every strict
ellipticity contrast Lambda>lambda.

This is an instantaneous functional obstruction, not a counterexample
to the kinetic equation's regularity target or to a time-integrated bound.
It also does not justify deleting the global entropy mode.

## QZM3. The zero-mode repair must be retained

The relative quadratic energy E_quad of QEC subtracts the spatial zero
mode of the local pair entropy. That mode has zero transport derivative
when mass and mean are spatially constant, but its COLLISION derivative
need not vanish. Removing it is therefore not harmless in the signed
collision calculation.

The full local-entropy/Hilbert mixture instead has the formal critical
collision potential

    U_full(a,v)=L_a(v)/pi+H_a F_a(v)
              =U_rel(a,v)+Lbar(v)/pi.            (QZM3.1)

For the family above, its leading value in the jth bump is

    U_full(a,c_j+e z)=(p_j(a)/pi)log(1/e)+O(1),

which is positive. Thus QZM1–2 do not refute a signed full-potential
estimate. A large-jump cutoff is essential in making this statement a
literal collision identity: the pure full stable generator applied to a
critical |v-w|^sigma cusp has a logarithmically divergent far tail. The
bounded-jump law has no such defect.

The next correct question is a signed, bounded-jump collision estimate
for the full local-cusp/Hilbert functional, retaining its spatial zero
mode. The Markov–Krein estimate in the companion note still has a changed
measure and cannot replace the original posterior weight.
