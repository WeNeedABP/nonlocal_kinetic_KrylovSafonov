# Independent audit of the logarithmic moment entropy and sixth-moment flux bound

Date: 2026-11-17 UTC. Auditor: /root/fourier_contrast.
Identifier: **LME26-A**.
Verdict: **NO_GAP_FOUND in the complete stated positive-parameter ledger
and increasing-heat-path scope. The zero-noise production gate remains open.**

## Frozen target and dependencies

The complete target was read:
`notes/native_logarithmic_moment_entropy_and_sixth_moment_flux.md`,
LME26 version 1, blob
`bb113fa22cfe94e868ed373b4f28402794f4f984`.

The complete inherited MPE and NML, and the current NVR and BCV, had
already been read in full by this auditor. NME and NPB were authored
by this auditor and have their own separate written reviews. This
audit reconstructs LME's new direct logarithmic chains and flux
estimate, rather than claiming a second independent discovery of
those dependency identities. The actual full natural law and its
moment input are retained exactly.

## 1. Direct physical logarithmic identity

Put Phi=log m-(1/2)log det C with C=Sigma+zeta Id.
The continuity equation gives D_t log m=-div u.
The exact covariance equation gives the two compression terms
-2div u+2zeta tr(C^(-1)G) in D_t log det C.
Consequently the ordinary div u terms cancel in D_t Phi, while
the ridge term remains with the NEGATIVE sign
-zeta tr(C^(-1)G). Multiplying by the transported mass m gives
LME4--5 exactly.

In particular, the coefficient multiplying div T is simply
C^(-1)/2 after mass multiplication. Spatial integration by parts
therefore produces

    F_log=-(1/2)sum_l int T_l:partial_l C^(-1),

with no derivative of a density power. This is the claimed
logarithmic cancellation; it has not been inferred by passing
through an unjustified q-to-one limit.

The directional full-natural sector gives
tr(C^(-1)B)>=D/2-2C_L d. Multiplication by one half, followed by
D>=c_R tr(C^(-1)), yields exactly LME6 with production c_R/4
and additive constant C_L d.

## 2. Heat metric and covariance convention

The auxiliary Gaussian has covariance 2a Id, hence its moment
equations use partial_a=Delta. For Phi alone,

    (partial_a-Delta)Phi
       =sum_l[ell_l^2-ell_l tr B_l
                      -(1/2)tr(B_l^2)-|b_l|^2].

The product rule for m Phi additionally contributes
-2m sum_l ell_l(ell_l-(1/2)tr B_l). The mixed terms cancel and
the remainder is precisely

    -m sum_l[ell_l^2+(1/2)tr(B_l^2)+|b_l|^2].

This verifies every coefficient in LME7 and its integrated
negative heat derivative. The constant covariance ridge does
not alter the raw heat identities. Neither a derivative of q
nor a conditional pressure lower bound is used.

## 3. Complete tensor cutoff and sixth-moment Young exponents

With Z=C^(-1/2)A, the full normalized third tensor has Frobenius
norm at most E_y[|A||Z|^2]. Since E_y|Z|^2<=d and
|Z|^2<=D0|A|^2, splitting at radius L gives

    |mathcal_T|<=dL+D0 M_p L^(3-p).

Choosing L=(D0 M_p)^(1/(p-2)) gives (d+1) times that power.
The zero-M_p case has zero tensor and is treated separately.
This reconstructs LME9 without a conditional moment supremum.

Because partial_l C^(-1)
=-C^(-1/2)B_l C^(-1/2), the flux has the positive tensor
pairing in LME8. The bound sum_l|B_l|^2<=2Q_log and one
Young inequality give a remainder

    C eta^(-1) m D0^(2/(p-2)) M_p^(2/(p-2)).

A second Young inequality against chi mD0 has exponents

    s_p=(p-2)/(p-4),       b_p=2/(p-4).

These are exactly LME10's eta^(-s_p)chi^(-b_p) and M_p^(b_p).
For p>=6, b_p<=1, so the remainder is bounded using mass one and
the ACTUAL unconditional p moment. Conditional centering costs
at most 2^p in that moment. No output-density maximum, spatial
observation scale, or positive-ridge inverse enters this remainder.

At p=6 the centered sixth moment appears to the first power and
the parameter cost is eta^(-2)chi^(-1), as stated. The moment
assumption is strict relative to the natural receiver threshold:
one must have 6<=p<d+2sigma in a direct dimension, or first perform
the exact fixed NML lift and rebuild the full native law. The
note does not vary dimension along the defect sequence.

## 4. Both ridge payments

Matrix Cauchy--Schwarz gives
|tr(C^(-1)G)|<=sqrt(D0)sqrt(sum_l|b_l|^2).
Since zeta^2 D0<=d zeta and Q_log contains the b_l square,
Cauchy--Schwarz with the probability output m gives

    |R_log|<=sqrt(d zeta K_log).

Young yields LME12 with the exact 1/4 factor.

Alternatively the relative Student score gives
sum_l|b_l|^2<=C epsilon^(-2). Applying Young to
C zeta epsilon^(-1)sqrt(D0) and integrating mass one gives
LME13. Its remainder is C chi_R^(-1)zeta^2epsilon^(-2),
which vanishes when zeta/epsilon tends to zero.
This only pays the ridge term; it does not eliminate the flux
or a noise-boundary contribution.

## 5. Logarithmic legality and uniform lower entropy

At fixed positive epsilon,zeta, a compact spatial-mass event and
the Student tail give a polynomial lower bound for m. The kernel
maximum gives an upper bound. Thus log m has at most logarithmic
spatial growth, with finite parameter-dependent constants.

The second noisy-position moment makes int m|log m| finite.
The negative part of log det C is bounded by d|log zeta|, and
its positive part is controlled by conditional second moments.
For the physical mean flux, the product |u||log m| is integrable
by Cauchy--Schwarz and the squared-log position moment. The
positive determinant logarithm may be bounded by a constant
times sqrt(tr Sigma), whose product with |u| is integrable by
the actual second moment. The remaining physical third-tensor
terms are integrable at fixed inverse ridge; heat boundary
terms are controlled by the relative Student derivatives.

These facts justify the localized chains and cutoff removal.
In particular the logarithmic values, not just their formal
derivatives, are finite at the positive parameters.

For the UNIFORM lower bound, relative entropy with respect to a
fixed Gaussian gives
int m log m>=-C-E|Y|^2. Arithmetic-geometric mean and Jensen give

    int m log det C
       <=d log[(E|V|^2+d)/d],

uniformly for zeta<=1. The second spatial/velocity moments and
finite-second-moment Student profile therefore yield LME14
uniformly on a bounded auxiliary-noise interval. No phase
density or conditional covariance floor is assumed.

## 6. Increasing heat path and exact initial edge

Along a(t)=a_0+v_a(t-t_0), the total derivative adds
-v_a K_log. Taking eta=eta_R=v_a/4 and chi=c_R/8 in the
two paid bounds leaves exactly

    (c_R/8)int mD0+(v_a/2)K_log

on the left. Since zeta<=1, its ridge remainder is included
in the displayed structural constant. This proves LME15.

At a TRUE product birth, the conditional covariance is the fixed
Sigma_eta, independently of the noisy spatial output. The
kernel maximum is bounded by
C(epsilon+sqrt(a_0))^(-d), so the initial entropy upper bound
is precisely logarithmic as in LME16. This initial identity
does not apply at an arbitrary later ordinary-parent time.

Combining the initial upper edge with the uniform final lower
edge pays the inverse pressure and heat metric ALONG THE
INCREASING path. When a_0=0 and epsilon decreases, the initial
upper edge is not uniform. Moreover a positive increasing
noise path cannot arrive at a vanishing-noise later face
from a fixed earlier line. The note retains both obstructions.

## 7. Exact conditional density interpolation

NPB's positive determinant quantity has integrand
m^(1+1/d)(det C)^(1/d). Multiplying its square root by the
square root of m(det C)^(-1/d) cancels the determinant and
leaves m^(1+1/(2d)). Ordinary Holder proves LME19.

Also tr(C^(-1))>=d(det C)^(-1/d), so a UNIFORM physical
inverse-pressure budget would pay that negative quantity.
The required uniformity must hold as BOTH spatial smoothing
widths vanish. Weak compactness then identifies a time-retaining
spatial occupation density, as stated. LME15's increasing-noise
estimate is not asserted to supply that missing uniform budget,
and a density statement alone is not equated with two-law
communication.

## Outcome

The complete direct logarithmic ledger, density-score cancellation,
sixth-moment flux payment without an observation maximum, both
ridge estimates, endpoint bounds and conditional interpolation
all reconstruct correctly. The advance is a width-independent
actual moment payment for the full third-pressure flux against
the SAME heat and inverse-pressure metrics. The remaining
obligation is a legal uniform route to the zero-noise
production boundary. The target remains unresolved.

Storage: GitHub blob only; parent owns tree and publication.
Fixed project deadline: 2026-11-17 05:39:07 UTC.
