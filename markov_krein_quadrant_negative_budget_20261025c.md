# A Markov–Krein weighted negative-potential budget

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: exact positive helper in a transformed posterior measure. It does
not prove the original-posterior estimate required by QEC3.

## MKQ1. Conventions and the physical potential

Let a range over a periodic circle of length M. The Hilbert transform H
has multiplier -i sign(n), and kills the constant mode. Let pi_a(v) be a
smooth probability density, with compact velocity support and smooth
dependence on a. Define

    F_a(v)=integral_(-infinity)^v pi_a(w)dw,
    L_a(v)=-integral log|v-w| pi_a(w)dw,
    pibar=M^(-1)integral_a pi_a da,
    Fbar=M^(-1)integral_a F_a da,
    Lbar=M^(-1)integral_a L_a da.

The quadrant potential in QEC3, with the standard real-line velocity
Fourier convention, is

    U(a,v)=(L_a(v)-Lbar(v))/pi+H_a F_a(v).       (MKQ1.1)

The symbol pi without an a-subscript in numerical constants denotes the
circle constant. In particular this note fixes the normalization omitted
in QEC's informal physical-space explanation. The desired collision
budget would have weight pi_a(v), not the measure introduced below.

## MKQ2. The exact strip identity

For fixed v, the complex function

    Z(a,v)=exp(-pi H_a F_a(v)+i pi F_a(v))

has only nonnegative spatial Fourier modes. Indeed -HF+iF has only
strictly positive modes in addition to the constant i Fbar. The constant
coefficient of its exponential is therefore exp(i pi Fbar). Taking
imaginary parts gives

    integral_a exp(-pi HF)sin(pi F) da
                              =M sin(pi Fbar).          (MKQ2.1)

Smoothness justifies Fourier multiplication and integration directly.
The identity remains valid where F takes the values 0 and 1; both sides
then have their continuous interpretations. No estimate for an absolute
Hilbert transform is used.

## MKQ3. Markov–Krein density and a universal weighted bound

The probability measure nu_a whose Stieltjes transform is

    integral (z-v)^(-1)nu_a(dv)
             =exp(-integral log(z-w)pi_a(w)dw), Im z>0,

is the order-one Markov–Krein transform of pi_a. For the smooth densities
considered here it has density

    nu_a(v)=pi^(-1)exp(L_a(v))sin(pi F_a(v)).     (MKQ3.1)

In particular nu_a is nonnegative and integrates to one. The same
construction applied to pibar gives a probability density

    nu_global(v)=pi^(-1)exp(Lbar(v))sin(pi Fbar(v)).

The transform identity and boundary-density formula are standard
Markov–Krein facts. A primary source is Jacques Faraut and Faiza Fourati,
*Markov–Krein transform*, Colloquium Mathematicum 144 (2016), 137–156,
DOI 10.4064/cm6235-10-2015, Theorems 3.2 and 4.3:
https://www.impan.pl/shop/publication/transaction/download/product/91463
The source supports these transform identities, not the inequality below
or the unproved original-posterior statement in QEC3.

Put A=exp(-pi HF)sin(pi F). On 0<F<1, equations MKQ1.1 and MKQ3.1 give

    exp(-pi U)=exp(Lbar)A/(pi nu_a).             (MKQ3.2)

For any x,y>=0, with the usual zero conventions,

    x[log(y/x)]_+<=y/e.

Apply this to x=nu_a and y=exp(Lbar)A/pi. By MKQ2.1,

    integral_a nu_a(v) U_-(a,v) da
      <= exp(Lbar)/(pi^2 e) integral_a A da
       = M nu_global(v)/(pi e).

Integrating in velocity proves the explicit universal estimate

    integral_a integral_v nu_a(v) U_-(a,v)dv da
                                      <= M/(pi e).     (MKQ3.3)

At velocities with F equal to an endpoint, interpret the inequality by
continuous approximation, or first restrict to 0<F<1 and pass by Fatou.
This is a genuine negative-part bound at the sharp strip normalization,
with no posterior-density or spatial-frequency constant.

## MKQ4. Why this does not close QEC3

The scalar source-rate collision tangent in QEC3 is a(a,v)pi_a(v), so its
unpaid term is integral pi_a U_-. Estimate MKQ3.3 instead weights the
Markov–Krein density nu_a. The two measures are not interchangeable.

For example, for an original two-atom posterior, its Markov–Krein image
is a beta-type continuous law in the interval joining the two atoms;
the original posterior remains concentrated at the endpoints. Smooth
approximations retain the absence of a universal pointwise comparison.
The cited paper's Section 2 gives this two-atom example explicitly.

The original density pi_a=partial_v F_a is the velocity derivative of
the common phase pi F_a of the spatial strip exponential and the local
Markov–Krein boundary transform. Thus the missing original-measure result
is a phase-derivative-weighted bound for a negative logarithmic modulus
ratio. An entropy inequality weighted by nu_a alone cannot establish it.

## Next concrete action

Determine whether the phase derivative can be transferred through MKQ3.2,
or construct a smooth hierarchical posterior field for which
integral pi_a U_- diverges. Even a positive answer concerns only QEC3's
scalar source-rate subclass; radius-dependent collision symbols and
variable mass/mean transport remain separate obligations.

## MKQ5. The full-potential variant after retaining the zero mode

The relative original-posterior premise above is now disproved in
quadrant_zero_mode_correction_20261025c.md. The positive route retains the
spatial zero mode and uses U_full=L_a/pi+H_aF_a, as derived in
full_quadrant_bounded_jump_identity_20261025c.md. The transformed-measure
bound has an equally direct full-potential version:

    exp(-pi U_full)=A/(pi nu_a),
    integral_a nu_a(U_full)_- da
                         <=M sin(pi Fbar)/(pi^2 e).

For any real reference c,

    integral_v sin(pi Fbar(v))dv
      <=pi [integral_(-infinity)^c Fbar(v)dv
                        +integral_c^infinity(1-Fbar(v))dv]
       =pi E_pibar|V-c|.

Consequently

    integral_a integral_v nu_a(U_full)_- dv da
                      <=M E_pibar|V-c|/(pi e).          (MKQ5.1)

This continues to use nu_a rather than the required original pi_a.
