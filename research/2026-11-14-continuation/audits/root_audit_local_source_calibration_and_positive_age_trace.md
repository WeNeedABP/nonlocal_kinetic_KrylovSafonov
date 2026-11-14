# Root audit of local source calibration and the positive-age trace

Date: 2026-11-14 UTC. Reviewer: /root.

Exact sources read in full:

- RLC v1, `../notes/local_reference_source_calibration_and_retained_core_absorption.md`,
  Git blob `634994fec31dbbab1e0193d193c43531cae83982`.
- PAC v1, `../notes/positive_age_source_calibration_reduces_to_a_finite_difference.md`,
  Git blob `071d2f5e9357d6c1a69e30185aaa87794ff4a2cb`.

Result: **PASS at the stated auxiliary scopes.** The larger-reference
reaction, larger-mark finite difference, and feedback fine budget remain
unproved. This is a written audit, not formal verification.

## Exact finite-channel calibration and the integrable local clock

In RLC the reference increment is fixed during the physical receiving
move. Its weight ratio is therefore exactly G_w/G, and changing the
reference integration variable recovers RLS's same-observation source.
Evenness gives the paired ground error O(m_2(b)); bounded relative
ground derivatives give a uniform ratio and its O(|w|) first difference.
The unweighted cross term in RLC4 vanishes only because the additive
channel is independent of the hidden parent and the conditional
residual has mean zero at F. That hypothesis is explicitly retained.
Weighted Young then proves RLC5 with the true outgoing mass ell_b R.

For the calibration formula, conditional centering may also be used
after conditioning on F'=F+tau w: conditional on F and w, the residual
still has zero mean. Thus only the factor R_w-1 remains in RLC7.
Conditional Cauchy--Schwarz divides by the unweighted output density;
the uniform two-sided comparison with the weighted output density
legitimately changes that denominator. This proves the O(m_2 R)
term, and conditional Jensen proves the D_b term. No lower bound
on an individual color density is required.

For b_(delta,rho), direct radial integration gives rate O(rho),
second moment O(rho^3), and stable coefficient O(rho^(sigma+1)).
The logarithmic incoming ball from RLS lies within the cutoff plateau
when |y|<=rho/2 and rho>=8delta. Hence its constants do not grow as
rho shrinks. Choosing rho=c_1(tau z)^(1/(sigma+1)) makes the coefficient
of D_sm a structural multiple of c_1^(sigma+1), which can be absorbed
in a prescribed part of RKR's retained square. The outgoing rate
cost is exactly O((tau z)^(-sigma/(sigma+1)))R. The second-moment
cost is O(rho^(2-sigma))R and is smaller on the stated fine strip.
The first clock is integrable at zero for every 0<sigma<2. Thus its
integrating factor stays between positive structural constants and
does preserve the critical 1/z scale, as asserted.

The same-observation source realization in RLC17--21 also checks.
The compact-source convolution has its local O(z)(delta+|y|)^(1-d)
bound, including the separate d=1 logarithmic calculation, and its
full far |y|^-d tail. The ground ratio is paid by the chosen soft or
Student terminal weight. Both reflected mark densities are present.
The local natural rate is integrable, and the full large receiving
rate is the native Student rate. This is one genuine marked source,
not an unpaid composition of instantaneous receiving operators.

## Genuine later sources and Gaussian calibration

PAC1 has precisely the source whose focal output at age zero is
RLC's receiving experiment. Its physical source does not contain a
posterior or the independent Gaussian. The continuation is the full
natural law, so its receiving ground is already included in the
source and is not multiplied again at the endpoint.

The complete reference convolution for k and <W>^theta k supplies
the source moment with its factor ell_b. Bounded compact translations
of the sender ground supply the pointwise parent domination. Under
the natural law the displayed Student Lyapunov estimate is valid for
0<theta<min(1,sigma). Its large-increment theta-moment rate can grow
like <V>^theta; PAC retains that term and pays it with this source
moment. It is not estimated uniformly in a large initial velocity.
Consequently PAC5 gives exactly the original-current-parent mass and
displacement inputs for the sharp-decoder layer cake. Dividing the
later risk by ell_b is essential to its stated uniform fine bound.

The ballistic cancellation in PAC7 is exact. Splitting physical
marks at h^(1/sigma), the small quadratic variation is bounded by
C tau^2 h^(2/sigma), while the small canonical drift is smaller.
The full remaining theta-moment is paid by
h rho^(theta-sigma)+h E<V>^theta. The latter is at most a constant
times h^(theta/sigma) on h<=1. This verifies PAC8 with every mark
retained. Convolution with the SAME Gaussian converts that coupled
displacement into the colored L1 estimate PAC10; multiplication by
a bounded output weight cannot increase the L1 difference.

Both the fixed-predictor loss and the Brier perspective are
1-Lipschitz for the sum of the two colored L1 norms. Their difference
therefore has the factor two in PAC11. This compares actual refitting
excesses, not unidentified posterior values.

In the refined FPT trace, the frozen posterior score scale is
tau^(1+1/sigma). With the mark split at tau^(1/sigma), its paired
small relative generator and the complementary event rate are each
O(1/tau). The focal transport cancels exactly along the receiving
characteristic. Integrating for h<=tau gives exp(C h/tau), including
the positive no-event factor and all other actual event cohorts by
positivity. No coefficient derivative appears.

Finally h=xi epsilon^sigma tau is genuinely positive at each stage.
The Gaussian error becomes
C ell_b xi^(theta/sigma) tau^(theta+theta/sigma), exactly as stated.
After the critical current weight, its remaining integral is
int tau^(theta+theta/sigma-1)d tau, which is finite. Hence this error
can vanish with xi uniformly in both positive floors. This does not
remove RLC's larger-mark D_b term or turn the later source-risk fine
bound into a vanishing error. Those terms remain explicit in PAC13.
