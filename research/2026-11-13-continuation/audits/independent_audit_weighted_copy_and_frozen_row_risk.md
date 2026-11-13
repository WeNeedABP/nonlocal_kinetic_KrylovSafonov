# Independent audit: weighted future copies and frozen whole-row risk

Date: 2026-11-13. Reviewer: /root/native_communication.
Review type: exact-source mathematical audit; no formal verification is claimed.

## Exact sources and verdict

- WFC, intended path
  `research/2026-11-13-continuation/notes/weighted_future_stable_copy_order_and_clock_cost.md`,
  immutable source blob `f111f945f76aeb2f86fccf58c034070c01e531e0`.
- FRR, intended path
  `research/2026-11-13-continuation/notes/frozen_full_row_revelation_and_exact_current.md`,
  immutable source blob `cc6fa27217a2db53c0e3dabc3fdfa1392bb5a9fe`.
  The blob, rather than the provisional path, fixes the reviewed version.

**NO_GAP_FOUND in the auxiliary claims proved in these exact versions.**
WFC supplies the stated convolution order and fixed-label logarithmic
telescope, with the explicit stronger physical clock. FRR supplies the
whole-row conditional Brier identity, its full-Levy passage with the
specified fixed smoothing, and the stated physical-time switch obstruction.

This audit does not establish a current bound for the native family, an
actual transfer from the frozen row experiment, a native endpoint theorem,
or the target estimate. The separate NPD power-current estimate, CSI
occupation counterexample, and inherited source/exit ledgers cited by the
notes are not independently re-audited here. WFC's direct weak identities
and FRR's current calculation are checked without using those results.

## 1. WFC: fixed-terminal signs and the actual-law identity

Use the source notation
L_u w=(-u w,w), psi_u(xi)=integral(1-cos(xi.L_u w))nu(dw),
r=t-s, and

    J(s,t,xi)=integral_s^t (t-u)^beta psi_u(xi)du.

At fixed t,

    partial_s J=-r^beta psi_s,
    partial_s exp(-theta J)=theta r^beta psi_s exp(-theta J).

The Fourier symbol of B_s=(1/2)integral delta^2_(L_s w)nu(dw)
is -psi_s. Therefore WFC3 has the correct negative generator sign:

    partial_s K=-theta r^beta B_s K.

For a conservative kinetic process with the stated even predictable row,
free coordinates remove the flight drift exactly: a velocity jump w at
physical time s changes (X_s-sV_s,V_s) by L_s w. Symmetric compensation
creates no extra drift under this linear map. Testing the martingale
problem against a smooth compactly supported function gives WFC4.
Convolving the two actual weak equations then gives WFC5, with the
residual Q_w-theta r^beta P. No derivative in physical time or state of
the row coefficient appears.

The mark integral is first interpreted with symmetric annuli. For a
standard fixed smooth mollifier with integrable second derivatives, the
small-mark L1 difference is O(|w|^2), uniformly on a fixed physical-time
interval; the large-mark L1 difference is bounded. These are integrable
against nu. This justifies the displayed smoothed equation and full-tail
passage. The residual posterior row belongs to
[lambda-theta T^beta,Lambda] where P>0; the strict positivity assertion
has exactly the hypothesis theta T^beta<lambda.

## 2. WFC: genuine convolution order, not just a symbol comparison

Let theta1>theta0 and C=(theta1/theta0)^(1/beta). On a=u-s in [0,r),

    (Cr-a)/(r-a)>=C,

so theta0(Cr-a)^beta>=theta1(r-a)^beta. The added slopes
u in (s+r,s+Cr] carry a nonnegative Levy measure as well. This proves
the actual measure inequality WFC7. Its difference is a symmetric
Levy measure: both original measures have finite integral of
min(1,|z|^2), hence so does the nonnegative difference. Its characteristic
exponent defines a genuine infinitely divisible probability H, giving
WFC8 exactly.

The minimality statement is correctly restricted to this measure-order
argument. If theta0 C^beta<theta1, domination fails on a nonempty interval
of old slopes near u=s, not merely at one null endpoint. The map
(u,w)->(-u w,w), w!=0, is injective; the failure cannot be removed by
overlap of two different slope representations.

For 1<gamma<2 the function Phi(p,q)=|q|^2 p^(gamma-2), extended in
the usual lower-semicontinuous way at p=0, is jointly convex. In the
scalar q case the Schur complement of its q-Hessian is

    (gamma-2)(1-gamma)q^2 p^(gamma-4)>=0.

The vector and Hilbert cases follow in the same way or by finite
orthogonal projections. Jensen under common convolution therefore
decreases V. Increasing either theta or the horizon at fixed s also
adds an actual nonnegative Levy measure. These facts give both signs
of WFC9.

Changing variables r->Cr gives the full two-face identity WFC10.
It remains valid even if [epsilon,C epsilon] overlaps [R,CR].
Nonnegativity and monotonicity of F yield its upper bound
log(C)F(epsilon). The same incoming law and the same label are
essential; no physical-time motion of that label has been paid.

## 3. WFC: exact scaling cost and normalized-family sign

For a velocity-only frequency (0,eta), psi_u is independent of u,
and

    J_r(0,eta)=r^(beta+1)psi_0(0,eta)/(beta+1).

After the shear at s, substitution a=r b in the full exponent gives
velocity scale r^((beta+1)/sigma) and position scale
r^(1+(beta+1)/sigma). Thus the Fourier energy ratio in WFC12 is
exactly (beta+1)r^(-beta-1). Factors of two from quadratic-energy
normalizations cancel in this ratio. A uniform 1/r comparison cannot
hold on these velocity modes when beta>0. This proves the stated
obstruction to the particular physical-energy/auxiliary-generator
comparison, without excluding other possible uses of the family.

For Jbar=r^(-beta)J,

    partial_s Jbar=(beta/r)Jbar-psi_s.

Differentiating the characteristic function gives

    partial_s Kbar=(beta theta/r)partial_theta Kbar-theta B_s Kbar.

Hence WFC13 has the correct sign on each term. At fixed s,t,
increasing theta is common convolution by a probability; convex
absolute density powers decrease. Accordingly

    (beta theta/r)partial_theta integral Pbar^gamma<=0

is a favorable term, exactly as WFC14 states.

The normalized old-slope densities are
theta1(1-a/r)^beta and theta0(1-a/(Cr))^beta. Their comparison fails
on an interval near a=0 for every fixed finite C when theta1>theta0.
This disproves the displayed positive Levy-difference construction.
It does not, by itself, disprove every non-infinitely-divisible
convolution factor or every comparison of a selected potential.
WFC explicitly preserves this distinction.

## 4. FRR: a legal whole-row random element

The experiment in FRR is genuinely one conditional channel:
given R, the new noise has the row k(R,w) frozen for every auxiliary
time a, and is conditionally independent of (U,F). Its generator
never reevaluates the row at the displaced observation. The upper
Poisson thinning construction and symmetric compensated limit are
legal because k is bounded and
integral min(1,|w|^2)nu(dw)<infinity.

For an actual jointly measurable physical row, a standard Borel row
encoding can be made explicit. Put

    m(dw)=c min(1,|w|^2)nu(dw),

with c normalizing its total mass. The equivalence class of a bounded
even row in the separable space L1(m) is a standard Borel random
element; joint measurability gives a measurable L1(m)-valued map.
It records the row nu-almost everywhere, which is all the generator
uses. Countably many integrals on a generating algebra give an
equivalent encoding. A jointly measurable representative may be
chosen. No finite entropy, finite alphabet, or summability over
physical mark coordinates is required.

One should not augment R with unrelated hidden information when using
the special assertion that a constant row reveals nothing. FRR8
takes R to be the coefficient row itself, as stipulated there.

## 5. FRR: direct finite-mark derivative and the refit term

For a finite symmetric annulus, conditional p_r and q_r solve the
same constant-coefficient forward convolution equation. Differentiating
integral q_r^2/p_r and changing variables in the gain term gives

    d_a integral q_r^2/p_r
      =-integral p_r(o) integral k(r,w)
           |v_r(o+Lw)-v_r(o)|^2 nu(dw)do.

This is nonpositive common-channel dissipation. Averaging conditional
rows yields J'=-D_R.

For the unrevealed experiment, the derivative scores of q^2/p are
2u and -u^2. Applying the actual incoming row-weighted gains yields

    I'=E integral k(R,w)
          [2F Delta_w u-(u(O+Lw)^2-u(O)^2)]nu(dw)
       =E integral k(R,w)
          [2(F-u(O))Delta_w u-(Delta_w u)^2]nu(dw).

This is precisely FRR3, with the same w in the coefficient and in
the observed jump. There is no mistaken product of two independently
averaged mark labels.

Conditional Pythagoras gives
Q=J-I=E|v(O,R)-u(O)|^2. Since J<=E F^2, one has
0<=Q<=E F^2-I=r. Thus

    T=-Q'-D_R,

including every receiving-predictor refit through the difference of
the two optimized informations. Integrating gives FRR7 with the
correct two endpoint signs. It is a bound on a signed time integral,
not on integral T_+.

## 6. FRR: full-Levy convergence under the fixed Student smoothing

The stated S assumptions imply, for every conditional row and time,

    |D p_r|<=C p_r,  |D^2 p_r|<=C p_r,
    |D q_r|<=C p_r,  |D^2 q_r|<=C p_r,  0<=q_r<=p_r.

They hold as well for the unconditional p,q. Positive S makes all
relevant p values positive. Quotient differentiation then bounds
D u, D^2 u, D v_r, and D^2 v_r uniformly in r and auxiliary time.
The constants may depend on the fixed smoothing scale; FRR claims
no uniform removal of that scale.

The linear part of T need not be absolutely integrable before
pairing. Evenness gives its paired form with
u(o+Lw)+u(o-Lw)-2u(o), bounded by C|Lw|^2. The two squared
increments are each bounded by C|Lw|^2 for small marks. The same
bound applies to D_R. All posterior values lie in [0,1], so the
large-mark terms are bounded. Thus the complete paired generators
are dominated by

    C min(1,|w|^2)nu(dw),

uniformly over conditional rows and on finite auxiliary intervals.

For completeness, finite-annulus noise converges to the full noise
under the common thinning construction: omitted small compensated
marks have uniformly vanishing L2 size, and omitted large marks
have uniformly vanishing probability. Convolution with the fixed
smooth S gives convergence of conditional p,q and their required
derivatives, while 0<=q<=p and the relative derivative bounds
control the posterior ratios. One may first pass on a finite mark
annulus and then let its inner and outer cutoffs tend to 0 and
infinity using the uniform paired domination above. This establishes
the full integral identity and absolute continuity in auxiliary a,
hence FRR5 at derivative times and FRR7 on every finite interval.

No infinite sum of row-coordinate energies is hidden in this passage.

## 7. FRR: scope of the physical-current identification

At a=0 an existing native common observation, followed by the fixed
independent S, can be absorbed into the initial U+G experiment.
Its actual incoming row is R, and the observed physical jump is
L_s w in free coordinates, or (0,w) in physical coordinates.
The passive old-posterior current at that one frozen time is
therefore exactly T(0).

At positive a, the channel has row-dependent noise with the initial
R retained. It is generally neither the original independent-copy
family nor an actual continuation which updates its row after each
physical state change. Thus identifying their derivatives or their
coarse endpoints would add an unproved theorem. FRR does not make
that identification. Live changes of F are also absent from the
frozen-label experiment and retain their separate physical ledger.

## 8. FRR: discontinuity of revelation and the switch sign

With F(v)=(1+epsilon sin v)/2 and delta>0, the row
a0+delta F(v) determines F(v) exactly, however small delta is.
Its row-revealed posterior equals F, so J=E F^2 and Q=r.
For the literal constant row a0, R is constant and J=I, so Q=0.
The identities require only the stated positive observation risk;
they do not infer that risk from the word nondegenerate alone.

These rows have exactly the required full-tail even stable bounds
after choosing a0 interior and delta small. Scalar stable time change
(or the corresponding smooth scalar stable SDE) constructs each
actual velocity process; deterministic concatenation constructs the
switch. A fixed deterministic switch time is almost surely not a
jump time. At a fixed positive smooth observation scale, continuity
in probability of the physical state and continuity of F give L1
continuity of the smoothed numerator and denominator and thus of
the Brier risk. A positive smooth initial law and positive
observation kernel give positive field risk in this example.

The field F(v) is a bounded classical solution with
h=-L_kF. Evenness and its bounded second derivative control all
small marks; boundedness controls the full tails. The deterministic
time discontinuity of k is allowed by the target and is absorbed in
the bounded h. It introduces no delta mass into the field equation.

At the physical switch from variable row to constant row, Q drops
from r(s_*) to 0. Along the backward age coordinate tau=L-s it
therefore has an upward atom of size r(s_*). The measure -d_tau Q
has a negative atom. In the displayed proposed inequality with
atom-free current, clock and error, evaluation on that singleton
would require 0<=-r(s_*), which is false. The sign of the
obstruction is correct.

This example is not the sharp native near-bit family and does not
rule out a causal potential tailored to a folded-Pucci row. Its
precise conclusion is the failure of silently replacing the frozen
auxiliary derivative by a physical-time derivative for arbitrary
measurable rows.

## 9. Remaining obligation

FRR removes the infinite-coordinate energy sum and keeps the full
predictor refit in one bounded-by-risk potential, inside its exact
row-frozen experiment. WFC provides an independent exact
amplitude/horizon convolution telescope with its stated clock cost.
Neither source supplies the actual native comparison connecting
these auxiliary derivatives and endpoints to the same physical
history, full source law, live field, retained defect and fine trace.

That transfer remains an unresolved research obligation. The exact
target is not claimed solved by either note or by this audit.
