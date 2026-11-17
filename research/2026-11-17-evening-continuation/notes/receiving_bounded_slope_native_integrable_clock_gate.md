# Exact native gate for a bounded-slope entropy with an integrable clock

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **BSC28**, version 1.
Status: proved CONDITIONAL native reduction and endpoint/receiver audit.
The required entropy/current family is not constructed here. In
particular no uniform small clock is asserted for a slow transition
from a linear axis profile to a small power.

## 1. Hypotheses of the conditional entropy family

Let L=log(1/alpha). On the one actual GEC27 native law, use the
same immutable original bit, original full even row, true gray/box
stop fixed independently of the observation horizon T, and fixed
retained interval 0<T_a<T_b<H. Initial gray removals belong to the
initial alive law. Direct-flip and initial-wrong errors are paid as
in GEC27 and GRD27.

For each alpha suppose phi_alpha:[0,1]->[0,infinity) is concave,
symmetric, vanishes at 0 and 1, and has one-sided slopes bounded
in absolute value by S_alpha. It is enough to assume C2 on (0,1)
and the ordinary Gaussian entropy chain rule; smooth linear pieces
near the two endpoints are a sufficient concrete regularity choice.
Write

    E_alpha(s,T)=integral P(s,T,y) phi_alpha(u(s,T,y)),
    u=P_1/(P_0+P_1), P=P_0+P_1.                         (BSC1)

All densities in BSC1 are the SAME convolved alive prior. No fixed
reference mass, posterior floor, changed color normalization, or
receiving refit is introduced.

Assume two uniform properties:

1. There exist structural c_*,eta_*>0 such that
   phi_alpha(u)>=c_* for eta_*<=u<=1-eta_*.
2. With a genuine kinetic Gaussian covariance of the GEC/SGC form,
   whose amplitude is bounded above and below by fixed positive
   structural constants, the full physical current plus the exact
   backward copy derivative obeys

       dE_alpha >= -gamma_alpha E_alpha/(T-s) ds
                    on the unkilled ordinary part,
       0<=gamma_alpha<=gamma_*<1.                       (BSC2)

The second item includes the entire original stable generator and
the actual Gaussian Fisher payment. A physical-current lower bound
alone is insufficient. All constants in the stated inequalities
are uniform in alpha, the classical index j, and the retained T.

Finally assume

    S_alpha/log L ->0,
    alpha S_alpha L^(sigma K_f gamma_*) ->0,             (BSC3)

where K_f is a fixed structural exponent large enough for the
native sharp good-set Gaussian face. These are the exact slope
conditions needed below.

## 2. True receiving coefficients are bounded by the same slope cap

For R(P_0,P_1)=P phi(u), its two first variations are

    R_0=phi(u)-u phi'(u),
    R_1=phi(u)+(1-u)phi'(u).                             (BSC4)

Concavity and the zero endpoint values give R_i>=0. Moreover
R_0 is nondecreasing in u, R_1 is nonincreasing in u, and their
endpoint limits are respectively -phi'(1-) and phi'(0+). Hence

    0<=R_0,R_1<=S_alpha.                                (BSC5)

Thus every literal receiving sink has entropy debit at most
S_alpha times its true removed mass. This applies to all jump
overshoots, both small and large marks, continuous exits, and
additional true box/direct-flip removals. No estimate of an
ordinary-versus-receiving posterior difference is required.

At a removal time atom, integrate BSC4 along the actual segment
from the pre-removal colored density pair to the post-removal pair.
The same uniform bounds hold throughout that segment, so its exact
entropy loss is at most S_alpha times the atomic removed mass.
Replacing this secant by the final posterior is unnecessary and
would not be the proof.

On a positive Gaussian floor, bounded first variations have
Gaussian backprojections with bounded second derivatives. The
full even stable current has the ordinary small-mark second-
difference majorant and the full large-mark mass majorant. All
mark pairings therefore remain absolutely legitimate for each
fixed alpha before removing j. The slope cap may grow with alpha;
it is fixed during that classical limit.

Combining BSC2 and the true sinks gives

    dE_alpha >= -gamma_alpha E_alpha/(T-s) ds
                                      -S_alpha dK_j(s), (BSC6)

where K_j is the ONE actual removal-mass measure, independent of T.

## 3. Fine and coarse faces

Symmetry, concavity, the zero endpoint values and the slope bound
give, pointwise,

    phi_alpha(u)<=S_alpha min(u,1-u)
                             <=2S_alpha u(1-u).        (BSC7)

Take delta_alpha=alpha log L and the native fine width
R_f=L^(-K_f), r_f=R_f^sigma. GEC27's genuine gray-stopped Brier
face is C alpha+o_j(1), uniformly in T. Therefore

    E_alpha(T-r_f,T)<=C S_alpha alpha+o_j(1),            (BSC8)

with S_alpha fixed before j tends to infinity. There is no
epsilon^p regularization baseline in BSC8. A construction with
positive axis values would fail this part of the argument and
must pay its separate baseline.

For the coarse face, both original initial color masses remain
structurally positive after removing the small initial gray mass.
Their supports lie in one fixed compact set. Since C_(0,T) ranges
over a fixed compact positive definite set, the two convolved
color densities are bounded below and their sum above on a fixed
output ball. The posterior there belongs to a fixed compact
subinterval of (0,1). The first hypothesis in Section 1 consequently
gives

    inf_(T_a<=T<=T_b) E_alpha(0,T)>=c_0>0.              (BSC9)

This proof uses the actual positive cores, not a Lipschitz
continuity estimate with the growing slope S_alpha. A degenerating
Gaussian amplitude would require a new coarse-face bound and is
excluded explicitly in BSC2.

## 4. Exact horizon integration, including atoms

The integrating factor in BSC6 is (T-s)^(-gamma_alpha). Integrate
to s=T-r_f and then over T in [T_a,T_b]. For every removal time v,

    integral_(v+r_f<=T<=T_b) (T-v)^(-gamma_alpha) dT
       <=C_(H,gamma_*),                                  (BSC10)

uniformly because gamma_alpha<=gamma_*<1. Tonelli applies to the
positive true removal measure, including all its time atoms. The
underlying stop and K_j must be the SAME for every T; a family
of horizon-dependent stops would not justify this step.

Using BSC8--9 gives

    c <= C S_alpha alpha r_f^(-gamma_alpha)
                         +C S_alpha K_j((0,H]) +o_j(1).
                                                               (BSC11)

The established native true-stop estimate is

    limsup_j K_j((0,H]) <= C/log L,

with the extra O(alpha) wrong/direct-flip mass and the vanishing
fixed-alpha box error included. First let j tend to infinity at
fixed alpha and all fixed entropy/observation parameters. Then
BSC11 is bounded by

    C alpha S_alpha L^(sigma K_f gamma_*)
                                +C S_alpha/log L.      (BSC12)

Under BSC3 both terms tend to zero. This contradicts the structural
coarse lower bound. Thus an entropy family satisfying ALL the
Section 1 hypotheses would close the inherited sharp-failure
reduction at the fixed structural target tuple.

## 5. Proposed logarithmic slope sizes and the unproved current

For a candidate linear-to-power transition with lower posterior
u_-=exp(-M^2), upper posterior u_+=exp(-M), and a fixed small p,
the suggested slope cap has size

    S_alpha <= C exp[(1-p)M^2].

If M^2=a log log L and a(1-p)<1, then
S_alpha<=C(log L)^(a(1-p)), which satisfies both conditions BSC3.
Were its COMPLETE Gaussian clock bounded by C(p+M^(-2)), a fixed
small structural p and sufficiently small alpha would make that
clock integrable. The endpoint and true-exit bookkeeping would
then work exactly as above.

That small-clock assertion is NOT established here and cannot be
deduced merely from a slow transition. For a smooth positive
entropy let e(u)=u phi'(u)/phi(u) near the lower axis. Finite-slope
linear behavior has e=1, while a power u^p has e=p. At a downward
crossing through e=1/2,

    -u^2 phi''(u)/phi(u)=e(u)(1-e(u))-u e'(u)>=1/4.       (BSC13)

A transition slow in log u makes a rare-prior rescaling at that
point resemble a local power of exponent 1/2, rather than the
small exponent p. This is a concrete warning about an ALL-prior
clock of order p+M^(-2). Product_current is testing that warning
with an exact common-row Gaussian current calibration. No
counterexample to the native law or the target is asserted by
BSC13 alone.

## 6. Posterior stopping does not preserve the Gaussian prior for free

An observed-output sink selected by a posterior threshold has
Euler coefficient phi(u) if it removes that SAME observed
phase/noise population. But subsequent survival conditioning then
correlates phase with the Gaussian noise. Its alive observation
need not be a fresh Gaussian convolution of a finite phase prior,
so the GFC/DFG posterior covariance identities cannot be imported
unchanged.

Refreshing the Gaussian restores a convolution, but the latent
removed population was selected by the earlier observation. Its
sink is now tested against a different ordinary observation and
the literal receiving/refit difference must be paid. A stopped
augmented Gaussian process could be studied directly; its full
copy and boundary equation is an additional obligation. Neither
choice is silently included in BSC6.

## Sources and exact remaining task

- GEC27 v1, blob `7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`:
  same-bound native law, true gray/box measure, exact horizon
  integration, sharp Gaussian face and compact coarse cores.
- SGC27 v2, blob `c7d805706ca3e8d5ef6f011b11ea43845c3a13bf`:
  actual covariance convention and full receiver bookkeeping.
- GRD27 v1, blob `c8bc647796d48f2f3ba0612e2eca07560d3cfd91`:
  true receiving posterior and time-atomic secant convention.
- GFC28 v1, blob `2e8c26a824096a5be95171fd9fd5ecef1d4dd8dd`:
  the proved untruncated power physical current, which does not
  prove BSC2 for a truncated entropy.

The remaining task is a valid entropy/current mechanism satisfying
BSC2 and BSC3 on the actual native law, or a new native estimate
paying the transition region where an all-prior small clock fails.
The bounded-slope native endpoint and true-exit ledger itself has
no unpaid posterior denominator or hidden logarithmic factor.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
