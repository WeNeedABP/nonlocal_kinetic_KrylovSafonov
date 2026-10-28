# Fresh audit of deterministic-restart entropy communication

Date: 2026-10-28. Auditor: `/root/mixed_current`.
Frozen source: `entropy_approximation_restart_entropy_communication.md`,
blob `3170b21cc17648fe923c99c76902f60cddc9b1e1`.
Verdict: **NO_GAP_FOUND under the stated uniform global row budget.**

Dependencies read in full for this audit: EAD
`entropy_approximation_square_dini.md`, its independent audit, and the
actual tagged-support proof TFS1--4. The audited EAD theorem is an input;
this audit reconstructs the additional predictable-history extension,
conditional restart, scaling, density-cylinder contradiction, and removed
channel interface. It does not assert the budget for unrestricted kernels.

## RCEA1. Conditioning and state averaging preserve the needed actual input

For E in the original F_s, conditioning on E preserves every future
martingale increment identity with its ORIGINAL predictable coefficient.
This is an initial conditioning of the future interval, not conditioning
on a terminal or future event. The full stable bounds and row norm are
pathwise hypotheses, so they survive this conditioning with no factor
depending on P(E).

Let H=L2(R^d\{0},|w|^(-d)dw). This is a separable Hilbert space. The
jointly measurable remainder k-a has norm at most sqrt(B), so it is a
bounded Bochner-measurable H-valued variable after identification of
representatives. Conditional expectation on the finite measure space
dt times P(.|E), given (t,Z_t), produces an H-valued conditional mean.
Conditional Jensen gives its squared norm at most B almost everywhere.
A joint measurable representative in (t,z,w) may be selected by simple
H-valued approximation. Pointwise stable bounds and evenness follow from
the same conditional expectation, for almost every physical increment.

The weak forward equation follows by disintegrating the ACTUAL generator
integrals. At dt-almost every time, V_t and V_(t-) agree, so using the
current phase in that disintegration changes no term. No assertion about
the original path's new predictable compensator is made or needed.

EAD's entropy convolution calculation uses precisely this weak forward
equation, the bounded actual posterior coefficient, and stable moment
bounds. Its factor part here is b=1,c(w)=a(w), with norm at most Lambda_a.
The remainder payment is at most B times the normalized horizon because

    min(1,|w|^sigma)|w|^(-d-sigma)<=|w|^(-d).

Thus the restart entropy constant is uniform whenever the restarted
initial moment is uniformly bounded. The entropy tail estimate follows
by splitting the density at a threshold M; its two payments are exactly
M times Lebesgue volume and H/log M.

## RCEA2. Kinetic scaling has the stated uniform constants

With t=s+r^sigma u, V'=r^(-1)(V-v_0) and
X'=r^(-1-sigma)(X-x_s-(t-s)v_0), one has (X')'=V'.
The transformed stable multiplier is k_t(rw), and the deterministic
baseline is a(rw). Dilation leaves |w|^(-d)dw invariant, so the SAME B
and factor sup norm apply. Evenness cancels the truncation drift on the
finite annulus between the old and new unit cutoffs. This is valid for
all sigma in (0,2), without a first moment of the full stable law.

The normalized quarter-box initial condition gives a uniformly bounded
spare beta moment, for any fixed beta in (0,min(sigma,1)). The standard
stable maximal estimate is uniform for predictable controls: split
jumps at a fixed fraction of 1/4, bound the large-jump probability by
its compensator, and use the small-jump martingale second moment and
Doob for the remainder. A fixed small tau therefore makes the velocity
increment exceed 1/4 with probability at most 1/4. On its complement
the path stays inside the half phase box throughout 0<=u<=tau.
Hence the claimed 3tau/4 occupation lower bound is valid.

The entropy threshold M and volume threshold eta are chosen using only
this normalized entropy constant and tau. In particular their choice
precedes, and is independent of, the probability of the later TFS event.

## RCEA3. The anisotropic density-cylinder step is legitimate

The kinetic group has law
(t,x,v) circ (s,y,w)=(t+s,x+y+s v,v+w). Its left translations preserve
Lebesgue measure and its displayed dilations are group automorphisms.
The proposed homogeneous quasi-norm has a quasi-triangle inequality:
the only cross term is s v, whose homogeneous size is controlled by
the time and velocity sizes. Inversion has comparable quasi-norm.
The resulting quasi-metric balls have volume proportional to
r^[sigma+d(1+sigma)+d] and satisfy doubling. The usual disjoint-ball
selection with fixed dilations supplies a weak-(1,1) maximal estimate,
and approximation by continuous functions gives differentiation.

More explicitly, Q_r is the left translate by (t_0,x_0,v_0) of

    -tau r^sigma<t'<0,
    |x'|<r^(1+sigma),       |v'|<r.

Indeed x'=x-x_0-(t-t_0)v_0, exactly matching RCE4.1 after substituting
x_s=x_0-tau r^sigma v_0. This fixed backward shape lies in a comparable
quasi-ball and occupies a fixed positive fraction of its volume.
Thus a kinetic density point makes the complement's RESCALED volume
arbitrarily small. Ordinary Euclidean density points alone would not
justify this step, but the group differentiation argument does.

Conditioning tag one on a compact initial event gives a positive actual
phase occupation density by EAD. Its carrier A_1 therefore has positive
Lebesgue measure in a bounded interior region. The needed density point
can be chosen with 0<t_0<T, leaving s>0 and the whole restart cylinder
inside the available horizon for small r.

## RCEA4. The rare tagged restart gives the contradiction on the same law

TFS gives positive probability to the tag-zero quarter phase box at the
single deterministic time s. This uses its actual predictable-law
support statement, not a lower bound for an unknown transition density.
Conditioning on this F_s event preserves the exact initial tag and the
spatial classifier for almost every future time. Its rescaled initial
support is the fixed compact quarter box, regardless of how rare the
event was.

The conditional law spends at least 3tau/4 expected time in Q. Its
occupation of Q minus A_1 is less than tau/4 by the uniform entropy
small-set estimate and the selected density cylinder. Thus it spends
positive time in A_1 while its immutable tag is zero. This contradicts
the actual classifier identity. No stopping-time restart, Markov
selection, or future-conditioned coefficient has entered the proof.

## RCEA5. Removed channel and scope

For the stated constant baseline a_0, finiteness of a GLOBAL logarithmic
row norm together with lambda<=k<=Lambda forces a_0 in [lambda,Lambda]:
otherwise the squared difference has a positive constant lower bound on
a set of infinite logarithmic measure. Since J/nu_sigma<=lambda/2,
the residual baseline a_0-J/nu_sigma is deterministic, even, bounded,
and at least lambda/2. Its rescaling has the same sup and lower bounds.
The remainder is unchanged, so the same B applies.

Charging J/nu_sigma to the global remainder would indeed be invalid:
that quotient can approach a nonzero constant at large increments,
whose logarithmic square integral diverges. Absorbing it into the
rank-one increment profile avoids this problem exactly as the source
does. EAD in fact needs ellipticity of the full actual multiplier, not
of the factor summand, but the stronger positive residual baseline here
is available.

No source edits were requested. RCE proves communication for the
explicit uniform global row-budget class. Constraint-preserving
realization and closure for the proposed sliding-window family remain
separate obligations, and arbitrary bounded measurable kernels need
not satisfy this row budget.

## RCEA6. Fresh delta audit of the predictable Hilbert-reference extension

The author appended RCE6 without changing RCE1--5. The appended source
was read and frozen at blob
`192cc2f995bf99323b666e823bfb47d3a65cb758`.
Verdict for the extension: **NO_GAP_FOUND.**

The predictable H-valued b_t is bounded and strongly measurable, so its
conditional expectation given current phase is a valid Bochner conditional
expectation of norm at most B_H. Since c(w) is deterministic with respect
to the actual history, conditional expectation commutes with the scalar
pairing against c(w). The H_log-valued remainder is averaged separately
and retains the B bound by the same Jensen argument as RCEA1. Thus the
observed weak forward coefficient has the EXACT decomposition required
by EAD, with factor norm product at most B_H C_H. Neither differentiation
of b_t nor a changed predictable compensator is used.

At every deterministic restart the two pointwise bounds survive initial
conditioning. Kinetic scaling replaces only c(w) by c(rw), preserving
its norm bound, and leaves the logarithmic remainder budget invariant.
Every constant in the confinement and density-cylinder argument is
therefore still uniform before the rare TFS event is selected.

For the displayed scalar augmentation, b_t=(A_t,1) and
c(w)=(1,-J/nu_sigma) have a finite uniform factor product. Their inner
product is exactly A_t-J/nu_sigma. The remainder is unchanged, whereas
the FULL actual residual coefficient has lower bound lambda/2. EAD
does not demand positivity of the factorized summand, so no extra
positivity premise is required for the general Hilbert extension.

This delta audit covers communication under RCE6.1 and the removed-channel
factorization. It does NOT audit the separately cited compact-annulus
realization/closure argument or infer the row constraint for unrestricted
kernels. The original audit conclusions remain unchanged.
