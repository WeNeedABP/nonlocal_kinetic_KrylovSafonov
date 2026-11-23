# Independent audit of SAC36

21 November 2026 UTC. Auditor: `/root/height_particles`.

Candidate: `../notes/direct_slowed_action_two_costate_curvature_payment.md`,
exact frozen Git blob **201cf67caf39c5d166416b43076035b09da1dd00**.
The complete candidate was read and independently reconstructed.

## Verdict

**NO_GAP_FOUND in the stated slowed-action classical-contact theorem,
its bounded-action decomposition, and its conditional finite-face
averaging consequence.** The remaining C/a clock and the native
logarithmic-height comparison are correctly retained as nonclosing.

The new calculation is the second endpoint costate in S3 and its
use to pay the full contact action. It does not assert a source law
for a nonsmooth envelope without the genuine contact hypotheses of
the cited IAC theorem.

## 1. Action homogeneity and the exact shrinking-rate sign

The dual action is a linear phase pairing minus

    (gamma/sigma) integral_0^a |eta-s xi|^sigma ds.

At its maximizing covector, Euler homogeneity makes the linear
pairing sigma times that integral term. Subtraction therefore gives
exactly

    q=gamma(sigma-1)/sigma
                        integral_0^a |eta-s xi|^sigma ds.

The identity extends to q=0 by continuity. No full phase gradient
is being substituted into the original vertical jump generator.

For a(t)=theta(T-t), a'=-theta. The directed action TO zero has

    partial_a C=-(gamma/sigma)|eta-a xi|^sigma,
    d_v.grad_x C=(gamma/sigma)
                          (|eta|^sigma-|eta-a xi|^sigma).

Adding the age derivative and the relative free-transport derivative
gives S3 with the favorable coefficient `-(1-theta)`. This sign
would be wrong for the action directed from zero, or if the relative
free-transport term were omitted; the candidate uses neither of those
incorrect conventions.

## 2. The complete original receiving calculation

IAC36's true receiving scalar minimum is unchanged when its action
age is a(t) instead of T-t. Its full original-row coercivity is

    b_R[c_0|eta|^sigma
             -C/(gamma a)(1+q^(1-sigma/2))].

The explicit material derivative of the decreasing weight subtracts
b_R times S3. Thus the first endpoint coefficient is
`c_0-gamma/sigma`, and the second is
`(1-theta)gamma/sigma`, exactly as in S5. The source factor after
division by the same weight and b_R is
`epsilon A/(1+epsilon F_contact)`.

The source row remains the original even row selected at that genuine
contact. There is no receiving truncation, no averaged optimizer row,
and no time derivative of a moving global cutoff in this step. Taking
gamma/sigma<=c_0/2 leaves both displayed endpoint coefficients positive.

## 3. Full action payment and allocation of the reserve

The map s -> |eta-s xi|^sigma is convex. Its integral is at most
the trapezoid value

    (a/2)(|eta|^sigma+|eta-a xi|^sigma).

Combining this with S1 and the two positive coefficients proves S7.
The explicit lower constant written in the candidate is correct:
the factor gamma on the second endpoint has not been lost when the
action is compared to q/a.

For alpha=1-sigma/2 in (0,1), q^alpha=o(q). Therefore for all q>=0,

    C gamma^(-1)(1+q^alpha)
          <=(c_(gamma,theta)/4)q+C_(gamma,theta).

After division by a, the first term is at most one quarter of the
paid endpoint expression Q. Three positive fractions of Q remain
available: one for |eta|^sigma, one for |eta-a xi|^sigma, and one
for q/a. This proves S9 with positive structural constants after
p,gamma,theta are fixed. It does not provide constants uniform in
theta->1 or gamma->0.

At the true infimum contact, the center gradients are
`grad_v R=-eta` and `grad_x R=-xi`; hence the second term becomes
`|grad_v R-a grad_x R|^sigma` with exactly the displayed sign.
The two endpoint covectors also control
`|grad_v R|^sigma+a^sigma|grad_x R|^sigma` by the triangle inequality.

The bounded-action split in Section 4 is just the same scalar
absorption separated at a fixed threshold. It removes no receiving
marks or optimizer atoms. If an independent finite-face/source identity
allows the individual inequalities to be averaged, the q_j/a terms
can be paid before that averaging. No common-gradient identification
is needed for this absorption. The candidate correctly leaves the
existence of that face identity as a separate premise.

## 4. Scalar consequence and retained limitation

Integrating C_*/a(t) along a legal center characteristic gives

    (C_*/theta)log[(T-t_0)/(T-t)],

so the prefactor and age in S10 are correct. The remaining source
is at most epsilon A times physical elapsed time. This improves
the earlier allowed power of log age to a linear logarithm.

The original native common-center obstruction in logarithmic height
is only of order log log(1/a). That remains compatible with S10.
The candidate therefore does not infer a native contradiction from
the improved clock and does not claim that bounded action alone
provides two-colour communication.

## Provenance of this review

I authored the IAC36 antecedent and co-developed the earlier LKA36
action with root. SAC36's slower-age endpoint identity, its separate
action payment, and its coefficient allocation are the candidate
author's subsequent work. Those new steps were independently
reconstructed in this audit. This provenance distinguishes an audit
of the new consequence from a second independent audit of every
antecedent theorem.
