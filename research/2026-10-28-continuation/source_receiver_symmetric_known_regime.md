# Source-receiver symmetry is an established proper class

Date: 2026-10-28. Author: /root.
Status: primary-source applicability check, not a new regularity theorem.
This note prevents misidentifying velocity-independent curved phases
as an unresolved or novel special case.

Primary source read directly: C. Imbert and L. Silvestre, *The weak
Harnack inequality for the Boltzmann equation without cut-off*,
arXiv:1608.07571v3 (21 February 2019), printed pages3--4, assumptions
(1.3)--(1.7) and Theorem1.5; published JEMS22 (2020),507--592.
https://arxiv.org/pdf/1608.07571

Their linear-equation theorem gives the displayed interior Holder
bound for bounded solutions with bounded source under coercivity,
two-sided integral upper bounds and cancellation assumptions. It
includes every stable-comparable SOURCE-RECEIVER symmetric kernel.
It does not identify increment evenness with that symmetry.

Here is the exact verification for our target with that extra premise.
For each fixed(t,x), assume K(v,v')=K(v',v) whenever both base velocities
are in B1. Extend to all source velocities by retaining the original
rows for v in B1, using their transpose when only v' is in B1, and
using lambda|v-v'|^(-d-2s) when both are outside B1. This extension is
symmetric and has the same pointwise stable bounds. It does not alter
the equation at any original equation base. No exterior equation or
exterior regularity of f is imposed.

The energy identity is

    -integral f Lf = (1/2) integral integral
                         (f(v')-f(v))^2 K(v,v')dv'dv.

Thus (1.3) holds with a structural lower constant. Radial integration
of the pointwise upper bound gives both inequalities in (1.5), and
the antisymmetric expressions in (1.6),(1.7) vanish identically. For
s<1/2 the half-ball quadratic moment in (1.4) is bounded below by a
positive structural constant times r^(2-2s). These checks hold on
the paper's larger kernel-base ball after the extension. Local
classical regularity and the bounded exterior tail justify the weak
identities on smaller Galilean cylinders whose closures lie inside
the classical region. On each such cylinder the compact derivative
bounds give the energy membership in Definition5.7; Lemma5.6 treats
bounded exterior values. Apply Theorem1.5 there and use the fixed-scale
later-time patch covering of LAR5. This pays the complete target
interior, including points approaching its top time, without assuming
a uniform energy bound up to the original equation boundary.

In particular ANY kernel kappa(t,x,w) independent of the source
velocity and even in w belongs to this established class, regardless
of its measurable dependence on(t,x). Therefore in d=1 the quadratic
phase class kappa(x+a t+q t^2/2,w) already has the exact estimate for
EVERY0<s<1 by this theorem. No bound on q is needed for that subclass.
The new QPH proof has substantive additional velocity dependence only
when transverse velocity coordinates are present. Its sigma<1 gap
must not be described as an open d=1 velocity-independent case.

The unrestricted target allows rough source-velocity dependence without
source-receiver symmetry; none of the extra cancellations above then
follows merely from increment evenness. This source check does not
resolve that target.
