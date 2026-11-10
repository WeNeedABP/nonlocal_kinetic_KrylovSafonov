# Independent audit of the small-row optimization diagnostic

Date: 2026-11-10 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the stated frozen-prior scope**.

Exact source:
../notes/small_row_control_and_robust_positive_signed_current.md,
blob 91664ac9f3a7adc43985cb05432f9bf9b45b36ff (RPC).

The complete source was read and the current, minimization, Fourier
coefficient, selector calibration, and randomized-row identity were
reconstructed. Its RRP v1 citation uses the same mathematical statement
as current RRP v2 af4902ae2fb3a7182a5275638cf8fa503bb8298c; that revision
only repaired a citation delimiter.

## 1. The optimization acts on the complete signed current

For R=int P u(1-u), the raw density derivatives are
phi_0=u^2 and phi_1=(1-u)^2. At the incoming V=0, the full natural
row is q(x,w)ell(w). The physical reverse derivative therefore changes
under b by minus the incoming b-weighted average of the paired receiving
difference of phi_I. This is precisely RPC2--3, including its factor
one half. The copy tangent does not change.

The identity differentiates the whole risk and thus retains the change
of its negative physical square. It is not a positive-part estimate
in which an adverse or favorable quadratic term has been silently
discarded.

For a literal spatial tag, b(x,w) may legally depend on that tag through
x. Pointwise minimization gives b=beta sign(D_I) and exactly RPC4.
The evenness of D_I in w makes the optimizer even. If the tag is not
determined by phase, conditional averaging must occur before optimizing;
the source correctly makes this distinction.

At a fixed positive copy age, the paired smooth posterior differences
are bounded by C min(|w|^2,1). The weighted stable integral is finite
for the entire stated order range. Approximation of the optimizer on
finite annuli and away from zero-mass stripe boundaries then gives the
same infimum in the specified continuous-phase subclass. This is an
approximation of an instantaneous functional, not an existence argument
for arbitrary feedback controls.

## 2. The first-order margin has the stated constants

For u=1/2-epsilon cos o,
phi_i=1/4+(2i-1)epsilon cos o+epsilon^2 cos^2 o.
Convolution of its paired second difference gives the leading term

D_i(x,w)=-(2i-1)epsilon a_1 cos x(1-cos(tau w)).

The uniform C2 posterior error in RPC6 contributes only a higher-order
integrable remainder. At leading order the two colored input measures
each have weak smooth component rho/2. Thus q_1 mu_1-q_0 mu_0 has
leading component Delta(w)rho/2, and

J(q)=epsilon a_1 b_0 K_Delta/4+O(epsilon^2).

The copy contribution and the common part of the physical row enter
only at the retained higher order. This independently verifies RPC9.

The perturbation debit is
beta epsilon a_1 kappa int rho|cos x|+O(epsilon^2).
Normalized Haar measure gives int rho|cos x|=2/pi, because the cos|cos|
term has zero average. With beta=1/4 this is
epsilon a_1 kappa/(2pi). Hence RPC11 has the correct coefficient.

For b_0=9/20 and K_Delta>=1.8 kappa, the positive coefficient is at
least (0.2025-1/(2pi))kappa. It is strictly positive. The same fixed
C epsilon^2 remainder works uniformly for every allowed perturbation.
For constant contrast two, the exact first-order threshold is
b_0>1/pi, as stated.

A finite number of fixed finer copy ages can be included in the
literal-cell approximation. Their posteriors are 1/2+O(epsilon);
the corresponding Brier improvements are O(epsilon^2). The linear
positive current therefore remains too large for the proposed finite
refinement payment after optimization. This says nothing about a
dynamic native estimate over a structural future interval.

## 3. All marks survive the common selector calibration

The smooth nonnegative even cutoff phi_R equals v^2 for |v|<=R.
At the incoming velocity zero and on an incoming tag plateau,
the full fold second difference is
(1-2I)2 alpha^2 phi_R(w)/sqrt(5).
With the exact CPB smoothing epsilon(0)=alpha^2, its selector is
RPC14. The difference between the two conditioned rows is therefore
Delta(w)=3 psi_0(2 phi_R(w)/(sqrt(5)r(w))).

For |w|<=R, the argument is at least 2/sqrt(5), so psi_0 is at least
2/3 and Delta is at least two. Everywhere else Delta remains between
zero and three. Choosing the complete tail of the positive kappa
integral to be at most 0.1 kappa gives K_Delta>=1.8 kappa.
The tail is bounded, not omitted. At V=0 the natural factor is exactly
ell(w), so there is no unlisted large-mark ratio.

The stripe transition strips can be removed with arbitrarily small
mass before the fixed-age copy. Its smooth kernel makes the resulting
posterior and total-density error as small in C2 as stated. On the
remaining support the common smooth B_N equals the literal bit.
The resulting W_0 is one common field, not two separately chosen
tag-dependent fields.

With fixed N and R, its endpoint deficit is O(alpha), while the
velocity perturbation is O(alpha^2). It stays within [0,1] and on
the appropriate fold branch at all receiving velocities. The
Hölder scaling A_alpha=(2L)^(-alpha/(1+sigma)) is legitimate by
interpolating the unit oscillation and the Lipschitz bound L.
The phase/receiving deficits, raw velocity curvature, and jump
square have the stated alpha orders, with their declared fixed
N,R dependence.

The prescribed initial time jet cancels the spatial transport and
leaves TW=-L_2 W_0=O_R(alpha^2) on its interior box. This is a valid
instantaneous equation check. The source does not claim that the
extension solves the equation on a structural future interval.

## 4. Randomization and scope

At the initial prior, an independently sampled parameter does not
change the copied densities or their posterior. RPC3 is linear in b,
so averaging the parameter gives exactly the current of its mean row.
A pointwise mean-zero perturbation leaves this instantaneous current
unchanged. An arbitrary randomized permitted perturbation still obeys
the same strict positive lower bound.

Fresh independent random marks with mean-zero b similarly average
their own compensator contribution to zero. The statement is about
the projected generator; no uniqueness of a selected martingale law
is inferred. At positive time the random parameter can correlate
with the phase and tag, and the source correctly forbids replacing
the conditional row by its initial mean.

The result therefore excludes a specific instantaneous optimization
or fresh-randomization shortcut. RRP's genuine uniform estimates on
a family of actual future laws remain intact. The example is not
an actual positive-age native history, a fixed-horizon PDE solution,
or a counterexample to the authoritative Hölder problem.

Written through the functioning GitHub connector after the local
executor outage. No numerical computation is claimed.
