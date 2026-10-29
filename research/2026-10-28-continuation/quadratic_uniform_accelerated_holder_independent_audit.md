# Independent audit of uniform accelerated-autonomous Holder regularity

Date: 2026-10-28. Auditor: `/root/lph_audit`.
Main source: `quadratic_phase_uniform_exact_holder.md`, Git blob
`76854a5661090e143c4a901cb9b3ad00353703fb`.
Large-parameter source: `general_closure_quadratic_large_parameter.md`,
Git blob `070947f2f05ae0ad31bc03352fecae659b41448b`.
Verdict: **NO_GAP_FOUND**, relative to the explicitly cited, separately
audited original-classical sharp-failure and exact-label reduction.
This establishes the stated proper coefficient class only.

The auditor read QPU and the revised all-order/full-accelerated-velocity
QLP in full, independently reconstructed their bounded and unbounded
parameter alternatives, and separately audited DMT at source
`d91c37969d43f25783619f4f6938589e48ad5c6c`. The original NDF/LTF/VCF,
XIH marked-law interface, and Lagrangian/focal limit arguments were
also inspected during the present audit work.

## 1. Exact class and preservation before the limit

The theorem concerns precisely

    kappa(x_1+a t+q t^2/2, v+qt e_1, w).

All accelerated-velocity components may enter arbitrarily measurably.
A separate original longitudinal velocity would equal `W-a-qt`
and retain the unknown arrival time; it is correctly excluded.
There is likewise no separate physical-time or transverse-position
argument. The acceleration is aligned with the chosen spatial phase.

Direct expansion of the kinetic Galilean substitution gives the
displayed `a_r=(a+qt0+v0,1)/r`, `q_r=q r^(sigma-1)`. The accelerated
velocity has a constant shift plus r times the new accelerated
velocity. Both output changes are absorbed in the Borel coefficient
without changing physical increment ellipticity. Time reversal and
velocity reflection preserve the same unrestricted real-parameter
class. At fixed physical time, the map from phase to its scalar
position argument and d accelerated-velocity arguments has full rank;
representative repairs and extensions can therefore be performed in
the allowed argument space. The original equation/source exceptional
sets are instead paid by the raw phase-density argument.

The small-increment baseline replacement and fixed finite channel J
retain the coefficient class. The marked channel is split before the
raw limit, so the laws used below converge to the designated actual
Q with the LSP classifier. The proof does not substitute arbitrary
solutions of a transformed martingale problem.

## 2. Why the required Markov family is actual

With `Y=X1+a t+qt^2/2`, `W=V1+a+qt`, the raw autonomous state is
`(Y,W,V_perp)`. It has transport Y'=W, deterministic W drift q, and
coefficient `kappa(Y,W-a,V_perp,w)`. Its additive small-jump baseline
and finite Borel residual proposals give the same literal recursive
strong Markov construction as the original raw laws.

On a signed branch, Y is strictly monotone before killing. Hitting
successive Y-planes is therefore a legitimate strong-Markov time
change. The subsequently chosen global h maps W invertibly into E
at each plane. These two facts supply the common continuation family;
closure of a projected formal generator is not used as a substitute.

## 3. Bounded parameters and exact arrival coordinates

After a deterministic restart, both positive limiting tags can be
restricted to one common small phase box by actual full phase support.
The box boundary can be chosen to have zero limiting mass. Restriction
is at a known time and does not condition on future survival.

Choose W in a positive compact interval and set `E1=h(W)-qy`,
`E_perp=V_perp`, with h globally increasing and equal to W^2/2
on that interval. In y-time, W drift is q/W and

    partial_y E1+h'(W)q/W=-q+q=0.

DMT retains the remaining transformed jump-truncation drift. Its
bound is uniform along the bounded parameter subsequence, at every
0<sigma<2. Thus the subcritical order causes no uncanceled drift
problem.

The observable `G=(1/W,E_perp/W)` is exactly the derivative of
physical arrival time and transverse position. Since dW/dE1=1/W,
its Jacobian determinant is `-W^(-(d+2))`. The other derivative and
time-modulus bounds are uniform on the fixed confined domain.
DMT/VCF consequently give uniform smooth arrival densities for both
tagged raw mixtures. Their initial clock values may vary over the
small phase box, but all are separated from the observation planes
by a fixed positive clock interval, so mixing preserves the bounds.

The generic-radius passage is the same paid one as ASC: define the
unrestricted plane hitting time independently of the killing radius,
exclude atoms of its prefix maximum for almost every plane, and
exclude the countably many planes reached at a velocity jump. Strict
survival then gives convergence. Conversely prelimit survival bounds
physical arrival times and forces the same limiting first hit; the
excluded equality at the radius is the only remaining case. The
limiting density therefore belongs to the SPECIFIC confined Q
arrival marginal.

The bi-Lipschitz clock transfers the dt-visible classifier to almost
every arrival plane. At fixed y its physical x1 is a function of the
arrival time, so the classifier is indeed a function of the arrival
vector U alone.

## 4. Every divergent parameter sequence is normalized without loss

For `L=|a|+|q|`, the limit coefficients c=a/L,d=q/L satisfy
|c|+|d|=1. Thus b(t)=c+dt is not identically zero; one compact
physical interval has fixed nonzero sign epsilon. No assumption on
the relative growth of a and q, and no division by q, is made.

The global signed h prevents the extraneous receiver branch of the
unrestricted square map. At fixed (y,E),

    W=L h^(-1)(c^2/2+d epsilon y+E1/L).

Hence the entire accelerated-velocity argument `(W-a,E_perp)` is
known from (y,E), including for the full receiver kernel. Arbitrary
rough W dependence does not reintroduce physical arrival time.

In the original clock before the h change, W drift is
`L d epsilon/s`, where s=W/L and dy/dt=|s|. The map
`Phi_y(W)=Lh(W/L)-Lc^2/2-dL epsilon y` has derivative s on the
retained branch, so its large deterministic drift cancels exactly.
Its Hessian is O(1/L); DMT therefore gives the ACTUAL truncated drift
`O(L^(-1)r^(2-sigma))` uniformly at every order. The transformed
non-even kernel is not incorrectly assigned zero compensated drift.

## 5. Renormalized transport and confinement

For theta=Y/L and T the inverse of phi(t)=ct+dt^2/2, put
`U1=L[t-T(theta)]`. Differentiating in y=epsilon theta gives exactly

    G1=L[(A+2E1/L)^(-1/2)-A^(-1/2)],
    G_perp=E_perp(A+2E1/L)^(-1/2),
    A=c^2+2d epsilon y.

The sign epsilon cancels. The large prefactor L cancels in the first
E derivative, leaving `partial_E1 G1=-(A+2E1/L)^(-3/2)`. Thus the
determinant `-B^(-(d+2)/2)` is uniformly separated from zero; all
needed spatial derivatives and clock-time moduli are bounded.

An E bound initially does not imply a physical V bound, since E
contains X. QLP correctly first integrates the uniformly bounded G1
from the bounded initial U1. Then its exact identities

    X1=-s0 U1-d U1^2/(2L),
    V1=2E1/(s+s0)-d U1

bound both physical variables. The denominator is bounded away from
zero on the common signed branch. These bounds can be used up to
the first hypothetical physical-buffer exit; the O(1/L) time-error
identity excludes such an exit for large L. Thus the confinement
argument is not circular.

The common radius selects the true confined Q marginal in the limit.
Its arrival coordinates are `(-X1/b(t),X_perp)`, an invertible spatial
change, and its clock is deterministic. Actual no-jump-at-deterministic-
time and generic prefix radii pay the terminal and killing limits.
The passed Fourier majorant gives smooth tagged spatial densities.

## 6. Support, segregation, and uniform structural conclusion

In either parameter alternative, a strict confined control path can
be perturbed in d independent velocity directions. The nondegenerate
arrival derivative gives an open endpoint ball. Initial phases in a
sufficiently small common box still reach a common smaller ball.
The original actual velocity-tube construction supplies positive
probability for these Lipschitz controls under Q itself; it does not
need Q to retain the structured coefficient or a Markov property.

Both smooth tagged densities therefore have full support in that
same open ball. Their positivity sets are open and dense there,
so they intersect. This contradicts their exact almost-everywhere
segregation at an admitted plane/time.

Every alleged structural failure sequence has one of the two parameter
subsequences just excluded. Constants internal to a convergent
subsequence may depend on its safe interval and finite limits; this
does not affect the qualitative contradiction producing a structural
exponent and estimate. The result is uniform in all real a,q and all
stable orders, for precisely the accelerated-autonomous class stated.

It leaves arbitrary independent `(t,x,v)` dependence unresolved.
In particular, perpendicular acceleration cannot be added casually:
the separate PAF reduction shows that a uniform such extension already
contains the unrestricted one-dimensional problem.
