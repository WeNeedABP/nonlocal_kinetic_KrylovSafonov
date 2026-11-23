# Independent audit of the fixed subcritical-force family

Date: 22 November 2026. Reviewer: `/root/contact_envelope`.
Candidate: `notes/communication_subcritical_fixed_force_native_tag_family.md`.
Exact reviewed blob: `2e28fe671bae60508d2981ef074cf565de51689b`.
Identifier: **SFA35 independent audit**.
Verdict: **NO_GAP_FOUND in the declared controlled finite-law scope**.

The input CGA35, exact `f5d7476a4eaffe760601f826a8ef57947b5ecd3d`, was
previously reviewed in my audit `2eb1fbc0c14d6cad23499efb632ebac0c9381aac`.
This review reconstructs the new subcritical limiting regime and its
steering consequence; no unrestricted acceleration SDE is invoked.

## 1. Absorption and surviving normalized price

For `0<sigma<1`, the chosen fixed annulus

    ell=(16CB/eta)^(1/(1-sigma))

gives `CB ell^(sigma-1)=eta/16`, retaining the required squared-field
margin. For each fixed positive B, the number `CB/ell` is finite and
the logarithmic damping eventually exceeds eight times it. There is
no claim of a uniform native onset as B tends to zero.

With `q_f=alpha^r`, `q_0=alpha^(r+c_log)` and `r+c_log<1`, CGA's initial
deficit, source, and logarithmic Young terms vanish at fixed B,T. Its
tail and mesh errors can be chosen to vanish in the inherited order.
The remaining price is `C B ell T`, and

    B ell = C_struct B^((2-sigma)/(1-sigma)).

This proves SF2 with `p_sigma>2`. The explicit surviving constant is
structural; fixed-stage source constants that may depend on T multiply
terms that have already vanished in the native limit.

## 2. Curvature, gradient, source, and maximal tag

CGA10 directly pays reset variance and normalized birth/negative
curvature by the stated `C T B^p_sigma` limsup. Retaining its damping
also yields `int P/q ->0`, because the normalized deficit integral has
the extra divisor `v_q` and the budget stays bounded at fixed B,T.

The three terms in CGA14 have the following limits: the term
`E_CGA/(ell v_q)` vanishes; the remaining two are bounded by
`C ell T` and `C ell^(sigma-1) T B^p_sigma`. Since
`ell^(sigma-1)` is a structural constant times `B^(-1)` and
`p_sigma-1=1/(1-sigma)`, SF5 follows. Multiplying that gradient bound
by B gives the sharper acceleration-action rate `C T B^p_sigma`.
The signed original-field identity then gives the same order for the
normalized absolute original material action, after adding the paid
full collision and acceleration terms. There is no need to use the
larger unmultiplied gradient rate for this conclusion.

All corresponding normalized budgets are finite at fixed nonzero B.
Since `q<=q_f` and `r>0`, multiplying by `q_f` proves the unweighted
limits SF6. Original jump energy uses the inherited full native birth
inequality. Reset feature squares use the independently audited
squared-field ledger and its factor-two absorption margin. None is
inferred from an annular-only estimate.

The honest first-feature-loss version of CGA10 gives SF7. It includes
an exiting reset and a true physical exit receiver. It does not imply
that the original source exit probability vanishes unless the required
exit or tube estimate is separately supplied. The candidate correctly
retains that restriction and the native complementary-product scope.

## 3. Literal controls and terminal comparison

The controlled law is a finite concatenation: after each reset, a
predictable bounded acceleration is held constant until the next mesh
time. Conditional on the post-reset history, the intervening reference
has the explicit constant-stable density with a deterministic
polynomial shift. Thus the original almost-everywhere source remains
legal exactly as in CGA. This does not rely on a density or existence
theorem for arbitrary Borel feedback drift.

For the two-half steering, the relative acceleration is `-4D/T^2` on
the first half and `+4D/T^2` on the second. Its total velocity integral
vanishes and its position integral is

    int_0^T (T-s) (b_0(s)-b_1(s)) ds = -D.

The force magnitude is B when `T^2=2|D|/B`. Hence the two unreset
references driven by the same stable path have exactly identical
terminal phases. The actual contact laws differ from those references
only by their performed reset martingales, yielding SF8 and SF9.

The continuation used for the full-space terminal algebra is explicit:
after each actual native stop, keep its stable driver and prescribed
deterministic force, but make no further contact resets. No source or
native-field claim is made on this artificial continuation. This makes
the same-driver comparison valid even when the two native stopping
times differ. On a common-survival event, the actual native paths agree
with the algebraic continuations.

For bounded nonzero initial separation, substitution of
`T=O(B^(-1/2))` gives the powers `B^(p_sigma-1/2)` in velocity and
`B^(p_sigma-3/2)` in position. Both vanish. The order of limits is
essential: T(B), the legal source box and B are fixed before the native
limit. Constants from the native source construction may depend on
this fixed experiment; their contributions disappear before the
subsequent small-B limit. Availability of the requisite enlarged
source box is explicitly a premise, not an alteration of the target.

## 4. Exact conclusion and limitation

The result provides a source-paid family of fixed small accelerations
below order one, with a superquadratic small-force variance price and
vanishing unweighted native resources. The later terminal comparison
is an L2 comparison of actual coupled paths after the declared
algebraic continuation. It is not exact matching of contact phases,
spatial total variation, or evaluation of a changing fine field on
nearby endpoints. Those stronger steps remain unpaid, as stated in
the candidate. No repair is requested.
