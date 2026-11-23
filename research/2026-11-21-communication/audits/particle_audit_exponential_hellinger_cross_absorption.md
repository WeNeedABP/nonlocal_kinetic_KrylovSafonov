# Independent audit of HCA36

21 November 2026. Auditor: `/root/height_particles`.

Candidate reconstructed in full:
`../notes/current_exponential_hellinger_cross_absorption.md`,
Git blob `884b35e112e123bba6aae47ea8edf5cbb479d22c`.

**Verdict: NO_GAP_FOUND in the stated actual-law compensated cross,
age-average absorption, and scoped current-integrability conclusions.**
The copy-age exponent is retained in the joint range
0<=beta<min(1,a_* theta). No bound on a single fixed terminal diagonal,
small coefficient-selection current, or target resolution follows.

The complete AEL35 source and matching original-law audit were reread at
`f21ee9266971d0be5ecd529f5aae61fdd25a1d48` and
`42f0811622f5d35818b1304e832305b324a876e9`. The complete HGR35 source
and matching envelope audit were reread at
`809ad71fadd6f63fecc7e025d53e942746e2c86e` and
`386f921382e2c741ee3dbd3d8fa7c0cb1d1c6a56`. The SFC/CBR identities
and full-copy score inputs are the exact versions identified in the
candidate and already reconstructed in the auditor's CLC and CHQ audits.

## 1. The small reserve uses the original height moment

For a=g'/g, the exponential jump remainder is
g(a-1-log a). Subtracting the square-root increment gives

    g[2sqrt(a)-2-log a]>=0.

This proves A2 for the actual joint receiving height. The bounded
coordinate argument from AEL retains all physical and pure vertical
jumps, continuous vertical convexity, and the nonnegative singular
contribution before taking the finite-height limit. No assertion that
singular activity is supported on the current physical path is needed.

Taking expectations in the actual exponential equation gives

    E R_theta <= m-E g_s+theta A m(T-s).

Since 1-exp(-theta H_s)<=theta H_s, this is A3. The finite ORIGINAL
entrance moment is essential to the O(theta) improvement; a first
moment only for a transformed height would not supply it. The physical
square-root jump activity is a nonnegative part of this reserve, giving
A4. The native trace is not needed for this step.

## 2. Sender energy, without a tilted row

The exact identity delta g=2sqrt(g)delta sqrt(g)+(delta sqrt(g))^2
uses the SENDING g. Since a frozen test B is in [0,1], multiplication
by delta B and Cauchy--Schwarz give A7--8. In fact the same proof also
bounds the integral of the absolute cross product before taking the
signed mark integral.

For the Brier posterior test B_i=int K beta_i, Jensen gives its jump
square bound. Weighted expectation of the source then produces p_i,
not a receiving population. With b'=b(o+Jw),

    beta_0'-beta_0=(b'-b)(b'+b),
    beta_1'-beta_1=-(b'-b)(2-b'-b).

The posterior-weighted sum of their squares is at most 4(b'-b)^2.
The original row upper bound therefore gives E_w<=4Lambda Dcal_w.
Young's inequality has exactly the constant

    4sqrt(Lambda H_w Dcal_w)
          <=eta Dcal_w+(4Lambda/eta)H_w,

which proves A11. No g'/g coefficient is substituted into the row.
The posterior sending coefficient k_i^g remains an average of k and
therefore retains the original ellipticity interval.

If absolute integrability is desired before the output integration,
apply A7 directly on the source-output-mark product measure with
B=beta_i(o) and the shifted output beta_i(o+Jw). The Hellinger factor
still integrates K to one, and its sending-energy factor is bounded
by the same 4Lambda Dcal_w. Thus the claimed full-cross integration
does not rely on cancellation between different outputs.

## 3. Copy-age and terminal-anchor averaging

The actual g path and its activity do not depend on the independent
copy-age variable. Fubini therefore gives the factor

    integral_0^H h^(-beta)dh=H^(1-beta)/(1-beta)

for beta<1. The same factor bounds an anchor average: for each physical
time the integral of (T_*-t)^(-beta) over allowed anchors of total
length at most H is maximized by the interval immediately to its right.

This reasoning does not apply to one prescribed T_*. A finite activity
measure can concentrate arbitrarily near that terminal point. A12--13
and the limitation A14 are therefore correctly separated. An actual
diagonal retains its own weighted activity, even though A11 itself is
valid for that weight wherever the quantities are finite.

## 4. Passive current, live cross, and positive source

The standard SFC cancellation subtracts A_copy only from the frozen
physical row. For the sending g-weighted populations the residual
coefficient a is at least lambda-A_copy. The live product rule adds
the FULL original k times delta g times delta test, which is exactly
the cross already bounded. The independent observation has no height
increment and hence supplies no subtraction in that cross.

The ordinary source -theta A g has the homogeneous Brier contribution
-theta A D_g. The exponential reserve is positive input at its actual
weak physical location and has a nonnegative Brier contribution. At a
positive singular atom, coordinatewise monotonicity gives that sign
for the full finite increment. It is not a chain equality with the
old first variation. This reconstructs the inequality A16 with the
correct orientation.

Write delta_+=b(o+w)-b(o) and delta_-=b(o-w)-b(o). Then
S^2+Aodd^2=2(delta_+^2+delta_-^2). Splitting A15 into its half-square
bracket and the remaining square gives

    j_g <= [v_b delta_k S-a(S^2+Aodd^2)/8]_+
                                  -a(S^2+Aodd^2)/8.

After even mark integration the last term is at least
(lambda-A_copy)Dcal/2 in -T_g. This verifies A18, including its factor.
The CBR score proof with the reduced positive square yields
Q_half<=C D_g/h. No corresponding upper bound for the full Dcal is
being assumed.

## 5. Native fine power and all weighted faces

The classification argument uses the ACTUAL source heights. Discarding
H>c_*log(1/h) costs at most m h^(c_*theta) under exp(-theta H).
On the remaining native sets the common quantitative phase gap gives
a fixed positive power threshold for the stable copy fluctuation.
Its sub-sigma moment gives C m h^eta_*. Taking c_* small and the
theta ceiling small enough proves A20. The stable tail limits this
argument to a bounded fine exponent; no arbitrary-theta claim is made.

For beta<a_*theta, integration gives exactly A21 with denominator
a_*theta-beta. The native comparison must hold on the entire carrier
in this calculation. A compact-only comparison leaves an outside-risk
term and cannot be silently substituted.

Integration by parts gives

    integral omega(partial_t-partial_h)D_g
      = integral omega[D_g(T,h)-D_g(s,h)]dh
        +integral[omega(h_f)D_g(t,h_f)-omega(H)D_g(t,H)]dt
        -beta integral h^(-1-beta)D_g.

Thus A22 has the correct sign and all four faces. The time faces are
bounded because beta<1 and D_g<=m/4. The coarse face is finite. The
fine face tends to zero because a_*theta>beta. A21 pays Q_half and,
if needed, the displayed weight derivative. That last term is actually
favorable when the identity is used to upper-bound the retained square.

## 6. Absorption and the complete signed current

On every positive age floor, insert the lower cross bound from A11
into A16 and choose eta smaller than half the coefficient in A18.
The resulting retained Dcal is bounded by the four faces, Q_half,
the source, and C theta B_H H^(1-beta)/(1-beta). These bounds are
uniform as the floor decreases. Nonnegativity gives the finite
age-weighted Dcal integral, and A11 then gives the corresponding
absolute live-cross integral.

For completeness, finite Dcal and Q_half alone should not be used
to bound the negative linear part of the marked current. Instead
use A16 once more, discard its nonnegative source, and rearrange:

    -integral omega T_g
       <= integral omega(partial_t-partial_h)D_g
                  + integral omega |Cross_g|
                  +theta A integral omega D_g.

Every term on the right has just been bounded. Since pointwise
(j_g)_+<=Q_half, the exact identity

    integral (j_g)_- = integral (j_g)_+ - integral j_g

then pays the full marked negative part as well. This verifies the
candidate's complete signed frozen-current conclusion without dropping
a source or an edge. Births and exits remain additional literal terms.

Finally A23 follows by minimizing
beta_i'(a-1)-beta_i log a over a>0; its minimum is minus the displayed
posterior-score relative entropy. Its coefficient is one, not theta.
The separate small total Hellinger reserve is what makes A11 useful.
The residual coefficient-selection estimate still costs
1/(a_*theta-beta), and the audit finds no valid small-theta cancellation
of that debt.

