# Independent audit of the natural spatial-terminal receiving-energy construction

Date: 2026-11-17 UTC. Reviewer: /root/native_information.
Verdict: **NO_GAP_FOUND** at the stated one-color, spatial-terminal scope.
This is a written reconstruction, not formal verification or external
expert certification. The reviewer did not develop this construction.

## Frozen candidate and inputs

Reviewed completely: NSL26 v1,
`../notes/challenge_natural_spatial_terminal_laminate_receiving_energy.md`,
Git blob **062422cb4a09e759f25a905a9e900e4c6cd6970e**.

The finite laminate input is the same one independently inspected in
the preceding LGE audit, including its primary author-uploaded v1
source. The earlier frozen constructions and interfaces are:

* LRE26 b236402da3c40756ede72334e86e9a4ebb00fbf1;
* LGE26 8f0e79b4f119ce51ba5e1417e47cfb0fef3a5d2b;
* my separate LGE audit 56789fc684c5265a39097ddcb2f986e71a9b5d48;
* NLA a0b78dd9cf86ae5c47327a3028c7754b878fd8e9;
* IFC26 5adba58800b2772c59c101b9b80e2585390e0561.

The six-frequency baseline is reconstructed directly below; no
unproved spectral nondegeneracy is imported from PSE. All conclusions
concern the same full natural process built from original even rows.

## 1. The global annular baseline lower bound

The baseline is a sum of six distinct cosine modes with frequencies
e_i+e_j and e_i-e_j. Their lengths are sqrt(2). At the chosen shift,
u(0)=0 and its Hessian is diag(-1,-1,2), as stated. Its gradient
need not vanish; this causes no problem because the ground gradient
vanishes at the selected velocity v=0.

If the original second difference vanished for every mark, Fourier
independence would force both cos(z_i+z_j) and cos(z_i-z_j) to
vanish for every coordinate pair. Adding and subtracting these
equalities gives cos(z_i)cos(z_j)=0 and sin(z_i)sin(z_j)=0.
Thus each pair must have one coordinate of sine-zero type and
one of cosine-zero type. The triangle of three coordinate pairs
cannot be assigned those opposite types on every edge. This
proves the required original nondegeneracy at every phase.

For the NATURAL paired increment D(v,y,a,w), real analyticity
in w is global on real R^3 because the Student denominators are
strictly positive. Zero annular absolute integral would imply
vanishing on an open annulus and hence everywhere. Replacing
w by w+(2pi n/a)e_1 leaves both periodic receiving values
unchanged. The ratio g(v-w_n)/g(v+w_n) tends to one, so dividing
the exact zero identity by its positive first ground ratio and
taking n to infinity would give the forbidden original second
difference. This proves positivity at every finite parameter.

For unbounded v, the two Student ratios tend uniformly to one
on the closed mark annulus, in every direction. The original
annular absolute integral has a positive minimum on the compact
(y,a) parameter space. The natural integral is therefore bounded
below outside a sufficiently large velocity ball; compactness
and continuity handle the remaining velocities. This establishes
NSL5 globally. It does not assume tightness of the whole natural
receiving tail as the sender escapes.

## 2. Actual natural baseline and its controlled comparison

For the original normalized Cauchy process, each terminal Fourier
mode accumulates the exponent

    int_0^tau |K k|r dr=|k|K tau^2/2.

All six |k| are sqrt(2), proving the exact expression NSL7.
On tau<=2Delta with K=Delta^(-1), every velocity derivative
of the reference baseline has a uniform bound of the required
fixed order: K tau<=2. Large spatial derivatives are allowed;
K is fixed before N.

The generator difference NSL8 is exact in the canonical natural
convention. Its small integrand has two first-order factors and
is O(|w|^2); its full large integrand is bounded by the sum of
the natural and original finite large rates. Hence its supremum
is uniformly bounded on the short comparison strip. Applying
the ACTUAL natural Dynkin formula to F, with the common terminal
data, gives ||U_0-F||_infinity<=C Delta. No final N-dependent
law is substituted in this argument.

The ground formula NSL10 is also valid. For each fixed initial
velocity, its positive density is bounded on a finite horizon by
the bounded g and bounded potential, so the localized martingale
is true and has expectation one. Derivatives of its logarithm
with respect to the initial velocity are bounded pathwise by
bounded logarithmic derivatives of g and bounded derivatives
of V_g. Differentiation under expectation gives the stated
phase bounds. The terminal spatial derivative is multiplied
by the corresponding power of h, exactly as in NSL10.

Time derivatives need only be local in phase. The separate
partial_t U_0 may contain the unbounded kinetic term v.grad_x
U_0, but the combination T U_0=-L_1^g U_0 is uniformly bounded
with the needed phase derivatives. This is the combination used
in the selector. The fixed-stage process construction needs
measurable time dependence and uniform phase bounds, not a
global bound on every separate time derivative.

On the fixed annulus the ground ratios are uniformly bounded,
so the supremum comparison changes its absolute increment mass
by at most C Delta. This proves the global S_0 lower bound after
one small choice of Delta. The upper bound follows from the
finite velocity derivative bounds and the complete large rate.

At t_*=T-3Delta/2,x=v=0, the ground is even and the reference
effective Hessian is a positive scalar times the displayed
saddle. Compact subannuli in two opposite sign cones have fixed
strict margins. The same supremum comparison preserves them,
and continuity supplies a time-position box and velocity ball.
No Hessian comparison between the natural and original baselines
is needed for this coarse-sign step.

## 3. Laminate cutoff, including its potentially dangerous transition

The fixed finite template gives amplitude ratio kappa^2<1 and
derivative growth D=c rho>1. The last-active-generation collar
argument from LRE/LGE applies unchanged, including child boundary
points and other branches. The complete prefix and future-amplitude
sums give NSL15. The exterior estimate uses the full natural rate
above eta r, which is O(1/r), times the total amplitude O(r^2).

The new time-position cutoff must not be treated as a convex
combination of indefinite Hessians. NSL avoids that invalid step.
When theta c^k<L, its ENTIRE perturbation increment mass is
at most CLr. When theta c^k>=L, the leading effective natural
Hessian has opposite eigenvalues of size theta c^k. The bounded
baseline and seed correction are paid by choosing L first; the
ground-gradient correction is paid by choosing r afterward.
The local third derivative bound then gives the two fine cones.

Both coarse signs persist in the root throughout the support of
theta because the fixed receiving mark sets land outside it;
their perturbation is only O(r^2). Therefore large fine masses
and small fine masses are both covered by NSL19. The transport
perturbation is (partial_t theta+v.grad_x theta)h_N, bounded by
C_theta r^2 since h_N is supported at bounded velocity.

There is no circular choice of constants: fix the baseline and
cutoff, then L, then an a_ref large enough for the dominant case,
and finally r small enough for the saddle and small-amplitude
margins. Constants may be very large, but are fixed before N.
In the exterior and small-amplitude cases the exact baseline
identity leaves the slack 1/a_ref; the O(Lr)+O(r^2) errors can
be made smaller than it using the global positive S_0 lower
bound. This proves the full-slab strict feasibility NSL20.

## 4. Exact selector, time gluing and actual-law identification

The H_g denominator and its uniform integral retain all incoming
Student tails. The tanh approximation consequently has one
uniform error CbC_g, so one fixed b gives a strictly interior
selector ratio at all t,x,v,N in the slab. Substitution into
the paired natural integral gives exactly -T P_N.

The final row is a convex interpolation with the original constant
row only where theta and its derivatives vanish. There P_N=U_0,
and BOTH rows have the same required generator value. Therefore
the interpolation preserves the exact equation, rather than
introducing a transition forcing. Outside the slab q_N=1 and
the baseline equation applies. The time cutoff is flat near the
slab endpoints, so no extension of an undefined selector is needed.

At each finite N, the paired quotient has bounded phase and
small scaled-mark derivatives. The large quotient is a bounded
weighted first-difference average, and its phase derivatives are
bounded by the same full H_g envelope. The positive denominator
then gives the required fixed-stage phase bounds for q_N. The
actual natural process follows from NLA4's small-jump construction
and finite large-jump interlacing, including the canonical drift.

Bounded P_N, its exact equation and the terminal spatial datum
give the bounded martingale identity from each initial state.
Thus P_N is the expectation of that SAME spatial terminal reward
under the FINAL q_N law. The earlier reference comparison has
not been used to replace this expectation.

## 5. Energy, actual source mass and all count identities

On the theta=1 patch, every final velocity cell has dominant
Hessian s_N M and a uniformly bounded remainder Hessian. The
quadratic/affine cross term vanishes in the centered fractional
pair integral. The remainder seminorm is O((rr_N)^3), while
the dominant seminorm is at least c|s_N|(rr_N)^3. The triangle
inequality and summation over final cells give r^6G^N, uniformly
on the declared time-position patch. All retained pairs have
both velocities in a fixed compact, where q_N gg'/Z is bounded
below. This proves the literal complete receiver-energy lower
bound; every other pair remains nonnegative.

The parent spatial occupation is not replaced by Lebesgue measure
or by a plateau. IFC supplies the stated original compact-path
event at every time in J from a fixed compact subset of the
initial eta law. The exact original-to-natural density has a
fixed lower bound on that event, since both endpoint velocities
are compact and the ground potential is uniformly bounded.
Applying this pointwise in the initial velocity and integrating
the same initial eta law proves positive actual parent mass on
J times B_ell, uniformly in N. This is a same-law support lower
bound, not a density assertion.

The fixed ground amplitude can reserve the common genuine reset
channel under the uniform original lower row bound. It changes
neither the natural row nor eta. At a reset, the count-times-square
product uses the TRUE receiving square, which is nonnegative.
Consequently exact bounded harmonicity gives the ordinary and
count-weighted future work estimates NSL25--26, and the deterministic
count compensator pays the terminal-count version as stated.

After alpha_N=G^(-N/4), the receiver energy on the actual positive-mass
source patch is at least cG^(N/2), while fidelity is O(alpha_N)
and future brackets are O(alpha_N^2). All constants are independent
of N, and the reward gap stays fixed.

## 6. Accepted scope and remaining native premises

The construction is an exact natural-law spatial-TERMINAL one-color
obstruction to an overstrong fresh receiver-energy estimate. It
simultaneously keeps a true Student source, actual parent mass,
all tails and exits, exact future harmonicity, and small ordinary
and counted one-color budgets.

The prescribed time-integrated spatial reward of NLA and a
nondegenerate two-color coarse face are not supplied. No extension
to either is accepted without its own proof. Divergence of the
full H^(1/2) receiving energy also does not contradict the target's
unspecified smaller positive Holder exponent. These qualifications
are explicit in the frozen source and remain part of this audit.
