# Independent audit of the actual posterior-multiplier calibration

Date: 3 November 2026. Auditor: /root.
Verdict: NO_GAP_FOUND for CIG WITH its required CIS scope companion.

Read completely:
- pairing_colored_cdf_information_gauge_and_multiplier.md,
  41e433c88a08cf0c184bf3f521703b0fc880d488.
- pairing_information_calibration_current_and_compact_scope.md,
  332df23aa044844b605e5bd3d0b8b9e1ff1ba6ea.

The companion is essential. The initial CIG text used a conservative
physical-current interpretation before imposing a bounded-velocity
stop, and described a common bounded chart without restricting output.
CIS replaces those unnecessary statements by bounded-alive flux and
a fixed output cutoff. The corrected result is checked below.

## Exact gauge

At one positive stable spatial observation, the colored balances are
partial_t p_i+partial_y j_i=s_i. With b=p_1/p and d=p j_1-j p_1,
the complete quadratic perspective identity is

    partial_t int p b^2
       =2 int (b_y/p)d + int[2b s_1-b^2(s_0+s_1)].

The full source coefficients have absolute value at most one.
In the SAME observed MC chart, the total-CDF/color-one work above
all alive velocities is (G p_1+d)/J. Changing variables therefore
requires exactly multiplier 2b_y/p and subtraction of its ACTUAL
cumulative-source term. The Jacobian cancels in the integrated
formula. At positive copy and compact output the multiplier is
continuous and bounded; this is not a uniform fine-copy bound.

For the stable copy, symmetry gives
2b L(bp)-b^2 Lp after integration equal to
-p integral (b(y+w)-b(y))^2 nu(dw), after moving L by symmetry.
Thus minus the copy-time derivative of the perspective is the
nonnegative heat in CIG8, with its exact normalization. The full
EWR work adds that heat to the physical work. The CDF identity
does not remove it.

## Actual law and endpoint energy

The calibration has one constant stable row, balanced labels,
initial velocity 0 or 4, and the SAME initial spatial density
q_n=q(1+a cos(nx))/Z_n for both colors, with 0<a<1/2.
At T_n=pi/(4n), their deterministic translations differ by pi/n.
Integrated stable spatial noise has scale C T_n^(1+1/sigma),
and the independent positive copy has width n^(-2).
Both widths multiplied by n tend to zero.

The uniform translation estimate
||q_n(. -h)-q_n||_1<=C min(1,n|h|)
therefore gives an o(1) convolution error without a stable first
moment. Smooth-envelope translation costs O(1/n). The two terminal
densities are L1-close to q(1 plus/minus a cos(ny))/(2Z_n).
The one-Lipschitz quadratic perspective and vanishing Fourier
coefficients of q yield initial energy 1/4 and limiting terminal
energy 1/4+a^2/8. This is an ENDPOINT ENERGY calculation only.

## Genuine original profiles, stops and the bounded-current gain

U_n(t,v)=P_(T_n-t) chi(v) is the actual bounded stable backward
martingale profile, with a fixed smooth transition chi between
velocities one and three. Its velocity Lipschitz bound at most
one supplies the stated FSG modulus with alpha_n=T_n.
On the event sup|L_t|<=1/2, its error from the initial label is
at most C T_n by the true stable tail estimate. Choosing one
fixed K above that C and one fixed R>5 gives genuine randomized
fidelity/velocity death probability O(T_n). Expected error,
squared error and full bracket are O(T_n); the martingale
variance identity conditions on the immutable initial label.

After killing, all alive velocities are bounded by 2R.
Endpoint colored-law variation changes by at most the death
probability, so its perspective gain retains a^2/8. The exact
bounded-alive-flux identity, WITH the true negative POSTdeath
source, now gives the same positive limit for the alive physical
work. No global conservative velocity moment or unbounded-current
deletion identity is invoked.

A fixed output cutoff equal to one on an enlargement of supp(q)
loses o(1) endpoint energy. Its actual information-flux face is
bounded by C_R T_n, and the true death face is also O(T_n).
The positive work gain therefore persists on a common retained
compact. This is precisely the repaired CIS argument.

## Vanishing whole CDF work and exact limitation

The original and killed spatial densities are uniformly bounded
because the original density is a probability convolution of
uniformly bounded q_n. Bounded alive velocities imply
|p j_1-j p_1|<=4R p^2, whose time/space integral is O(T_n).
The cumulative true death source contributes at most its O(T_n)
mass after multiplication by p_1 and integration. Hence the
COMPLETE CDF work has variation O(T_n), including its source term.

Physical information work has a positive limit while that variation
vanishes, with the genuine full-row law, fixed velocity clearance,
small profile energy and actual randomized deaths all retained.
Thus those premises alone cannot give the proposed uniform
multiplier estimate at arbitrary short physical scales.

The example has fresh oscillatory initial laws, shrinking duration
and positive age, and a shrinking fixed copy height. It is not a
target counterexample, a fixed macroscopic positive-age obstruction,
or an order-one current integrated over a shrinking copy interval.
The required nonlinear multiplier/source pairing and positive
copy-heat term remain exact research obligations.

