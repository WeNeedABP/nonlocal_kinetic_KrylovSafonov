# Independent audit of the outgoing-observation communication interpolation

Date: 2026-11-04. Auditor: `/root/communication2`.
Verdict: **NO_GAP_FOUND** in OAI's stated actual-law estimates.

Audited source: `defect_outgoing_observation_communication_interpolation.md`
(OAI), Git blob `b36fdf7ac51bc6d10f082b8a3b68926d1d68f938`.
I read OAI and its complete OJC dependency,
`defect_one_jump_common_feedback_spatial_overlap.md`,
`666f7db8ca258d4d48e317c5272a918585fd1b8a`, in full. The argument
supplies common submeasures in the displayed observation coordinate;
it does not supply an unpaid profile-fidelity or source estimate.

## AOC1. Exact one-jump change of variables, including h=0

Fix the deterministic additive stable row in [l,u], a common compact
initial phase set, and 0<=h<=H. Choose the constant A large compared
with the compact phase radius times 1+H and the fixed unit remainder
buffer. Split the independent constant symmetric channel l/2 on an
annulus with radii A_-/(h+s), A_+/(h+s). Its finite rate is a fixed
constant times (h+s)^sigma. Removing this channel preserves a bounded
even additive remainder and creates no uncompensated annular drift.

The upper stable maximal bound for the remainder gives

    P(sup_(t<=s)|R_v(t)|>1/(h+s)) <= C s(h+s)^sigma.

By choosing s_0 depending on H and the fixed bounds, this is at most
1/2 uniformly in 0<s<=s_0 and h in [0,H]. On the complementary
event, |R_x+h R_v(s)|<=(s+h)sup|R_v|<=1. This event is independent
of the selected constant channel.

For one selected jump at theta in [s/4,s/2], its actual observation is

    Y_h=x_0+(s+h)v_0+R_x+h R_v+(s+h-theta)w.

The coefficient satisfies
(h+s)/2 <= h+s-theta <= h+s, also when h=0. For y in one fixed
small ball about A e_1, every inverse mark lies in the selected
annulus uniformly in the good remainder and compact initial phase.
The mark density is at least c(h+s)^(d+sigma), and the inverse
spatial Jacobian is at least c(h+s)^(-d). The exactly-one-jump
Poisson law contributes a time interval of length s/4 and the
factor exp[-C s(h+s)^sigma]. Consequently its conditional density
on that fixed ball is at least c s(h+s)^sigma. Averaging the
independent good remainder proves the common-submeasure inequality.

This computation uses all d mark coordinates to generate the d
observation coordinates. It is valid in every dimension and does
not assert a one-jump full-phase density when d>1.

## AOC2. The actual last quiet potential-clock interval

Under OJC10 the common law is realized by the deterministic additive
baseline plus its independent finite potential proposal clock of rate
M. Upper stable moments are uniform in M because the complete actual
row has a fixed stable upper bound. Applying those estimates after
conditioning on either initial tag puts at least 3/4 of EACH actual
prefix law at time T-s in a common compact phase set, independently
of M and the feedback. The initial tags remain balanced and immutable.

With s=c_0/(1+M), c_0 chosen within the terminal buffer and the
preceding additive small-time range, the event of no POTENTIAL
proposal in [T-s,T] is independent of the prefix and baseline and
has probability exp(-Ms)>=exp(-c_0). This is stronger and more
precise than conditioning merely on no accepted jump. On that
event the actual future is exactly the baseline used in AOC1.

Each tag-conditioned outgoing law therefore dominates the SAME
Lebesgue submeasure, of mass at least

    c (1+M)^(-1) [h+(1+M)^(-1)]^sigma.

The constants c_0 in s are absorbed using the comparability of
h+c_0/(1+M) and h+1/(1+M). The binary prior factor converts this
to OAI6 for every common Borel [0,1] readout. No propagation of
spatial-only overlap through later dynamics occurs: the readout
X_T+hV_T is evaluated at the end of this last slab itself.

## AOC3. Generic short-time upper order

For the two starts X_0=+/-e_1, V_0=0, moving the outgoing observation
across the separating hyperplane requires

    (s+h) sup_(t<=s)|V_t| >= 1.

The stable maximal bound gives a probability at most
C s(h+s)^sigma. A half-space test bounds the maximal common mass
of the two endpoint observation laws by the sum of these crossing
probabilities. This verifies optimality of the short additive order
in its generic compact-start scope. It says nothing about optimality
of the fixed macroscopic time lower bound as M grows.

## AOC4. Exact scale consequence for SOC's paid observables

For a smooth bounded test F of the outgoing coordinate, SOC's small-only
completion changes that coordinate by

    Delta Y_h = integral_0^T M_t dt + h M_T,

where, conditional on the entire original history, the added process
M has mean zero. Its conditional second moment is at most
C_(T,H) r^(2-sigma). Taylor's formula therefore bounds the tagged
test error by C_(T,H)||D^2 F||_infinity r^(2-sigma), with no first-order
error. The original tag is measurable in that conditioned history.
The actual common-feedback replacement still costs C sqrt(A_r)
through the exact CFB likelihood action on the completed population.

Since M_r<=C r^(-sigma), OAI gives the supported conditional gate

    e_old(F(X_T+hV_T))
       + C_(T,H)||D^2 F||_infinity r^(2-sigma)
       + C sqrt(A_r)
          >= c r^sigma (h+r^sigma)^sigma,       0<r<=1.

This adds only the outgoing linear observation to SOC's already
conditional-centered coupling; it does not replace A_r by a crude
unpaid occupation estimate. If a JMT argument instead pays a common
profile's drift, OAI's lower bound applies to that profile only when
it actually has the outgoing-coordinate representation and the
same-law fidelity has been established.

For fixed positive h and a fixed smooth test, the displayed quadratic
completion term is o(r^sigma) when sigma<1. At sigma>=1 this particular
upper estimate alone is not o(r^sigma). This is a comparison of the
proved powers, not an obstruction to sharper couplings or cancellation.
At h=0 the comparison reverts to OJC's exponent sigma(1+sigma).
For h=r^a it is sigma[1+min(a,sigma)], with the same qualifications.

There is also no gain obtained merely by placing this geometry inside
HOC's short continuation window. If the total permitted age is H_0,
so s+h<=H_0, the mass of THIS one-jump component is at most
H_0^(1+sigma). At the minimal HOC observation scale
ell=H_0^((1+sigma)/sigma), this equals ell^sigma. The currently proved
logarithmic spatial-copy risk bound does not show a fidelity error
smaller than that power. This comparison does not bound the full
actual overlap above; it records why this specific construction and
the existing trace estimate do not alone close the argument.

## AOC5. Scope retained

The fixed positive outgoing age yields the improved geometric rate
(1+M)^(-1), hence r^sigma for SOC's finite rate. A buffered additive
terminal test has the correct representation, but its wrong-bit mean
or common-law source must still be paid. OAI does not prove either,
nor a uniform overlap statement for arbitrary measurable stable rows
without their literal finite-proposal representation. The unrestricted
exact target remains unresolved.
