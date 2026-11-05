# A two-copy critical Hilbert budget matched to logarithmic coherence

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: complete auxiliary estimates and a conditional matching calculation;
author checked, separate review requested. Scope d=1 and 0<sigma<1.
Variable mass/mean transport and arbitrary-contrast absorption remain open.

This uses a linear two-copy primitive of odd velocity degree sigma. It has
no nonlinear same-label group circulation of MCO. The collision estimate
is sharper than applying an absolute spatial kernel bound: it uses Gaussian
feature L2 coherence before integrating the critical scale.

## TCH1. Primitive and endpoint

Let a belong to a mass-label circle of finite length M. Let pi_a be probability
velocity laws, with M2=int E_pi_a V^2 da<infinity. Define, for t>0,z in R,

    Q_a(t,z)=E exp(-t(V-z)^2),
    J_a(t,z)=E[V exp(-t(V-z)^2)],
    A_a=J_a-zQ_a=(1/(2t))partial_z Q_a.

For epsilon>0 put

    P_epsilon=integral_0^infinity e^(-epsilon^2 t)t^(-sigma/2)
                                 integral_z <A,H Q>_a dz dt.  (TCH1.1)

H is the periodic mass-coordinate Hilbert transform. Uniformly in epsilon,

    |P_epsilon|<=C_sigma[M+sqrt(M M2)].             (TCH1.2)

For t>=1, |A|<=C t^(-1/2)Q(t/2,z). Gaussian-center integration and
Q<=1 give ||A||_(a,z)<=C t^(-3/4)sqrt(M),
||Q||_(a,z)<=C t^(-1/4)sqrt(M). Their product is C M/t, so the high
scale integral converges. For t<=1, <zQ,HQ>=0 at each z. Replace A by J.
Cauchy--Schwarz in pi gives J^2<=Q E[V^2 exp(-t(V-z)^2)], hence
||J||_2<=C t^(-1/4)sqrt(M2). The low-scale weighted product is
C sqrt(M M2)t^(-(1+sigma)/2), integrable because sigma<1.

Gaussian-center and scale integration show that P_epsilon is a positive
constant multiple of the two-copy Hilbert pairing with odd kernel

    h_epsilon(v-w)=(v-w)[epsilon^2+(v-w)^2/2]^((sigma-1)/2).

At epsilon=0 this is a positive multiple of sgn(v-w)|v-w|^sigma.
The endpoint estimate therefore permits a zero-regularizer limit, though
its full physical derivative still requires the stated integrability.

## TCH2. A Gaussian collision envelope and its L2 consequence

At each a suppose the velocity generator is increment even, with

    0<=K_a(v,w)<=Lambda |w|^(-1-sigma),
    integral w^2 K_a(v,w)dw<=B2<infinity.          (TCH2.1)

The second condition holds for actual bounded-jump reference laws; arbitrary
measurable source dependence and positive latent-source mixtures are allowed.
Let C_a(t,z)=E_pi_a L_v exp(-t(V-z)^2). For Phi(u)=(1+|u|)^(-1-sigma),

    |L_v exp(-t(v-z)^2)|
       <=C_sigma Lambda t^(sigma/2)Phi(sqrt(t)(v-z)). (TCH2.2)

Proof at t=1: for |v-z|<=2 use the ordinary C2 stable split. For |v-z|>2,
split increments at |v-z|/2. The smaller increments are bounded by the
Gaussian second derivative along points staying far from z and contribute
faster than any power. For the larger increments, integrate the two
receiving Gaussians against K<=C Lambda |v-z|^(-1-sigma); their integrals
are finite. The central Gaussian term is exponentially small. Scaling
proves TCH2.2. Restricting the allowed increments does not worsen this
absolute centered-increment estimate.

The convolution inequality Phi*Phi<=C_sigma Phi follows by splitting the
integration variable according to which of its distances from the two
endpoints is at least half their separation. Consequently

    ||C(t,.)||_(a,z)^2
       <=C Lambda^2 t^(sigma-1/2)
           integral_a E_(pi_a tensor pi_a)Phi(sqrt(t)|V-W|)da. (TCH2.3)

Similarly |partial_z exp(-t(V-z)^2)|<=C sqrt(t)exp(-t(V-z)^2/2) gives

    ||Q_z(t,.)||_(a,z)^2
       <=C t^(1/2) integral_a E exp(-ct|V-W|^2)da. (TCH2.4)

For small feature scales an alternative estimate uses the second moment
in TCH2.1. Minkowski and the exact centered-second-difference bound in L2_z
imply

    ||C(t,.)||_(a,z)<=C B2 t^(3/4)sqrt(M).         (TCH2.5)

Indeed ||g_t''||_(L2_z)=C t^(3/4), and the centered increment has L2 norm
at most w^2||g_t''||_2. This argument does not require bounded jump support
if B2 is finite.

## TCH3. Collision derivative paid by CPL's logarithmic source

Collisions preserve each spatial mass, so the mass labels and posterior
normalization do not change under this part of the derivative. Since
A=Q_z/(2t), skew-adjointness in a and integration by parts in z give exactly

    (P_epsilon)_collision'
      =-integral_0^infinity e^(-epsilon^2t)t^(-1-sigma/2)
                                      <C,H Q_z>_(a,z) dt.      (TCH3.1)

For t<=1, TCH2.5 and the elementary Q_z norm bound give an integrable
majorant C B2 M t^(-sigma/2). For t>=1, TCH2.3--4 and Cauchy--Schwarz give
an upper bound by

    C Lambda e^(-epsilon^2t)t^(-1)
                integral_a E Phi(sqrt(t)|V-W|)da.

Here the Gaussian coherence can be bounded by a constant times Phi.
The elementary critical integral satisfies, for every r>=0,

    integral_1^infinity e^(-epsilon^2t)Phi(sqrt(t)r)dt/t
      <=C_sigma[1+log_+(1/(epsilon+r))].           (TCH3.2)

Split at t=(epsilon+r)^(-2) when epsilon+r<1. Above that point, either
the exponential factor or the polynomial Phi factor gives a uniformly
integrable tail; below it the integral is logarithmic. If epsilon+r>=1,
the whole integral is bounded by the same tail argument.

Thus

    |(P_epsilon)_collision'|
      <=C_sigma(B2+Lambda)M
        +C_sigma Lambda integral_a E
                         log_+(1/(epsilon+|V-W|))da.          (TCH3.3)

This is the same local-posterior logarithmic quantity supplied with a
negative sign by CPL, since da=m dx. It is not an inverse pair power and
uses no grouped N-copy generator. Fixed epsilon justifies differentiation
by the displayed integrable bounds; removal of epsilon requires the
corresponding logarithmic integrability or a combined regularized balance.
Killing and moving mass-label endpoints are not included in this theorem.

## TCH4. Exact constant-mass/mean shape match

Consider smooth compact-velocity posterior fields on the circle at an
instant with spatially constant mass m0 and mean b0. Shift b0 to zero.
Physical transport is pi_tau=-m0 v partial_a pi. For n!=0 let mu_n be the
nth Fourier coefficient of pi in a; it is a finite complex velocity
measure of total mass zero. Define the nonnegative shape energy

    E_shape=sum_(n!=0)|n| integral_R
                    |mu_n_hat(xi)|^2 |xi|^(-2-sigma)d xi.

Its low-frequency integrability follows from zero mass and a first moment;
0<sigma<1 is essential here. Extended energy is allowed.

The unregularized pair primitive P_0 has exact physical transport

    (P_0)_transport'=-c_sigma m0 E_shape,  c_sigma>0. (TCH4.1)

This is HSR2's finite-part/CND identity with distance exponent 1+sigma<2,
or follows directly from the Fourier representation of |v-w|^(1+sigma).
It is nonlinear in the posterior field because the primitive itself is
quadratic, and requires no small posterior oscillation.

Now take CPL's entropy kernel with any fixed beta>2,

    H_e(A)=integral_e^1 z^(beta+sigma-1)(z^2+A^2)^(-beta/2)dz,
    E_e=int_a E_(pi_a tensor pi_a)H_e(V-W)da.

Its exact physical transport at the same constant-mass/mean instant is

    (E_e)_transport'
       =-m0 integral_a double integral (v-w)H_e(v-w)
                                      partial_a pi_a(dv)pi_a(dw) da.

The pure linear part of (v-w)H_e(0) pairs to zero with each zero-mass
Fourier measure. Uniformly in e and xi!=0,

    |partial_xi H_e_hat(xi)|<=C_(beta,sigma)|xi|^(-2-sigma). (TCH4.2)

To verify it, insert the positive Laplace/Gaussian representation of
(z^2+A^2)^(-beta/2), Fourier transform in A, differentiate, and extend the
positive z integral from (e,1) to (0,infinity). The resulting bound is

    C |xi| integral_0^infinity
            u^(-(sigma+5)/2) exp(-xi^2/(4u))du
       =C |xi|^(-2-sigma).

The choice beta>2 makes the ordinary Fourier derivative unproblematic;
the formula also has a distributional version for other beta.
Plancherel and the absolute multiplier bound now yield

    |(E_e)_transport'|<=C_(beta,sigma) m0 E_shape.   (TCH4.3)

Thus the local entropy's shape transport is matched to the favorable
linear two-copy primitive at constant mass and mean. The comparison is
with P_0; a common regularized physical balance and rough-law passage are
separate obligations. TCH3 alone does not justify that passage.

## TCH5. The remaining barriers are explicit

CPL has collision production at most -c lambda D_log+C Lambda M.
TCH3 lets a sufficiently small multiple of P_epsilon preserve that negative
source. TCH4 instead needs a sufficiently large multiple of P_0 to dominate
the local shape transport. Nothing here proves these coefficient ranges
overlap for arbitrary Lambda/lambda. This is a real matching mechanism,
not an arbitrary-contrast closure.

Moreover actual reference laws generally have variable spatial mass and
mean. Their exact transport includes the mass/mean terms identified in
HSR/MMP; TCH4 does not cover them. The lower-density, regularization, killing,
and whole-space interfaces remain open. This note is a positive two-copy
budget useful for a further compensated argument, not a target solution or
a replacement for the existing small-contrast theorem.
