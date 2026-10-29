# Independent root reconstruction of the actual diagonal ambiguity theorem

Date: 2026-10-29. Reviewer: `/root`, distinct from the source author.

CANDIDATE_VERSION: `binary_actual_diagonal_ambiguity_divergence.md`, Git blob
`c7c5f2c1dcb6b3c06000d23d3b17043c039e50ac`.

SCOPE_CHECKED_AND_NOT_CHECKED: NAD1--6, including the directed measure
identity, the moving-time trace, Gaussian-to-stable risk transfer, and
averaged logarithmic lower bound. The positive reference density and its
relative-score bounds are the exact saved SFC interface; the full LSP
construction is inherited. This review does not prove an upper bound on
normalized ambiguity, does not concern a killed law, and does not
interchange a finite-alpha profile limit with an observation-scale limit.

VERDICT: NO_GAP_FOUND within this scope. This is a written independent
mathematical reconstruction, not formal verification or a proof of the
unrestricted target.

## 1. The conservative measure identity has the stated direction

Let mu_t and eta_t be respectively the actual phase law and its measure
weighted by the immutable initial tag I. Both satisfy their weak kinetic
equations with the original predictable jump flux; the tagged equation
retains the multiplier I. With p=mu*g_h and q=eta*g_h, convolution of
transport leaves the commutator mu*(v_noise partial_x g_h). SFC's exact
reference equation is

    partial_h g_h-v partial_x g_h=A L_0 g_h.

Consequently the observed equations, with the noise variable accounted
for, are

    (partial_t+v partial_x-partial_h)p=L^*_(k-A) p,
    (partial_t+v partial_x-partial_h)q=L^*_(I(k-A)) mu*g_h.

These are flux equations, not an assertion that q and p have the same
observed scalar coefficient. The latter equation has receiving flux
p[a b+c], with b=q/p and c=Cov(I,k|O). Applying the perspective q^2/p
and integrating transport gives the BCI residual current T. Since
integral q=E I is constant and D=E I-integral q^2/p, the correct identity is

    (partial_t-partial_h)D=-T.

The residual is increment even and has lower bound lambda/2. SAC thus
gives T<=C A2/h. There is no live-color term because I is a fixed random
variable, not a smooth function substituted into the generator.

The weak-to-global calculation can be localized first. Finite sub-sigma
maximal moments control transport boundaries by taking a velocity cutoff
of radius R and a spatial cutoff of radius R^2, then letting R increase.
The centered small-mark current is absolutely controlled on positive-h
rectangles by the inherited relative first/second scores; the large-mark
tail has finite stable mass. Thus no first velocity moment is silently
required when sigma<=1.

## 2. The diagonal representative and trace are genuine

Tagged laws are weakly continuous at deterministic times under the
stated stochastic-continuity assumption. Convolution with the fixed
positive reference kernel is continuous in L1 for h>0, including locally
in h. Binary Bayes risk is Lipschitz in the two tagged observation
densities in L1. Hence D is jointly continuous for positive h.

The distributional derivative in direction partial_t-partial_h has a
locally integrable right side. In coordinates (t0,h)=(t+h,h), D has an
absolutely continuous representative on almost every positive-h diagonal;
continuity identifies it with the actual conditional risk. For
z(h)=D(t0-h,h), the sign is therefore

    z'(h)=T(t0-h,h)<=C z(h) M(t0-h,h)/h.

At a readable deterministic t0, approximate I in L2 by a bounded
continuous function of Z_t0. Stochastic continuity and Y_h tending to zero
in probability imply L2 convergence of that same bounded continuous
function evaluated at Z_(t0-h)+Y_h. Bayes optimality then yields z(h)->0.
This argument does not substitute a moving t into a fixed-t trace theorem.

Both tagged densities are positive at every observation, so z(h)>0.
Integration of z'/z gives the stated logarithmic inequality and forces
the integral of M dh/h to diverge on almost every readable diagonal.

## 3. The noise comparison uses an admissible randomized estimator

For any binary tagged prior (I,X), use the optimal Gaussian posterior at
X+Y+rG. This is a randomized estimator based on the available observation
X+Y. Its risk bounds the optimal risk from above. Conditional on X,I,Y,
compare the two Gaussian translates in the bounded squared loss; their
L1 distance is at most C min(1,|Y|/r). This proves NAD5.1 without a
Gaussian-versus-stable density comparison or a hidden conditioning on Y.

The spatial reference noise has beta moment C h^[beta(1+1/sigma)].
Taking r=h^[(1+1/sigma)/2] gives a positive power remainder. The LSP
Gaussian logarithmic risk bound therefore transfers to the stable full
phase observation, whose additional velocity coordinate can only lower
risk. The exactly observed physical time is integrated throughout.

## 4. The fixed-horizon overlap and Jensen step are uniform

Uniform sub-sigma moments and the positive tag probabilities put a fixed
fraction of each tagged law in one compact phase ball at every time.
On one fixed observation ball, continuity and strict positivity of g_H
give a positive lower bound on both tagged convolutions, while boundedness
of g_H bounds their sum from above. Integrating p0 p1/(p0+p1) gives a
time-uniform positive D(t,H).

Integrating the diagonal logarithmic inequality in t0 over J=[a,b], with
H<a, and applying concavity of log to the lower endpoint risk gives

    integral_J integral_r^H M(t0-h,h) dh/h dt0
        >=c |J| log log(1/r)-C.

The shifted risk interval remains inside the interval on which LSP's
averaged risk bound is available. No pointwise-in-time rate is needed.

## 5. Scope retained

The conclusion is a necessary property of the same conservative actual
law. It does not contradict a finite Dini integral of the unnormalized
risk: the normalized uncertainty measure can concentrate on a rare set
of nearly balanced posteriors. A finite normalized logarithmic budget
would exclude the tag, but such a budget remains unproved. Killing terms
must be included for a stopped law. The finite-alpha original-law
refinement in OCC is a separate candidate and is not certified here.

Dependencies reconstructed against: SFC, Git blob
`e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`; SAC, Git blob
`ec8c7d7969fa34837f96dcd64cad3fe875173d6e`; the exact LSP risk/moment
interface in blob `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`.
