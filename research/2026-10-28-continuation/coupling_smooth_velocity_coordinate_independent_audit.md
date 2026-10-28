# Independent audit of smooth-coordinate stable maximal bounds

Date: 2026-10-28. Auditor: `/root/lph_audit`.
Source: `coupling_smooth_velocity_coordinate_maximal.md`, Git blob
`d91c37969d43f25783619f4f6938589e48ad5c6c`.
Verdict: **NO_GAP_FOUND**. The audited revision explicitly includes
C1-time/C2-velocity Ito regularity and a common time modulus for D_zF
when varying the family. The Fourier statement is used on the fixed
compact time interval of application.

The auditor independently derived the drift/annulus argument before
reading the full source, and then checked DMT1--4 against the actual
NDF/VCF proof and QLP's raw Markov realization. The conclusion covers
every 0<sigma<2; it does not discard the non-even transformed drift.

## 1. The exact truncation drift

Write Delta=Phi(v+w)-Phi(v). Applying the jump Ito formula first in
the original symmetric truncation produces the small-jump correction
`integral_(|w|<=1)(Delta-DPhi(v)w)K(w)dw`. Converting the transformed
jumps to truncation `z 1_(|z|<=r)` adds the ordinary difference of
the two truncation terms. Together, after the stated time/drift
cancellation, these equal

    PV integral Delta 1_(|Delta|<=r) K(w)dw,

since the original linear compensator has zero integral on every
symmetric annulus. For sufficiently small r the support of the retained
transformed jumps lies in a bounded small original ball. No large-jump
first moment is required, including when sigma<=1.

Global diffeomorphism and the derivative bounds imply global upper
and lower distance bounds: the inverse derivative is bounded by 1/l,
and integration along straight segments in the full range proves the
lower distance estimate. The transformed density is therefore stable
comparable, with lower constant `lambda l^(d+sigma)/L^d` and upper
constant `Lambda L^(d+sigma)/l^d` before any bounded clock multiplier.

## 2. The measurable-kernel cutoff mismatch is paid

Let A=DPhi(v), and write

    Delta_+=Aw+R_+,    Delta_-=-Aw+R_-,
    |R_+|,|R_-| <= M|w|^2/2.

Symmetrization pairs the ORIGINAL equal densities K(w)=K(-w). On
common membership in the retained transformed ball, the paired
increment is bounded by M|w|^2 and |w|<=r/l, giving the claimed
`C Lambda M r^(2-sigma)` integral.

On a mismatch of membership, one retained increment again gives
|w|<=r/l. The common linear radius |Aw| must be within
`M r^2/(2l^2)` of r. If Mr is sufficiently small, this set is an
ellipsoidal annulus with |w| comparable to r and volume at most
`C M r^(d+1)`. The retained increment has magnitude at most r and
K is at most `C Lambda r^(-d-sigma)` there. Their product gives
the same `C Lambda M r^(2-sigma)` bound.

This argument needs no continuity, derivative, angular regularity,
or source-receiver symmetry of K. The integrable estimates also
establish existence of the displayed principal value. If M=0,
membership is symmetric and the drift vanishes exactly.

## 3. Conditional maximal estimate and natural rescaling

Split the transformed jumps at a fixed fraction of radius r. The
large-jump count has conditional expectation at most `C h r^-sigma`;
the small compensated martingale has conditional quadratic variation
at most `C h r^(2-sigma)`. The remaining drift variation is at most
`C h M r^(2-sigma)`.

One may either use DMT3's small-h proof and the trivial bound for
larger h, or bound the drift contribution by

    C h M r^(1-sigma)
       <= C h r^-sigma   when Mr is bounded.

Both give the asserted conditional maximal probability. The proof
is valid after stopping and under any bounded positive clock factor.
At the Fourier scale r, the rescaled drift parameter is Mr, so
small scales improve rather than worsen this estimate for every
sigma. This is precisely why the argument avoids the subcritical
obstruction of an uncanceled fixed drift.

## 4. The imported Fourier argument uses no additional evenness

In NDF, evenness is used in the maximal estimate. The finite actual
receiver channel, its first-jump compensation, and its common killed
continuation only use a pointwise stable floor, that maximal estimate,
and one consistent Markov family. DMT supplies all of these under
its explicit extra Markov premise. The possibly non-even removed
receiver channel causes no difficulty: survival is always estimated
under the original transformed law, as in NDF.

For a nonlinear observable, the controlled-loop phase error from
the second velocity derivative is O(r). Time variation of D_zF
contributes its modulus at O(r^sigma). Both vanish as r decreases.
The common central phase is retained, so no bound involving a large
initial velocity is silently introduced. VCF's boundary-shell loss
and receiver construction use the same maximal estimate. These facts
give the stated high-frequency contraction and its iteration. On a
fixed compact time interval the bounded low frequencies are paid
by a larger harmless prefactor.

Uniform bounded D_tD_zF is a sufficient common modulus and is exactly
what QLP supplies. An unrelated varying family with no common time
modulus would not inherit a uniform frequency threshold.

## 5. QLP's strong Markov interface is literal

There is no need to infer Markov uniqueness for a projected generator.
Before clocking, use the accelerated longitudinal velocity
`W_1=V_1+a+qt`. The raw state `(Y,W_1,V_perp)` is an autonomous
finite-interlacing Markov process: its deterministic drift is known,
and the coefficient is `kappa(Y,V_perp,w)`. Physical arrival time
does not enter that coefficient.

On the retained signed branch, the monotone Y-clock is its ordinary
hitting-plane time change. At each fixed Y the global h coordinate
in QLP is an invertible change of W_1, leaving V_perp unchanged.
Thus the closed `(y,E)` family comes from a genuine Markov time
change and invertible coordinate change, not from an unproved
state-dependent thinning SDE uniqueness assertion.

QLP's velocity Hessian is O(1/L_n), its global velocity map is
uniformly bi-Lipschitz, and its clock factor is uniformly bounded.
Its continuous time/transport terms cancel exactly before applying
the Ito correction. Therefore the all-order drift bound pays the
extension of its finite-variation argument to sigma>=1. This audit
does not replace the separate QLP confinement, limit, or original
classical sharp-failure interfaces.
