# Root audit: weighted barrier and exact kinetic envelopes

Date: 2026-11-04. Reviewer: `/root`.

Sources read completely and independently reconstructed:

- IWB, `challenge_transport_invariant_weighted_barrier.md`, frozen blob
  `498b8dd260773b7a468c9246e8ddcd62fdd5a150`.
- JSE, `core_joint_stable_envelope_actual_law.md`, frozen blob
  `e63712914b06e38720522aef1134762d1bae7f0c`.
- OEG, `regularization_upper_core_ordered_envelopes.md`, frozen blob
  `071c35ad2341df54ff0f8a12f5eabbf892149953`.

Verdict: **NO_GAP_FOUND in the auxiliary statements and the explicit
limitations below.** This is a written mathematical audit, not formal
verification and not a proof of the unrestricted target.

## 1. IWB: generator, contact placement, and temporal boundary

The parameter interval is nonempty for every target dimension and order.
With beta=sigma/2, one can choose max(1,sigma)<M<1+sigma/2; then
m=M-beta lies in (0,1), hence below d. These strict inequalities pay
three different integrals: M>sigma controls the small numerator cusp,
m<d controls receivers near zero velocity, and beta<sigma controls the
far tail.

For Psi=<x-tv>^M <v>^(-m)+<v>^beta, the transport derivative vanishes
exactly. Splitting the centered velocity differences at |w| comparable
to <v>, and also at <x-tv> for the numerator, gives

    integral |delta_w^2 Psi| |w|^(-d-sigma) dw
        <= C_H Psi <v>^(-sigma).

In the near-zero receiver region the factor
integral_(|v'|<=C<v>) <v'>^(-m) dv' is at most C<v>^(d-m).
This is the term a naive pointwise denominator comparison would miss.
The result is uniform in the original measurable row, since the proof
uses its upper bound only. Its constant depends on the fixed time strip.

At a paired maximum of F_0+F_1-P, with F_i=-log u_i, the quadratic
velocity contact gives the paired receiving lower bound
exp(-B|w|^2) cosh(2B q.w). Dropping the cosh factor in the favorable
direction gives an upper logarithmic collision contribution C B^(sigma/2).
No bound on the linear contact gradient is required for this step.

For fixed inward centers, differentiating their common direction e
produces the NONNEGATIVE term 2BA |(v_0-v_1)_perp|^2/R. The remaining
term is -C_0 (v_0-v_1).e/R. Thus closeness to the inward centers gives
the claimed C_0 A/R lower bound in every dimension.

The anchor-score interface now explicitly retains the spatial logarithm:
a fixed common receiving ball and the sharp same-velocity modulus yield

    1-C alpha <= R_anchor^(alpha/(1+sigma)).

For small alpha this implies R_anchor>=exp(-2C(1+sigma)). Therefore
C_0 log R_anchor is a fixed debit. Without this step, a possibly tiny
anchor separation could not simply have been discarded. The receiving
ball at velocity scale A then pays the separate A^sigma average loss.

The score coercivity first gives B sum|v_i-center_i|^2 <= C log A+C_H.
With B=K_1 log A/A^2 and K_1 large it gives |v_i| comparable to A.
At large separation the improved product bound is
Psi_0 Psi_1 >= c_H R^M A^(2beta-M). Combining it with the available
score gives gamma=(M+sigma+epsilon)/(M-C_0). The stated condition
epsilon+(1+sigma)C_0<sigma(M-1) is exactly gamma<1+sigma. Consequently
A^(1-gamma) dominates both B^(sigma/2) and A^(-sigma) for fixed H.

The essential-source repair is valid in the stated order: finite-radius
classical logarithmic extremals are continuous; the omitted positive
exterior contribution is at most C R_0^(-sigma), since u is positive.
An exceptional pointwise representative of the original row is not used.

**Scope:** this excludes a sufficiently high interior or terminal
forward spacetime maximum. It does not exclude the earliest forward
face. The characteristic geometry x approximately t v makes that face
substantive. No constant uniform in H, free temporal tilt, or complete
contradiction is supplied by IWB.

## 2. JSE: actual kinetic law and receiving-gap work

The joint penalty A|x-y-t(c-v)|^2+B|c-v|^2 is invariant when the output
advances with velocity c and its active input advances with velocity v.
It is also invariant when both velocities receive the same mark. These
two exact identities give the output transport inequality and
g=delta^2 G>=f=delta^2 F at active inputs.

The widened sign row, lower lambda/2 and upper Lambda+lambda/2, pays
lambda |f|/4 in addition to the original native equation. The receiving
gap g-f is nonnegative and is paid on the SAME actual law. Compact input
maxima at finite native index avoid taking an unqualified supremum of
arbitrary Borel exterior data. Finite potential clocks give literal
paths with X'=C, and the free-flight derivative uses an active
competitor rather than a nonsmooth diffusion formula.

Omitted small positive curvature is bounded by
C(A+B)rho^(2-sigma). Omitted large positive curvature is bounded by
C D R^(-sigma), where D=M-G. These are the two necessary annular debts.
The true exit jump keeps its post-jump envelope. Stable moments with
exponent larger than the confinement exponent justify the output exit
limit and endpoint uniform integrability.

The retained-control limit keeps the active input measure and its mark
row, and passes each finite-annulus nonnegative work integral before
removing the annuli. It does not claim a unique feedback or a unique
martingale problem. Its full curvature and receiving-gap bounds imply
the output-envelope absolute-curvature bound by |g|<=|f|+(g-f).

For a rebuilt fixed core, f<=2b_t|w|^2 and g>=-2b_t|w|^2. Splitting
f>=0 and f<0 proves a_0 g-k f >= l(g-f)+l|f|-C b_t|w|^2 for every
a_0 in [l,u]. Thus the fixed-core version retains BOTH work terms, with
the explicit C(A+B)r^(2-sigma) debit. It is a fresh own-law bound.

**Scope:** the unrestricted output row still has arbitrary feedback at
infinitely many small marks. Input/output L2 proximity and the work
budget do not by themselves give common spatial occupation or a
decoder-transfer theorem.

## 3. OEG: ordered envelopes and decoder on the rebuilt laws

The essential-source and Borel-tail interface is explicit. Native
finite-radius extremals extend their almost-everywhere inequalities by
continuity, with the original tail paid by
C((1+M_n)^alpha R_n^(-sigma)+R_n^(alpha-sigma)). An auxiliary envelope
cutoff makes each fixed-n function bounded and globally Lipschitz;
its full receiving error has the same vanishing tail allowance.

The constant upper core has the claimed one-sided algebra. For the
high envelope its difference from the original maximal integrand is
lambda(P+N)/4-Lambda N/2. For the low envelope it is
-lambda(P+N)/4+Lambda P/2. Semiconvexity and semiconcavity bound exactly
the respective harmful signs. Full absolute curvature is retained.

The weak Dynkin proof mollifies a LINEAR inequality for the selected row.
The constant core commutes with mollification; local measure Hessians
give an integrable core generator because sigma<2. The finite outer
commutator is bounded and tends to zero almost everywhere. Literal
constant-core plus finite-proposal laws have positive-time phase
absolute continuity, so this commutator vanishes in the actual stopped
occupation integral. Fatou passes the nonnegative curvature term.
The true exit value and the initial endpoint are retained.

For the exact gap, maximizing A_n R^(alpha/p)-alpha b R^2/2 gives
the displayed M_(alpha,b,T,n). Expanding its logarithm gives
D_(b,T)=(1+log(bp))/(2p)-log C_T^circ, including the transport-shear
constant. There is no uniform gap assertion with T subsequently enlarged.

The two separate receiving averages use the same velocity ball.
Their deterministic difference is at most 1-delta, so their
delta/4-near-zero and delta/4-near-one sets are disjoint. Their own-law
curvature budgets therefore construct ONE spatial decoder for BOTH
new laws. This is not an old-to-new fidelity inference. Dividing by
delta and optimizing the velocity radius gives the stated
C_T sqrt((1+b r^(2-sigma))/D_(b,T)) bound.

**Scope:** choosing b=r^(-q), 0<q<2-sigma, gives small risk only as
r tends to zero after the native and exponent limits, at fixed T.
The laws retain full stable outer tails. A fixed-core communication
constant, a local-diffusion asymptotic floor, and a long-horizon
large-jump deletion cannot be interchanged without paying their
cutoff, onset, likelihood and horizon constants. This remains the
unresolved final interface.
