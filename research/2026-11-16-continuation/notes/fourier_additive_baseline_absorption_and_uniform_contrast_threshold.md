# Additive baseline absorption and a contrast threshold independent of its upper bound

Date: 2026-11-16 UTC. Author: `/root/fourier_extension`.
Identifier: **ABA26**, version 1.
Status: complete candidate quantitative refinement and proper-class actual
Fourier-column extension; independent audit requested.

The repository already proves the exact classical Holder target near an
arbitrary Borel-time additive reference, in TR1--TR4. This note does not
claim that regime as new. It gives a shorter free-endpoint coupling which
makes the permitted perturbation relative to the stable lower reserve
independent of the additive reference's upper bound. It also transfers
FMP, RFC26 and ASC to such additive baselines. The pointwise or Fourier
smallness hypothesis remains substantive.

## 1. Notation and statements

Put sigma=2s in (0,2). For the Fourier formulas normalize the full stable
measure nu_sigma by

    int [1-cos(eta.w)] nu_sigma(dw)=|eta|^sigma.

Multiplying the raw target measure by its fixed normalization constant
only changes structural constants. Let a(r,w) be Borel, even in w,
independent of x,v, and satisfy

    0<a_*<=a(r,w)<=A_*<infinity.                         (ABA1)

There is no time, radial or angular regularity assumption.

**Theorem A: quantitative refinement of TR.** There is epsilon_*(d,sigma)>0
such that the exact classical Holder conclusion in SH/TR holds whenever
the actual Borel increment-even row satisfies

    |q(r,x,v,w)-a(r,w)|<=epsilon a_*,
    0<=epsilon<=epsilon_*(d,sigma).                     (ABA2)

The threshold does not depend on A_*/a_*. The final Holder constant may
depend on a_*,A_* and the fixed interior margins, as permitted by the
target. One may retain the old exponent gamma/(1+sigma), with
gamma=min(1,sigma)/2. The bounded classical domain, full receiving
velocity tails, essential norms and almost-everywhere equation are
exactly those in the audited TR theorem. No new assertion about a
limiting rough process is needed for Theorem A.

**Theorem B: full-activity Fourier rows.** Let the perturbation be given
by the explicit FMP data

    q(r,x,v,w)=a(r,w)+e Re int b(r,w,xi,zeta)
                    exp(i[xi.x+zeta.v]) Gamma_(r,w)(d xi,d zeta),
    Gamma_(r,w)(R^(2d))<=1, |b|<=1, 0<=e<a_*.           (ABA3)

The data b and Gamma are Borel and even in w. Then FMP's existence,
uniqueness, cutoff-to-actual-law convergence and Borel strong Markov
conclusions hold, and the exact frequency expansion has remainder

    M(e/a_*)^(K+1).                                    (ABA4)

Every estimate proved for the positive constant-baseline words at
baseline a_* also holds for ABA3 with the same bound. In particular:

* FMR/FMP's positive-power spatial nonconcentration holds at every
  strict reserve e/a_*<1.
* RFC26's actual spatial-column and spatial-density estimates hold
  at the same structural small e/a_* threshold.
* ASC's fixed-physical-time averaged affine-shear column estimates
  hold at its same structural small e/a_* threshold.

These Fourier estimates and their smallness thresholds are independent
of A_*; the finite upper bound is used for actual-law construction and
localization. There are no frequency-moment, finite-library, state
Lipschitz or finite physical-activity hypotheses. ABA3 remains a
proper-class representation and variation assumption.

## 2. A common additive remainder costs nothing in translation coupling

For a translation-invariant metric cost c(z,z') and probability laws
mu_1,mu_2,rho on phase space,

    W_c(mu_1*rho,mu_2*rho)<=W_c(mu_1,mu_2).             (ABA5)

Indeed start with any coupling (Y_1,Y_2) of mu_1,mu_2, take one
independent R with law rho, and use (Y_1+R,Y_2+R). Its cost is
exactly c(Y_1,Y_2). An infimum gives ABA5. No derivative or moment
of rho appears in this bound. This elementary observation is useful
because TR's free reference is additive in phase space.

Normalize a_*=1 by t'=a_*t, x'=a_*x, v'=v, as in TR1. Write
R=A_*/a_* and assume epsilon<=1/2. Set

    b(r,w)=a(r,w)-epsilon
           =(1-epsilon)+(a(r,w)-1).                    (ABA6)

The full kinetic additive law with row b is the sum of an isotropic
stable kinetic process of coefficient ell=1-epsilon and an independent
kinetic additive process with row a-1. This follows directly from
independent Poisson measures, including compensated small marks.
Both rows are nonnegative and even. On a deterministic block, their
phase endpoints add; the deterministic free transport of the initial
state is included only once.

Use SH's metric and cost

    d_*(z,z')=|v-v'|+|x-x'|^(1/(1+sigma)),
    c(z,z')=d_*(z,z')^gamma,
    0<gamma<min(1,sigma).                               (ABA7)

Both are translation invariant. The audited stable-core endpoint
coupling in SH2.3--SH2.4 says that if r=d_*(z_1,z_2) and
tau=A r^sigma, A>=1, then

    W_c(P_ell^tau(z_1),P_ell^tau(z_2))
          <=C_(d,sigma,gamma) A^((gamma-1)/sigma) r^gamma,
    1/2<=ell<=1.                                      (ABA8)

This bound follows from the stable-core weighted density derivative,
the maximal coupling of translated core densities, and kinetic
scaling. It does not involve the upper bound R of the additional
row a-1. Apply ABA5 with the common additive-remainder endpoint law.
The full Borel-time baseline consequently satisfies

    W_c(P_b^(s,s+tau)(z_1),P_b^(s,s+tau)(z_2))
          <=C_(d,sigma,gamma) A^((gamma-1)/sigma) r^gamma,   (ABA9)

uniformly in the absolute start time s and in the complete function
a. Forward transport +V and the backward comparison transport -V
have the same estimate after spatial reflection.

One can retain complete marginal paths in this construction: couple
the two stable-core endpoints as in SH, sample their core paths
conditionally on those endpoints, and add the SAME independent
additive-remainder path. Alternatively only the endpoint coupling is
needed before the standard path disintegration used in SH/TR. This
is not a coadapted coupling assertion.

## 3. Uniform perturbation contraction and the inherited classical proof

For arbitrary Borel rows q_i satisfying ABA2, define the comparison
cutoffs, in the normalized variables, by

    q_(i,delta)=b+1_(|w|>delta)(q_i-b).                (ABA10)

Since 0<=q_i-b<=2epsilon, these are constructed by the full additive
baseline b and finite residual proposals at intensity
2epsilon 1_(|w|>delta)nu_sigma(dw)dr, accepted at the actual state.
The same construction is valid for two different rows q_1,q_2 with
this common additive reference.

Couple an actual cutoff path with its free b path by sharing all
baseline noise. Their velocity difference is exactly the accepted
residual sum; its even predictable intensity is at most
2epsilon nu_sigma. The large/small-mark argument in SH2.1 gives

    P(sup_(u<=tau)|V_actual(u)-V_b(u)|>u0)
        <=min(1,C epsilon tau u0^(-sigma)).

The position difference is the integral of this velocity difference.
Integrating the tail at powers gamma and gamma/(1+sigma), as in
SH2.2, gives

    W_c(P_(i,delta)^(s,s+tau)(z_i),P_b^(s,s+tau)(z_i))
       <=C epsilon^q0 tau^(gamma/sigma),
    q0=gamma/[sigma(1+sigma)].                         (ABA11)

This constant also does not depend on R. Glue ABA11, ABA9 and ABA11
to obtain actual endpoint couplings with

    E c(Z_1',Z_2')
      <=[C A^((gamma-1)/sigma)
             +C epsilon^q0 A^(gamma/sigma)] r^gamma. (ABA12)

Choose A so the first term is at most 1/4, and then epsilon_*<=1/2
so the second is at most 1/4. Both choices depend only on
d,sigma,gamma. Measurable full block paths are retained by SH/TR's
standard-Borel disintegration of the actual/free joint path laws.
This proves the desired one-block contraction with no reference-ratio
dependence in its threshold.

All remaining interfaces are the already audited TR ones:

1. Borel representative repair and extension preserve the exact
   equation almost everywhere and the perturbation interval.
2. At each fixed delta, the last PROPOSED residual jump precedes
   every prescribed positive elapsed time almost surely. Conditional
   on the complete finite proposal configuration and the state at
   its last time, the remaining baseline increments are independent.
   They have a smooth full-phase density, since their stable core
   has one and the additional additive law is a convolution factor.
   Hence the cutoff law has qualitative endpoint and occupation
   absolute continuity, enough for the almost-everywhere equation.
3. Replacing q by ABA10 changes the classical collision operator
   by at most C epsilon ||D_v^2 G|| delta^(2-sigma) on the fixed
   comparison compact. The same actual cutoff process is used for
   both signs of the source estimate.
4. The stable upper bound R+epsilon supplies the actual marginal
   maximal, Lyapunov and exit estimates in the shrinking-block
   proof. Their constants may depend on R. The contraction ABA12
   does not have to improve as R grows: localization changes the
   final constant, not the required epsilon_*.
5. SH/TR's synchronized finite-block telescope uses each marginal's
   own exit and no joint within-block stopping theorem. Its fixed
   classical cutoff error is then removed by delta decreasing to
   zero. The one-path time comparison yields the same Euclidean
   exponent gamma/(1+sigma).

This establishes Theorem A with precisely the earlier classical
domain and essential-norm scope. It sharpens the stated dependence
in TR2.4; it does not remove proximity to ONE state-independent
additive reference. In particular it does not contradict the
repository's variable-reference coefficient-stability obstruction.

## 4. Actual laws with an additive Fourier baseline

For ABA3 the appropriate FMP cutoffs are

    q_delta^F=a+1_(|w|>delta)(q-a).                      (ABA13)

These differ from the classical comparison cutoffs ABA10. Construct
them using the additive small-mark row a 1_(|w|<=delta) and finite
large-mark proposals at rate (A_*+e)nu_sigma, accepted with probability
q/(A_*+e). This is literal finite interlacing with Borel-time data.

For each compact smooth phase test phi, its generator is Borel in
time and continuous in state: the Fourier transform of a finite
measure is continuous for each fixed (r,w), and the second difference
is dominated by C_phi min(|w|^2,1). The cutoff error is uniformly

    sup_(r,z)|(A_r^delta-A_r)phi(z)|
                     <=C_phi e delta^(2-sigma).            (ABA14)

FMP's stopped velocity bound holds with A_*+e in place of a0+e.
It supplies compact containment and tightness without a large-tail
first moment. In the Skorokhod representation, phase values converge
at almost every physical time. For the SAME time r, generator state
continuity and ABA14 permit dominated convergence. The compact-test
martingale identities and X'=V pass exactly as in FMP. Thus a
conservative solution exists for every initial law and starting time.

Define the deterministic baseline symbol

    psi_a(r,eta)=int a(r,w)[1-cos(eta.w)]nu_sigma(dw),
    a_*|eta|^sigma<=psi_a(r,eta)<=A_*|eta|^sigma.       (ABA15)

For terminal (t,k,eta), put eta_r=eta+(t-r)k and

    J_a(r,t)=int_r^t psi_a(u,eta_u)du,
    f_r(x,v)=exp[-J_a(r,t)] exp(i[k.x+eta_r.v]).      (ABA16)

Its deterministic scalar factor is absolutely continuous in r;
the baseline transport-generator cancellation holds almost
everywhere in time. Multiplication by an absolutely continuous
scalar is legitimate in the localized martingale identity. The
remaining exponential localization and receding-tail argument is
exactly FMP8--FMP9. It uses the combined operator, so it introduces
no velocity first-moment requirement and no time continuity of a.

The exact Duhamel formula is

    Phi=G_a-e T_a Phi,
    G_a(t;k,eta)=exp[-J_a(0,t)] Phi_0(k,eta+t k),     (ABA17)

where T_a is FMP11 with exp[-a0 J] replaced by exp[-J_a]. Its
outgoing physical factor remains [1-cos(eta_r.w)]; no factor a is
inserted into the perturbation routing. By ABA15,

    |T_a F|<=||F||_infinity int_0^t exp[-J_a(r,t)]|eta_r|^sigma dr
       <=||F||_infinity/a_*
                     int_0^t exp[-J_a(r,t)]psi_a(r,eta_r)dr
       <=||F||_infinity/a_*.                           (ABA18)

The last integral is 1-exp[-J_a(0,t)]. Thus e/a_*<1 gives exactly
FMP's characteristic-function uniqueness, then full path-law
uniqueness by deterministic-time reweighting. Pointwise limits of
the Borel cutoff-law maps and conditional martingale identities
give its Borel strong Markov family, with the same proof. Iteration
of ABA17 gives ABA4 for signed initial data of variation at most M.

## 5. Positive-word domination transfers the column estimates

At a fixed finite word, the ordered physical times, marks, signed
Fourier labels and transported phase frequencies are exactly those
in the constant-baseline expansion. The ONLY changed factors are
the free damping factors on its successive physical intervals.
Each such factor satisfies

    exp[-int_I psi_a(r,eta_word(r))dr]
       <=exp[-a_* int_I |eta_word(r)|^sigma dr].       (ABA19)

All factors after taking absolute values are nonnegative. Denote the
order-K positive word weights by W_K^a and W_K^(a_*). With the same
subprobability routing Gamma and |b| discarded, Tonelli and ABA19 give

    W_K^a(t;k,eta)<=W_K^(a_*)(t;k,eta)                 (ABA20)

pointwise for every external frequency and time, including all
physical activity. The initial transform is bounded by M in both
majorants. The exact full-activity identification has already been
proved in Section 4; this is not an assertion that a formal series
constructs an unidentified law.

Every positive-word FMR, RFC26 or ASC estimate therefore transfers
term by term, with baseline a_* and without any upper-bound cost.
For clarity, two resulting bounds are, on a fixed positive strip,

    int_h^(2h) int_(N<=|k|<2N)|Phi_t(k,0)| dk dt
              <=C M N^(-delta),
    0<delta<1/(1+sigma),                               (ABA21)

at RFC26's threshold, and

    sup_(T in [h,2h], A,S,Z)
      int_0^1 int_(N<=|k|<2N)
        |Phi_T(k+S,(tau+A)k+Z)| dk d tau
              <=C M N^(-delta),  0<delta<1,            (ABA22)

at ASC's threshold. Here A is the external scalar shear offset and
is unrelated to the upper coefficient bound A_*. Their squared
versions follow from |Phi|<=M. The corresponding L2 Sobolev and
Lq Holder spatial or projected densities follow by the same Fourier
inversion and annular interpolation arguments. The all-reserve FMR
nonconcentration bound transfers in the same way. Constants depend
on the indicated lower reserve, exponents and positive strip, and
not on A_*.

## 6. Exact research scope and remaining gate

TR already establishes a near-additive-reference classical theorem
at every finite reference ellipticity ratio. The new quantitative
point is that common convolution noise cannot worsen the relevant
endpoint translation coupling, so its threshold can be chosen
independently of that ratio. The actual-law and column statements
apply to the additional Fourier representation ABA3; they do not
represent every bounded measurable base multiplier.

The arbitrary-base, arbitrary-contrast target remains open in this
note. The FGA lower bounds on required Fourier variation remain
unaffected by additive absorption. A state-dependent proposed
baseline cannot be inserted in ABA5 or ABA19: its noise is no
longer one common independent convolution factor, and its free
Fourier evolution no longer has the scalar symbol ABA15.

## Exact sources and audit interfaces

The following complete source statements were read, not inferred
from navigation labels:

* `research/legacy-root/notes/undated/small_contrast_holder.md`,
  frozen audited proof `4962c5331f142199a498714e2e0ec9a2bd78e2bb`,
  current status-bearing blob `7aef75dccbcd68275be69ba320bcf6bf25f04c4b`.
* `research/legacy-root/notes/undated/additive_reference_holder.md`,
  frozen proof `52bca3182baa9a51b2a881753d25ed247f6e2272`, current
  blob `110105d0ffbbf3fdd4413367b80cbfa56182cef0`.
* `research/legacy-root/notes/undated/time_dependent_reference_holder.md`,
  frozen proof `f84bd652d6ade644085a820c72e7f5bca33668a9`, current
  blob `637abb483ddb16c1a524b6b7055de737e41ed35e`; matching complete
  `time_reference_audit.md`, blob
  `6f247f8b957a43fa22f8c14b8829443b492f9c09`.
* This window's FMP v1,
  `notes/fourier_measure_full_activity_martingale_problem.md`,
  `f61c863c3375a4b1fafcf8c65dceda872340ddc6`; root audit
  `0b02deaf61f031ad5797c7af79dff6864a9435e5`.
* RFC26 v1,
  `notes/fourier_reciprocal_frequency_columns_for_timewise_measure_rows.md`,
  `5d6b0db80435203876afb7475a595f3931a4049e`.
* ASC v1,
  `notes/fourier_averaged_affine_shear_columns_and_bootstrap_scope.md`,
  `69e6c650373a7f96b9e9c9099ba725d76e452b5a`.

The author derived the convolution refinement and baseline absorption
after the parent directed a check of the existing additive-reference
results. Those earlier target regimes are explicitly retained. This
is a candidate synthesis with its exact new interfaces exposed for
review, not external certification or a full target resolution.
