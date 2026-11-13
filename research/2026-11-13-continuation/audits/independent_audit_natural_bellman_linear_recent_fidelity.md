# Independent audit of the natural Bellman envelope and its linear recent fidelity

Date: 2026-11-13 UTC. Auditor: /root/smooth_baseline.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

## Exact source binding

Audited source:

- notes/natural_bellman_envelope_and_linear_recent_fidelity.md,
  NGB v2, Git blob 2c07b3240b5265ba83bfe59e03f373e114d57ef8,
  authored by /root/current_bound.

I fetched and read the complete exact v2 after first reading v1.
The v2 clarifications bind NLA v2, choose r_0=r so the natural
initial receiver is eta, and spell out the fixed-annulus derivative
induction. The source leaves the target and source/current gate open.

Shared sources reconstructed during this research window include
GSM v2 56bc611c05c4d75045a0b37a1f0ff2e354fced1a,
NLA v2 a0b78dd9cf86ae5c47327a3028c7754b878fd8e9,
IRB cc549deae27a08acc7e6b4fc69692714527c0c41,
BPF 8e762cf83639c06a399b61a1e9e24fbe2ea8870d,
FRT 8043f6a74c4fccd4a6772301cd2063ccba6fdb4a,
CWF 41e902b8db9f8a77f6255e2abbb16c97e4156c9e,
and GSR 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.
I authored NLA and therefore this is an independent audit of the
new NGB control/limit/count arguments, not a new independent audit
of my own NLA construction.

## 1. Actual controlled law and exact scalar duality

The control is even BEFORE the natural transform. Pairing w and
-w gives exactly

    L_b^g V=(1/2)int b(w)D_g V(w)nu(dw),

with the two receiving g ratios in NGB5. The original symmetric
PV equals the natural compensated formulation including its
canonical drift. Replacing D_g by delta_w^2 V would be incorrect;
the source does not make that replacement.

For a scalar d and e=eps r0, maximize
b d-e[kappa-sqrt(kappa^2-b^2)] over |b|<=kappa.
The maximizer is b=kappa d/sqrt(d^2+e^2), and the value is
kappa[sqrt(d^2+e^2)-e]. The factor 1/2 gives NGB7--8.
The penalty is nonnegative, vanishes at b=0, and is at most
(kappa eps/2)int r0 nu. This last integral is finite at both
zero and infinity, uniformly in the control annulus.

The total original-even deviation from the old selector is
bounded by the ONE original margin. Thus the native W proof
applies on each controlled law's own good region and exits.
The endpoint-g cancellation is performed on that same controlled
law; it is not a transfer of an old occupation integral.
The product initial tilt is fixed before the controls and is
identical among them. The optimal feedback is independent of I.
These facts justify NGB12 without interchanging a supremum and
an average over the tagged initial family.

## 2. Classical finite-annulus construction

At fixed inner and outer cutoffs, every receiving ratio and its
phase derivatives are globally bounded. The mark mass is finite.
The smooth scalar Hamiltonian is globally Lipschitz in the
bounded-function norm and locally Lipschitz in C_b^k.

The derivative induction stated in v2 closes: the highest
derivative at each order enters through the bounded first scalar
derivative of the Hamiltonian and through a bounded finite-mark
linear operator. All remaining terms involve lower derivatives
and finite constants depending on eps,delta,R. Gronwall and
induction therefore continue the solution over the fixed strip.
This is not a claim of cutoff-uniform derivative bounds.

The full natural baseline evolution remains unchanged.
Its C_b^k bounds and local-in-phase time differentiation are
precisely the NLA input. No global sup-norm strong continuity
for unbounded kinetic transport is assumed.

The outer control cutoff is a substantive safeguard.
Without it, finite total linear tail mass alone does not bound
products of receiving ratios in high nonlinear derivatives.
NGB avoids that issue rather than suppressing it.

Verification with the scalar duality proves the control value,
and choosing zero control plus nonnegative reward gives V>=0.
The nonnegative penalty and total remaining reward give V<=A.
The optimizing finite-annulus rule has an actual controlled law.
Copied predictable controls used later are legitimate randomized
controls on the coupled filtration; they need not be functions
of the second state alone.

## 3. Work and bracket on the unchanged baseline

Dynkin gives

    E int J=E V(S)-E Y.

Both expectations are compared with the same immutable I at
the same initial law, giving the linear small-work estimate.
The scalar lower bound
sqrt(d^2+e^2)-e>=|d|-e proves NGB14.

For Z=V-A I, the terminal value is zero and the drift is
-J+a(I-theta_tilde). The square identity gives

    E int Gamma_Q V
      =-E Z(S)^2+2E int Z J
                    -2E int Z a(I-theta_tilde).

Since |Z|<=1, NGB13 and the controlled reward fidelity pay the
right side. This is the full NEW natural jump bracket. The
canonical drift remains in the linear equation and produces
no separate carré-du-champ term.

From any state, Dynkin and V(H)=0 give
E int(J+a theta_tilde)=V<=1. Applying the square identity to V
itself gives
E int Gamma_Q V<=2 E int(J+a theta_tilde)<=2V<=2.
These global future-potential bounds justify the BPF
ordered-integral moments. Their constants do not use an
individual coefficient derivative norm.

## 4. Coupling uniform in both control cutoffs

For copied b, all of its phase dependence disappears from the
first controlled component except through g(v+w)/g(v).
For |w|<1 its phase derivative is O(|w|), uniformly in b.
The positive small density lies between structural constants.

The radial inverse comparison does not differentiate the
possibly discontinuous mark cutoff of b. Its tail integrals
are absolutely continuous and strictly decreasing. Comparing
them and using their positive radial derivative gives the
claimed Lipschitz amplitude bound C min(|auxiliary mark|,1).
The same bound is square integrable. The small canonical
drift is uniformly Lipschitz because the extra factor w
multiplies a ratio-minus-one derivative O(|w|).

The remaining c_s component has the fixed-j bounds supplied
by NLA. This yields the L2 difference estimate before the
first unmatched large proposal.

For the large kernels, integrate the phase derivative of the
natural receiving ratio against the FULL large stable measure.
Its integral is uniformly finite by the natural-tail convolution
estimate. The q_s derivative bounds therefore give total
variation Lipschitz dependence C_j|z-z'|. A maximal coupling
uses identical increments for matched jumps, so the difference
does not change at those jumps. The process difference must
be frozen immediately BEFORE the first unmatched heavy jump;
NGB19 is stated before that event. The mismatch probability
is then C_j|z-z'|. No second moment of the unmatched large
jump is invoked.

The copied penalty agrees exactly. Bounded reward after
mismatch and its fixed-j Lipschitz bound before mismatch
give the uniform-cutoff phase modulus. Dynamic programming,
small-jump square bounds, bounded canonical drift, and
O(h) large-proposal probability give the local time modulus.
Thus monotone locally uniform convergence is justified.

Fatou is applied on the ONE unchanged baseline occupation
and its full receiving-mark measure. Each fixed nonzero
mark eventually lies in the expanding annulus. This proves
the full D_g and full Gamma conclusions. No derivative or
classical equation for V_infinity is asserted.

The small-mark comparison with ordinary delta^2 is also
correct: the difference of each g ratio from one is O(|w|),
and Cauchy--Schwarz against int_(|w|<=1)|w|^2nu gives NGB21.
It supplies no analogous full ordinary outer-tail estimate.

## 5. Final-count change of law and the outer tail

The genuine original even finite channel becomes, after
natural transformation, the density

    g(v+w)[r(v+w)+r(v-w)]dw.

Its full rate is bounded. Multiplying its marked count by
gamma gives the exact likelihood
gamma^N exp[-(gamma-1)int rate].
The exponential factor is bounded above and below on the
fixed strip. A small fixed gamma-1 keeps the original-even
row perturbation strictly inside kappa.

This b_gamma is not annular. Its actual law nevertheless
exists as a bounded finite-channel modification, and the
same pointwise folded and endpoint-g native proof applies.
The truncation errors in the Bellman comparison are then
estimated, not silently set to zero.

The small omitted channel has uniformly bounded density
with respect to Lebesgue measure, hence mass O(delta^d).
For the product outer part, |w|>R forces either |v|>R/2
or |v+w|>R/2. The natural endpoint p-moment and the fixed
product receiver tail give CR^(-p).

For the reflected outer part, write y=v+w. Then its density
is g(y)r(2v-y). If |w|>R, either |y|>R or |2v-y|>R.
In the first region use sup_(|y|>R)g(y)<=CR^(-m) and int r;
in the second use sup_(|2v-y|>R)r(2v-y)<=CR^(-m) and int g.
This gives a UNIFORM CR^(-m) bound for that half. The stated
averaged CR^(-p), p<m, therefore follows for the whole channel.

The endpoint moment itself follows from the exact natural
density with uniformly bounded original-even potential and
sup_v |v|^p g(v)<infinity. No original first moment is required.
The source correctly states an averaged tail estimate,
because the product part is not uniformly small at large
incoming v.

Under the tilted law, J-L_b V controls the truncated D_g
curvature with the strict margin kappa-kappa', up to those
paid omitted-mark errors. Also J<=kappa C_g/2. The final-count
likelihood then pays (1+N_H^ev)int J on the baseline.
This proves NGB23 with the FINAL continued count.

## 6. The same-field future-potential identity and recent calibration

Subtracting the linear U equation from the Bellman equation
gives

    V_n-U=E^g_(t,z)int_t^H J_n>=0.

Both fields use the same reward, generator, and physical law.
For an adapted recent weight, conditional expectation moves
its future-work potential inside the same path expectation.
The pathwise integral of the age kernel is at most
h+N_H^prod/a_*. Since N^prod<=N^ev, NGB23 pays the result.

Combining this with NLA's harmonic recent calibration gives
linear ABSOLUTE recent fidelity uniformly in h. This step
does not use the larger absolute-maximal error, and it does
not infer an h-uniform bound for instantaneous J_n.

Local-uniform convergence along each bounded cadlag path
range, together with the integrable final count, passes this
bounded-field fidelity uniformly over h. The derivative
and instantaneous-work conclusions retain their separate
Fatou scopes.

The original W-derived decoder alone supplies the sharp
spatial modulus. NGB's use of the same immutable fine budget
is compatible because its recent fidelity is O(alpha);
the source does not assign that modulus to V_infinity.

## Verdict and remaining obligation

The natural transformed control, fixed-cutoff classical
construction, two-cutoff coupling, full actual bracket,
final-count tail passage, and same-field recent calibration
are supported by the stated arguments. No material gap
found in these auxiliary conclusions.

The exact paid curvature is D_g. The source-minus-square
or signed physical-current estimate needed for the target
is still open. This audit does not turn latent near-bit
fidelity into an observed trace or a communication theorem.
