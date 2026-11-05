# A precise translation premise closing the common-velocity reset comparison

Date: 2026-10-26. Author: `/root/signed_transport`.
Status: elementary conditional bridge; the required record regularity is
not proved. This is not a solution of the target.

## RTB1. Two actual records with a common clock and velocity

Let Pi_l be a finite positive measure of mass at most one on
(s,x_0,x_1,u), supported where |x_0-x_1|<=l. Denote its two marginals
on (s,x,u) by mu_0,l and mu_1,l. Thus both have exactly the same clock
and receiving-velocity marginal, as in the successful actual reset
record in SRE6. No density of Pi_l is assumed.

Suppose the two families have a uniform modulus of translation in x:

    ||tau_h mu_i,l-mu_i,l||_TV<=omega(|h|), i=0,1,
    omega(r)->0 as r->0,                           (RTB1.1)

where the norm is total variation of the full (s,x,u) measure. One can
replace omega by its nondecreasing envelope. This hypothesis retains s;
a bound only after integrating out the clock is not RTB1.1.

## RTB2. Convolution turns the coupling into total variation

Let rho_epsilon(x)=epsilon^(-1)rho(x/epsilon), with rho a smooth compactly
supported probability density in [-1,1]. Convolve only in x. Tonelli
and RTB1.1 give

    ||mu_i,l-rho_epsilon*_x mu_i,l||_TV<=omega(epsilon).

The common (s,u) coupling and the L1 translation bound of rho give

    ||rho_epsilon*_x mu_0,l-rho_epsilon*_x mu_1,l||_TV
      <=integral Pi_l int_x
           |rho_epsilon(x-x_0)-rho_epsilon(x-x_1)|dx
      <=||rho'||_L1 l/epsilon.

This argument does not differentiate in s or u. Consequently

    ||mu_0,l-mu_1,l||_TV
                    <=2omega(epsilon)+C l/epsilon. (RTB2.1)

For example epsilon=sqrt(l) makes the right side tend to zero. If
omega(r)<=C r^a with a>0, choose epsilon=l^(1/(1+a)) to obtain

    ||mu_0,l-mu_1,l||_TV<=C l^(a/(1+a)).             (RTB2.2)

A sufficient hypothesis is a uniform finite full-measure derivative
||D_x mu_i,l||_TV<=C; its translation modulus is C|h| and yields C sqrt(l).
For a clock/velocity disintegration with spatial densities, a bound on
the integral of their spatial BV norms is another equivalent sufficient
form. A family of scalar BV estimates for individual clock tests does
not automatically provide this full-measure derivative bound.

## RTB3. Exact use with SRE6 and the unresolved premise

SRE6 supplies the actual successful Pi_l, a common clock and receiving
velocity, |x_0-x_1|<=l, and, under its positive success hypothesis,

    integral [f(s,x_1,u)-f(s,x_0,u)]dPi_l
                       >=c_success-b0-delta-C sqrt(delta/l).

For any bounded measurable 0<=f<=1 the absolute value of the left side
is at most ||mu_1,l-mu_0,l||_TV. Therefore RTB1.1 for these SAME actual
reset marginals, uniformly in the solution/comparison family, would
contradict this lower bound along the subpolynomial widths of SRE6.

This criterion asks for regularity of the observation measures, not a
previously unproved modulus of the solutions. Uniform integrability of
the measures alone is insufficient to imply RTB1.1: uniformly bounded
alternating fine-scale densities can have order-one translation distance
at a shift tending to zero. Existing phase-only BV or clock-integrated
bounds also do not automatically retain the joint clock needed here.

The next concrete obligation is thus a uniform spatial translation bound
for the joint common-clock reset records, or a different estimate that
directly bounds their signed action on the actual solution. Neither is
established by this conditional convolution lemma.
