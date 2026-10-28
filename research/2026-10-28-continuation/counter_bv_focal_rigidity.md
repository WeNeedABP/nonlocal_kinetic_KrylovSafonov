# Bounded-variation focal clocks cannot create an all-time spatial carrier

Date: 2026-10-28. Author: /root/counterprobe.
Status: auxiliary proof; separate reconstruction requested. This rules out a
specific extension of the endpoint KES mechanism. It does not resolve the
unrestricted Hölder problem or exclude arbitrary Borel spatial labels.

## FCR1. Precise setting

Let (X,V) be an existing conservative kinetic semimartingale on [0,T],
dX=V dt, with càdlàg velocity, no continuous local-martingale part, zero
velocity drift relative to the truncation h(w)=w 1_{|w|<=1}, and predictable
increment-even jump density

    lambda |w|^(-d-sigma) <= K_t(w) <= Lambda |w|^(-d-sigma),
    0<sigma<2.

These are actual characteristics, not merely forward equations. No initial
density, Markov property, uniqueness, or full first moment is assumed.
A process is called driftless below only when its ENTIRE predictable
finite-variation characteristic IN THE SAME FILTRATION carrying (X,V,C)
vanishes for this symmetric truncation; in particular, a singular continuous
drift is not allowed. Passing to the natural filtration of Y alone and
projecting a nonzero drift is not authorized. A deterministic
absolutely continuous operational clock preserves this meaning. Allowing
an unrecorded finite-variation drift would invalidate the conclusions.

Two conclusions hold.

**FCR-D.** Let C:[0,T]->R^(d x d) be deterministic càdlàg and of bounded
variation. Suppose Y=X+C(t)V has no deterministic-time jumps and is
driftless. Then on (0,T)

    C(t)=C_0-t Id.                                      (FCR1.1)

Consequently det C(t) vanishes at at most d distinct times. A full
spatial focus C(t)=0 can occur at most once. A deterministic focal
matrix cannot be restarted, folded, or changed on a fat Cantor time set
while preserving an actual driftless projected law.

**FCR-A.** Let c be an adapted continuous real-valued finite-variation
process, and suppose Y=X+cV is driftless. Then, pathwise almost surely,

    c'_ac(t)=-1 for Lebesgue-a.e. t,
    |dc_s| is carried by {t:V_t=0},
    Lebesgue{t:c(t)=0}=0.                              (FCR1.2)

Here dc_s is the singular part of the finite-variation measure dc.
Thus even adapted continuous BV clock resets cannot make the focal
coordinate equal position on a set of positive physical-time measure.
The assertion does not say that adapted singular resets are impossible;
they may be supported on the random zero set of velocity.

## FCR2. Velocity avoids every deterministic affine hyperplane

For every deterministic t>0, every unit vector e, and every a in R,

    P(e.V_t=a)=0.                                      (FCR2.1)

Here is a direct actual-law proof, avoiding any density inference. It is
the one-jump specialization of the selected-original-jump argument used
in research/2026-10-28-window/label_rigidity_monotone_graph_exclusion.md
(MGE2--4); the needed construction is spelled out below.

Set s=t-delta, A=delta^(1/sigma), and choose the F_s-measurable sign
q in {-1,1} so that q(e.V_s-a)>=0. Select from the actual jump measure
a finite even channel J(w)dw dt, equal to a sufficiently small constant
multiple of lambda |w|^(-d-sigma) on the two balls of radius eta A
centered at +A e and -A e, and zero elsewhere. Its rate is comparable
to A^(-sigma) and it is below the actual intensity. Independently
marking the original jumps implements this channel. Its counting measure
has deterministic compensator; conditional on F_s it is a Poisson
random measure with this deterministic intensity.

Choose epsilon smaller than eta. On [s,t] suppress only the residual
original jumps with |w|>epsilon A, using the mean-one likelihood

    D=exp(integral_s^t ell_r dr)
                   1_{no residual jump with |w|>epsilon A},

where ell_r is their original predictable rate. The removed rate is
bounded by C Lambda epsilon^(-sigma) A^(-sigma), so

    D <= exp(C Lambda epsilon^(-sigma)).                (FCR2.2)

Both selected and removed channels are even. Under the changed law the
retained small residual velocity is a square-integrable martingale,
with conditional expected bracket at most

    C Lambda delta (epsilon A)^(2-sigma)
        = C Lambda epsilon^(2-sigma) A^2.               (FCR2.3)

Let E be the event of exactly one selected jump, in the ball near q A e,
and no other selected jump. Its conditional changed-law probability is
one fixed q_E>0, since delta A^(-sigma)=1; q_E depends on eta and the
structural parameters but NOT on epsilon. Conditional Doob from (FCR2.3)
gives

    Q(sup_(s<=r<=t)|M_r-M_s|>A/4 | F_s)
        <= C Lambda epsilon^(2-sigma).

Choose epsilon so that this is <=q_E/2. The elementary union bound then
gives Q(E and small-residual-good | F_s)>=q_E/2. This argument does not
condition on future accepted residual jumps or assume their independence
from the selected skeleton. In particular no enlarged-filtration
skeleton theorem is required for this one-jump escape.
Take eta<1/8. On the resulting event,

    q(e.V_t-a) >= 5A/8.

The likelihood bound (FCR2.2) transfers this to an original-law
conditional probability at least p>0, independent of delta, the
initial state, and the actual predictable coefficient. Thus

    P(e.V_t=a | F_(t-delta)) <= 1-p.                    (FCR2.4)

There is no jump at the deterministic time t, because the compensator
has an absolutely continuous time marginal (first count jumps exceeding
1/n, then take the countable union). Hence V_t and the hyperplane event
are F_(t-)-measurable. Upward conditional convergence as delta decreases
to zero turns (FCR2.4) into 1_{e.V_t=a}<=1-p, proving (FCR2.1).
In particular, by Fubini,

    integral_0^T 1_{V_t=0}dt=0 almost surely.            (FCR2.5)

The argument does not claim absolute continuity of the velocity law.

## FCR3. The exact finite-variation characteristic of a focal projection

First take a continuous locally bounded predictable matrix-valued BV
process C. Semimartingale integration by parts gives

    d(X+CV)=C dV+V dt+(dC)V.                            (FCR3.1)

Products in the final term mean the matrix measure dC applied to the
velocity; changing V to V_- has no effect for continuous C. No
quadratic cross term is present because C is continuous BV.

The transformed jump measure is the push-forward under w -> C_t w.
Its truncation correction is the integral of

    h(C_t w)-C_t h(w)

against the even measure K_t(w)dw. It is zero. Indeed the integrand is
odd and absolutely integrable: it vanishes in a sufficiently small
neighborhood of zero after localization on a bound for C, and its
large-increment part is bounded/integrable. This remains valid for
singular matrices C; no inverse is used. It also remains valid for
sigma<=1, with no unjustified full first moment.

Consequently the entire predictable finite-variation characteristic of
the projected law is exactly

    F_t=integral_0^t V_r dr+integral_0^t (dC_r)V_r.     (FCR3.2)

Locally boundedness of càdlàg V and localization of the BV norm suffice
to define this pathwise term. If the projected law is driftless, uniqueness
of semimartingale characteristics forces F to vanish identically.

## FCR4. Deterministic matrix rigidity

Any jump of deterministic càdlàg BV C occurs at a deterministic time.
At such a positive time t, velocity has no jump, so

    Delta Y_t=(Delta C_t)V_t.

If Delta C_t were nonzero, a nonzero row of this fixed matrix and
(FCR2.1) would imply P(Delta Y_t=0)=0. This contradicts the assumed
absence of deterministic-time jumps of Y. Hence C is continuous on
the open interval. The endpoint values are immaterial to the conclusion.

Let mu=dt+sum_(j,k)|dC_jk| on a compact subinterval of (0,T), and
write the deterministic matrix measure Id dt+dC as H(t)mu(dt).
By (FCR3.2), driftlessness implies

    H(t)V_t=0 for mu times P-almost every (t,omega).     (FCR4.1)

For each deterministic t>0 with H(t)!=0, at least one row is a
nonzero deterministic vector, and (FCR2.1) gives
P(H(t)V_t=0)=0. Fubini in (FCR4.1) therefore gives H=0 mu-a.e.
Thus dC=-Id dt, proving (FCR1.1). Finally
det(C_0-t Id) is a polynomial of degree d with leading coefficient
(-1)^d, so it has at most d distinct real roots.

## FCR5. Adapted scalar clocks: the exact remaining flexibility

For C=c Id, equation (FCR3.2) says, as a pathwise vector-valued measure,

    V_t(dt+dc_t)=0.                                    (FCR5.1)

The absolutely continuous part gives V_t(1+c'_ac(t))=0 for almost
every physical time, almost surely. Equation (FCR2.5) gives
c'_ac=-1 almost everywhere. The singular part of (FCR5.1) gives
V_t dc_s(t)=0; since the scalar Radon--Nikodym derivative of dc_s
against |dc_s| is a sign, this says |dc_s| is supported on {V=0}.

A real BV function has derivative zero at almost every point of any
fixed level set. For completeness, almost every point of that level set
is a Lebesgue density point and a point of differentiability; a nonzero
derivative would prevent nearby points on one side from retaining the
same value, contradicting density one. Applying this pathwise to {c=0}
and combining it with c'_ac=-1 proves its zero Lebesgue measure.

This argument permits singular clock variation carried by a random
velocity-zero set. It does not silently claim that every adapted clock
is affine, or that a deterministic hyperplane statement can be used
conditionally at an arbitrary random time.

## FCR6. Consequence and exact limitation for dense-focus constructions

The inherited KES lift uses C(t)=(T-t)Id; its nonkinetic singular label
is visible from X+(T-t)V, becoming a pure spatial label only at T.
FCR-D proves that replacing this by a deterministic BV focal matrix
cannot create infinitely many focal times while retaining the driftless
nonkinetic mechanism. FCR-A also excludes positive-time focusing from
adapted continuous scalar BV resets. In particular, a proposed fat-Cantor
focus set is incompatible with the actual characteristic calculation.

These statements do NOT exclude a label becoming spatial for another
reason while C is nonzero; a degenerate conditional velocity law could
in principle make it recoverable. They do not cover arbitrary non-BV
or jump-correlated transformations, nor do they exclude a new
construction that directly controls an entire kinetic phase law.
The unrestricted Hölder target and all-time Borel-label obligation
remain unresolved. A viable continuation of the focus route must pay
the extra projected drift, or give an actual non-focal segregation
mechanism, instead of concatenating the driftless KES identity.

