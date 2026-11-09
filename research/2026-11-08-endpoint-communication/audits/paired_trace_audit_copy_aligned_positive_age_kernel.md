# Independent audit of copy-aligned positive source ages

Date: 2026-11-09. Reviewer: /root/paired_trace.

CANDIDATE_VERSION: `../notes/copy_aligned_positive_age_kernel_clock_and_transfer.md`,
Git blob `8d7628339d889c1fb8b759d78be4474338b9de7e`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: separate-agent reconstruction of the
actual path weight, directed source identity, diagonal count-martingale
change of law, all four copy faces, and fixed-horizon raw-decoder scope.
The candidate was read completely and its hash checked. The complete RTC,
BCM and CST sources were read at their cited versions. This audit does
not duplicate the previously reviewed stable-copy construction in SFC;
its compatible reflected-copy balance is retained as an explicit input.

SCOPE_CHECKED_AND_NOT_CHECKED: CAP1--CAP18 as the displayed auxiliary
construction. Its fixed-horizon source and decoder constants are retained.
No uniform long-history fidelity bound, favorable copied-current sign,
physical-to-copied decoder transfer, or target solution is certified.

VERDICT: NO_GAP_FOUND in that stated scope.

## 1. Directed differentiation gives exactly the claimed phase source

For
\(W=b+\kappa^{-1}\sum_{s\le t}a(\tau,t-s)\),
physical differentiation of the actual path weight gives the continuous
coefficient
\(b_t+\kappa^{-1}\sum_{s<t}a_u(\tau,t-s)\), and a source increment
\(\kappa^{-1}a(\tau,0)\). Horizon differentiation gives
\(b_\tau+\kappa^{-1}\sum_{s<t}a_\tau(\tau,t-s)\).
In a product with a phase test, the simultaneous source increment
multiplies the true POSTvelocity value. Thus, writing
\(r=a_u-a_\tau\), the directed phase source before collecting terms is
\[
 (b_t-b_\tau)\mu_t
   +\int_0^t r(\tau,u)\nu_{t-u,t}du
   +a(\tau,0)\mathcal A_t^\Gamma.
\]
Since
\[
 b_t-b_\tau=-a(\tau,t)+\int_0^t a_\tau(\tau,u)du
           =-a(\tau,0)-\int_0^t r(\tau,u)du,
\]
this is CAP4. Its spatial projection is CAP3 because the genuine source
changes neither position nor the immutable tag. No future-conditioned
quantity has been placed inside a compensator: the cohort is the actual
source-event disintegration stipulated in the statement.

For \(a(\tau,u)=f(\tau+u)\), the derivative \(r\) vanishes. Positivity and
\(\int f\le1-\theta\) give the ordinary floor \(b\ge\theta\). The full
phase source remains \(f(\tau)(\mathcal A_t^\Gamma-\mu_t)\), with both
signs of unit mass before multiplication. This verifies CAP6--CAP7.
The spatial reaction cancels; the phase source does not.

## 2. The diagonal martingale and its actual new row

On \(t+\tau=L\), the deterministic compensator of the counted term is
\(\int_0^t f(L-s)ds\). Therefore CAP8 is exactly a compensated counting
martingale. Its jumps are \(f(L-s)/\kappa\), and its lower bound is
\[
 W_t^L\ge1-\int_0^t f(L-s)ds\ge\theta.
\]
The fixed constant source intensity, in the filtration retaining the
initial tag, gives \(E[W_t^L\mid I]=1\). The counting martingale isometry
gives
\(E|W_t^L-1|^2=\kappa^{-1}\int_{L-t}^L f(r)^2dr\).
This proves CAP9 without any endpoint/source-count independence.

For a test of the joint tagged endpoint, pushforward contracts total
variation mass. Hence its variation is at most \(E|W_t^L-1|\), which is
bounded by the square root of the preceding variance. This gives CAP10
with its stated no-half convention and survives any common observation.

The change-of-law formula CAP11 has the correct normalization. Under
terminal density \(W^L\), a marked source atom has likelihood factor
\[
 \frac{W_{s-}^L+f(L-s)/\kappa}{W_{s-}^L}.
\]
Its old compensator is \(\kappa\Gamma_s(dw)ds\); the new source
compensator is consequently
\(\kappa\Gamma_s+f(L-s)\Gamma_s/W_{s-}^L\). Non-source atoms have no
likelihood jump. Adding the unchanged part of the original row gives
exactly CAP11. The terminal density is a true positive martingale, so
this is a genuine change of path law and keeps the complete initial
joint law unchanged.

If \(\Gamma_s\) is even, the increment row stays even and the changed
finite symmetric-truncation first moment is zero. There is no introduced
continuous martingale. Compact support and uniform density domination
by a finite stable channel bound the new row above, with the stated
\(\theta,\|f\|_\infty\) and source constants. Its old lower floor remains.
For a noneven source these evenness and zero-drift consequences are
unavailable; the positive population identities themselves remain valid,
exactly as the candidate distinguishes.

## 3. The complete current has no omitted reaction

After the compatible independent reflected copy, directed differentiation
acts both on the copy kernel and on the explicit horizon dependence of
\(W\). The latter is precisely the derivative computed in Section 1.
The spatial source vanishes for CAP5, so the copied densities satisfy
the conservative directed balance with their genuine physical-plus-copy
flux. The quadratic perspective therefore gives CAP12. No fixed-age
refit term has been dropped; the population itself changes with horizon.

At each fixed smooth \(f\), the path weight is bounded by a constant
multiple of \(1+N_T\). Its physical finite variation is also controlled:
on a fixed rectangle its continuous derivative has magnitude bounded
by \(C_f(1+N_T)\), and its source jumps are bounded by
\(\|f\|_\infty/\kappa\). The constant retains \(\|f'\|_\infty\) and the
physical horizon. This supplies the fixed-profile source-variation
input in the inherited weighted local-flux construction; a bound on
weight size alone is not being used as an unproved flux theorem.
True postsource velocities and bounded source marks remain in that
construction. At orders \(\sigma\le1\) no full first velocity moment
is substituted for its local signed-current realization.

Since \(Dw=0\), integrating \(D(E_f-E)\) gives the physical terminal
face minus the physical initial face, plus the lower-copy face minus
the upper-copy face. These are exactly CAP13's four terms. A later
block has a nonzero initial face in general, and it is retained.
The perspective is 1-Lipschitz in colored total variation. Each face
has weighted length at most \(1/a\), so CAP10 yields
\[
          |\mathcal W_{f,w}-\mathcal W_w|
                  \le4\|f\|_2/(a\sqrt\kappa).
\]
This is a bound for the complete SIGNED integrals, uniformly in the
lower-copy horizon; it is not a positive-part estimate.

For the physical lower face, approximate-identity convolution recovers
the physical Bayes information of any finite tagged measure. One proof
uses continuous bounded approximations to the physical posterior in
the variational characterization of squared-loss risk. Also, for fixed
\(f\), the actual population changes continuously in total variation
as \(\tau\downarrow0\): the expectation of the absolute weight difference
is bounded by \(C_T\|f'\|_\infty\tau\). The perspective Lipschitz bound
and dominated convergence justify the asserted true zero-copy face.
No physical Lebesgue density is required.

## 4. Long age and long history remain real costs

At \(t_1=t_0+H-\tau_0\), all mass contributing to
\(A_f(t_0,H)\) has \(r\in[H,H+t_0]\). In the fine-copy population at
\((t_1,\tau_0)\), the same mass has age \(r-\tau_0\ge H-\tau_0\).
This proves CAP15 whenever these times lie in the supplied actual
history. Cauchy--Schwarz on the interval of length \(t\) proves CAP16.
Thus on a fixed physical horizon an arbitrarily small \(L^2\) norm
forces a small cohort mass. An order-one broad cohort with very small
\(L^2\) norm necessarily draws on a long source history.

CAP14 itself permits a later short block after such a long history,
because its initial face is estimated by CAP10 instead of set to zero.
But its raw-profile source and curvature constants have not thereby
become uniform in the length of that history. The candidate explicitly
retains this distinction. In particular the diagonal martingale tilt
is a separately identified actual law, not a license to move an old
curvature budget to that tilted law.

## 5. Reconstruction of the fixed-horizon raw-decoder estimate

On RTC's actual TSC law, write \(\mathcal C_t\) for its paid nonnegative
absolute curvature. Positivity and \(b\le1\) give
\[
 E\int_0^T W_{t,\tau}\mathcal C_tdt
 \le E\int_0^T\mathcal C_tdt
   +\frac{\|f\|_\infty}{\kappa}
      E\sum_{s\le T,\ \mathrm{source}}\int_s^T\mathcal C_tdt.
\]
Apply RTC's conditional cumulative curvature estimate AFTER each true
source birth, and then its even-bump dominated birth-deficit estimate.
The last expression is at most
\(C_T(1+\|f\|_\infty)\alpha\). Curvature at the source time itself is
never assumed paid. This proves CAP17 in precisely its fixed-horizon,
fixed-source scope.

The corresponding conditional height and spare-moment estimates are
applied in the same manner. The incoming source velocity has the old
law's stable maximal tail by constant-rate compensation; the bounded
mark and the actual postbirth increments preserve that tail on the fixed
horizon. Averaging the positive age mass, which is at most one, yields
the required cohort tail. RTC's same deterministic receiving decoder
then gives CAP18, uniformly in the copy parameter used in the weight.
The ordinary floor pays the uncopied old-weighted posterior refit by
RPF's joint componentwise domination, with its explicit \(1/\theta\).

The verified output is a positive family with cancelled spatial directed
reaction, a finite full-phase directed clock, a complete signed-current
comparison, and a paid physical decoder at each fixed horizon. A
favorable bound for the full copied current or its full-phase source
response is still absent. No mathematical resolution is inferred from
this auxiliary interface.
