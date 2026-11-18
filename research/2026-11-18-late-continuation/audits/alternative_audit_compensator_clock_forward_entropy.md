# Independent audit of the genuine compensator-clock payment

Date: 2026-11-18 UTC. Auditor: `/root/alternative`.
Target: **CST31 v1**,
`../notes/root_compensator_clock_forward_entropy_and_brier_cross.md`,
frozen blob `02a316b5455e4e38abe9f8c04ddf16d2391d81fd`.
Verdict: **NO_GAP_FOUND in the stated stopping, entropy-transfer, and
conditional cross-term payment.** The full observation current and the
unrestricted target are not certified.

The complete target, its DBC31 input
`c0d1bd246570511502885160fdc1ba1c81bde8e1`, and DBC's independent audit
`48076fef6b1af61a1f5e0c1b47930e051668c79c` were read. DBC's exact common
positive field and original receiving convention are retained. Its
upstream classical folded construction is imported at the audited scope.

## 1. The stop uses the original filtration and pays its actual receiver

From `D=(H/m0)exp(-C)` and the continuous predictable measure `dA`,
predictable Bayes gives

    E_Q C_H = E_P integral D_- dA/H_- 
            = (1/m0) E_P integral exp(-C) dA
            <= (1-m0)/m0.

The last step uses `E A_H=E H_H-m0<=1-m0`. No conditioning on a future
low-cost event is used. The first passage of continuous `C` through `L`
is a stopping time and has the exact value `C=L` on its finite crossing.
Bounded optional sampling of `D` therefore gives

    E_P[H_zeta 1_{zeta<=H}]
       =m0 exp(L) Q(zeta<=H)
       <=exp(L)(1-m0)/L.

This controls weighted removed population, as claimed, and does not
control the unweighted original stopping probability. Brier risk is
coordinatewise increasing with first derivatives in `[0,1]`; hence its
finite removal secant is at most the total removed output mass.
Normalization of each observation kernel makes that mass exactly the
weighted native receiving mass. The argument also applies when the
stopping measure has no atoms. A simultaneous true exit must be counted
once, as specified in the target.

## 2. Entropy is transferred with its full finite-variation factor

Before the real stop, `H_-=m0 exp(C)D_-` and `exp(C)<=exp(L)`.
Consequently

    E_P integral_live H_- q Psi(H'/H) nu dt
       <=m0 exp(L) E_Q integral q Psi(H'/H) nu dt
       <=m0 exp(L)(-log m0).

This is precisely the forward orientation needed for the cross term.
The initial tilt, changed Doob characteristics, and clock factor have
not been suppressed. The retained original bit partitions the original
population, so summing its two color measures uses the same total bound.

## 3. The dual inequality leaves only sender-weighted energy

For `r>0`, the convex dual of `Psi(r)=r log r-r+1` is
`exp(x)-1-x` when paired with `r-1`. Apply it with each sign of `u`.
For `|u|<=1` and `eta>=1`,

    |(r-1)u| <=eta Psi(r)
                 +eta[exp(|u|/eta)-1-|u|/eta]
              <=eta Psi(r)+e |u|^2/(2 eta).

Multiplication by the original sender weight `hq`, followed by the
positive physical compensator, proves CST9. Finite-annulus exhaustion
is legitimate whenever the displayed sender energy is finite. The
bound does not require source-receiver symmetry or a pointwise upper
bound on the ratio `r`.

## 4. The posterior production and absorption constants are correct

The translated Brier backprojection has

    Delta a_i(z)=integral G(y-Xi_r z)
                     [beta_i(y+D_r w)-beta_i(y)] dy.

Jensen, `|beta_i(u')-beta_i(u)|<=2|u'-u|`, and `q<=Lambda'` yield
`D_a<=4 Lambda' D_post`. This uses the original live weighted
population in `P`, including its genuine clock removal. For a constant
translation-invariant output jump row, the exact concave Bregman
remainder is `-P'(u'-u)^2`; output translation and evenness of the mark
measure convert its integrated receiving weight to `P`. Thus the
positive production really is `a D_post` in the normalization used.

The cross debit is at most

    eta K_(P,L)+(2 e Lambda'/eta) D_post.

Choosing `eta>=max(1,4e Lambda'/a)` consumes at most half of that stated
positive production. This verifies the numerical absorption in CST31.
It does not show that a proposed observation current has no additional
dilation or age terms.

All payments here are unweighted in physical time. A singular age
weight can multiply both entropy and stop costs, so the explicit
`O(theta r_f^(-gamma))` limitation is material. The audit endorses that
limitation and no stronger conclusion.
