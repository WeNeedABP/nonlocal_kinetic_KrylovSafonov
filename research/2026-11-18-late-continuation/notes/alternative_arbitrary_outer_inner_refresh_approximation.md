# Arbitrary actual outer marks and independent inner refresh

Date: 18 November 2026 UTC. Author: `/root/alternative`.
Identifier: **AIR31**, version 2.
The extension was proposed by `/root`; this note supplies its precise
filtration, receiver, density, and comparison statements.
Status: proposed complete auxiliary theorem; independent audit requested.

The reference keeps the original outer point process as an exogenous
adapted process. It is generally history dependent and does not preserve
a common state-only coefficient row for different colors. No native
profile equation or source-fidelity property is transferred to it.

The analytic input is SOP31 v3,
`alternative_scalar_occupation_primitives_full_tail.md`,
blob `854c4e42b4e2fb1e5de1c2acfbffe1fd572a92c3`, especially its
actual predictable-law translation estimate and same-stop smoothing
comparison. OST's refresh count and BCP's velocity barrier remain its
upstream inputs; they are not new assertions here.

After version 1, the full TBI antecedent was recovered and read:
`research/2026-10-28-continuation/truncated_baseline_interlacing_density.md`,
blob `289c16f3fa2521eea1e591e26979c92315bf116f`. Its Section 2 already
contains the exact truncated-stable kinetic Fourier density proof
reproduced in AIR8--10. Its Section 3 constructs a different reference:
outer acceptance is evaluated at that reference's own state. AIR's
addition is the **original-history outer retention**, its coupling to
the given full law, and the uniform same-stop time-primitive TV estimate.
The smooth truncated-kernel density itself is inherited, not a new
result. Version 1 is retained unchanged in the versions directory.

## 1. A precise enlarged-filtration construction

Let the original actual law (X,V) on [0,H] have the full predictable
increment-even row q_t(w), lambda<=q_t(w)<=Lambda, stable order sigma
in (0,2), zero symmetric-cutoff drift, and no continuous velocity
martingale. Let I in [0,1] be measurable in the original initial
sigma algebra and tau<=H an original stopping time. Fix epsilon in
(0,1] and a_0 in [lambda,Lambda].

Write the original mark measure as N. In its original filtration,

    V_t=V_0+O_t^epsilon+M_t^epsilon,
    O_t^epsilon=integral_(0,t] integral_(|w|>=epsilon) w N(ds,dw).
                                                               (AIR1)

The outer sum has finitely many marks on a finite horizon almost
surely. No absolute large-jump first moment is assumed. The inner
M^epsilon is the compensated square-integrable martingale of marks
|w|<epsilon. Increment evenness cancels every finite symmetric-annulus
drift, so AIR1 is the exact original decomposition.

On a product extension, adjoin a symmetric Levy martingale L^epsilon
independent of the **entire original path sigma algebra**, with jump
density a_0 1_(|w|<epsilon)|w|^(-d-sigma). Define

    V_t^ref=V_0+O_t^epsilon+L_t^epsilon,
    X_t^ref=X_0+integral_0^t V_s^ref ds.                    (AIR2)

The original outer selector is never re-evaluated at (X^ref,V^ref),
and it never sees the newly added inner noise. Enlarge the time-t
filtration only by the independent L^epsilon history up to time t.
The original compensator then remains its original compensator.
In this enlarged filtration the reference law has row

    q_t^ref(w)=q_t(w)1_(|w|>=epsilon)
                         +a_0 1_(|w|<epsilon).             (AIR3)

It is predictable, increment even, and between lambda and Lambda.
It need not be a function of the reference current phase. SOP31 A
requires no such Markov representation. The original tau is also
a stopping time for this enlarged filtration.

## 2. Path comparison and time-primitive total variation

The two velocities differ only by the square-integrable martingale

    D_t=M_t^epsilon-L_t^epsilon.

Independence gives zero cross quadratic variation. The original
upper row bound and the independent inner compensator give

    E sup_(t<=H)|D_t|^2 <= C_H epsilon^(2-sigma),
    sup_(t<=H)|X_t-X_t^ref| <= H sup_(t<=H)|D_t|.          (AIR4)

This estimate has no shell-count constant and retains all original
outer marks, including their actual receivers and decision history.

Fix a unit vector e, a bounded Lipschitz psi:R^d->R, and deterministic
J subset [0,H]. Form both scalar occupation primitives with the same
I and the same original tau:

    nu_J(B)=E[I integral_(J intersect [0,tau))
                            psi(V_t)1_(e dot X_t in B)dt],
    nu_J^ref(B)=E[I integral_(J intersect [0,tau))
                   psi(V_t^ref)1_(e dot X_t^ref in B)dt]. (AIR5)

SOP31 A applies to each marginal actual predictable law. If b>0 is
its spatial translation exponent, convolve both measures at scalar
spatial radius rho. Their two unsmoothing costs total at most
C||psi||_BL rho^b. AIR4 and the translation bound for the mollifier
give the smoothed difference at most

    C||psi||_BL epsilon^((2-sigma)/2)(1+rho^(-1)).

Choosing rho=epsilon^((2-sigma)/(2(1+b))) proves

    sup_J ||nu_J-nu_J^ref||_TV
        <= C||psi||_BL epsilon^theta,
    theta=(2-sigma)b/[2(1+b)]>0.                         (AIR6)

The constants are uniform over the original arbitrary full row,
entrance, and stop. The reference in AIR6 is not the additive stable
law unless the actual outer row was already constant. Nor is its
stopping rule replaced by the reference path's own geometric exit.

## 3. The reference has smooth phase marginals at every positive time

Conditional on the complete original history, the outer path and
entrance in AIR2 are fixed and the independent L^epsilon is unchanged.
At each deterministic t>0,

    (X_t^ref,V_t^ref)=Z_t^outer+
                (integral_0^t (t-s)dL_s^epsilon,L_t^epsilon),
                                                               (AIR7)

where Z_t^outer is measurable in that original history. The second
term has a bounded smooth phase density p_(epsilon,t). Here is a
direct Fourier check, requiring no transition-density theorem for
rough rows. With

    Psi_epsilon(zeta)=a_0 integral_(|w|<epsilon)
                             (1-cos(zeta dot w))nu(dw),

stable scaling and the finite outer-mark mass give

    Psi_epsilon(zeta)>=c|zeta|^sigma-C epsilon^(-sigma).
                                                               (AIR8)

The modulus of the phase characteristic function is

    exp[-integral_0^t Psi_epsilon(eta+s xi)ds].            (AIR9)

For each fixed t>0, norm equivalence on the finite-dimensional space
of affine functions s->eta+s xi gives

    integral_0^t |eta+s xi|^sigma ds
                          >=c_t(|eta|^sigma+|xi|^sigma).

Thus AIR9 is bounded by

    exp(Ct epsilon^(-sigma))
                  exp[-c_t(|eta|^sigma+|xi|^sigma)].       (AIR10)

Multiplication by any polynomial remains integrable in (xi,eta).
Fourier inversion proves p_(epsilon,t) belongs to C_b^infinity in
the full phase. These constants may diverge as epsilon decreases or
as t approaches zero; no uniform small-epsilon bound is asserted.

The stopped, initial-weighted reference measure at time t therefore
has the explicit phase density

    p^ref(t,z)=E_original[
          I 1_(t<tau) p_(epsilon,t)(z-Z_t^outer)].        (AIR11)

All phase derivatives may pass through this bounded mixture at each
t>0. The density is jointly measurable in (t,z), so its ordinary
physical-time phase occupation is absolutely continuous. The formula
uses that tau and I belong to the original history; there is no
future-conditioned generator assertion. Conditional independence in
AIR7 is only a way to compute this reference marginal.

## 4. What this approximation does and does not control

AIR6 is a constructive uniform approximation, in time-primitive TV,
of arbitrary actual scalar spatial velocity moments by moments of
laws with smooth phase marginals. The exact outer decision history
is retained. The analytic modulus does not depend on how many inner
shells the original coefficient uses.

For a smooth temporal mollifier at scale Delta, integration by parts
against the measure-valued primitive also gives

    ||chi_Delta *_t (mu-mu^ref)||_TV
            <=C(1+H/Delta)||psi||_BL epsilon^theta,        (AIR12)

where mu and mu^ref are the joint (t,e dot x) moment occupations from
AIR5. The endpoint of the finite time interval is retained in this
bound. It does not remove the temporal mollifier.

Uniform primitive convergence does not imply convergence in joint
physical-time--position total variation. For instance narrow spatial
approximations to the moving measure dt delta_(x=t) have strongly
convergent interval primitives while their joint measures remain
singular in the limit. Such an example is not an admissible noisy
kinetic law; it identifies the exact invalid functional-analytic
inference that AIR6 alone would permit. AIR10 supplies no uniform
reference-density estimate with which to repair it.

Finally, if the original q was one common state row for two native
colors, AIR3 is not automatically one common row conditional on the
reference phase: its conditional averages can retain color-dependent
original-history information. The original classical equation,
martingale fidelity, and native jump-energy budgets cannot be assigned
to AIR2 without an additional proved comparison. Those are separate
remaining obligations, not consequences of this construction.
