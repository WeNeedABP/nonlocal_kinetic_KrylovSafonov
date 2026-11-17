# The optimal cumulative Cauchy copy profile within the midpoint sector

Date: 2026-11-17 UTC. Author: `/root`.
Identifier: **ACP26**, version 1. Status: auxiliary variational theorem;
independent audit requested. The target remains unresolved.

This answers a narrow optimization question left by CTE26. Once its
triangular posterior estimate is used and the remaining physical square
is eliminated by scalar maximization, can a nonconstant copy intensity
turn the resulting critical clock into an integrable one? It cannot.
The constant midpoint intensity has the least asymptotic cumulative
cost. This statement is about that specified estimate, not a lower
bound on the actual current or on every possible proof method.

## 1. The same actual original law with a variable copy profile

Use CTE26's one-dimensional, order-one original kinetic law, with
increment-even `lambda <= q <= Lambda`,

    nu(dw)=dw/(pi w^2),
    a0=(lambda+Lambda)/2, R=Lambda-lambda,
    rho=R/(lambda+Lambda).

The label F is bounded, nonnegative and measurable at birth, or the
same row is explicitly assumed in its enlarged filtration. It does
not change as the copy profile is varied. The observation is ONLY

    O=X_t+tau V_t+W_tau,
    m=E K, n=E(FK), u=n/m,
    G=E F^2-int m u^2.

Let `a:(0,tau_0] -> (0,infinity)` be locally absolutely continuous,
with `a(tau)->0` as tau decreases to zero. At age tau, the independent
copy W_tau has the Cauchy density p_(a(tau)). For a genuine increasing
ballistic copy one may take

    a(tau)=int_0^tau r theta(r) dr,
    W_tau=int_0^tau r dS_r,

where S has independent symmetric Cauchy increments of deterministic
intensity theta(r)>=0. Thus `theta(tau)=a'(tau)/tau` almost everywhere.
The theorem below also permits a'<0 where the parameter family is not
an increasing copy process; the output kernel at each age is still a
positive Cauchy observation. No physical row is altered in either case.

Fix a reserved fraction `0<=chi<1` of the midpoint dissipation, and put

    A=(1-chi)a0 >0.

Assume

    a'(tau)/tau < A                                      (ACP1)

almost everywhere. For all formulas involving a finite cumulative
clock, assume the displayed positive denominator is nonzero almost
everywhere; if its reciprocal is not integrable, the lower bound below
holds in the extended sense and that profile cannot provide a finite
clock.

## 2. The pointwise sector and its scalar optimized clock

Write `D=int m(y)|u(y+tau w)-u(y)|^2 dy nu(dw)`.
The exact Cauchy triangular estimate proved in CTE26 gives

    J <= [tau/(2a(tau))] G.                              (ACP2)

The physical pair current is at most `-a0 D+R sqrt(D J)`.
The reverse copy contributes `+[a'(tau)/tau]D`: indeed
`-partial_a int m u^2` is the Cauchy output square, and changing
variables h=tau w multiplies that output square by tau. Hence, on
the reverse physical characteristic t=T-tau,

    G'_(physical+copy)
       <= -chi a0 D
          -[A-a'(tau)/tau]D
          +R sqrt(tau G D/(2a(tau))).                    (ACP3)

Maximizing the last two terms over the NONNEGATIVE scalar D gives

    G'_(physical+copy) <= -chi a0 D + c_a(tau) G,

    c_a(tau)=R^2 tau /
              {8 a(tau)[A-a'(tau)/tau]}.                (ACP4)

This is the smallest coefficient obtained from ACP3 by discarding all
further information about D. It need not be the smallest coefficient
valid for the actual stochastic law. The negative correction in CTE8,
relations between D and G, source chronology, and other live-field
identities can all contain information absent from ACP3.

## 3. Exact cumulative comparison with the constant midpoint

For any `0<tau_-<tau_+<=tau_0`, define

    z=log tau,
    b(z)=2a(tau)/(A tau^2),
    r_chi=R/(2A)=rho/(1-chi).

First `0<b(z)<=1`. Integrating ACP1 on `[epsilon,tau]` and using
`a(epsilon)->0` yields `a(tau)<=A tau^2/2`. Positivity of a supplies
the strict lower bound. No limit of b itself at zero is required.

Differentiating in z gives

    a'(tau)/tau=A[b+b_z/2],
    h(z)=b(1-b-b_z/2)>0,
    c_a(tau) d tau = r_chi^2 dz/h(z).                   (ACP5)

For every h>0, the tangent-line inequality for the reciprocal is

    1/h >= 8-16h.

Substitute ACP5 and complete the square:

    1/h >= 4+16(b-1/2)^2+4(b^2)_z.                     (ACP6)

Integration therefore proves the quantitative bound

    int_(tau_-)^(tau_+) c_a(tau) d tau
      >= 4 r_chi^2 log(tau_+/tau_-)
         +16 r_chi^2 int_(log tau_-)^(log tau_+) (b-1/2)^2 dz
         +4 r_chi^2 [b(log tau_+)^2-b(log tau_-)^2].     (ACP7)

In particular, since 0<b<=1,

    int_(tau_-)^(tau_+) c_a(tau) d tau
      >= 4 r_chi^2 log(tau_+/tau_-)-4 r_chi^2.           (ACP8)

The constant profile

    theta=A/2, a(tau)=A tau^2/4, b=1/2

has exact clock `4 r_chi^2/tau`. It attains equality in ACP7 on
every interval. Thus it minimizes the asymptotic cumulative coefficient
per logarithmic age among all admissible profiles. A nonconstant
profile may improve a finite interval by its bounded endpoint term;
the displayed nonnegative square quantifies its additional bulk cost.

The argument is legitimate for locally absolutely continuous a. The
function b is locally absolutely continuous; if the integral of 1/h
is finite on a compact z interval, all other displayed terms are
integrable there. If it is infinite, the asserted lower bound holds
automatically. The derivative of b^2 has its exact endpoint integral.

## 4. Reciprocal amplification and what this does not exclude

When R>0, fix tau_+ and define the amplification from fine age to that
coarse age by

    M(tau_-)=exp(int_(tau_-)^(tau_+) c_a(tau) d tau).

ACP8 implies

    M(tau_-) >= exp(-4 r_chi^2)
                         (tau_+/tau_-)^(4 r_chi^2).

Equivalently, in `Z=log(tau_+/tau_-)`,

    int_0^infinity M(tau_+ exp(-Z))^(-1) dZ < infinity. (ACP9)

Thus varying the copy intensity does not supply GAC's required
divergent reciprocal amplification integral through this discarded-
square sector. When R=0 the clock vanishes and this obstruction is
absent, consistently with the constant-coefficient case.

For any `1<gamma<=2`, CTE's positive Stieltjes transfer applies with
the same age profile, source population, and constants. Reweighting
by F+s changes neither a nor q; integrating the quadratic estimate
gives the same c_a multiplying G_gamma and the corresponding directed
retained dissipation. The variational calculation therefore applies
to those all-power estimates as well. Normalizing the Shannon limit
does not alter c_a.

The literal source and any receiving exit remain EXACTLY those of
ISC/CTE. Nothing in this scalar age optimization assigns them a sign.
For a natural ground row, CTE's bounded-even hypothesis fails, and
ACP is not transferred to it without a separate argument. The result
does not exclude a proof that uses the retained D, the exact negative
midpoint correction, the live harmonic jump increments, a different
observation, or same-field source/transport chronology.

## 5. Provenance and next action

- CTE26 v1, `root_exact_cauchy_triangular_energy_and_midpoint_sector.md`,
  blob `768bc5c678e68fee34aa5e6cd88f17f89bc75e0e`: exact triangular
  energy, midpoint sector, all-power transfer and source/sink convention.
- CTE independent audit,
  `../audits/native_audit_exact_cauchy_triangular_energy_and_sector.md`,
  blob `a01b7cd85723576eefa41a7ed1c890e0f9746cae`.
- ISC26 v2, blob `ab9184e622f2b62cfdedd174beec4cf1219866db`:
  common-law filtration and positive-age weak-chain justification.
- GAC,
  `../../2026-11-10-transport/notes/integrated_fine_budget_and_general_amplification_criterion.md`,
  blob `369338011ea2f0a62edd4920776cbb9245f73264`, is the inherited
  requirement for a divergent reciprocal amplification integral. ACP
  only evaluates that requirement for the specified clock; it is not
  a replacement criterion.

The next useful refinement must retain additional structure discarded
in ACP3--4, rather than merely choose a nonconstant Cauchy copy age.
