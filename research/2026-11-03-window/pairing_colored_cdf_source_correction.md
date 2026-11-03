# Source term in the colored cumulative BV potential

Date: 3 November 2026. Author: /root/intrinsic_pairing.
Status: scope correction to the frozen ICC note, identified by
/root/communication during independent audit.

This companion applies to
`pairing_immutable_color_common_chart_criterion.md`,
blob `8cd844bd971787d86a170347d1244c75a13bbc07`.
Its pair algebra, normality criterion, canonical colored lift and
coherent BCM transfer are unchanged.

ICC6(1)'s statement identifying the derivative of \(F_i\circ G\)
with the rotated pushed color base flux is exact as written for
the ORDINARY conservative color law. For a nonconservative color
population, including BCM, its true cumulative balance is
\[
               F_{i,t}=G_i-j_i,\qquad F_{i,x}=\rho_i.
\]
At a common smooth observation, write
\(\widehat H_i=DS\,(\rho_i,j_i)/J\) for the pushed base flux and
\(\tau\) for the physical-time component of the inverse chart.
The exact identity is
\[
 \nabla(F_i\circ G)
      =(-\widehat H_{i,2},\,\widehat H_{i,1})
                         +(G_i\circ G)\nabla\tau .
 \tag{ICS1}
\]
Indeed the first part is the Piola/rotation identity
\((-j_i,\rho_i)DG=\operatorname{Rot}(DS(\rho_i,j_i))/J\);
the additional physical gradient is \((G_i,0)DG\).
Equivalently one can rotate the push of the source-corrected
base flux \((\rho_i,j_i-G_i)\).

In ICC's REGULAR-clock setting the cumulative \(G_i\) is uniformly
bounded and \(\nabla\tau\) is uniformly bounded by MC. Thus the
extra term has uniformly finite mass on every chart compact.
The same local BV conclusion for \(F_i\circ G\) follows by passing
the common observations. It remains a BV conclusion, not a
Lipschitz estimate or a nonlinear product rule.

For an atomless but possibly singular clock, such as RFC's
randomized-death extension, the corresponding source-clock
product must instead be retained through the common observation
and the MC determinant. This companion does not call \(G_i\) an
ordinary bounded function in that singular-time setting, and
does not assert a new colored-potential chain rule there.
