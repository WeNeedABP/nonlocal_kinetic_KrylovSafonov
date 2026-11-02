# Conditional pressure-clock power at arbitrary first-path stopping times

Date: 2026-11-02. Author: /root/rank_source.
Status: auxiliary extension of the audited WSC cone proof; independent
audit requested. It applies to all bounded-jump rows in the displayed
moment scope, without EOS or a phase-Markov premise.

## CCP1. Actual clock and conditional estimate

Use WSC's scalar actual kinetic law on a buffered interval [s_0,T].
The partner spatial laws satisfy its power concentration with exponent
beta, and the third-weighted spatial measure satisfies

 nu_t([x-r,x+r])<=L r^eta,
 nu_t(dx)=E[(1+|V_t|)^3 delta_(X_t)(dx)],             (CCP1)

uniformly for t in the buffer. Fix 0<eta<beta with the required moment
3 beta/(beta-eta) finite. In the H6 scope one may, for example, fix
any eta<beta/2. Let

 A_t-A_s=E'[sum_(s<r<=t, transverse meetings)|V_r-V'_r|
                                                    | first path]

be the global conditional weighted partner clock, normalized without
the symmetric factor 1/2. It is continuous, intrinsic, and has the
moment bounds already proved in AES/WCP.

Let S be any stopping time in the FIRST path's actual filtration,
possibly including its independent source markings. It must not use
an unreduced external partner path. For every integer p>=1 and h<=1,
with the future interval truncated at T if needed,

 E[(A_((S+h) cap T)-A_S)^p | F_S]
      <=C_(p,eta) h^(eta p)(1+|V_S|)^(p(1+eta)).      (CCP2)

The constant depends on the fixed buffered and row/moment data. No
source-compensation factor occurs: this is a conditional statement
at one arbitrary first-path stop.

## CCP2. Proof with the true future and replicated partners

Introduce p independent actual partners. Conditional on the complete
first path, the product of their weighted crossing clocks has mean
(A_(S+h)-A_S)^p. Conditional on F_S and the partners' states/histories
at S, apply exactly WSC4--10. The conditional clock moment and the
conditional future increment tail are uniform for the actual continued
law. On a dyadic future-increment bin k, positivity of the i-th clock
requires

 |X_S-X'_S,i|<=C h(1+|V_S|+|V'_S,i|+2^k).             (CCP3)

Conditional Cauchy--Schwarz and the 2p moment bound give a product of
the cone indicators times

 C_(p,N)2^(-kN) product_i(1+|V_S|+|V'_S,i|).          (CCP4)

The partner law at the random S, conditional on the first history,
is exactly the deterministic entrance law mu_S. This follows because
S reads only the first path and its legal markings. Its partners are
independent; no conditional independence of a future tail event is
assumed.

Put B=1+|V_S|. The third-weighted Frostman estimate and the same shell
sum as WSC8 give

 integral 1_(|X_S-y|<=C h(B+|v|+2^k))
                          (B+|v|)mu_S(dy,dv)
             <=C L h^eta B^(1+eta)2^(k eta).            (CCP5)

For example use B+|v|<=B(1+|v|), split 1+|v| into dyadic 2^l,
and sum 2^(-2l)(B^eta+2^(l eta)+2^(k eta)). Integrating the independent
partner states in CCP4, choosing N>p eta, and summing k proves CCP2.
This proof keeps the actual first continuation after S. It works at
a genuine source stop using its actual postjump V_S, but does not
require that S be a source.

## CCP3. Localized paths are Holder in time below eta

Let sigma_M be the first exit of |V| from [-M,M] after the buffer
start, with immediate stopping if the initial velocity is outside.
Stop A at sigma_M, calling the stopped clock A^M. For deterministic
s<t, CCP2 and {s<sigma_M} in F_s give

             E|A^M_t-A^M_s|^p<=C_(p,M)|t-s|^(eta p). (CCP6)

All finite p are allowed here even with only the stated fixed ordinary
velocity moment: the p independent partners each enter the same
third-weighted shell sum, while the first velocity is stopped. The
bounded-jump future increment estimate itself has all finite moments.

The elementary one-parameter Kolmogorov continuity argument, with
p arbitrarily large, gives a version of A^M that is Holder of every
order alpha<eta. Its already known continuous version agrees at all
rational times and therefore is indistinguishable from this version.
Every cadlag velocity path is bounded on the finite time interval, so
exhausting integer M proves the same local Holder conclusion for A,
with path-dependent constants.

This is a positive-power time regularity of the WEIGHTED conditional
clock. It is not rank BV, finite unweighted crossing count, or a time
density bound for pressure.

## CCP4. A two-time pressure energy without source-phase overlap

Sample the earlier time by uniform inverse levels of the continuous
adapted A. At each resulting stopping time S, CCP2 with p=1 applies.
Integration over levels and monotone convergence therefore give

 E integral_(s<t, t-s<=h) dA_s dA_t
    <=C h^eta E integral_(s_0,T] (1+|V_s|)^(1+eta)dA_s. (CCP7)

The right side is finite in the actual H6/PWM scope: 1+eta<2 and the
weighted meeting velocity second moment is paid by PWM. Hence

              E integral_(0<t-s<=h)dA_s dA_t<=C h^eta. (CCP8)

This estimate needs no source measure, no absolute-continuity premise
between source and pressure, and no ECI. It strengthens the scope of
the energy bound in GCD6, while GCD6 retains its separate exact
source-age identity on the phase overlap.

The sliding-interval calculation consequently gives

 integral_(s_0,T-h) E[(A_(t+h)-A_t)^2]dt<=C h^(1+eta), (CCP9)

and normalized exponential-age self-energy is O(h^(eta-1)). Equivalently
the clock path has square-integrable fractional time differences of
order s<(1+eta)/2, after the usual buffered endpoint localization.
The assertion concerns the primitive A, not an L2 density dA/dt.

## CCP5. What the gain does not pay

The time exponent eta can be small. These bounds allow singular
continuous clocks and do not control an inverse crossing speed.
They do not bound the rough receiving entropy derivative. In
particular Holder regularity of A and GCD's whole-path bridges do not
identify the pressure-clock mean of a source-history label with its
ordinary mean at an off-graph phase point.

Dependencies: WSC4--10, FTC/PTC and the weighted concentration step;
AES/WCP for the actual continuous clock; PWM for CCP4's finite velocity
moment. All hypotheses are the actual ones in those notes.
