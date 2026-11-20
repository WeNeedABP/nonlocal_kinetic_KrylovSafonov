# VMI35 — The exact moment-current interface after velocity posterior purification

20 November 2026. Author: `/root/duality_alternative`.
**Exact algebra and a scale diagnostic; not a target closure.**

Input VPR35 is `alternative_velocity_posterior_risk_and_original_row_covariance.md`,
blob fb8de88f582eeda59ff1ae208e0cf06c536c5f81. The issue here is whether
its small COLOURED covariance creates the missing physical conditional
velocity spread or removes the fine-age clock of a kinetic observer.
Neither conclusion follows from the identities alone.

## 1. Gaussian observation and the common mixed transport current

For this section use a Gaussian velocity observation of covariance e^2 I.
The VPR Bayes-risk proof still applies because its density is bounded by
C e^sigma |w|^(-d-sigma). Relative derivative bounds may be taken on fixed
observed velocity compacts when the original source velocities are bounded.
No global bounded Gaussian score is asserted.

Write

    P=K_e mu,       G=K_e(g mu),       b=G/P.

The observed noise currents obey the exact Stein identities

    J=K_e((v-y)mu)=e^2 grad_y P,
    J_g=K_e((v-y)g mu)=e^2 grad_y G,
    C_tr=J_g-bJ=e^2 P grad_y b.                          (M1)

Thus VPR's small transport covariance is a small VELOCITY derivative
of the posterior. It is not an estimate for the entire common current J.

The exact mass equation has the mixed term

    partial_t P+div_x(yP)+e^2 div_x grad_y P=L_A^*P,      (M2)

with the same full observed original row A as in VPR. All true boundary
and source terms remain if present. In particular the term
e^2 div_x grad_y P cannot be deleted because its coefficient is small.

## 2. The artificial pressure cancels even after colour purification

To isolate the algebra, temporarily suppose b=h(t,x) is a smooth
velocity-independent decoder and all coloured source errors vanish.
Subtract h times M2 from the equation for hP. The collision terms cancel
because h is independent of the collision velocity. The result is

    P partial_t h
       +grad_x h dot [yP+e^2 grad_y P]=0.                (M3)

For every compact smooth velocity test phi, Gaussian integration by parts
gives the exact identity

    integral [y phi(y)-e^2 grad_y phi(y)]P(dy)
          =integral v (K_e phi)(v)mu(dv).               (M4)

Consequently M3 tested against phi contains the ORIGINAL velocity,
weighted by K_e phi. It does not contain an additional independent
velocity of covariance e^2 I. M4 is valid as a conditional measure
identity at each unblurred base, and does not need a spatial density.

When actual second moments and legitimate unbounded moment tests are
available, this is the familiar cancellation

    integral y tensor y P = integral v tensor v mu+e^2 m I,
    integral y tensor (e^2 grad_y P) = -e^2 m I.         (M5)

The first artificial pressure is cancelled exactly by the common mixed
current. A full stable target law need not have second moments or finite
overshoot first moments; M4 with compact phi is the appropriate bounded
identity and does not import those extra hypotheses. M5 is only its
finite-moment illustration.

Small colour covariance C_tr does not remove the second term of M3.
Indeed when b=h exactly, C_tr is zero, yet that common term is still
present and cancels M5. At a singular base supported on a physical
velocity graph, the corrected velocity in M4 is the graph velocity.
This is an algebraic calibration, not an admissible full-stable kinetic
counterexample: such a graph need not satisfy the full mass equation.

For nonsmooth limiting h, M3 is not an automatic product rule. It can
only be used through controlled smooth dual approximations or a proved
renormalization statement. The cancellation above already occurs for
smooth h, so assuming that extra regularity would not create the
missing physical covariance.

## 3. Relation to the existing compensated-integrability route

FPI, blob 33dc01e04581a0e1cd37b03fe72d82fba0ddb18b, proves that a true
conditional velocity spread hypothesis for the original occupation gives
quantitative spacetime density by the positive moment tensor and Serre's
measure theorem. Its current divergence is paid by bounded original
velocity tests and the true endpoints. That is a conditional result:
the lower bound on PHYSICAL conditional covariance remains its premise.

M1–M5 show exactly why VPR does not provide that premise for free.
It pays row-feature correlations and the coloured part of a Gaussian
transport correction. The common correction retains the original
physical moments and cancels artificial observer variance.

The prior GMC28 note, blob 84384f4090d427bf3c7e03e29db0a94ea8959f01,
concerns a different 2-by-2 matrix: its entries are the moments of the
LABEL (1,g), and its entropy is P Var(g | observation)^p. Its exact
live-label source GMC20–21 remains relevant, but that matrix should
not be confused with the physical (1,v) moment tensor in FPI.

## 4. A fixed vertical floor does not by itself remove the kinetic age clock

Let P_h be the constant-reference kinetic semigroup with stable order
sigma. Its Fourier damping, with the free-flight convention, is

    exp[-lambda integral_0^h |eta+s xi|^sigma ds].

A physical source velocity increment w is observed after age h in the
direction (h w,w). Consider first a final velocity floor

    S_h=K_e P_h.

The exact diagonal physical/auxiliary identity involves
S_h(A_q^*-A_lambda^*) on the original law; the constant transport cancels.
However the Fourier multiplier of K_e only damps eta. At eta=0 and

    xi=h^(-1-1/sigma) xi0,

the kinetic damping stays of fixed nonzero size, while the source jump
frequency is

    |h xi+eta|^sigma=h^(-1)|xi0|^sigma.                  (M6)

Thus a vertical floor AFTER kinetic evolution does not uniformly bound
the source-mark clock as h decreases to zero. Its spatial component still
sees the kinetic fine scale. The terminal h=0 observer is well behaved,
but no uniform estimate in a punctured interval follows from that fact.

Reverse the order:

    S_h=P_h K_e.

Now the initial velocity floor damps the source jump frequency
eta+h xi, but the exact generator difference contains

    K_e A_q^*-A_lambda^*K_e
       =K_e L_q^*-L_lambda^*K_e-div_x J.                (M7)

This is just the transport commutator from M2. VPR pays the colour-only
part C_tr of this current, while its common part is the correction
already displayed in M3–M5. Assigning it a positive elliptic or
hypoelliptic sign would require a further argument.

M6 is a constant-reference multiplier diagnostic. It does not claim
that every nonlinear posterior entropy necessarily has the worst clock;
it rules out replacing its actual directional smoothing scale by e
without an additional cancellation.

## 5. Remaining executable use of VPR

At fixed e, VPR gives a genuine small covariance with every rough mark
and a small original feature current. A closing duality argument would
have to consume the resulting COMMON equation while retaining M2's
mixed current, or prove a physical conditional-spread/renormalization
mechanism from the original full stable equation. The existing compact
height decoders may help justify controlled dual tests, but are not an
estimate for the common current by themselves.

No generic uncoloured absolute continuity, physical rank improvement,
or uniform kinetic observer clock is established here.
