# Independent audit of the focal difference carrier

Date: 2026-10-29. Reviewer: `/root/receiver_trace`.
Frozen source: `coupling_independent_focal_difference_carrier.md`,
`9537a91f6c15ecbd1ba555b9fb70d34ce317f98e`.
Verdict: **NO_GAP_FOUND** in IDC1--5 at the terminal-difference and
difference-of-two-hit-times scope.

I read the complete IDC source and checked its interfaces against the
complete SEC, FPD, HME and repaired SHT sources. The independent audit
of SEC itself remains the separate audit named in IDC; this note
audits the new complex-test/product construction.

## AID1. Two-sided complex tolerance is genuinely paid

The microscopic Doeblin chain acts on every bounded torus test,
so its uniform approximation applies to `exp(i xi)`, not only cosine.
Its invariant mean `m` has `Re m<=-b<0`, hence `|m|>=b`.
Choosing the smaller tolerance first is legitimate: it merely increases
the fixed cycle count `L` before choosing the shell ratio.

For the backward sine test, the reference kinetic semigroup and finite
annular perturbation have exactly the same `C_b^k` bounds as for cosine.
The terminal sine has bounded derivatives of every order. Differentiated
Duhamel therefore pays the first/second derivatives on this fixed
horizon. Applying the full small-mark second-moment and large-mark
intensity comparison separately to real and imaginary parts gives the
claimed complex error, after adjusting its numerical constant.

Increasing the fixed gap `Q`, and then the first shell, is compatible
with all prior shell and likelihood requirements. The source correctly
does not infer the sine estimate from the previous one-sided cosine
inequality.

## AID2. Independent product and the positive difference bias

Conditioning two independent path laws on their product past preserves
the product conditional expectation of their bounded terminal factors.
The spatial difference factor is therefore `z1 conjugate(z0)`, with
each `zi` within `eta` of the SAME invariant `m`.

The deterministic bound

    Re(z1 conjugate(z0)) >= |m|^2-2|m| eta-eta^2

is correct. Since `|m|<=1`, `|m|>=b`, and `eta<=b^2/16`, its right
side exceeds `b^2/2`. Two negative real parts alone would not have
sufficed; IDC pays the full complex approximation explicitly.

The time-separated approximants of the difference digit have summable
expected errors by the finite beta moments of both velocity suprema.
Their bounded martingale differences have square-summable variance
after division by the index. The martingale convergence/Kronecker
argument therefore proves the stated positive liminf of the full
sequence of digit averages.

## AID3. One null carrier, independent of both starting points

Lebesgue orthogonality gives squared norm `O(1/N)` for the cosine
average. Along `N=k^2` the resulting deviation probabilities are
summable. Boundedness of each summand fills the gaps between
consecutive squares, whose relative lengths tend to zero. This
proves the full-sequence Lebesgue-a.e. limit zero used for `B_H`.

The fixed subsequence and carrier do not depend on either initial
state or clock. Removing finitely many terms pays any two earlier
starts. The proof first uses moments for deterministic starts; mixing
the common-carrier conclusion afterward permits arbitrary independent
initial laws even when those mixtures have no finite moment.

Each deterministic-start terminal position is nonatomic by PTC5.
Mixtures remain nonatomic, and independence makes their difference
nonatomic by conditioning on either terminal variable. The terminal
difference carrier is therefore singular nonatomic, rather than just
non-Rajchman.

## AID4. Product equivalence and the actual hit-time component

At `sigma=1`, apply HME separately on the two path spaces. The product
likelihood is strictly positive and has expectation one; hence the
two product path measures are equivalent. The fixed null carrier of
the terminal difference is preserved by this exact equivalence.

The two cone-survival events are independent and each has probability
at least one quarter. Their product mass is at least one sixteenth.
On that event the two original physical hitting times equal their
respective reciprocal endpoints. SHT's carried-prefix construction
preserves both identifications after choosing the two global original
laws independently. The rows and refined shell parameters can be
the same for both populations.

Restricting each independent nonatomic hitting measure to its own
survival event preserves nonatoms; the product restriction still
factorizes. Its difference measure is a positive singular nonatomic
submeasure. No subtraction involving infinite hitting times is made.

The conclusion is a difference of two hits of a fixed deterministic
line. It is not the time when the two spatial trajectories meet.
The inverse clock of a relative path would generally destroy the
independent sum of one-state generators, exactly as IDC5 records.
No spatial tag or classical Holder failure follows from this audit.
