# Independent audit: conditional terminal entropy and the range current

Date: 2026-10-30. Auditor: `/root/bridge_intrinsic_energy`.
Source: `clock_conditional_entropy_terminal_and_range.md`, frozen Git
blob `7c0a187b61e8bcd516dc41c06e1bcdc12a3c2460`.
The original reconstruction below audited predecessor
`aafccc1ef63cb9a9e13dc6b734dba05f619fa4e5`; CBTA6 verifies the stronger
cap estimate added in the current version.
Status: **NO GAP FOUND in CBT1--15 and the explicit sign caveat.**

## CBTA1. Uniform terminal conditional-velocity entropy

At each observed position, apply joint convexity of relative entropy
to Gaussian velocity laws of common variance R^2, coupled by the
product of the two latent conditional velocity measures. The Gaussian
KL is |v-w|^2/(2R^2), bounded by (|v|^2+|w|^2)/R^2. Multiplication by
the recent position mass gives exactly CBT2.

The second velocity moment there is also a latent measure dominated
by mu/h. Indeed its density relative to the old latent phase measure
is the position-kernel average of n_X/m_X, which lies in [0,1/h].
Its mass is exactly mass(nu). The first moment in CBT2 already belongs
to nu<=mu/h. Thus both moments have the same cap and bounded mass,
uniformly in the positive position observation width.

For kappa<=mu/h with mass at most N_*, split at |v|=L. On the tail,
|v|^2<=C_eta exp(eta|v|/2), so

    integral |v|^2 dkappa
       <=N_*L^2+C_eta h^(-1)e^(-eta L/2)
                                  integral e^(eta|v|)dmu.

L=2log(1/h)/eta proves the O([1+log(1/h)]^2) terminal bound. It also
covers h=1 with the constant term. After N_0 conditioning the recent
mass is bounded deterministically, while exponential moments may
be random. Taking the expectation of this tail estimate uses the
unconditional DBP exponential moment and introduces no falsely uniform
conditional-clock moment. The terminal edge is therefore genuinely
paid uniformly as base smoothing decreases to zero.

## CBTA2. Covariance derivatives and transport cancellation

The covariance in CBT5 is the pullback of the terminal covariance by
free transport plus the actual future non-A Gram. Current remaining
clock variance enters only the velocity block. Its spatial and cross
blocks are constant on each filled interval.

Direct differentiation in physical s gives E'=2B and B'=C. The atom
boundary terms vanish because their factors r-s vanish at r=s. E and
B are absolutely continuous; C has only its downward clock jumps and
has derivative zero on the physical range. Matrix notation gives
S'=A S+S A^T with A(x,v)=(v,0), exactly as stated.

For a common Gaussian convolution, the transported velocity flux is

    v f+B grad_x f+C grad_v f.

The covariance derivative contributes B Delta_x f+C partial_x partial_v f,
which cancels the two added transport derivatives. The remaining
range transport is -v.grad_x f and gives zero integrated relative
entropy production. This cancellation is for the moving covariance,
not DLG's fixed velocity observation.

## CBTA3. The base-current sign is exact

The fixed-terminal Doob population has base current
j_F=E[F_t V_s delta_(X_s)|N_0]. Position is continuous and of finite
variation. Its smooth tests have no martingale cross variation, hence
partial_s rho_F+div_x j_F=0, including at both A and non-A jumps.
There is no physical birth/death source for this off-diagonal family.

Convolution with covariance E_s gives

    partial_s f_X=-div_x(J_F-B grad_x f_X).

The conditional Gaussian velocity noise has mean B E^(-1)z, equal
to -B grad gamma_E/gamma_E. Therefore the observed full-phase velocity
moment is exactly J_F-B grad_x f_X. This verifies the sign in CBT10.

The base relative-entropy derivative is consequently

    P_X=integral (J_n-r_X J_m).grad_x log r_X
                      -B integral n_X|grad_x log r_X|^2.

Since B<=0, the second term is nonnegative. The first is an actual
signed posterior-velocity current and has no sign supplied by the
terminal conditional entropy estimate.

At fixed positive observation and ratio regularization, Gaussian
Fisher bounds, the cap, and the available velocity moments justify
these differentiations and the weak current pairings. Conditional
clock covariance bounds can depend on that finite clock. Uniformity
as the base smoothing vanishes is asserted only for the terminal
bound, not for these range currents.

## CBTA4. Chronology and the finite A sign

The base entropy is constant through every non-A bridge and has zero
A state-jump operator because position does not change. Its physical
range variation is integral P_X. Hence

    H_phase(t)-H_phase(a)=C(t)-C(a)+integral P_X.

The full phase range production is precisely the retained finite A
term P_A after the transport cancellation. It follows that

    sum_nonA [H(1)-H(0)]
       =C(t)-C(a)+integral P_X-integral P_A.

This identity must be read through the regularized global weak equation
or finite interval truncations, not by inventing successors for dense
clock atoms. At fixed positive smoothing, bounded covariance and
finite total operational clock, together with the paid added-current
energy, justify that passage. The factor q in BCI9 is converted into
operational length dl=q du, giving theta/4 times operational Fisher in
CBT14.

The sign caveat is correct and material: NAC bounds P_A,circ ABOVE,
whereas the Fisher rearrangement needs an upper bound for -P_A. Its
available estimate cannot be substituted with the opposite sign. The
explicit current-birth contribution is also part of P_A and remains
until the proper source conversion. No A term is silently discarded.

## CBTA5. Physical diagonal and remaining gate

At s=t, E=e, B=0, and the weighted base currents are the actual physical
old/recent currents. With FIXED covariance diag(e,R^2), physical phase
transport produces DLG's mixed term P_log; base transport produces
P_base. Subtracting the entropy balances therefore gives conditional
transport P_log-P_base. At the diagonal, the moving covariance has
cross derivative B'=R^2, which contributes -P_log to phase entropy and
zero to base entropy. This independently checks CBT15's reconciliation.

Varying the terminal t changes the covariance too: E has derivative
2R^2(t-s) and upward jumps theta q_t(t-s)^2. Each added common Gaussian
observation decreases full and base entropy separately, but the
difference has no resulting sign. Their omission would be invalid.

The terminal conditional-velocity edge is now bounded by O(log^2(1/h))
uniformly in base smoothing. The physical-range base current, incoming
conditional-history leverage, and the minus A production remain.
Thus this is a real improvement in boundary accounting, not the full
signed spatial-current estimate required to close DLG or the original
Holder problem.

## CBTA6. The stronger terminal cap estimate

The added CBT4a is correct and makes the moment estimate redundant for
the actual capped pair. Since n/m<=1/h and total masses are M,N,

    0<=C<=H_phase,canonical
         <=N log(1/h)-N log(N/M)
         =N log(M/(hN)).

The first comparison uses nonnegativity of the canonical position
entropy. For M<=2 and N<=N_*, the last expression is bounded by
C[1+log(1/h)], using N log(M/N)<=M/e. Conditional-clock masses in NAC
have the required deterministic bounds, so averaging adds no issue.
The zero-mass expression is interpreted continuously. No exponential
velocity moment is needed for this stronger actual-pair bound.

The earlier Gaussian-mixture O(log^2) estimate remains a valid auxiliary
bound, but is not the strongest terminal statement here. The same
cap already bounds the full canonical phase entropy, so this refinement
does not itself resolve the physical-range current, entropy-edge
coefficient, or A sign. NO GAP FOUND at the revised source hash.

## CBTA7. Full phase chronology avoids the optional base debit

The final source adds a conclusion-only clarification to the previously
audited `c8170eb1a6944a9760cba0f836fee7d00c9962a8`. Its pointwise cap
also bounds the full canonical phase entropy, so one may telescope
the full entropy directly as

    sum non-A entropy changes
      =H_phase(t)-H_phase(a)-integral P_A.

There is then no separately introduced position-marginal range term.
The P_X debit in the conditional-velocity representation is the exact
cost of OPTIONAL subtraction of the position entropy, not an intrinsic
unpaid terminal edge of the full phase representation. This correction
is valid and supersedes any reading of earlier audit wording that made
P_X unavoidable. It does not by itself bound the desired spatial current
or justify uniform terminal diagonal conversion. The full phase cap
and the conditional-velocity cap remain O(1+log(1/h)).
