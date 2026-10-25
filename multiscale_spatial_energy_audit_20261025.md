# Whole review of the two-test multiscale spatial energy bound

CANDIDATE_VERSION:
`multiscale_spatial_energy_20261025.md`, repaired whole-file Git blob
`928b4617b9a1997b14ce6562fa6a8705e23d1843`, complete MSE1--MSE4.
The reviewer read the complete source and verified its bytes. The original
requested version was `1c4a69c05cfff888daf1e253b1a444b6afe3bcb3`; the
only change was the fixed largest scale in the normalized Riesz conclusion.

REVIEW_MODE_AND_ACTUAL_PROVENANCE:
Manual mathematical reconstruction by `/root/compactness_rigidity`, a
separate worker from the proof author. The reviewer shared the parent
research context, had previously reconstructed the VS barrier, and had
worked on different contact and multi-copy arguments. The reviewer did
not author either of the two tests in MSE. This was not a fresh-context
or formally independent certificate. During review the author reported
that another worker had independently noticed the same largest-scale
constant clarification; this report records the actual overlap rather
than claiming isolated discovery. No proof assistant was used.

SCOPE_CHECKED_AND_NOT_CHECKED:
Checked the exact inverse-velocity input; both finite-sum pair tests;
their full measurable-kernel generator estimates; the uniform endpoint
bounds; the stopped Dynkin signs; the infinite-scale limit; the critical
Riesz exponent; and the transfer to independently stopped surviving laws.
Also read and checked the optional sublinear barrier input used above
sigma one, though the main theorem does not require that improvement.

The actual-process existence and pre-stop compensator hypotheses remain
assumptions. The result is one-dimensional and requires the stated initial
velocity bound. No projected uniform integrability, arbitrary-set hitting
estimate, density bootstrap, or Holder theorem is included.

VERDICT: **NO_GAP_FOUND for the complete auxiliary theorem at the repaired
frozen version.**

ISSUES:
In the original version, the normalized global Riesz conclusion did not
explicitly fix the largest shell. With variable `r_0`, the region beyond
`delta_0=Lr_0^(1+sigma)` can cost
`max(1,delta_0^(-alpha))T`, so its constant need not be uniform in `r_0`.
The author repaired MSE4 by setting `r_0=1` there and retaining the more
general shell estimate in MSE2--3. The reviewer verified the replacement.
No other material issue was found.

MOST_FRAGILE_STEP_RECONSTRUCTED:

## 1. The exact inverse exponent is available at arbitrary common stops

For `A=V-W`, the actual difference jump measure is even and has bounds
`2lambda,2Lambda`; independent copies have no simultaneous jumps. The
VS positive-power test supplies a fixed `0<beta<sigma` and

\[
 L(\epsilon^2+A^2)^{\beta/2}
       \ge c(\epsilon+|A|)^{-\kappa},\qquad
 \kappa=\sigma-\beta>0.
\]

The stopped moment bound at an exponent strictly between beta and sigma
pays the test's endpoints, including velocity overshoots. The resulting
occupation bound is uniform in epsilon. Its nonnegative lower integrand
increases to `|A|^(-kappa)` as epsilon decreases. Monotone convergence thus
gives the endpoint exponent itself, rather than requiring a smaller
layer-cake exponent. It also proves that `A=0` has zero time occupation.
An additional common stopping time only reduces the integral and does not
require independence of the pair after that stop.

The optional SVB improvement is consistent: near exponent one the negative
centered-difference integral is `O(1-p)`, uniformly after normalization,
while a fixed distant annulus has positive contribution bounded below.
Taking `p<1` sufficiently close to one gives the stated positive barrier
above sigma one. The proof below only uses beta positive and below sigma.

## 2. Geometric summation controls the reciprocal high-pass test before taking its generator

Let `p=1+beta` and

\[
 H_N(D,A)=\sum_{j<N}r_j^p\Theta_{\delta_j}(D)
                              \frac{\chi(A/r_j)}A.
\]

Only scales `r_j<=C|A|` contribute. Since the primitives are uniformly
bounded and `sum_{r_j<=C|A|}r_j^p<=C|A|^p`, the function and its first
two A derivatives are bounded respectively by

\[
 C|A|^\beta,\quad C|A|^{\beta-1},\quad C|A|^{\beta-2}.
\]

Cutoff derivatives occur at scales comparable to `|A|` and satisfy the
same bounds. Separately, each summand has supremum `O(r_j^(p-1))`, so
`||H_N||_infinity<=C sum r_j^beta<=C`, uniformly in N and in all spatial
scales. The proof sums the test first; it does not sum N independent
absolute generator bounds with an unnoticed factor N.

At `A!=0`, split its centered jump integral at `|w|=|A|/2`. The small
part is controlled by the Hessian and has size `C|A|^(beta-sigma)`.
For the remainder, the amplitude bound at the base and the two receivers
gives `C(|A|^beta+|w|^beta)`, whose stable tail integral has the same size
because beta is below sigma. The actual pair coefficient is only bounded
above by `2Lambda`; no derivative of it appears. At A=0, H_N is odd as a
function of A, so its centered generator is exactly zero.

The transport derivative is exactly the nonnegative sum

\[
 A\partial_DH_N
    =\sum_{j<N}r_j^p\phi_{\delta_j}(D)\chi(A/r_j).
\]

Stopped Dynkin rearranges this integral into a bounded endpoint difference
minus the jump integral. Taking the latter in absolute value and using
the exact inverse-velocity occupation bound proves MSE2.6 uniformly in N.
No `p`-th velocity endpoint moment is inserted.

## 3. The compact velocity bump pays the missing low-relative-velocity part

The pair bump has a uniformly negative generator on a fixed narrow core:
small increments remain in a concavity ball, the positive part at other
increments is `O(gamma^2)`, and a fixed annulus lands outside its support
and gives a strictly negative contribution from the lower kernel bound.
Globally its generator is bounded by `Cr^(-sigma)`. Choose chi zero on
the smaller core and one outside the larger core. Since negativity holds
through its transition collar, constants can be selected so that

\[
 L\psi(A/r)\le r^{-\sigma}[-2c+C\chi(A/r)]
\]

at every A, including the collar.

For

\[
 F_N=\sum_{j<N}r_j^{p+\sigma}\phi_{\delta_j}(D)\psi(A/r_j),
 \qquad \delta_j=Lr_j^{1+\sigma},
\]

positivity and `phi_delta<=delta^(-1)` give
`0<=F_N<=L^(-1)sum r_j^beta<=C`. On the support of its j-th velocity
bump, `|A|<=2r_j`; hence the transport term has magnitude at most

\[
 C\frac{r_j^{p+\sigma+1}}{\delta_j}\phi_{\delta_j}(D)
       =\frac CLr_j^p\phi_{\delta_j}(D).
\]

Taking L large absorbs this into one half of the negative core term. This
gives the exact inequality in MSE3.4, with the high-pass sum already paid
by H_N. Stopped Dynkin then has the favorable sign

\[
 cE\int\sum r_j^p\phi_{\delta_j}(D)
 \le E F_N(D_0,A_0)-E F_N(D_\tau,A_\tau)
           +C E\int\text{high-pass sum}.
\]

The terminal F_N is nonnegative and is discarded only in this displayed
upper bound. Every test and combined generator is bounded for finite N,
although their separate derivative bounds can depend on the smallest
scale. This suffices for the finite-N stopped identity. The final bound
does not depend on N.

## 4. The scale sum gives the critical spatial energy

All integrands in MSE3.5 are nonnegative, so increasing N is justified by
monotone convergence. Put

\[
 \alpha=1-\frac p{1+\sigma}=\frac\kappa{1+\sigma}>0.
\]

For `delta_(j+1)<|D|<=delta_j`, the j-th term alone is bounded below by
a fixed multiple of

\[
 \frac{r_j^p}{\delta_j}
       =L^{-p/(1+\sigma)}\delta_j^{-\alpha}
       \ge c_L|D|^{-\alpha}.
\]

The last inequality uses the fixed scale ratio
`delta_j/delta_(j+1)=4^(1+sigma)`. At D=0 the summands grow like
`r_j^(-kappa)`, so the infinite sum diverges there. With `r_0=1`, the
complement of the largest spatial scale contributes only a structural
multiple of T to the truncated Riesz kernel. This proves the stated
critical, not merely subcritical, exponent.

For a surviving law, use independent copies including their individual
stopping rules, and stop the pair at the first of the two stops. Independence
before killing identifies the pair expectation with the product of the
two surviving subprobability laws at each deterministic time. The bounded
pair tests retain the actual stopping states, including exit jumps. No
derivative of a boundary-killed reference-law field is used; arbitrary
additional boundary stopping is therefore legitimate in this argument.

SOURCE_AND_HYPOTHESIS_CHECKS:

Read and reconstructed VS1--VS3 in `velocity_slab.md`, blob
`3f65b913c359299715b94c7002dc9d2f8d9a5619`, for the exact inverse-moment
input. Read the complete optional
`sublinear_velocity_barrier_20261025.md`, blob
`151c350cd656a8dbadee88bc50f1bc9d625b7c50`, and checked its positive-power
construction; its later FDC consequence is not needed for MSE. The two
new pair tests and every limiting exchange were reconstructed directly.

Constants retain the initial velocity bound R_0, the structural kernel
parameters, and the fixed chosen profiles and exponents. The processes
need not be Markov, but must have the displayed actual compensators and
bounded-test stopped identities. No pair symmetry, coefficient continuity,
forward density, posterior regularity, or free-flight substitution was
introduced. Finite positive-order Riesz energy is compatible with singular
continuous spatial measures, so the source correctly leaves projected UI
and the original target unresolved.
