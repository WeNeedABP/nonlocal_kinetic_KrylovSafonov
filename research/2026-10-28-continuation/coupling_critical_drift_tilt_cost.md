# Critical and subcritical costs for bounded relative jump tilts

Date: 2026-10-28. Author: /root/lph_audit.
Status: complete auxiliary estimate; independent audit requested.
This complements `coupling_predictable_drift_tilt_cost.md` (DTC).
It concerns only |f|<=1/2 relative tilts supported in |w|<=1, with
drift change b=integral w f(w)K(w)dw and budget E=integral f^2 K.
It is neither a regularity theorem nor a universal coupling obstruction.

## DCE1. At sigma=1 the large-drift cost is exponential

Let K be increment-even and between lambda |w|^-d-1 and
Lambda |w|^-d-1. Uniformly over such K, the minimum possible squared
tilt budget for sufficiently large |b| obeys

    c exp(c'|b|) <= inf E <= C exp(C'|b|),

where positive constants depend only on d,lambda,Lambda. The exponential
rate constants are not claimed sharp.

For the lower bound, any admissible finite-budget tilt satisfies, for
0<r<=1,

    |b|<=C E^(1/2)r^(1/2)+C log(1/r).

The inner-ball term is Cauchy--Schwarz against the finite second
moment. The outer-annulus term uses |f|<=1/2 and the radial integral
integral_r^1 u^-1 du. For E>=1 take r=1/E, obtaining

    |b|<=C(1+log E).

For E<1 the whole-unit-ball Cauchy--Schwarz estimate bounds |b| by a
structural constant. Thus sufficiently large |b| forces the stated
exponential lower bound. The drift integral is absolutely convergent
whenever E is finite.

For an exact construction, set

    M_r=integral_(r<|w|<=1) (w tensor w)/|w| K(w)dw.

Its eigenvalues are bounded above and below by structural positive
constants times log(1/r). Choose ell=1+A|b| with a sufficiently large
structural A, r=exp(-ell), eta=M_r^-1 b, and

    f(w)=(eta.w)/|w| 1_(r<|w|<=1).

Then |eta|<=C|b|/ell<=1/2, so |f|<=1/2, and

    integral w f(w)K(w)dw=M_r eta=b

exactly, including arbitrary vector directions and anisotropic rough
even rows. Its budget satisfies

    E<=C |eta|^2 integral_r^1 u^-2 du
      <=C |b|^2 ell^-2 exp(ell)
      <=C exp(A|b|).

When b=0 use f=0. The annulus has finite jump intensity for each
fixed b, and the construction is predictable for predictable b,K.
It supplies the upper bound. The same positive-sign change of actual
unit-truncation drift and the same finite-budget likelihood payment
as in DTC apply. Entropy and Hellinger integrands remain comparable
to f^2.

## DCE2. At sigma<1 this class has a finite drift ceiling

For 0<sigma<1, every admissible tilt satisfies directly

    |b|<=integral_(|w|<=1)|w| |f(w)|K(w)dw
        <=C_d Lambda/[2(1-sigma)].

Thus arbitrarily large predictable drifts cannot be created by this
bounded relative small-jump control class, regardless of its squared
budget. This is an upper ceiling, not an exact characterization of
the attainable vector set for each anisotropic row.

Small drifts are attainable with finite quadratic cost. On a fixed
annulus, for example 1/2<|w|<=1, its covariance is uniformly positive
definite. Taking f(w)=eta.w on that annulus with eta chosen by its
inverse covariance realizes every sufficiently small b, has
|f|<=1/2, and costs at most C|b|^2. The matching local lower bound
follows from whole-unit-ball Cauchy--Schwarz. Constants may depend
on sigma and the stable bounds.

## DCE3. Exact interpretation

DTC proves polynomial large-drift cost at 1<sigma<2. This note gives
an exponential large-drift cost at sigma=1 and a finite drift ceiling
at sigma<1, all within exactly the same bounded unit-increment tilt
class. It does not permit moving or synchronizing arbitrary rough
coefficient rows, changing law by an unsupported spatial translation,
or bypassing the common-continuation requirement of the Fourier proof.

In particular DTC's terminal magnitude (T-t)^(1/sigma-1) stays bounded
at sigma=1 and tends to zero at sigma<1. Its supercritical logarithmic
cost divergence is not claimed at these orders. Any obstruction for
a different terminal strategy would require a separate argument.
The unrestricted kinetic target remains unresolved.
