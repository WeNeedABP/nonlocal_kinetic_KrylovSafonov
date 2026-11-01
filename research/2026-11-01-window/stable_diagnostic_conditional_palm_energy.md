# Conditional running-reward energy pays the incoming Palm-prior defect on lag strips

Date: 2026-11-01. Author: `/root/stable_diagnostic`, independently
developing the conditional-energy route proposed by `/root` and checked
at the current-atom identity by `/root/lower_activity`.
Status: conditional common-state Markov lemma; independent audit requested.
It is NOT a Markovization of the general adapted sharp-profile limit.
The required prelimit/limit applicability must be verified separately.

## CPE1. Exact conditional Markov setting

Fix a terminal t, a lag ell with 0<2ell<=t, and a discount h. Let
`a=t-2ell`. Retain the initial history through a and the ENTIRE selected
outer B time/q/direction clock on [a,t], with its physical endpoint
marks still unrevealed. The selected B channel has deterministic
intensity `ds nu(dq,dtheta)` and physical jump kernels Q_(q,theta).
It is a proper retained lower subchannel, not the complementary non-A
clock. An UNSCHEDULED remaining row with a stable lower floor survives
this conditioning, as in RSG.

Assume the conditional process is a common-state, time-inhomogeneous
strong Markov process on the augmented state Y=(X,V,W), where W is
the bounded A counting flag. Its unscheduled physical characteristics
are the unchanged remaining row. At the known B times, the physical
mark has its original kernel Q_(q,theta), and the B update leaves W
unchanged. The future selected clock is exogenous; it is not a latent
parameter on which the original physical field was allowed to depend.

This conditional Markov property is available only where the actual
common-state construction has supplied it (for example a verified
finite microscopic-cutoff interlacing construction). It is an explicit
hypothesis here. A general adapted limiting law or an arbitrary history-
dependent accepted-source rule cannot silently be substituted. The
accepted source used below is a deterministic Borel function of the
current physical state and the finite augmentation W.

Let g_s(Y_s) be a nonnegative running reward satisfying

    0<=g_s<=C_A/h.                                    (CPE1)

For future exponentially discounted A births, g is the ACTUAL accepted-
birth compensator rate, with its factor exp(-(t-s)/h)/h. RSG preserves
that compensator after the selected-clock conditioning. In particular
the bounded A rate gives CPE1. We use this running compensator, not the
raw random birth count, whose variance has a different scale.

Under each conditional clock/history law define the actual future value

    u_s(y)=E_(s,y)[ integral_s^t g_r(Y_r)dr ],
    0<=u_s<=C_A(t-s)/h<=2C_A ell/h.                  (CPE2)

No differentiability of u in time or state is assumed.

## CPE2. Conditional energy from a bounded martingale

Along the conditional actual law,

    M_s=u_s(Y_s)+integral_a^s g_r(Y_r)dr
        =E[ integral_a^t g_r(Y_r)dr | F_s,retained clock ]

is a square-integrable martingale, with a cadlag version, and

    0<=M_s<=2C_A ell/h.

The total expected quadratic variation on [a,t] is therefore at most
C ell^2/h^2. In particular its contribution from the UNSCHEDULED
remaining jumps satisfies

    E integral_a^t Gamma_rem u_s(Y_(s-))ds
                                      <=C ell^2/h^2.          (CPE3)

Here Gamma_rem uses the actual augmented-state update at each remaining
mark, including the W update at A events.

To justify the jump integrand without a smooth backward PDE, strong
Markov conditioning identifies u at actual post-jump states with the
Doob value. At dt-almost every time its predictable pre-jump version
agrees with u_s evaluated at the pre-jump state. Compensation on each
finite annulus transfers that equality to its actual jump times; a
countable exhaustion covers the unscheduled jumps. The jump of M is
then the corresponding increment of u, since the running integral is
continuous. Its squared increments are part of the martingale quadratic
variation. Any other martingale contribution is nonnegative and can be
discarded in obtaining CPE3.

At the KNOWN selected B times the value generally satisfies
`u_(s-)=Q_q u_s` and the scheduled mark contributes a conditional
variance. We do NOT charge `(Q_q u_s-u_s)^2` to that scheduled variance.
The separate unscheduled remaining lower floor is precisely what pays
that mean defect in the next step.

## CPE3. The current-atom Palm prior and its Bregman divergence

At a current s in (a,t), let omega denote the future clock with no added
atom at s. Inserting a CURRENT B atom with kernel Q_q changes the future
value to Q_q u_s. The subsequent common-state future kernel and the
rest of the future clock are the same. This is the exact place where
the conditional Markov property is used.

Let rho_s be the conditional unweighted incoming augmented-state law.
The old terminal Doob multiplier is unchanged by this non-A atom and
is at least one. Write the old prior as `m0=A_s rho_s`, A_s>=1. The
recent prior has a past component unaffected by B and the future value
u_s. Thus the added-atom recent prior differs by

    e_q=rho_s (Q_q u_s-u_s).                         (CPE4)

Both recent priors are nonnegative, although e_q may be signed.
This notation includes W in the state, so no hidden flag replacement
or independently translated future law is used.

Let O be any common observation at the incoming state, including the
fixed rational velocity kernel, positive base spatial blur, and the
rest-clock Gaussian observation. Define the BARE incoming prior
defect, before adding the current atom's auxiliary Gaussian covariance,

    B_Palm(s,t;q)=B_H(O(m0,n0+e_q) || O(m0,n0)),
    H(m,n)=integral m psi(n/m),
    psi(r)=(1+r)log(1+r)-r.

For this same-old-component divergence, B_H is exactly generalized
relative entropy between the augmented numerators m0+n0+e_q and m0+n0.
It therefore decreases under the common observation O. Since
psi''(r)=1/(1+r)<=1 on nonnegative ratios and A_s>=1,

    B_Palm(s,t;q)
       <=(1/2) integral rho_s (Q_q u_s-u_s)^2
       <=(1/2) integral rho_s Q_q[(u_s(after B)-u_s)^2]. (CPE5)

The second step is Jensen. There is no spatial derivative, observation
inverse covariance, or ratio-cap logarithm in CPE5.

## CPE4. Compare to the remaining actual jump energy

Suppose first that the selected B physical row is bounded by C_B times
the remaining NON-A row, with the same phase/flag update. Integrating
CPE5 in nu then gives

    integral B_Palm(s,t;q)nu(dq)
                           <=C_B E[Gamma_rem u_s(Y_s)].       (CPE6)

It suffices more generally that B is dominated by C_B times the entire
remaining physical row K-B, as in the usual RSG budget. The only update
mismatch is the finite A channel: B leaves W unchanged, while A changes
it. If J_A has total rate at most kappa_A, then for each A mark

    |u(after phase jump,same W)-u(before)|^2
      <=2|u(after actual A update)-u(before)|^2
                                     +8||u_s||_infinity^2.

Consequently CPE6 has the additional term
`C C_B kappa_A ||u_s||_infinity^2`. Integrating over [a,t], CPE2--3
prove, for ell bounded by a fixed horizon,

    integral_a^t ds E_clock integral B_Palm(s,t;q)nu(dq)
                                      <=C ell^2/h^2.          (CPE7)

The finite-A error costs O(ell^3/h^2) and is absorbed in that bound.
This avoids an unjustified identification of the A flag update with
the inserted B update.

If a coarser entropy construction retains fewer past labels or does
not observe W, reveal those labels only for this upper bound and then
use data processing. The added current atom has the same incoming
past-label law on both sides. No future-mark conditioning is inserted
into a predictable compensation identity.

## CPE5. Lag-strip payment and the remaining applicability debt

Restrict CPE7 to `t-2ell<=s<=t-ell` and divide by ell. It gives

    (1/ell) integral_(t-2ell)^(t-ell) ds
           E_clock integral B_Palm(s,t;q)nu(dq)
                                       <=C ell/h^2.           (CPE8)

For ell<=h this is at most C/h. Integrating over an interior band of
terminal times preserves the bound with its interval-length factor.
This is a strip-averaged estimate, not a uniform pointwise-in-s claim.

The estimate directly addresses the bare incoming Palm-prior Bregman
left after the bounded-remainder heat and Gaussian-rotation payments.
It uses a bounded future RUNNING reward and a genuinely random remaining
lower channel under the retained q-clock. A complementary clock that
freezes every non-A jump would invalidate that energy comparison.

To apply this to the final sharp-profile law, one must either establish
the same conditional common-state Markov/value-function representation
for that law, or prove the whole entropy/source argument on the verified
Markov prelimits with uniform constants and pass through the authorized
reduction. Nothing in CPE supplies that limit passage automatically.
The original Hölder target is not declared resolved by this lemma.

## CPE6. Subsequent removal of this lemma's Markov applicability debt

The fresh-category argument in
`lower_activity_palm_reclassification_verification.md` now proves the
same incoming-Palm payment directly on the actual adapted RSG law,
provided the selected B channel is dominated by the remaining REST
channel and the original path/control and accepted-source rule ignore
the fresh B/REST labels. It compares the same complete original path
under a change of one fresh category, and uses conditional expectations
on the full-history Campbell sigma fields. It does not Markovize the
phase law. See `stable_diagnostic_palm_reclassification_audit.md` for the
independent audit of that exact identification.

Moreover, the single Hilbert-valued Doob martingale of the bounded
source-rate process proves the fixed moving-lag bound

    integral_s B_Palm(s,s+l) ds<=C T min(l/h^2,1/h),

as audited in `stable_diagnostic_moving_terminal_energy_audit.md`.
Thus this note remains a valid simpler conditional Markov proof, but its
Markov and strip-only limitations are no longer the strongest available
result under the specified fresh-category construction. The actual
physical-current and strict entropy-contraction obligations remain.
