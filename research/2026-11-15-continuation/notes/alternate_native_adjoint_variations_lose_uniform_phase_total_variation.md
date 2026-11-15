# Native adjoint Taylor coefficients do not have a uniform phase-TV budget

Date: 2026-11-15 UTC. Author: `/root/independent_route`.
Abbreviation: **DTV**, version 1.
Status: exact native first-variation obstruction to one proposed DBI
iteration norm; independent audit requested.
This is not an obstruction to spatial occupation regularity and is not
a counterexample to the target. It occurs inside the already closed
position-independent coefficient class.

## 1. The precise failed iteration interface

DBI v1,
`alternate_dense_multifocal_first_interaction_spatial_occupation.md`,
blob `86a4a52b2e9c1593a8ba66c8ffcd3922d463cb38`, proves a uniform
positive-age L2_t H_x^s, s<1/2, bound for the first adjoint interaction,
starting from a finite phase measure of total variation M. One possible
all-order attempt would repeatedly use that same estimate and pay each
intermediate adjoint Taylor coefficient by its phase total variation.

The following explicit native family rules out a uniform intermediate
TV premise. Even the first coefficient has TV at least c sqrt(J), where
J is the number of disjoint mark bands, while the original row has one
fixed ellipticity tuple and the initial law has mass one.

## 2. One actual full stable row

Work in d=1 on T_x=R/(2pi Z) and unwrapped V in R, with the literal
transport X'=V. Normalize the complete symmetric stable measure by

    int [1-cos(eta w)]nu_sigma(dw)=|eta|^sigma,
    0<sigma<2.

Fix a_0>0 and |epsilon|<a_0. For j=1,...,J set

    k_j=5^j,
    B_j={w:1/k_j<|w|<2/k_j},
    q_epsilon(v,w)=a_0+epsilon sum_(j=1)^J
                                 1_(B_j)(w)cos(k_j v).       (DTV1)

The B_j are even and pairwise disjoint. Thus every row has bounds
a_0-|epsilon| and a_0+|epsilon|, independent of J. All marks outside
their finite union retain the complete stable baseline a_0. For each
fixed finite J the marked union has finite intensity, and ordinary
stable noise plus finite interlacing realizes ONE actual Markov law.
There are no stopped paths, deleted tails, or separate tagged rows.

Take an initial velocity whose projection modulo 2pi is uniform. A
uniform lift on [-pi,pi) suffices. A smooth compactly supported lift is
also possible: take a nonnegative smooth bump phi with positive periodic
sum and set

    r(v)=phi(v)/[2pi sum_(l in Z)phi(v+2pi l)].

Its periodic sum is 1/(2pi), so it has mass one and the required uniform
projection. The initial position may be arbitrary and independent; in
particular it may be uniform on T_x. The velocity process modulo 2pi
is autonomous because DTV1 is periodic and independent of position.

The signed derivative of the actual phase law at epsilon=0 exists in
TV for every fixed J by the bounded finite-rate perturbation formula.
Denote it by mu_t^(1). Projection modulo velocity period is a bounded
linear map on signed measures, so it commutes with this derivative.

## 3. Exact first derivative of the wrapped velocity marginal

Write

    A_j(eta)=int_(B_j)[1-cos(eta w)]nu_sigma(dw).

Stable scaling gives one strictly positive constant

    b_sigma=int_(1<|z|<2)[1-cos z]nu_sigma(dz)>0,
    A_j(k_j)=b_sigma k_j^sigma.                  (DTV2)

At epsilon=0 the wrapped velocity marginal stays uniform. For integer
l, its first-variation characteristic function therefore solves

    partial_t r_1(t,l)=-a_0 |l|^sigma r_1(t,l)
       -(1/2)sum_j A_j(l)[1_(l+k_j=0)+1_(l-k_j=0)],
    r_1(0,l)=0.                                  (DTV3)

This is the actual-law OUTPUT-symbol orientation, as in DBI. Hence
only l=plus-or-minus k_j are nonzero, and

    r_1(t,plus-or-minus k_j)
      =-[b_sigma/(2a_0)](1-exp[-a_0 t k_j^sigma]). (DTV4)

Fourier inversion gives the exact density of the projected signed
velocity variation:

    rho_1(t,v)=-[b_sigma/(2pi a_0)]
                sum_(j=1)^J c_j(t)cos(k_j v),
    c_j(t)=1-exp[-a_0 t k_j^sigma].               (DTV5)

This calculation uses the full unwrapped stable generator before its
legitimate periodic projection. It is not a finite jump quadrature or
a periodic replacement of the physical transport.

## 4. A self-contained sqrt(J) lower bound

Let expectation below mean normalized Lebesgue measure on [0,2pi], and
put S=sum_j c_j cos(k_j v). The frequencies 5^j have no nontrivial signed
four-term relation: after grouping equal largest frequencies, a nonzero
largest coefficient cannot be canceled by the at most three remaining
lower-frequency terms. Thus the usual pairings give

    E S^2=(1/2)sum_j c_j^2,
    E S^4=(3/8)sum_j c_j^4
                   +(3/2)sum_(i<j)c_i^2 c_j^2
             <=(3/4)(sum_j c_j^2)^2.              (DTV6)

The interpolation inequality
||S||_2<=||S||_1^(1/3)||S||_4^(2/3) now implies

    E|S| >= [sum_j c_j^2]^(1/2)/sqrt(6).          (DTV7)

For any fixed h>0 and t in [h,2h],

    c_j(t)>=c_h:=1-exp[-a_0 h 5^sigma]>0.

Consequently the full phase variation satisfies

    ||mu_t^(1)||_TV
      >=||rho_1(t,v)dv||_TV
      >=[b_sigma c_h/(a_0 sqrt(6))]sqrt(J),        (DTV8)

uniformly on that entire positive-age strip. Cauchy--Schwarz also bounds
the wrapped norm above by C sqrt(J), so this loss has the stated scale.

The original positive laws still have mass and TV exactly one. The
growing object is their derivative with respect to the row amplitude,
not the positive law itself. There is no contradiction with positivity
or with the ordinary parabolic/position-independent Holder theorem.

## 5. What this does and does not establish

DTV8 prevents uniform iteration of DBI through the crude norm

    sup_(h<=t<=2h) ||intermediate phase Taylor coefficient||_TV.

The obstruction is already produced by the genuine native first
coefficient of one row, not by an arbitrarily prescribed source path.
Thus replacing the intermediate coefficient by an arbitrary bounded-TV
input would lose precisely a property that is not available uniformly.

This does NOT prove that higher-order spatial occupation coefficients
are large. Indeed, if the initial X is uniform and independent of V,
the actual X marginal remains uniform: condition on the entire velocity
path and translate the independent uniform X_0. Every spatial Taylor
coefficient then vanishes, while DTV8 still holds in phase. This makes
the limitation of the TV norm especially explicit.

The next all-order DBI action must retain the velocity-frequency and
time structure that distinguishes those harmless velocity carriers
from genuine spatial output. A weighted interaction-word estimate,
rather than a phase-TV recursion, remains the concrete open obligation.
No nonuniformity of the target's solution estimate follows from DTV.
