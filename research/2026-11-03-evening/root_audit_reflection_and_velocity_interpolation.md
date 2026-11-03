# Root audit of reflection regularity and the velocity interpolation proof

Date: 3 November 2026. Reviewer: /root.
Sources:
- counter_coordinate_reflection_holder.md,
  f2a66a35848715c473ec6dbdd1126d4cbf7a92a5 (VRH).
- counter_velocity_to_spatial_holder.md,
  4369b44379c4f9cd1d0c30fc3977f2fce97babfa (VSI/CIR).
- inherited velocity_modulus_interpolation_20261025.md,
  5ac0e9e16884740a83678312b98953d597b4e08d (VM25), read completely.

Verdict: NO_GAP_FOUND in VRH1--7 and VSI1--6/CIR1--2. VSI supplies a
different envelope proof of an implication already established by VM25;
it is not expanded unrestricted regularity scope. CIR is the explicit
central-inversion proper-class application, and its additional symmetry
is indispensable to the velocity estimate presently proved.

## Ordinary parabolic input, with exact finite marginal rows

After scaling a nonzero velocity gap to one, the small-mark paired
second response of |D|^beta is O(beta |w|^2). On the remaining marks,
the logarithmic bound for |r^beta-1| is integrable near both receivers
that hit zero and at infinity for fixed beta_0<sigma. This proves the
uniform O(beta) full paired-action bound and the stated omitted-mark
error. Its absolute value is not incorrectly taken on first increments.

The common source removes marks z+D and z from the two independent
marginals and places them simultaneously, making the receiving gap
zero. Integrating either coordinate restores precisely its removed
subdensity. The correction to the gap power is
|D|^beta-|z|^beta-|D+z|^beta, at most -|D|^beta on the chosen ball.
Its rate is at least c lambda |D|^(-sigma). The remainder need not be
even; only the complete restored marginal rows are used in the paired
power bound and the ambient-cutoff estimate.

For each fixed gap cutoff eta, all chains have finite rates at positive
mark cutoff epsilon, and the common channel is bounded on the stopped
gap range. The strict negative power drift pays expected stopped time.
A smooth nonnegative ambient cutoff pays actual velocity exits, and the
time face is paid by E tau/T_0. The actual post-exit gap is nonnegative
and integrable under the stable beta moment; it is retained in Dynkin.
On the gap face, the fixed classical test has its individual compact
continuity modulus. Its omitted generator tends to zero at fixed eta.
Taking epsilon to zero before eta, without passing any path law, gives
VRH13. The same marginal maximal estimate gives VRH15 with all exits
and source terms present. No raw-Borel density or uniqueness is used.

## Exact reflection sources and their scope

The true outer velocity tail is bounded before extending the inner
extremal inequalities from a.e. sources to actual sources. The bounded
cutoff exterior is then restored. Coordinate reflections preserve the
isotropic Pucci class; the solution identity makes the reflected time
and spatial derivatives equal, so sign averaging cancels transport.
For CIR, the two sources v and -v already give this cancellation. The
enlarged radii in CIR leave the required ordinary parabolic buffer for
the later velocity premise, with constants independent of the solution.

VRH's multiple wells have genuine mirrored optimizers because BOTH the
localized solution and penalty obey the same reflections. Localizing
the optimizers at distance at least 3rho from coordinate planes pays
the possible penalty cusps. Small marks use the local Hessian and large
marks use gamma-growth below sigma. The nonnegative complete receiving
slack has the favorable sign. All mirror contacts consequently give the
coercive upper/lower Hamiltonian inequalities with the stated signs.
Their linear-cone comparisons and the earlier fixed-x time estimate give
the claimed spatial exponent. Contacts can be taken strictly before the
top time and then extended to its trace; no endpoint derivative equality
is required beyond the ordinary interior contact argument.

## The nonsymmetric single-well interpolation

For VSI, the well center lies within rho of v_0 and the actual optimizer
lies within r=eta rho of that center. The exponent gap
gamma-beta>=sigma/4 makes these constants uniform for beta<=beta_0.
The complete penalty action is O(B r^(beta-sigma)); its favorable
receiving slack is retained before applying this bound.

The optimizer uncertainty gives exactly
m_t+a.grad m-r|grad m|<=F and n_t+a.grad n+r|grad n|>=-F.
The upper equation propagates by a supremum over the past ball of
radius rh; the lower propagates by an infimum. This is the correct
orientation of the two first-order comparisons. The stated expanding
radial barrier, or its smooth approximation and a small positive time
slope, proves it without a stochastic endpoint argument.

Choosing a_+ and a_- as in VSI12 makes the two PAST ball centers
identical. Their common diameter is eta times the original pair scale.
The true uncertainty is therefore passed to a smaller same-time
oscillation, rather than deleted. With h=kappa(eta rho)^sigma the
penalty source integrated over h costs O(B rho^beta).

The recursively enlarged spatial radii and earlier times stay within
the fixed stated margins. Their total increments are geometric with
ratio eta^(sigma/(1+sigma)). For the individual classical function,
the final oscillation tends to zero uniformly on that compact patch.
Summing yields the exact factor
(2kappa)^(-beta/q) eta^(-sigma beta/q)/(1-eta^(beta/q)).
The large-separation bound retains the exponentially small threshold;
its power cancels as stated when eta=exp(-1/beta). Thus the uniform
small-beta claim does not hide an unbounded coarse-scale constant.

A single-center cone along x+v_0h has earlier uncertainty radius rh.
The already proved spatial exponent pays (rh)^(beta/q) at the same
order as r^beta when h=kappa r^sigma. This verifies the general
temporal consequence. CIR additionally has the ordinary parabolic
fixed-position time exponent from its averaged equation.

## Provenance and remaining obligation

VM25 already proved the velocity-only-to-joint implication for the full
class, by literal finite-remainder characteristic comparison and a
transport rectangle. Its beta dependence can likewise be tracked with
an exponentially small auxiliary parameter. VSI/CIR now explicitly
records that prior scope; neither implication nor uniform-small-beta
constants are advertised as a first unrestricted reduction.

The central-inversion application gives a structural estimate for an
arbitrary position/time-dependent centrally velocity-even solution,
without imposing symmetry on its coefficient row. A general solution
need not have that symmetry. An occupation-weighted receiving-energy
estimate is not the uniform velocity seminorm premise, and the resulting
interpolation constant is not the sharp 1+O(alpha) contact constant.
The full target therefore remains unresolved.
