# The full quadrant functional: an exact bounded-jump collision reduction

Date: 2026-10-25. Author: `/root/signed_transport`, building on the zero-mode
correction identified by `/root`.
Status: proved smooth-scope identity with a moment-paid remainder; the
original-posterior negative-potential estimate is open.
Scope: d=1, 0<sigma<1, a periodic mass label of length M, scalar source
rates, and bounded jumps. This does not cover all radius-dependent kernels.

## FQB1. Retain the spatial zero mode

Let pi_a(v) be a smooth probability density, compactly supported in velocity
and smooth in a. Write M2=integral_a integral_v v^2 pi_a(v)dv da. Put

    C_e=2 Gamma(1+sigma)sin(pi sigma/2),
    C_o=2 Gamma(1+sigma)cos(pi sigma/2),
    h(v)=sign(v)|v|^sigma.

Use Fourier transform exp(-i xi v), Hilbert multiplier -i sign(n), and

    T pi=-(|.|^sigma*pi)/C_e+H_a(h*pi)/C_o,
    E_full=integral_a integral_v pi_a(v)(T pi)(a,v)dv da. (FQB1.1)

Both terms are well-defined by ordinary convolution and integration. The
operator T is formally symmetric: the odd velocity convolution and the
spatial Hilbert transform are both skew-adjoint and commute. Thus
E_full'=2<pi',T pi>. The first term is a negative local pair-distance
energy. The second is the two-copy Hilbert primitive in TCH, with fixed
normalization. Its endpoint and that of the first term are bounded by
C_sigma(M+sqrt(M M2)), by TCH's Gaussian representation.

For n!=0 the Fourier symbol is exactly

    [1-sign(n)sign(xi)]|xi|^(-1-sigma).

Its n=0 part must be read as the physical pair-power energy in FQB1.1;
the divergent constant in a naive Fourier integral is not part of the
definition. At spatially constant mass and mean, the n=0 transport
derivative vanishes. Hence FQB1.1 has precisely QEC2's favorable transport
derivative, including its stated smoothness and boundary qualifications.

## FQB2. Bounded-jump scalar generator

Fix kappa>0, and define

    L_1 phi(v)=kappa integral_(|w|<=1)
                   [phi(v+w)-phi(v)]|w|^(-1-sigma)dw.

Let L_infinity have the same kernel on all increments, and let

    c_sigma=2pi kappa/C_e.

Then L_infinity has Fourier multiplier -c_sigma|xi|^sigma. The equality
of constants follows by evaluating the standard cosine integral, or by
the Fourier transform of |v|^sigma used in QEC1. Assume the backward
generator is a(a,v)L_1 with lambda<=a<=Lambda. Its forward tangent is

    pi_collision'=L_1(a pi).

Self-adjointness of L_1 and symmetry of T give the exact identity

    (E_full)_collision'=2 integral a pi L_1(T pi).       (FQB2.1)

All terms below are absolutely integrable after centered differences;
one can first use smooth bounded rates and then pass to measurable rates
by the explicit integral estimates.

## FQB3. The even critical logarithm and its bounded-jump remainder

For x!=0 define

    I_sigma(x)=integral_0^1
       [|x+w|^sigma+|x-w|^sigma-2|x|^sigma]w^(-1-sigma)dw.

Then

    L_1[-|x|^sigma/C_e]=-c_sigma I_sigma(x)/(2pi).

There is a function r_e with

    I_sigma(x)/(2pi)=-log|x|/pi+r_e(x),
    |r_e(x)|<=C_sigma[1+log_+|x|].                (FQB3.1)

To verify the only delicate point, for 0<x<1/2 substitute w=xu. The
integrand becomes [(1+u)^sigma+|1-u|^sigma-2]u^(-1-sigma), which equals
2/u plus an integrable remainder for u>=2. The part u<=2 is integrable
(the centered difference is O(u^2) at zero). Hence
I_sigma(x)=2log(1/x)+O_sigma(1). For x>=1/2 the centered integral is
uniformly bounded; for x large its size is O_sigma(x^(sigma-2)). This
proves FQB3.1, also for negative x by evenness.

Let L_a(v)=-integral log|v-w|pi_a(w)dw. The even contribution therefore is

    L_1[-|.|^sigma*pi_a/C_e]
                       =-c_sigma L_a/pi-c_sigma(r_e*pi_a).

Its remainder charge satisfies

    |integral a pi (r_e*pi)|<=C_sigma Lambda(M+M2),     (FQB3.2)

using log_+|v-w|<=C(1+v^2+w^2).

## FQB4. The odd critical sign kernel and its tail remainder

The full centered stable integral of the odd critical power h converges:
at large w its two shifted odd terms cancel to first order. In Fourier
variables, or by homogeneity and evaluation of its coefficient,

    L_infinity h(x)=-(c_sigma C_o/2)sign(x).       (FQB4.1)

The Fourier verification multiplies
hat h=-i C_o sign(xi)|xi|^(-1-sigma) by
-c_sigma|xi|^sigma and uses the transform of sign(x). No additive
constant occurs because the result is odd. Let

    B=L_1-L_infinity,
    b(xi)=kappa integral_(|w|>1)(1-cos(xi w))|w|^(-1-sigma)dw.

Thus B has multiplier b>=0 and

    b(xi)<=C_sigma kappa min(|xi|^sigma,1).       (FQB4.2)

Writing F_a(v)=integral_(-infinity)^v pi_a(w)dw and using H_a1=0,

    H_a[(L_1 h)*pi]/C_o
                  =-c_sigma H_aF_a+H_a[(B h)*pi]/C_o.  (FQB4.3)

The last term is not estimated pointwise. Its source-weighted charge is
bounded using Parseval in a and v. Put A(a,xi)=Fourier_v(a pi) and
Pi(a,xi)=Fourier_v(pi); let Pi_perp remove the spatial zero mode. Then

    ||A(.,xi)||_(L2_a)<=Lambda sqrt(M),
    ||Pi_perp(.,xi)||_(L2_a)
           <=min(sqrt(M), |xi|sqrt(M2)).         (FQB4.4)

The second bound follows because the spatial projection is a contraction
and Pi(a,0)=1, while |exp(-i xi v)-1|<=|xi v|. The Fourier modulus of
(B h)/C_o is b(xi)|xi|^(-1-sigma). Equations FQB4.2–4 give

    |integral a pi H_a[(B h)*pi]/C_o|
             <=C_sigma kappa Lambda[M+sqrt(M M2)].    (FQB4.5)

Near xi=0, b|xi|^(-1-sigma)<=C/|xi| and Pi_perp supplies |xi|;
at infinity the integrable factor |xi|^(-1-sigma) suffices. This is why
the large-jump odd remainder is moment-paid despite the Hilbert transform.

## FQB5. The exact remaining scalar collision question

Combine FQB2–4. With

    U_full(a,v)=L_a(v)/pi+H_aF_a(v),

one obtains

    (E_full)_collision'
       =-2c_sigma integral a(a,v)pi_a(v)U_full(a,v) da dv+R,
    |R|<=C_(sigma,kappa) Lambda(M+M2).            (FQB5.1)

Thus a moment-paid bound for integral pi_a(U_full)_- would close the
adverse part of this scalar-rate collision calculation at arbitrary
ellipticity contrast. The full local log potential retains precisely the
zero mode whose deletion caused QZM's counterexample.

No such original-posterior negative-part bound is proved here. The
Markov–Krein companion note proves a bound with a transformed weight;
those measures cannot be interchanged. Radius-dependent coefficients,
variable mass/mean transport, regularization limits, and killing remain
separate interfaces before any conclusion for the exact target.
