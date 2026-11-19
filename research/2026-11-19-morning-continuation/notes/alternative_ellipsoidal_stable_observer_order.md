# Exact convolution order for a full-angular stable phase observer

Date: 2026-11-19 UTC. Author: `/root/alternative`.
Identifier: **ESA32**, version 1.
Status: written auxiliary theorem, independent audit requested.
This changes the observation noise, not the physical kinetic law.

## 1. The changed observer and its exact Levy density

Fix d>=1 and 0<sigma<2, and set n=2d. Let P_(a,h), for a,h>0,
be the symmetric n-dimensional stable probability with Fourier transform

    P_(a,h) hat(xi,eta)
      =exp[-a h (h^2 |xi|^2+|eta|^2)^(sigma/2)].       (ESA1)

The harmless isotropic normalization is chosen so that the exponent of
the standard stable law is |zeta|^sigma. This is the pushforward of a
standard isotropic law by `(a h)^(1/sigma) diag(h I_d,I_d)`.
It is NOT the integrated-velocity kinetic stable observer in HCO31.

Writing z=(x,v), its full ambient Levy density is

    k_(a,h)(x,v)
      =c_(n,sigma) a h^(1-d)
               (h^(-2)|x|^2+|v|^2)^(-(n+sigma)/2).    (ESA2)

Indeed the change of variables from the isotropic Levy density
`c |z|^(-n-sigma)` contributes determinant `(a h)^(n/sigma) h^d`
in the denominator and the inverse norm contributes
`(a h)^((n+sigma)/sigma)`. Their quotient is `a h^(1-d)`.
The density is positive in every ambient direction and satisfies the
complete small- and large-mark Levy integrability condition.

## 2. Necessary and sufficient independent convolution comparisons

For 0<h<=H, let L=H/h. Then

    P_(a,h)=P_(b,H)*R for some probability R
      iff a/b>=L^(d+sigma+1),                          (ESA3)

whereas

    P_(b,H)=P_(a,h)*R for some probability R
      iff b/a>=L^(d-1).                               (ESA4)

The remainder is allowed to be any probability; infinite divisibility
is not an additional premise.

Proof. Put p=(n+sigma)/2. The Levy-density ratio is

    k_(a,h)/k_(b,H)
      =(a/b)L^(d-1)
         [(H^(-2)|x|^2+|v|^2)
           /(h^(-2)|x|^2+|v|^2)]^p.                  (ESA5)

The bracket ranges from L^(-2) to 1. Its infimum is attained on
the spatial axis and its supremum on the velocity axis; open cones
approach these values, so the essential extrema are the same. Therefore

    ess inf k_(a,h)/k_(b,H)=(a/b)L^(-d-sigma-1),
    ess sup k_(a,h)/k_(b,H)=(a/b)L^(d-1).              (ESA6)

Nonnegative difference of the two Levy densities suffices for the
corresponding convolution factor, by constructing its symmetric Levy
law. This proves sufficiency in both statements.

For necessity, any characteristic quotient is exp[-F], where F is
the difference of the two continuous sigma-homogeneous exponents.
A characteristic function has modulus at most one, so F>=0. For every
t>0, exp[-tF(zeta)]=exp[-F(t^(1/sigma)zeta)] is again a characteristic
function, that of the correspondingly dilated factor. For every
nonnegative smooth compactly supported test phi away from the origin,
Fourier inversion and dominated convergence give

    lim_(t down to 0) t^(-1) int phi dR_t
        =int phi (k_first-k_second) dz.               (ESA7)

The domination is `C |phi hat(zeta)| |zeta|^sigma`;
the Levy integrability and the second-order cosine bound justify
identification with the signed Levy density. The left side is
nonnegative. Thus the density difference must be nonnegative, and
ESA6 proves necessity. This is the same elementary necessity argument
as the audited HCO31, applied here to the different ambient density.

## 3. What plain horizon growth can and cannot do

At fixed a, differentiation at every nonzero z yields

    h partial_h log k_(a,h)(z)
       =1-d+(2d+sigma) r_h(z),
    r_h(z)=h^(-2)|x|^2/(h^(-2)|x|^2+|v|^2) in [0,1]. (ESA8)

Consequently the signed scale generator satisfies the pointwise bounds

    -(d-1) k_(a,h)/h <= partial_h k_(a,h)
                         <=(d+sigma+1) k_(a,h)/h.     (ESA9)

For d=1 this derivative is nonnegative. However, even in d=1, plain
horizon growth cannot absorb ANY fixed amplitude increase kappa>1:
ESA4 requires b/a>=1, and replacing a by kappa a violates this.
For d>1 even plain-horizon monotonicity fails. The measure-zero
velocity axis itself is not the issue: neighboring open cones have
the same essential lower ratio.

Fix epsilon>0 and instead set a(h)=a_0 h^(d-1+epsilon). Then

    h partial_h log k_(a(h),h)
          =epsilon+(2d+sigma) r_h >=epsilon,
    k_(a(H),H)>=L^epsilon k_(a(h),h).                 (ESA10)

Thus if L^epsilon>=kappa, a genuine independent additive factor exists
from the intensity-kappa version of the h observer to the H observer.
This exact comparison incurs no TV or entropy-continuity error.

It changes the fine geometry: velocity noise has scale
`a_0^(1/sigma) h^((d+epsilon)/sigma)` and position noise has scale
`a_0^(1/sigma) h^(1+(d+epsilon)/sigma)`. It must not be described as
the natural kinetic stable heat kernel with a constant amplitude.

## 4. Scope and next interface

HCO31 proves that merely extending the integrated-velocity stable
horizon cannot dominate an increased earlier intensity. ESA32 avoids
that support premise by using an observation with a positive full
phase Levy density. It gives exact Blackwell/convolution comparison
for every finite positive prior and its immutable labels, because
the factor is independent and common to all inputs.

The observer's scale derivative acts in full phase directions.
Those directions are not the original physical velocity jump marks.
The physical transport commutator, any amplitude derivative, the
native source and true boundary/exit terms must all be retained in
an actual-law argument. ESA32 does NOT assert that the new scale
energy pays the physical signed coefficient current, that a phase
occupation density exists, or that the unrestricted target is solved.

The exact next test is a comparison between the true fixed-direction
physical Bregman dissipation and the full-angular observer dissipation,
with the SAME scalar/vector coefficient potential and all tails.
The separate CPE32 note supplies a localized analytic comparison;
it does not identify a common potential for mark-dependent rows.

## Read sources and provenance

- HCO31: `../../2026-11-18-late-continuation/notes/root_stable_horizon_convolution_order_obstruction.md`,
  source blob `d065bb537ecbce9968c9ec7150cf27f473242eae`.
- Its full audit was read:
  `../../2026-11-18-late-continuation/audits/native_audit_stable_horizon_convolution_order.md`,
  blob `31556563babd4dc7131d3ca28af5f61db35e77eb`.
- HCA31 v2: `../../2026-11-18-late-continuation/notes/root_stable_horizon_approximate_convolution.md`.
  It is used only to distinguish its priced approximate comparison
  from ESA3--4; no HCA estimate is a proof dependency here.

All formulas in ESA1--10 are derived above. No external unrestricted
regularity theorem is used.
