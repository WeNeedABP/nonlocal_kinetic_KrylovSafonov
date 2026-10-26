# A global velocity pair-log budget and a revised signed interpolation question

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: proved global time budget; the signed interpolation in GPL4 is
refuted by the later tiled construction cited there. The global budget is a consequence of the critical-cusp mechanism
already used locally in CPL, here without posterior spatial reselection.

## GPL1. Actual bounded-jump pair setup

Let 0<sigma<2 and d>=1. Consider two independent copies of an actual
conservative kinetic approximation with zero velocity drift and retained
velocity increments |w|<=1. At each current time and phase state their
predictable velocity kernels satisfy

    lambda |w|^(-d-sigma)<=k_i(t,w)<=Lambda |w|^(-d-sigma),
    k_i(t,w)=k_i(t,-w),       0<|w|<=1.

The coefficients may depend on each copy's complete phase state. The
spatial drift is the actual kinetic drift and does not enter the test
below. No common-clock conditional-iid transfer is needed: use independent
copies of the actual one-coordinate law. Assume its nonexplosive
bounded-test Dynkin construction, with all retained small jumps down to
zero. If the construction uses a finite small-jump cutoff delta, first
fix epsilon and pass delta to zero. At finite delta the tail logarithm is
cut off by log(1/delta); GPL2.1 is not uniform when epsilon is much smaller
than delta. For fixed epsilon, the uniformly bounded Hessian of psi_epsilon
controls the discarded generator part by C_epsilon delta^(2-sigma).
The usual second-moment localization justifies the unbounded test below.

Write A=V_1-V_2 and let the initial velocity second moments be finite.
For 0<epsilon<=1 set

    psi_epsilon(A)=(epsilon^2+|A|^2)^(sigma/2).

## GPL2. Pointwise lower bound for the critical cusp

There are positive constants c,C depending only on d,sigma such that
the actual pair generator obeys

    L_pair psi_epsilon(A)
      >=c lambda log_+[1/(epsilon+|A|)]-C Lambda. (GPL2.1)

Here is a uniform proof. Put r=epsilon+|A|. On |w|<=c_0 r the negative
part of the centered second difference is bounded by
C r^(sigma-2)|w|^2; this follows from the Hessian of psi_epsilon and the
comparability of epsilon+|A+theta w| with r. Its integral against the
upper stable kernel is bounded by C Lambda. The remaining intermediate
annulus |w| comparable to r has centered difference bounded below by
-C r^sigma and therefore also contributes at worst -C Lambda.

Choose a fixed large constant C_0. If C_0 r<=|w|<=1, then
psi_epsilon(A+w)+psi_epsilon(A-w)-2psi_epsilon(A)
is at least c |w|^sigma: both shifted magnitudes dominate |w| and the
subtracted central value is at most C r^sigma. The lower kernel on this
annulus therefore gives c lambda integral_(C_0r)^1 d rho/rho.
This proves GPL2.1 when r is small. When r is bounded below, splitting
at a fixed small radius and using the same Hessian/annulus bounds gives
the uniform lower bound -C Lambda; the requested logarithm is then
bounded. Sum the two one-coordinate contributions. Increment evenness
justifies the centered differences; pairwise kernel symmetry is not used.

## GPL3. The actual global-marginal time integral

Let rho_t be the global velocity probability marginal of the actual
conservative one-coordinate law, after integrating over position. Apply
Dynkin to psi_epsilon(V_1-V_2). The endpoint is bounded by

    E psi_epsilon(A_t)<=C[1+E|V_1(t)|^2+E|V_2(t)|^2],

and the retained velocity second-moment rate is at most C Lambda. Thus
for 0<=T<=1,

    integral_0^T integral rho_t(dv)rho_t(dw)
                    log_+[1/(epsilon+|v-w|)]dt
      <=C_(d,sigma,lambda,Lambda)
                    [1+E|V_1(0)|^2+E|V_2(0)|^2].      (GPL3.1)

Let epsilon decrease to zero and use monotone convergence. This proves
the same estimate for log_+(1/|v-w|), with the value +infinity on the
diagonal. The source is therefore finite for almost every physical time,
even if the initial velocities coincide.

The stopped Dynkin proof also applies up to the minimum of the two actual
localization/killing times, with an explicit compatible frozen endpoint.
For ordinary stopping after a retained jump, keep that stopped velocity.
For big-jump killing before applying the large mark, adjoin a frozen state
which records both PRE-KILL retained velocities; the killing transition
leaves psi_epsilon unchanged and disables all subsequent evolution. Its
generator is the retained pair generator before death and zero afterward.
This is a compatible killed-generator construction, not an application of
ordinary optional stopping to a possibly infinite-moment large-jump
endpoint. The same construction preserves the second-moment bound. For
independently killed copies this yields the unnormalized version

    integral_0^T integral rho_t^kill(dv)rho_t^kill(dw)
                         log_+(1/|v-w|)dt<=C.           (GPL3.2)

One does not normalize by the possibly small surviving mass. In
particular, a big-jump killing construction keeps the original
characteristics before the killing event and does not apply the killed
large mark to the frozen endpoint. GPL3.2 is not a survival-conditioned
probability estimate.

## GPL4. A concrete positive interpolation target left open by FQM

Return to d=1, 0<sigma<1, constant spatial mass and mean, and the full
quadrant potential U_full and shape energy D_sigma of FQB/FQM. For a
posterior field pi_a on a circle of mass M let

    pibar=M^(-1)integral_a pi_a da,
    G(pibar)=integral pibar(dv)pibar(dw)log_+(1/|v-w|).

The scaled FQM sequence has G(pibar_N) of order at least log N because
all its velocities lie in an interval of size O(N^(-kappa)). Hence FQM
does not refute a strengthened interpolation estimate of the form

    integral_a integral_v pi_a(v)(U_full)_-(a,v)dv da
       <=eta D_sigma(pi)+C_eta[1+M+M2+G(pibar)],        (GPL4.1)

with the appropriate fixed-M normalization. Equation GPL4.1 was proposed
as a research question, NOT a proved theorem. The later tiled construction
in tiled_quadrant_global_log_obstruction_20261025c.md refutes it as well:
global velocity concentration, moments and shape energy can all remain
bounded while the selected negative part diverges. GPL1–3 remain valid
positive time budgets; their combination with shape alone is insufficient.

A positive proof would still have to keep the global law in GPL3 matched
to the actual law in the functional, address killed mass normalization,
and separately handle variable mass/mean, arbitrary radial source
coefficients, and the limit/interface requirements of the exact target.
