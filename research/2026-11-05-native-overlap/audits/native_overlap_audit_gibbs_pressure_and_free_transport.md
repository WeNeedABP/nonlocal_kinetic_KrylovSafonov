# Independent audit: Gibbs pressure ledger and free-transport calibration

Date: 2026-11-05. Auditor: /root/native_overlap.
Verdict: **NO_GAP_FOUND in the precisely scoped auxiliary claims below.**

Reviewed complete current files:

* GSP, \`../notes/receiving_geometry_gibbs_spacetime_pressure_ledger.md\`,
  blob \`b674c48c4331bec15f12d402691763c778790ac4\`.
  This supersedes the earlier \`acf87c...\` source-trace draft.
* FGR, \`../notes/receiving_geometry_free_transport_gibbs_rate_calibration.md\`,
  blob \`91fe3eebc74266c3ea26d2dd5d99901bc37d2675\`.

The audit reconstructs the formulas from the displayed Gibbs weight and
the explicit trigonometric field. It does not assign an independent
proof of coverage to these identities.

## 1. Centered covariance and reaction signs

For \`Tq=rq\`, write \`m=integral q\`, \`u=E[v]\`, and
\`xi=v-u\`. The zeroth moment is

    partial_t m+div(m u)=m E[r].

The first centered moment gives

    D_u u+m^(-1) div(m Sigma)=E[xi r].

For the second centered moment, differentiating both factors of xi
under T yields

    D_u Sigma_ab+Sigma_ak partial_k u_b
      +Sigma_bk partial_k u_a
      +m^(-1) partial_k(m C_abk)
       =E[(xi_a xi_b-Sigma_ab)r].

The terms involving D_u u vanish because E[xi]=0. The subtraction
\`-Sigma_ab E[r]\` comes from the zeroth-moment reaction. This verifies
GSP4--5, including the full third central moment.

Contraction with the inverse covariance gives exactly two copies of
div u. Since \`r=-Th/theta\`, the right side is
\`-theta^(-1)E[(Q-d)Th]\`. Combining with
\`D_u H=E[Th]+theta div u\` gives

    D_u[H+(theta/2)log det Sigma]
       =E[(1+d/2-Q/2)Th]
        -(theta/(2m)) Sigma^(-1)_ab partial_k(m C_abk).

Thus the signs in GSP6--9 are correct. No nonnegative diffusion
production has been imported into this transport-reaction identity.

The signed multiplier has exact mean one and absolute mean at most
d+1. An absolute source cap is sufficient for its source mean; a
one-sided cap is insufficient. This distinction is correctly explicit.

## 2. Relative minima and compact source caps

Subtracting the actual scalar minimum m_0(t) changes the Gibbs mass
by \`exp(m_0/theta)\`, changes H and F by \`-m_0\`, and leaves every
conditional central moment unchanged. Its spatial logarithmic
derivatives also remain unchanged. Therefore the extra term in
GSP10 is exactly \`-m_0'(t)\`, with coefficient one. The proof uses
actual finite-index endpoint increments, and retains the singular
part of the limiting minimum-defect measure. There is no erroneous
replacement of that measure by only its a.e. derivative.

The absolute bound for the SPC barrier contribution on the CML
natural compact can be checked directly. On a block t comparable
to T, CML bounds x/T^{1+1/sigma} and v/T^{1/sigma}. Hence the scaled
radial variable R in SPC stays bounded above and below. In the exact
SPC transport formula every term then has absolute value at most

    C_compact (2+t)^(2alpha/sigma-1),

and its full collision term has the same absolute bound. For fixed
block T before alpha tends to zero this becomes C_compact/(2+t).
A fixed compact Gibbs velocity support and its bounded flow speed
keep paths launched in the stated initial compact inside another
such compact. This verifies the claimed barrier source control.

The revised file correctly distinguishes this pointwise barrier cap
from the normalized original forcing's essential cap. Fubini gives
the latter for a.e. (t,x) after averaging velocities. A fixed smooth
Gibbs flow carries an absolutely continuous initial spatial law to
an absolutely continuous spatial law by its nonzero classical
Jacobian. Therefore the essential cap is valid along almost every
such trajectory. It is not automatically valid along a prescribed
minimum-started trajectory. The revision does not modify original
rows on a null source set and does not assert that forbidden trace.

## 3. Full spacetime identity and source weighting

Multiplication of the material F equation by m gives

    partial_t(m F)+div(m u F)
       =m D_u F+m F E[r].

Thus the additional mass-reaction term is
\`-m F E[Th]/theta\`. Integration against eta and by parts in space
produces the positive term

    +(theta/2) integral m C_abk partial_k(eta Sigma^(-1)_ab).

This verifies the mass reaction, inverse-covariance derivative,
cutoff derivative, and both time faces in GSP11. None can be discarded
by merely calling the Gibbs weight a probability law.

One useful detail for the phrase "the source part is paid" is as
follows. The weak formula also weights the source by m F/theta,
not only by m omega. In the intended nonnegative (absolute or
relative) field, fixed velocity support gives an upper bound for
the eigenvalues of Sigma. GSP12 gives the lower bound for F in
GSP13. Consequently

    -C theta <= F <= -theta log m+C theta,

where constants may depend on the fixed cutoff, penalty, and
temperature conventions. Also 0<m<=integral chi. The elementary
boundedness of m|log m| on this fixed bounded interval gives a
uniform bound on \`m|F|/theta\` on a bounded spatial region. Thus an
absolute essential source cap does indeed control the source
reaction in the full spacetime formula at these fixed parameters.
This does not control the collision part of that reaction or the
third flux.

## 4. Entropy determinant estimate

For pi=q/m and q<=M,

    integral pi log pi<=log(M/m).

Relative entropy to the Gaussian with covariance Sigma gives

    integral pi log pi>=-(d/2)log(2pi e)-(1/2)log det Sigma.

Combining these inequalities gives exactly GSP12; substitution into
F and into the power expression gives both inequalities in GSP13.
The direction of the determinant inequality is correct. It is a
lower bound for the covariance determinant in terms of the possibly
tiny Gibbs mass, not a uniform covariance lower bound.

Accordingly F can stay bounded while H grows and log det Sigma
decreases. GSP retains this alternative and the unpaid endpoint
covariance. The determinant estimate alone does not imply a
finite-height spatial occupation component.

## 5. Exact free-transport calibration

For FGR, set \`A=N(x-(t-1/2)v)\`. Then

    T A=0,  T sin v=0,

so Th_N=0 everywhere. The identity
\`sin A sin v=[cos(A-v)-cos(A+v)]/2\` gives exactly the displayed
two-frequency expansion and the signs of FGR3. The full even stable
operator acts on each cosine with multiplier
\`-c_sigma |frequency|^sigma\`; the tail has not been removed.

For 0<=t<=1, both frequencies have absolute value at most N/2+1.
Since a_N=(1+N)^(-sigma), the full source bound is at most c_sigma.
The target-sign forcing is -Lh_N and the native-plus-generator
forcing is Lh_N. The tuple, row, and bound are all fixed.

At (t,x)=(1/2,0), h_N is identically two as a function of v.
All original second differences and the original collision operator
there are zero. At center zero the fixed Gibbs law is even and

    theta partial_x beta_N
        =a_N N integral v sin v pi(dv)>0.

The positive factor after a_N N is fixed, while a_N N diverges
precisely in the selected range sigma<1. Thus large instantaneous
positive Gibbs expansion coexists with zero receiving transport
and zero actual receiving curvature at this source fiber.

For a fixed center, the velocity support makes the Gibbs flow
classical, global on the compact time interval, and bounded in
speed. SSI's identity with Th_N=0 gives

    theta log J=H_N(t,X_t,c)-H_N(t_0,X_t0,c).

The pointwise amplitude a_N bounds the difference of H_N from its
constant reference by a_N, and hence bounds the **signed**
logarithmic Jacobian by 2a_N (by a_N for the stated initial fiber).
This does not assert a bound on the time integral of the positive
part of the instantaneous expansion. The file only uses the exact
signed endpoint identity, so the distinction is preserved.

## 6. Scope retained

FGR refutes the proposed general instantaneous interface to a
positive RTD receiving-transport gap. It is an actual bounded
classical constant-kernel calibration, not an all-exponent
counterexample to the target. Its spatial amplitude tends to zero,
and the two sharp complementary native anchors are absent.

GSP gives exact original-row identities and identifies unpaid
combined collision, third-flux, and covariance-face terms. The
essential-source restriction is repaired in the reviewed version.
Neither file proves the common spatial coverage required by OPEN-1.

