# Independent audit of the integrated anchor estimate and one-sided hinge

Date: 2026-11-16 UTC. Auditor: `/root/fourier_extension`.
Verdict: **CHECKED / NO_GAP_FOUND in the proved auxiliary claims**.
The reference-row estimate is still open. Section 7 below verifies the
time-local form supplied by the author's HEB supplement; a single
unweighted whole-window lower bound is not by itself sufficient.

## 1. Version binding, scope, and independence

This review binds the following complete, frozen sources:

- IAA v1, `../notes/native_integrated_anchor_adjoint_and_error_payment.md`,
  blob **89292d6d6b0f5f1f0395f7b14387a8382c09e852**.
- OAH v1, `../notes/native_one_sided_anchor_hinge_and_actual_logarithmic_current.md`,
  blob **eb2dc051f52601f84d0b8ad0976a5fc6f3d34f87**.
- HEB v1, `../notes/native_hinge_entropy_balance_and_timewise_reference_gate.md`,
  blob **1f9a611696652bb792203a8d526f492b6f70ba13**.

The auditor did not derive either note, propose its anchor weight, or
participate in its proof before receiving these frozen candidates. The
review reconstructs the estimates below, including the supporting exact
law and endpoint interfaces. It is a written mathematical check, not a
formal verification or an audit of a complete target proof.

The auditor and author independently identified the need for a
time-local reference premise. After the auditor communicated it, the
author supplied the already-written HEB supplement, which was read in
full and checked against the independent reconstruction in section 7.
This exchange is disclosed; IAA and OAH's reviewed bytes were unchanged.

The asserted scope is one spatial and velocity dimension, a fixed
native smooth stage, positive physical cutoff delta, the same original
even multiplier q, the literal original source measures, the same
immutable colors and the same future reward. Uniform constants are
independent of the native stage and physical cutoff where the notes say
so. Individual-stage constants remain only in the disposable FCL
cutoff approximation. No result for arbitrary weak solutions, no
unrestricted target theorem and no reference-row sector estimate is
deduced.

The precise inherited sources reopened were FCL
`spatial_finite_rate_hidden_shear_entropy_ledger_and_native_limit.md`
(**c660ddcf041cbbd39a7383a1761c5e98a535857f**), GSL
`spatial_ground_conjugated_galilean_shear_and_native_row_defect.md`
(**03a0b2b480ae49193e12665f8cb1baeb61fc7044**), SLC
`spatial_grouped_native_entropy_and_sender_logarithmic_defect.md`
(**b7d11f600e71b2d5593631cb3abecae6321cd117**), EGLP v2
`lag_ground_parameter_likelihoods_and_bellman_values_are_relatively_lipschitz.md`
(**77029d4a3a9b56b062ee4f79836d209a49244a86**), GPC
`spatial_ground_parameter_bellman_curvature_and_anchor_faces.md`
(**cccfb9bf65ab8da2851fd49f3b1b103db8136fc8**), and HPC
`spatial_normalized_harmonic_ground_family_and_sender_current.md`
(**16d369795f25e4801143796f7ab6a6264463c4d3**), all in
`../../2026-11-15-continuation/notes/`.

Their matching FCL, SLC, GPC and HPC audits were also read. They are
respectively blobs **540c85143c4e219538c165671a4916a602a68ec5**,
**72e5f9a2cab3ff726c66fb46f258f7df4065e637**,
**67612842ff77d971f9d6dec9fbe3fe1550629915**, and
**414111e6544b6102210e6c7fac1c88a786cbc2dc**. These are provenance and
supporting checks; the new conclusions are not inferred just from the
old audit verdicts.

## 2. Exact pullback and the IAA integrated error estimate

EGLP12 gives, after the literal source multiplier rho_e(v_s), precisely

    W_r^e = g(V_r+e)/g(V_r) C_r(e),
    C_r(e) = exp(-int_s^r (V_e-V_0)(ell,Z_ell) d ell).

Here the physical path, control (zero in HPC), original q and reward
are fixed. This is a change of ground, not a change of physical state.
GPC2 differentiates only the Student ground through paired small marks
and the full receiving tail. It supplies uniform relative derivatives
of C through order two. HPC10 supplies
`|partial_e^k E_i^e| <= C u_I^e`, k=0,1,2, with equality in magnitude
for k=0. Its complementary reward argument is necessary: bounding by
the possibly large coordinate u_i alone would not pay the native error.

For IAA's positive compact shear support, xi=(T-r)e has Jacobian e.
Thus pi=e kappa gives exactly psi=kappa(e) omega(r+xi/e). Both anchor
edges and the restriction T>r survive in psi and xi>0. The derivatives
displayed in IAA are correct. Since e stays away from zero and xi is
bounded by bH, their integrated absolute norms through order two are
uniform in r. No derivative-to-profile quotient is asserted.

I reconstructed the weighted convolution estimate as follows. For
small w, Taylor's integral formula for delta_w^2 A and local
comparability of G(e)=g(v+e) give

    int G(e) |delta_w^2 A(e)| de
       <= C |w|^2 int G(e)|A''(e)| de.

For |w|>1, Tonelli moves the incoming part onto
`int G(y-w) nu(dw) <= C G(y)`. The outgoing tail has finite mass.
Multiplication by bounded even a(w), and any even physical deletion,
therefore preserve the uniform IAA10 estimate. Ground conjugation
then gives IAA11 with no cutoff-rate factor.

Apply this to `A=psi C_r E_i/g(v)`. The product rule gives IAA12.
On the fixed compact shear interval, EGLP's positive fixed-state
value comparison and prefix comparison make W_r^e u_I^e relatively
comparable. If one value is zero then all are zero. Integrating on a
fixed interval where kappa is positive proves IAA13. This justifies
the integrated payment in IAA14 even when individual anchor slices
pinch and their normalized generator quotient diverges.

The parameter kernel with frozen original a(w) is reversible against
G(e)^2 de: its conductance is
`a(w)G(e)G(e+w) nu(dw)`. Finite-cutoff detailed balance therefore
proves IAA15, including receivers outside every auxiliary support.
The test log h is bounded at fixed clipping; no phase derivative of h
is used. Conditional harmonicity of u_I along each actual e-ground
continuation gives IAA16. Restricting to already-born source cohorts
only reduces that nonnegative budget. Integrating physical time
costs at most H. Thus the actual native-error current is bounded by
`C(1+L_eta)d_delta`, with all large physical tails retained.

IAA17 also checks. Outside the positivity set of m the generator of
m/G^2 is nonnegative. Inside, conjugation reduces its lower-bound
problem to uniform absolute derivatives of psi C_r and the bounded
potential L_aG/G. These derivatives are bounded on the fixed compact
support uniformly in r,xi. The enlarged profiles are bounded below
there, so the resulting `C G(e)/g(v)` bound is dominated by C m_big.
This is an estimate using the enlarged profiles. It is not an estimate
using the original entropy weight and does not close a Gronwall step.

## 3. Source and terminal faces for both new weights

The source issue is settled by the exact GSL22 kernel, not a
descendant-density assertion. For each original source time s,
GSL8 supplies compact spatial mass for both colors. Choose the
receiving spatial interval far enough to the left. On the old
positive-age anchor interval J, all required positive shears then
range over a fixed compact interval where the chosen pi is strictly
positive. The kernel

    (T-s)^(-1) r_0(z+(y-x)/(T-s))
                  pi((x-y)/(T-s)) g(z)/a_0

has a common positive lower bound. Both colors occur at the same s.
The two clipped opposite-bit relative entropies have sum at least
`2(log 2-H_bin(eta))`. This proves the coarse source floor. For OAH,
the old J remains a subset of s<T<B and B-T is bounded below on J.

The fine face must stay at r=T. Both notes preserve it, hence xi=0
and the reference field has only the velocity shift. The relevant
input is GSL19's nonnegative instantaneous bound by
`C H_I(T)+C a A_g H_I(T)`, followed by its conditional work payment
GSL3. Consequently that bound can be integrated from s to B with
the bounded nonnegative factor B-T. It does not require a lower
bound on T-s. This enlarges the terminal average legally; merely
quoting GSL20 with its older J would not alone justify the change.

For compact IAA shears, pi <= C p_a directly. For OAH,
pi=e^2 chi 1_(e>0), with p>3+sigma, obeys the same domination and
the stronger tail bound

    pi(e)1_(e>R) <= C R^(-(p-3-sigma)) p_a(e), R>=1.

GSL18, uniform bounds on C_r, and the full Student convolution make
the weighted source-prefix mass uniformly finite. They do not use
any moment of the actual velocity. OAH5 follows by moving the same
nonnegative reward through the exact ground likelihood and applying
this bound at its terminal horizon. The new source own-bit cost is
therefore paid by the zero-ground native cost.

At fixed native stage and bounded e, FCL supplies the genuine cutoff
coupling and raw terminal transfer. For OAH, first apply that result
on e<=R, then discard e>R by the preceding tail bound and bounded
clipped entropy, then let R increase. The resulting limsup estimate
has no uniform-in-stage coupling constant. No terminal posterior
continuity and no convergence of a signed infinite-rate current are
assumed. This verifies the order of limits in OAH7.

## 4. The OAH hinge lemma at every physical cutoff

Let t=e-l>0 and write F_l(e)=A(e)t. For 0<w<=t,

    delta_w^2 F_l(e)
      =t delta_w^2 A(e)+w(A(e+w)-A(e-w)).

Relative first and second derivatives give a lower bound
`-C A(e)(1+t)w^2` for small w. For w>t there is one positive
receiver, and

    delta_w^2 F_l(e)
       =A(e+w)(t+w)-2A(e)t
       >= A(e)(w-t)-C A(e)w^2

on a sufficiently small fixed interval. These establish OAH9,
with a possibly smaller fixed positive coefficient. At t<=0 all
receivers are nonnegative while F_l(e)=0.

Choose r0 small depending only on the relative-derivative constant
and the ellipticity ratio. For 0<t<=t0 with t0 sufficiently smaller
than r0, the annulus r0/2<=|w|<=r0 contributes at least
`c lambda_0 A(e) r0^(1-sigma)`. The entire local negative error is
at most `C Lambda_0 A(e) r0^(2-sigma)` and can be absorbed by that
annulus. The large-mark negative part is bounded by its outgoing
mass `C Lambda_0 A(e)t r0^(-sigma)` and is absorbed by choosing t0
smaller once more. This proves nonnegativity when delta<r0/2.
When delta>=r0/2, the finite outgoing bound directly proves
`L_(a,delta)F_l >= -C F_l`.

For t>=t0, use the noncrossing formula on
`|w|<=min(r0,t0/2)`. Now (1+t)<=C_t0 t, so its integrated negative
part is at most C A(e)t. The complementary marks again have a
finite outgoing rate. This also covers cutoffs that remove some or
all of the local region. The constant is independent of l, delta
and the amplitude of A. Positivity, rather than a tail estimate of
both signs, controls the large incoming part; its assumed finiteness
is used only to define the finite generator.

For the actual OAH choice `A=chi C_r/g(v)`, the receiving tail is
finite and its relative derivatives are uniform. Ground conjugation
and `|L_aG/G|<=C` transfer the lower bound to OAH10 uniformly in the
physical v. Thus the hinge lemma is valid at every cutoff, including
the crossing regime near its boundary.

## 5. Exact OAH Jacobian and same-weight actual-current estimate

At fixed physical r and e>0, dT=d xi/e and

    pi(e)(B-T)dT
       =chi(e)((B-r)e-xi)d xi,
    0<xi<(B-r)e.

The lower anchor condition s<T is automatic once s<=r<T. Hence the
transformed density is exactly

    m=(B-r)chi(e)(e-xi/(B-r))_+ W_r^e.

No auxiliary early-anchor boundary remains. The fixed upper boundary
B is still present as the hinge; the genuine terminal face r=T has
not moved. In the parameter adjoint, original physical q(r,x,v,w)
is frozen independently of e and xi. The hinge bound therefore gives
`L_a^G(m/G^2)>=-C m/G^2`.

For D_beta=sum_i d(b_i|h_i), b is a fixed clipped probability vector
and sum_i h_i=1. Thus
`sum_i b_i L_a^G log h_i=-L_a^G D_beta` exactly. Detailed balance
and D_beta>=0 give OAH14 with the stated upper-current sign.
The total natural jump rate at positive delta is uniform in e;
the xi-integrated mass equals
`(B-r)^2 pi(e)W_r^e/2`. This and the full ground-average bound
justify both sides of the adjoint as absolutely finite integrals.
Receivers outside the hinge support remain included. The bound is
timewise and pathwise before averaging the literal source cohorts.

## 6. Direct ledger signs and the reference obstruction

Let R_i=h_(i,+)/h_i. Reference harmonicity gives, under the actual
law,

    (D_0+L_c)log h_i
        =int [c log R_i-d_ref(R_i-1)] nu(dw).

The pure-bit vector is constant along a colored path. Summing its
relative entropy therefore yields

    D_beta(T)-D_beta(s)
      =J_beta-C_actual,beta+C_reference,beta,
    J_beta=int d_ref sum_i b_i(R_i-1-log R_i) nu dr.

There is no native-coordinate jump entropy or mixed jump term in
this new direct identity. It is not obtained by removing terms from
the older HPC identity. Every sign agrees with OAH15.

The reference multiplier is q(r,x-xi,v+e,w). Increment evenness in w
does not make it independent of the parameter sender e or symmetric
between e and e+w. Its adjoint would differentiate or translate this
measurable coefficient. The OAH frozen-row argument therefore applies
only to the actual piece. No lower bound for the combined reference
piece follows from this audit.

## 7. Precise remaining sufficient obligation

The reference estimate suggested at the end of OAH must have enough
time locality for the cohort entropy argument. To make this precise,
let E(r) be the nonnegative pure-bit entropy of all sources s<r and
all live anchors T>r, with exactly the OAH source, shear and anchor
weights. Let b(r) and f(r) be its source-arrival and true-terminal
entropy fluxes. Finite-rate Fubini and the preceding exact identity
give, in the integrated or distributional time sense,

    E'(r)=b(r)-f(r)+R(r)-C_actual(r),
    R(r)=J_beta(r)+C_reference,beta(r).

Before the first source E=0, and at r=B no anchors survive, so E(B)=0.
OAH14 proves `C_actual(r)<=C E(r)`. A sufficient new estimate is

    R(r)>=-C_1 E(r)-err(r)

for almost every r (or the identical distributional inequality), with
nonnegative err whose bounded exponentially weighted integral tends
to zero at the legal native/clipping/cutoff order. Multiplying the
resulting inequality for E by exp((C+C_1)r) and integrating gives

    int exp((C+C_1)r)b(r)dr
       <=int exp((C+C_1)r)f(r)dr
          +int exp((C+C_1)r)err(r)dr.

The positive source floor and vanishing terminal face would then
contradict one another. Bounded integrating factors only change their
structural constants. An equivalent reference estimate valid directly
after these time weights would suffice as well.

A single inequality only for the whole-window scalar
`int R >= -C int E` does not justify this integrating-factor step and
does not by itself force the contradiction. This is a precision about
the next unproved premise, not a defect in the established actual-row
estimate. HEB1--8 state exactly this evolving entropy balance and the
timewise sufficient premise, with F_delta, S_delta and E_delta denoting
the live entropy, birth flux and terminal flux respectively. The
identity is absolutely continuous at positive cutoff and clipping:
the reference field is absolutely continuous along kinetic
characteristics with bounded finite-rate right side, all parameter
averages have finite weighted mass, and the literal source has an
ordinary time density. Differentiating the two domain edges gives
precisely the displayed two fluxes. No third boundary appears. HEB's
conditional contradiction and its warning against the whole-window
substitute both check. This audit does not establish the premise HEB7
or the final assembly of the inherited target reduction.

## Outcome

IAA pays the actual native-error current and gives a valid enlarged-
profile pure-bit estimate. OAH improves the latter to a same-weight
actual-current bound through a legal one-sided anchor hinge. HEB gives
the exact evolving balance and a correct sufficient timewise gate. Their
faces, exact laws, complete receiving tails and stated cutoff order
survive this review. The reference-row lower bound in section 7 is
open, and the unrestricted authoritative target remains unresolved.
