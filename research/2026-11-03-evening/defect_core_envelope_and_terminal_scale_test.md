# Exact scale tests for the remaining core and buffered-readout gates

Date: 2026-11-04. Author: `/root/defect`.
Status: proved algebraic/quantitative interface tests; no target closure.
Abbreviation: CET.

These tests retain the actual-law distinctions in FCS and OAI. They
identify what the displayed estimates do and do not pay; they do not
turn a failed upper-bound argument into a lower bound on an actual
profile error.

## CET1. The current HOC bound does not beat the outgoing component

Let the actual terminal observation width be ell and the remaining
reference age be h. HOC's two-sided heavy-tail comparison has cost
bounded by

\[
              \exp\{C h^{1+\sigma}/\ell^\sigma\}.
                                                        \tag{CET1}
\]

At a natural width `ell^sigma` comparable with `h^(1+sigma)`, the
currently paid original spatial-copy trace consequently gives a
buffered wrong-tag upper bound of the form

\[
 \eta_h\le C\,
 \omega(c\log(1/h))^{\sigma/(d+\sigma)},             \tag{CET2}
\]

where omega is the inherited logarithmic spatial-copy modulus. This
bound is uniform in the genuinely constructed permitted reference
futures, but alpha tending to zero at a FIXED h and ell leaves the
fixed-width bound on its right, rather than proving zero error.

For SOC's finite proposal rate `M_r` of order `r^(-sigma)`, OAI's
outgoing observation component has order

\[
                   r^\sigma(h+r^\sigma)^\sigma.      \tag{CET3}
\]

In the fixed-age regime `r^sigma<=h`,

\[
             r^\sigma(h+r^\sigma)^\sigma
                    \le2^\sigma h^{1+\sigma}.         \tag{CET4}
\]

The displayed logarithmic bound in CET2 is not
`o(h^(1+sigma))` as h tends to zero. Thus it cannot, by itself, prove
fidelity smaller than the component in CET3 in this regime, even if
one temporarily assigns zero cost to the unresolved action and the
completion error. Fixing h first does not remove the issue: alpha
alone does not make the paid fixed-width bound tend to zero.

This is a limitation of the AVAILABLE upper estimates. The actual
wrong-tag risk may be much smaller. No lower bound on it or on SOC's
exact ambiguity-weighted action is proved here. Larger observation
widths reduce the comparison cost but worsen the available spatial
resolution; smaller widths increase CET1. Nothing in this test rules
out a new sharper actual trace or a signed cancellation argument.

## CET2. Opposite signs ask for opposite one-sided envelopes

For a bounded velocity profile U(v), define the quadratic envelopes

\[
 \begin{split}
 U^{+,\varepsilon}(v)
   &=\sup_y\{U(v+y)-|y|^2/(2\varepsilon)\},\\
 U^{-,\varepsilon}(v)
   &=\inf_y\{U(v+y)+|y|^2/(2\varepsilon)\}.
 \end{split}                                           \tag{CET5}
\]

Time and position can be retained as parameters in this algebraic
statement. Expanding the quadratic shows that
`U^(+,epsilon)+|v|^2/(2epsilon)` is convex and
`U^(-,epsilon)-|v|^2/(2epsilon)` is concave. Therefore

\[
 \delta_w^2U^{+,\varepsilon}\ge-|w|^2/\varepsilon,
 \qquad
 \delta_w^2U^{-,\varepsilon}\le |w|^2/\varepsilon.
                                                        \tag{CET6}
\]

FCS's positive constant-core defect is controlled by
`integral_(|w|<=r)(e_I delta_w^2 U)_- nu(dw)`.
For the low tag I=0, the SUP envelope supplies the useful lower
curvature bound. For the high tag I=1, the INF envelope supplies
the useful upper curvature bound. In each separate case CET6 gives
the finite core bound

\[
                C\varepsilon^{-1}r^{2-\sigma}.       \tag{CET7}
\]

These are two DIFFERENT deterministic functions. JMT transfers the
absolute drift of one common profile using its UNCOLORED occupation
budget. A drift estimate for the sup envelope only on the low-tag
branch, and for the inf envelope only on the high-tag branch, does
not meet that premise. Averaging the two tagwise rows introduces
the unestimated response of each envelope on the other tag's
occupation.

The ordering `U^(+,epsilon)>=U^(-,epsilon)` is useful but does not
by itself pay this missing source. Indeed, if one could independently
construct ONE common law under which the sup envelope stays near 0
on tag zero and the inf envelope stays near 1 on tag one, the ordered
tests would still conflict on any common endpoint component:

\[
       U^{+,\varepsilon}+(1-U^{-,\varepsilon})
                       =1+(U^{+,\varepsilon}-U^{-,\varepsilon})
                       \ge1.                          \tag{CET8}
\]

What is absent is the common-law drift construction with those two
simultaneous fidelities. Thus the problem is the unproved source
interface, not a claim that two ordered profiles can never imply
communication.

## CET3. The sharp alpha modulus gives an exponential envelope cost

Suppose the same-time velocity alpha seminorm of U is at most one.
Then either one-sided envelope differs from U by at most

\[
 \begin{split}
 A_\alpha(\varepsilon)
   &=\sup_{a\ge0}\{a^\alpha-a^2/(2\varepsilon)\}\\
   &=(1-\alpha/2)(\alpha\varepsilon)^{\alpha/(2-\alpha)}.
 \end{split}                                           \tag{CET9}
\]

The optimizer is `a=(alpha epsilon)^(1/(2-alpha))`; this verifies
both the value and the alpha dependence explicitly. For every fixed
epsilon>0, the displayed upper allowance tends to 1 as alpha tends
to zero. To make this allowance smaller than any fixed number
`a_* in (0,1)`, one must choose epsilon on an exponential small-alpha
scale, in particular

\[
                 \varepsilon\le C_\alpha e^{-c_*/\alpha},
 \qquad \log C_\alpha=O(\log(1/\alpha)).              \tag{CET10}
\]

Combining only the displayed estimates creates a severe competition.
Suppose a communication gate has lower order r^p with p>0 and its
unavoidable initial error is of order alpha. A useful contradiction
would require at least `alpha=o(r^p)`. Then r is bounded below on a
polynomial alpha scale. At such r, the core UPPER allowance
`r^(2-sigma)/epsilon` obtained from CET7 and CET10 grows exponentially
relative to that polynomial scale. It is therefore not shown small
enough for the gate by these estimates.

Again, CET9 and CET7 are upper estimates. This calculation does not
assert that the actual envelope error or actual new-law core response
attains those allowances. It proves that this particular uniform
modulus/semiconvexity argument has not paid the required scale. A
genuine occupation-sensitive envelope estimate could be stronger.

## CET4. The transport and coefficient interface also remains real

A velocity envelope taken at fixed x does not freely preserve the
kinetic source. At a differentiable active shift y, its transport
derivative uses

\[
 \partial_tU(t,x,v+y)+v\cdot D_xU(t,x,v+y)
       =TU(t,x,v+y)-y\cdot D_xU(t,x,v+y).             \tag{CET11}
\]

There is no bound for the final transport error from the small-alpha
same-time modulus alone. A Galilean shift
`U(t,x+(t-t_0)y,v+y)` removes this particular commutator, since its
transport differentiates with velocity v+y. It still shifts the
coefficient's source, and the sup/inf envelopes preserve distinct
one-sided elliptic inequalities rather than automatically one common
small absolute classical drift on the finite-core law.

A common two-sided smooth regularization can bound both signs of
velocity curvature, but it retains a scale-dependent derivative cost
and must justify its actual kinetic source. None of these operations
licenses inserting a TSC-law source or energy estimate into the
different finite-core law Q^r.

## Exact next obligation and provenance

FCS `defect_finite_core_sign_control_source_gate.md`,
`2a9c626655b5929c81a4107d760de85779d94f20`, reduces the source route
to the positive core work on its OWN actual law, with the full
classical/generator interface retained. OAI
`defect_outgoing_observation_communication_interpolation.md`,
`b36fdf7ac51bc6d10f082b8a3b68926d1d68f938`, improves the outgoing
readout communication component. HOC supplies the conditional
future comparison and its logarithmic observed-risk input.

A new closing estimate must either pay that positive core work at
the required communication scale, construct one common law with
both ordered-envelope fidelities, or improve the actual buffered
readout trace beyond the displayed scale competition. The exact
unrestricted target remains unresolved.
