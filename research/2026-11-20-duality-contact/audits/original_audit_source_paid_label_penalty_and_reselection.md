# Independent audit of LSP35 — Source-paid mean-label penalty

20 November 2026. Auditor: `/root/original_law`.

Exact candidate:
`notes/envelope_native_source_paid_label_penalty_and_reselection.md`,
Git blob `8b6facc10880fe5961a009ff10333741f638b430`.

Exact supporting inputs read in full:
OAC35 `ba7a51ce6a7c8c6ace436fb301994cddeb1bc58a`
and OLS35 `45b22e8f62932002479e0771cd2141f33fc4214b`.

**Verdict: NO_GAP_FOUND in the stated auxiliary theorem under L1's
global classical hypotheses.** No native globalization or communication
theorem is certified. The actual two target-label center rows and laws
may differ.

## 1. Variational geometry and fixed-stage regularity

The quadratic acts on the MEAN label. It is therefore convex in the
probability measure, unlike a positive variance penalty. Mixing two
optimal measures with different mean labels strictly lowers the
objective, so the mean b is unique.

The open conjugate domain argument inherited from OAC remains valid:
the bounded F and bounded penalty shift the normal value only by a
finite amount at the fixed kappa/stage. On an interior normal compact,
linear coercivity of q minus the normal plane beats the at-most-kappa
marginal change in the mean-label penalty. This gives genuine compact
optimizers. The concave quadratic dual objective has a compact convex
maximizer set. Its phase means form a compact convex set, so every
normal subgradient is the mean of one maximizing measure. This recovers
attainment at each prescribed center.

The effective feature is exactly eta=kappa(b-i). First variation gives
one common supporting normal for q+F+eta ell. The moment vector
(a,ell(a)) has dimension 2d+1, and preserving it preserves the cost on
the contact set. Thus 2d+2 atoms suffice.

The uniqueness of b fixes eta. Any two phase supporting normals agree
at every positive atom with the gradient of the SAME smooth effective
obstacle. This justifies phase C1 regularity without a position Hessian
assumption. Translating all atoms vertically gives a finite global
velocity C1,1 bound, including the quadratic penalty remainder.
Its constant may depend on kappa and the stage; the candidate does not
claim otherwise.

Nonnegativity of all three terms in L5 is essential and valid:
F>=0, the Jensen gap of convex q is nonnegative, and the mean-label
penalty is nonnegative. In particular kappa(b-i)^2/2<=K globally.

## 2. Exact derivative and original-source accounting

Differentiating fixed optimal competitors along free flight gives L9.
The penalty derivative is eta times the mean material derivative of
ell. No derivative of a chosen contact selector is required.

For a one-atom mark w, the candidate mean shift is u=theta_l w and its
label shift is d_l=theta_l Delta_w ell. Expanding its SQUARED mean
penalty gives exactly

    eta theta_l Delta_w ell
                    +(kappa/2)theta_l^2(Delta_w ell)^2.

This verifies every term and coefficient in L10, including the literal
receiving objective gap G_l.

The stable change of variables introduces theta_l^sigma in the pulled
center row, with no extra prefactor. The source part retains the original
theta_l weight. The absorption coefficient in L11 is

    1-kappa epsilon-(kappa epsilon/2)
                  =1-(3/2)kappa epsilon>=1/2.

Here theta_l^2<=theta_l is used only in the positive quadratic remainder.
The kappa a allowance remains. All original mark tails stay present.

The full combined penalty price is the OAC expression, and its
nonnegative majorants apply to atom-dependent deleted inner mark
regions. The improved Jensen inequality in L5 still bounds its q gap
by K. Therefore the displayed logarithmic upper price is independent
of kappa and of the global height M, though the finite-stage contact
compact and differentiability constants need not be.

## 3. Actual law, minimum-cost array, and cutoff order

The compatible row is the explicitly continuous extremal row of K.
It is a NEW row. It is not identified with the Borel pulled original
mixture, and the source inequality continues to use the original rows
only at genuine original atoms.

The array cost is continuous on fixed-stage local compact optimal
graphs. Small marks have a quadratic gap bound because the common
supporting normal cancels the first derivative. Large marks have OAC's
combined logarithmic bound plus bounded finite-stage label terms.
Zero-weight atoms use compact contact padding. These facts support
the lower semicontinuous minimum and its measurable minimizing choice.

For a center cutoff r, the missing original region is
|w|<=r/theta_l. Applying OAC's estimate to the fixed-stage field
F+eta ell is valid uniformly over |eta|<=kappa, with a constant that
may depend on that stage and kappa. The positive quadratic label
remainder is bounded by the FULL original energy, so deleting its
inner part only improves the upper estimate. Fixed positive gap
thresholds are retained through the actual weak-law passage.

The localization upper bound also remains available. From L1,

    D F+eta D ell
       <=A+kappa a-(1-kappa epsilon)B
                               -L_k F-eta L_k ell.

The last two full operators are globally bounded at the fixed stage,
and 1-kappa epsilon is positive. Thus unbounded B cannot invalidate
the global upper bound used in OAC's localization argument. The
terminal jump-exit value is the actual global K.

## 4. Strong convexity genuinely pays the missing reselection

At one fixed receiving center, the candidate and optimizer have the
SAME phase mean. Mixing them gives the exact strong-convexity identity
in L16. Optimality followed by s down to zero proves

    objective(candidate)-objective(optimum)
                >=(kappa/2)|b_candidate-b_optimum|^2.

This is a real new estimate for the OLS reselection term. It does not
call that term an original pointwise label increment.

The predictable original-atom marking of the actual center jumps is
the OAC marking. Its uniformly bounded row ratio transfers the paid
nonnegative gap into the sum of actual selected gaps. The same change
of variables transfers the original square label energy into
sum theta_l^2 Gamma_k(ell), bounded by
epsilon sum theta_l B. Hence L18--L20 follow with structural constants.

The two sides in the selected pre-/post-jump label difference refer to
the unique continuous state function b. No temporal BV or derivative of
an arbitrary representation is used. All jumps up to and including a
true jump exit are covered.

## 5. Retention, native order, and exact limits of the result

L21 follows directly from the height penalty and the stopped height
ledger. For L22, the logarithmic source bound is at most a linear
function of K plus the retained constant source. An exponential
integrating factor and a constant allowance give a nonnegative
supermartingale. Its maximal inequality gives the stated
C C_*/(kappa r^2) bound.

The order kappa->infinity with kappa alpha->0 and
kappa o_j(1)->0 is legitimate ONLY after the actual native construction
supplies L1, a uniform initial witness, and the declared localization.
The theorem correctly leaves those tasks open. In particular a merely
Borel actual birth is not silently treated as the continuous B required
here; a native continuous lower birth and its matching label estimate
must be supplied when this assumption is instantiated.

Finally, small jump variation and retention near two different targets
do not create a contradiction. The two K potentials can give different
center rows and laws, and even coincident barycentric centers can be
represented by different original colours. A common-current or actual
center-to-atom receiving fidelity estimate is still required. No
unbounded native globalization, uniform contact compact, or target
Hölder conclusion follows from this audit.
