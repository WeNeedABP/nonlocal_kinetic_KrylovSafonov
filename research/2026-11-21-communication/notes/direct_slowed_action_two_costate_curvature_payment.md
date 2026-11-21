# SAC36 — Slowing the action age retains a second costate and pays large curvature

21 November 2026 UTC. Author: `/root/direct_proof`.
**Auxiliary classical-contact consequence of IAC36; independent audit
requested. No native closure is claimed.**

The action age need not equal the remaining physical time. A fixed
slower shrinking rate retains a second endpoint costate in the exact
material derivative. Together with IAC's positive original-row gain,
it pays the unbounded action-dependent curvature term. The resulting
clock is independent of both the height and the contact action.

## 1. Exact directed-action identities at a genuine contact

Fix `1<sigma<2`, `beta=sigma/(sigma-1)`, and the directed action
`C_a(d)` of LKA36, with intensity gamma>0 and age a>0. At any phase
d write

    xi=grad_x C_a(d),       eta=grad_v C_a(d),
    q=C_a(d).

The dual formula and Euler homogeneity give the additional exact
identity

    q=gamma(sigma-1)/sigma
                       integral_0^a |eta-s xi|^sigma ds.       (S1)

Indeed the dual objective is a linear pairing minus a homogeneous
degree-sigma function. At its optimizer the linear pairing is sigma
times that function. This also proves S1 at zero by continuity.

Let physical time be t and choose

    a(t)=theta(T-t),             0<theta<1.                      (S2)

When the contact and center both move by free transport, their
relative state has derivative `(d_v,0)`. The identities in LKA36 give

    D_pair C_a
       =gamma/sigma [|eta|^sigma
                     -(1-theta)|eta-a xi|^sigma].               (S3)

In detail, `partial_a C_a=-(gamma/sigma)|eta-a xi|^sigma` and
`d_v.grad_x C_a=(gamma/sigma)(|eta|^sigma-|eta-a xi|^sigma)`;
multiplication of the first identity by a'=-theta proves S3.
Thus the second term is favorable for a decreasing weight. It was
exactly zero at the unit shrinking rate used in IAC36.

## 2. Retaining both terms in the original receiving calculation

Use the same original height F>=0, source `P F<=A` with A>=0,
and all legal attained-contact hypotheses as IAC36. Fix any p>1 and
let

    R(t,z)=inf_b [log(1+epsilon F(t,b))+C_(a(t))(b-z)].             (S4)

At a genuine smooth minimizing contact b, write

    r_F=log(1+epsilon F(t,b)),       q=C_a(b-z),       R=r_F+q.

Every original receiving velocity remains in IAC's scalar minimization.
Repeat I15--I18 using S3 in place of the unit-rate material identity.
For the same c_0>0 furnished by IAC's full original-row estimate,

    D R+(c_0-gamma/sigma)|eta|^sigma
          +(1-theta)gamma/sigma |eta-a xi|^sigma
       <=epsilon A/(1+epsilon F(t,b))
          +C/(gamma a) [1+q^(1-sigma/2)].                       (S5)

Here D is center free transport, and
`(grad_x R,grad_v R)=(-xi,-eta)` at the declared contact.
Choose one fixed structural gamma such that
`gamma/sigma<=c_0/2`. No averaging of optimizer rows is involved.

The individual action q and the source factor in S5 are deliberately
retained. In particular, neither is replaced by a function of the
maximum height before the next estimate.

## 3. The endpoint pair controls the full contact action

By convexity of `|.|^sigma` along the affine segment,

    integral_0^a |eta-s xi|^sigma ds
       <=a/2 [|eta|^sigma+|eta-a xi|^sigma].                    (S6)

Define the positive paid expression

    Q=(c_0/2)|eta|^sigma
          +(1-theta)gamma/sigma |eta-a xi|^sigma.

Since gamma is fixed and positive, S1--S6 imply

    Q>=c_(gamma,theta) q/a.                                   (S7)

The constant may be chosen as
`2 sigma min(c_0/2,(1-theta)gamma/sigma)/(gamma(sigma-1))`.
It is positive. This is not a claim uniform as theta tends to one.
Nor is the coefficient `1/gamma` silently retained after the terminal
costate has been multiplied by gamma.

Put alpha=1-sigma/2, so 0<alpha<1. The elementary scalar inequality

    C gamma^(-1)(1+q^alpha)
                  <=(c_(gamma,theta)/4)q+C_(gamma,theta)        (S8)

holds for every q>=0. Use one quarter of Q, through S7, to pay the
q term in S8. Leaving further positive fractions unused yields

    D R+c_1 |grad_v R|^sigma
        +c_2 |grad_v R-a grad_x R|^sigma+c_3 q/a
       <=epsilon A/(1+epsilon F(t,b))+C_*/a.                   (S9)

All constants are positive and structural after p,gamma,theta are
fixed; c_2 includes the factor gamma(1-theta). Constants may be
reduced to distribute Q among the three retained terms. S9 is the
claimed height-independent curvature-clock estimate.

Equivalently the two costates control
`|grad_v R|^sigma+a^sigma|grad_x R|^sigma`, with structural constants,
by the triangle inequality. This is a genuine physical vertical and
terminal costate estimate, rather than substituting a full phase
gradient into a velocity-only generator.

## 4. Bounded-action decomposition and compatible averaging

Choose a structural action threshold q_* large enough for
`C gamma^(-1)q^alpha<=(c_(gamma,theta)/4)q` when q>=q_*.
At such contacts, S7 pays the entire nonconstant curvature term.
At q<=q_* that term is bounded by a structural constant. This is the
literal bounded-action decomposition underlying S8; it does not
truncate the receiving marks or discard any optimizer.

If a separately justified finite contact face has weights omega_j,
with sum omega_j=1, and the source/current identity truly allows the
individual S5 inequalities to be averaged, the same absorption works
BEFORE averaging. It leaves

    c_3/a sum_j omega_j q_j

and a constant clock C_*/a. No common gradient is required for this
particular algebra, because the endpoint coercivities and the action
are paid individually. Jensen can subsequently retain positive
costates of the averaged gradient if the relevant envelope
differentiation has been proved. This paragraph is conditional on that
separate face/source identity; it does not supply it.

## 5. What the improved clock does and does not prove

On any center free characteristic where the contact hypotheses stay
legal, dropping the positive terms in S9 gives

    R(t,z_t)<=R(t_0,z_(t_0))+epsilon A(t-t_0)
                 +(C_*/theta)log[(T-t_0)/(T-t)].               (S10)

This improves IAC36's coarse `log(1/(T-t))^(2/sigma)` allowance to
linear logarithmic growth. The contact geometry still has the same
kinetic scale, up to the fixed theta factors: bounded q places its
displacement at `a^(1/sigma)` in the kinetic metric. Allowing the
native finite height M to grow proportionally to log(1/a) therefore
remains compatible with the saved native gap calculation.

However the crude common-center native obstruction is a lower bound
of order `log log(1/a)` on the logarithmic height R. That lower bound
is still compatible with S10. Neither the exact endpoint costate nor
the bounded-action decomposition proves a two-colour overlap or the
target theorem. A closing argument must use more than this scalar
growth comparison, for example an actual mixed-label source identity
with an additional gain not already spent on S8.

## Exact inputs

* LKA36, `particle_log_height_kinetic_action_and_matched_contact_debit.md`,
  `3c68aa2f3b1c8b271671e6c2d0f4f05044bb4c5e`.
* IAC36 v2, `particle_inside_action_receiving_conjugate_and_coercivity.md`,
  `bdaaa2c025c1a3592b21c685b8b1f5d78bfa0c79`.
* Independent IAC audit,
  `../audits/direct_audit_inside_action_receiving_conjugate.md`,
  `02d12982c7006b7de151f1a7aa4d13df783ca8e9`.

This note was derived after the IAC audit, in response to the explicit
question whether its contact action and endpoint covectors could be
kept instead of replacing all curvature by a power of R.
