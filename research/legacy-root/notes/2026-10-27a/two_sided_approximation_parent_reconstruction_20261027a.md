# Parent reconstruction of the two-sided viscosity approximation

Date2026-10-27. Reviewer /root, separate from author /root/viscosity_approximation.
Candidate source: two_sided_classical_viscosity_approximation_20261027a.md,
initial frozen blob244c51c84ec921d2d1a1f8e96b60ef8114eef889, plus the explicitly
stated affine-time strengthening below. This record is an independent written
reconstruction of the named interfaces. It is not formal verification.

## APR1. Sign reconstruction

The forward sandwich is M^-u-H<=Tu<=M^+u+H. Under
Ru(t,x,v)=u(-t,x,-v), T Ru=-R Tu and M^±Ru=R M^±u.
Thus the lower forward inequality becomes T Ru+M^-Ru<=H.
The upper forward inequality becomes T(-Ru)+M^-(-Ru)<=H.
The existing JSR lower-test smoothing theorem therefore supplies,
after undoing reflection and the sign, smooth a_0,b_0 with
Ta_0-M^+a_0<=H+tau and Tb_0-M^-b_0>=-H-tau.
Separate constructions suffice for these barriers; neither is asserted
to satisfy both inequalities. Compact-uniform convergence orders them
after opposite constant shifts. Far velocity patching costs O(M R^-sigma).

## APR2. Exact coefficient rather than a derivative bound

For delta=delta_j w, the mixed smooth remainder is
(theta p_eta(delta) -(1-theta)p_eta(-delta)). If delta>0,
this is delta theta beta(delta/eta). If delta<0, it is
delta(1-theta)beta(-delta/eta). At zero it vanishes.
Thus the actual scalar jump coefficient is
lambda+(Lambda-lambda)1_{|j|>epsilon}
 [theta beta(delta/eta)+(1-theta)beta(-delta/eta)].
Only one beta term is nonzero, giving the exact range[lambda,Lambda].
Because delta_j=delta_{-j}, increment evenness is exact. No pair symmetry
or radial smoothness is used. The derivative of p_eta may exceed one,
but it affects only the auxiliary nonlinear comparison constant.

For the two smooth barriers, replacing M by P loses at most
C||D_v^2g|| epsilon^(2-sigma)+C eta epsilon^-sigma.
Choose epsilon first and eta second. Their dependence on the barrier
jets does not enter the final source or solution bounds.

## APR3. One equation, comparison, and smooth existence

At a fixed approximation, let theta(z,r) decrease smoothly from one at
a(z) to zero at b(z), with a positive gap. At a the chosen nonlinear
diffusion is P^+a; at b it is P^-b. Exterior source terms A,B dominate
only the corresponding positive barrier residuals and vanish on the
interior target neighborhood. Therefore a,b are a subsolution and a
supersolution of the same equation, with the same source function q(z,r).

After y=x-tv, the stable baseline is a positive convolution evolution
with Fourier multiplier exp(-c integral_s^t |eta-r xi|^sigma dr).
It commutes with all y,v derivatives. The nonlinear remainder sees
only |j|>epsilon, whose total intensity is finite. A scalar cap makes
the remainder globally Lipschitz and bounded in BUC. At a point of an
ordered pair U<=V, all receiving increments are favorable; the central
difference costs at most a finite constant times(V-U)(z). Consequently
N+C Id is order preserving. Positive-semigroup Picard iteration proves
comparison with a,b. Their trap makes the cap inactive. Derivative
induction uses only the finite jump intensity, bounded nonlinear jets,
and the derivative-commuting evolution; the top derivative is linear,
so Gronwall supplies each C_b^k bound. The full baseline is integrable
on C_b^2 and gives the classical time equation.

There is one topology detail to make explicit in the candidate: bounded
original-coordinate jets alone do not make free transport strongly
continuous on BUC. Here it is repaired concretely. The nonconstant
phase parts of a,b have compact support. For large|v|, all shifted
receivers that meet that support have|j| comparable to|v|. Every phase
derivative of their integral contribution is O((1+|v|)^(-d-sigma)).
The residual fields A,B therefore approach spatial constants with these
uniform tails. After y=x-tv, truncate the velocity tails and use uniform
continuity on the remaining bounded-v region; the same argument applies
to each phase derivative. The needed time continuity in BUC^k follows.
This is specific to the constructed coefficients, not a general claim
about free transport. The author and separate reviewer are incorporating
this explicit repair into the proof and its audit.

## APR4. Exact-source strengthening

Before the final trapping equation, the original patched barriers have
Ta-P^+a<=H+3tau and P^-b-Tb<=H+3tau.
For t in[t0,t1], replace a by a-4tau(t-t0) and b by b+4tau(t-t0).
All velocity second differences stay identical, while the two unfavorable
transport residuals decrease by4tau. Consequently both barriers work
with H itself in the source construction. Their gap increases, and the
whole-space norm and approximation error worsen only by4tau|I|.
The source on the target neighborhood now obeys |h|<=H exactly.
For H=0 the approximants solve homogeneous original-class equations
there. This check does not require a forward extension past the time cap.

## APR5. Liouville and parameter openness

For an ancient continuous viscosity function with kinetic growth alpha<sigma,
clip at height C R^alpha on a backward box of radius R, leaving all values
at|v|<=2R unchanged. For receivers with|v|<=R, the only changed increments
have|j| comparable to R or larger. Their full contribution is bounded by
C R^(alpha-sigma), directly integrating the polynomial tail. The clipped
function remains a viscosity sandwich with this bounded source.

The approximation theorem transfers any fixed-order classical Holder
estimate to that bounded continuous function. Kinetic dilation by R gives
source and solution bounds O(R^alpha). With a known kinetic exponent beta,
the oscillation on any fixed compact box is O(R^(alpha-beta)); it tends
to zero for alpha<min(beta,sigma). Continuous trace handles the cap.
This supplies exactly the VNL premise of FVO. Its compactness proof retains
all intermediate tails at fixed order; no local limit is substituted.

A Euclidean classical exponent a yields a positive kinetic exponent by
restricting to bounded velocity boxes: beta may be chosen below
a min(1,sigma). Conversely a kinetic exponent yields a Euclidean one.
The normalized(2-sigma) convention is converted by simultaneous time and
space rescaling, uniformly near a fixed interior order. Thus openness is
about the original target class, not a different coefficient normalization.

Final delta check: the substantive version b142d2a4df250ef186d695f634bfac7e065d3664
retains the explicit topology repair, exact-source correction, and a larger
time slab around the target closed interval.

Verdict: NO_GAP_FOUND in these reconstructed interfaces. The full
proof of SNR/JSR remains a named dependency; its signs and whole-velocity
application were checked here, not independently re-proved line by line.
The all-order estimate remains unresolved because openness alone gives
no control at a possible lower endpoint.
