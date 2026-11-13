# Independent audit of the common outer-age logarithmic transfer

Date: 2026-11-13 UTC. Reviewer: /root/native_communication.
Exact source reviewed: **COA version 2**,
95ecaa663cc488b753332e8e9116370f789bb594,
notes/common_outer_age_logarithmic_current_and_birth_cancellation.md.

Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

This audit certifies the actual common-age mixture, its complete
parameter/source ledger, the same-classifier fine budget, the scalar
transfer with its correctly normalized residual, and the full homogeneous
chronology calibration. It does not certify a bound on the upper-scale
loss or identify the instantaneous negative forms with actual recent-law
jump energy. The original target remains unresolved.

## 1. Exact dependencies inspected

I read COA v2 in full and independently reconstructed its formulas.
I checked the relevant inputs against:
- RMC v1, 762bf747fe17cc3616d92d77489f8cb7b2b9f32b, especially its
  actual mild source, uniform two-leg comparison, and genuine seed sign;
- STB v2, 8a30f8d9d82ae97508e65ba65730ba696582dc91, in full, and its
  exact audit 6ca2ffc47079e6c33f76a212b1e40f537319f374;
- LKB v2, 370bddce4075afc00690479bd4b027b43a1d878c, in full, and its
  exact audit 3070a4c3f93825de26c2248d0840d8c8b45f549d;
- SAC v1, 8cb7aba2f85ab5f2476d59afb802e22eeabde1df, especially
  SAC18--23;
- PCB v1, baf9ee27beb960309a751597b31b319747d9d51a, especially
  PCB17--25.

I had separately audited the frozen RMC source at
51fa281c733e0d6c85c4278628f305076313fd9e. That earlier audit is not
altered or enlarged here.

## 2. The actual mixture has one common outer age

At fixed positive Z,h, every inner member has
\[
 \nu_{\ell,h}(c)=e^{-c/h}\mu_c
       +\int_0^c h^{-1}e^{-a/h}B_\ell(c-a)P_{c-a,c}\,da,
 \qquad \nu_{\ell,h}(0)=\mu_0.
\]
The same h occurs throughout the inner integral in r. Averaging the
fixed-parameter forward equations therefore gives exactly
\[
 (\partial_c-A_c^*)\bar\nu_{Z,h}
       =(\bar B_Z-\bar\nu_{Z,h})/h,\qquad
 \bar\nu_{Z,h}(0)=\mu_0.
\]
No rate-weighted mixture was substituted. If the inner ages differed,
this equation would not follow; COA explicitly avoids that case.

The family is actual in the required sense. For each fixed inner scale
the positive path weight is the genuine marked-count weight of SAC,
with the unchanged full future continuation. One can first sample a
latent inner r and then use its actual marked construction. Integrating
those laws gives the displayed positive mixture. It does not require
adding all channel intensities to the physical generator. Overlapping
markings, if used, are merely an alternative coupling of the same
family. Their rates are not summed.

The finite upper range ell<=A tau_*^(1/sigma) is structural. STB's
audited extension decreases the channel-designation prefactor by a
constant depending on that range, so every original completion remains
inside the reserved margin. All full physical marks remain.

The varying h(tau),Z(tau) specify a family of fixed-parameter actual
weights evaluated at c=L-tau. They are not silently interpreted as
a single physical process with a different time-dependent age hazard.

## 3. Complete reverse derivative and all edge terms

At fixed c,Z, differentiating the common exponential age gives
\[
 h\partial_h\bar\nu
 = (c/h)e^{-c/h}\mu_c
   +\int_0^c(a/h-1)k_h(a)\bar B_Z(c-a)P_{c-a,c}\,da.
\]
The seed derivative is present. At fixed c,h, the normalized scale
average gives
\[
 \partial_Z\bar\nu=(\nu_{\ell_Z,h}-\bar\nu)/Z.
\]
Since Z'=-1/tau, its contribution to the reverse Brier envelope is
\[
 [R_{\rm rec}-{\rm Loss}_v(\nu_{\ell_Z,h})]/(\tau Z).
\]
Its sign agrees with COA5. There is no additional inner ell derivative:
ell_r is fixed at each r, and its moving upper edge has just been counted.

The physical derivative at fixed h,Z contributes the complete actual
TBC current and the source/death term
\[
 [R_{\rm rec}-{\rm Loss}_v(\bar B_Z)]/h.
\]
Adding h'partial_h and Z'partial_Z yields COA5 exactly. Every loss in
that formula uses the same CURRENT recent posterior v. The original
birth S remains observed, whereas the later source times and inner
r remain latent.

At positive parameter floors the signed coefficient measures have
finite variation. In particular the h derivative is controlled by a
constant multiple of an age-2h weight as in RMC, and the Z derivative
has finite mass at the fixed positive Z. The paired TBC convention
and full natural tails are unchanged.

## 4. The fine estimate is a single-classifier calculation

I checked the application of STB before invoking any risk inequality.
At each z, its deterministic spacetime classifier is the same for
every inner r. The actual source changes only velocity, retaining
the parent's time, position, S and I. Its bad-parent indicator is
therefore independent of r before the subsequent continuation.

The true source/horizon integral has the form
\[
 \int_L\int_0^{L-\tau} k_{h_z}(a)
       E_{\mu_{L-\tau-a}}
       1_{\{D_{\rm birth}>b\alpha z\}}\,da\,dL.
\]
The normalized inner-r integral has already become one. Change
variables to birth age c_0=L-tau-a at this FIXED z, enlarge the
nonnegative ranges, and integrate k_h over a. Its mass is one.
Only then integrate z. The result is the ordinary same-law layer cake
\[
 (b\alpha)^{-1}\int E_{\mu_{c_0}}D_{\rm birth}\,dc_0\le C.
\]
There is no independence claim involving a count and a decoder error.

The receiving beta moment is uniformly bounded over the fixed inner
scale range. The actual full-path moment from STB gives the displacement
error C_A(h_z^beta+tau_z^beta), whose separated-level tail is summable
when h_z<=C exp(-eta z). The seed is the ordinary continued law and
uses the same classifier at its current spacetime point.

Taking Bayes risk below THIS ONE classifier proves COA4. It does not
use the false upper concavity inequality for separately refitted risks
of mixture members.

For the same F or U, at each fixed z,h_z, integrate the uniform
PCB21/SAC19 fidelity in L and then average inner r. This gives C_A d_j
per z and hence C_A d_j M on the finite fine range. The fields and
their actual laws are not changed. This statement is integrated in
the horizon; it is not an instantaneous work-density estimate.

## 5. Uniform observed comparison and the exact initial seed sign

RMC6 compares each true additive descendant with its instantaneous
source by C min(1,a/tau) in colored output variation. Its proof uses
two actual full focal legs, one starting from V+w and the other from V,
followed by the scale-invariant comparison of (tau+a)w with tau w.
The bound is uniform in the inner ell; no receiving row is replaced
by the original parent row in that comparison.

Average this estimate over r before integrating the common age.
The integrated source error is C h/tau. The separate seed has colored
variation at most 2e^{-c/h}. This proves COA6.

The homogeneous Brier functional is Lipschitz in colored L1 variation
because its two partial derivatives are squared losses bounded by one.
Thus the same estimate applies to
E=R_rec-R_ins.

At c=0, the actual recent law is exactly mu_0. The instantaneous
mixture output is its original output plus an independent additive
mixture with the specified fixed law. Data processing gives
\[
 E(L)=B(\mu_0H_L)-B(\bar B_Z(0)H_L)\le0.
\]
Only this genuine first-birth endpoint is used. There is no ordering
claim for an intermediate seed/source mixture.

The instantaneous source matches LKB exactly:
\[
 \tau\ell_0=A\tau\tau_*^{1/\sigma}=b,\qquad
 \tau\ell_Z=A\tau^{1+1/\sigma}=a.
\]
Its posterior is its OWN u. COA8 is an identity of two scalar risks;
it does not identify u and v.

## 6. The normalized residual has only endpoint cost

Write Gamma=1/(tau Z). LKB gives
\[
 dR_{\rm ins}\le(C_1+\Gamma)R_{\rm ins}\,d\tau
       +[\sigma L_{\rm hi}^{ins}-\kappa_0L_{\rm lo}^{ins}]
                           \Gamma\,d\tau
       -c_1D_{\rm ins}\,d\tau .
\]
Substitute R_ins=R_rec-E and dR_rec=dR_ins+dE.
This gives COA9, including the essential term
\(-(C_1+\Gamma)E\,d\tau\).

For W=e^{-C_1 tau}Z,
\[
 W'/W=-C_1-\Gamma.
\]
Consequently
\[
 W[dE-(C_1+\Gamma)E\,d\tau]=d(WE)
\]
exactly. The previous bare-dE logarithmic cost is absent here because
the matching coefficient times E is retained.

On a fine strip buffered away from c=0, h=epsilon tau/(1+Z) gives
\[
 |E|\le C\epsilon/(1+Z)+C e^{-c(1+Z)/\epsilon}.
\]
Thus W|E|<=C epsilon at the fine endpoint, after a harmless adjustment
for epsilon<=1. At the coarse endpoint E<=0 has the favorable sign.

The same reasoning applies to an additional scalar nonnegative clock
A_clock only if the proposed bound really uses R_ins: substitution must
then keep the matching -A_clock E. Multiplying by the full integrating
factor again produces an exact endpoint derivative. If its total clock
is bounded by K on selected good horizons, the fine cost is at most
C e^K epsilon. No intermediate bound on an unpaired rough-clock
product with E is being asserted.

All L_hi^ins, L_lo^ins and D_ins remain on the INSTANTANEOUS
ordinary-parent experiment. Their exact forms use its current mixture
predictor. The valid scalar inequality does not turn D_ins into the
recent population's actual predictable jump square.

## 7. Precise scope of the native work budget

The d_j/h input supplied by PCB17--25 is instantaneous-in-time work
under the ACTUAL RECENT population, integrated over the physical
horizon and the original birth measure. It is not a newly established
curvature trace under the separate instantaneous birth prior bar B_Z.

With that interpretation, averaging the common-h family gives the
same C_A d_j/h bound. Since W is comparable to Z and
d tau=-tau dZ, its coefficient-one weighted integral is
\[
 C_A{d_j\over\epsilon}
       \int^{M} Z(1+Z)\,dZ
 \le C_A d_j M^3/\epsilon .
\]
After removing classical errors in their fixed-alpha order, choosing
epsilon=M^{-q}, M=alpha^{-rho}, rho<1/(3+q), makes this vanish.
The fine-field correction alpha M also vanishes and M stays within
STB's range c_f/alpha.

This pays only the identified nonnegative recent-law work or work
already proved on its stated actual measure. It does not pay
L_hi^ins, transfer an arbitrary posterior, or identify the laws of
the negative forms in the preceding section.

## 8. Homogeneous chronology with every physical mark retained

For the separate ORIGINAL constant even stable law, adding a velocity
w at birth r shifts the later state at c by ((c-r)w,w). All later Levy
increments have the same complete law and remain in the continuation.
After the ballistic observation, the added shift is
(tau+c-r)w. This proves COA11 exactly.

The chosen admissible Gamma_l marking is only a designation within
the original homogeneous stable measure; it is not a replacement of
that measure by a finite-activity model. No Student natural-law
claim is needed in this calibration.

The auxiliary output convolution law is therefore
\[
 M=e^{-c/h}\delta_0+\int_0^c k_h(a)\Gamma_{(\tau+a)\ell}\,da.
\]
Along c=L-tau with h,ell fixed:
- the seed derivative is \(h^{-1}e^{-c/h}\delta_0\);
- the moving upper age endpoint contributes
  \(-k_h(c)\Gamma_{L\ell}\);
- integration by parts in a supplies the opposite upper edge,
  \(-h^{-1}\Gamma_{\tau\ell}\), and
  \(h^{-1}\int_0^c k_h(a)\Gamma_{(\tau+a)\ell}\,da\).

Their sum is exactly
\[
 \partial_\tau M=(M-\Gamma_{\tau\ell})/h.
\]
The current of the ordinary factor mu_c H_tau is separate; this
display computes the auxiliary convolution contribution and does
not discard that ordinary current.

At a fixed positive tau floor and c bounded away from zero,
Taylor expansion in age gives
\[
 (M-\Gamma_{\tau\ell})/h
       \longrightarrow\partial_\tau\Gamma_{\tau\ell}
 \quad\hbox{in L1}.
\]
The first exponential age moment is h up to an exponentially small
upper-edge correction. The second scale derivative has L1 norm
C/tau^2, so the remainder is O(h/tau^2); seed and edge terms vanish
exponentially after division by h. Thus the source chronology
really reconstructs the instantaneous dilation, even though
tau+c-r is fixed along each single original birth.

## 9. Audit boundary

COA is a valid common-outer-age realization and normalized scalar
transfer of LKB. It fixes the source and moving-parameter accounting
and supplies a constant actual-family fine budget.

The precise unresolved term remains
\[
 \sigma L_{\rm hi}^{ins}-\kappa_0 L_{\rm lo}^{ins}
                          -c_1\tau ZD_{\rm ins}
\]
on the SAME instantaneous mixture predictor, or a genuinely different
native argument with its actual age and row commutators retained.
No favorable sign, tight risk clock, or vanishing upper error for that
quantity is certified here. The original Holder target is not resolved.
