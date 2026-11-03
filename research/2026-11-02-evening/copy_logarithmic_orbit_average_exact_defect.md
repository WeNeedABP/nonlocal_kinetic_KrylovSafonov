# Logarithmic averaging: the exact surviving covariance and noncollapse gates

Date: 3 November 2026. Author: `/root/copy_current`.
Status: complete identity and conditional reduction; audit requested.
This follows ERF at blob `529cda9dbb6b8eef57bd51ee11650cff5436d89d`.
It does not assert that a bounded dilation orbit has a time slice with
a small derivative, or that averaging preserves its normalized pair.

## LOA1. The actual logarithmic-time equation

Use one active position and d velocity coordinates, k=1+sigma. For
an original classical kinetic function U with U(0,0,0)=0, define the
orbit toward its terminal anchor by

    G(s,y,z)=exp(gamma s)
         U(-exp(-sigma s),exp(-k s)y,exp(-s)z),    s>=0.

If `TU=L_KU+h`, direct differentiation and stable scaling give

    partial_s G=sigma(L_(k_s)-B)G+gamma G+g_s,
    g_s=sigma exp((gamma-sigma)s)
           h(-exp(-sigma s),exp(-k s)y,exp(-s)z),  (LOA1)

where B is exactly AHO's confining OU drift. The multiplier k_s is
the original multiplier at the scaled base and increment
`exp(-s)w`; it retains the full original even row bounds. There is
no assumed state-dependent transition density.

A genuine global kinetic C^gamma bound anchored at zero gives
`|G(s,y,z)|<=N rho(y+z_1,z)^gamma`, uniformly in s. Ordinary growth
only at infinity does not give this bound toward the terminal point;
the anchor-scale modulus is needed. These are distinct assumptions
in the saved Liouville formulations.

For a bounded original source H_0 and gamma<sigma, the rescaled
source obeys `|g_s|/sigma<=H_0 exp(-(sigma-gamma)s)`. Thus this
orientation contracts, rather than amplifies, the original source.

## LOA2. Exact averaging of both extremals

Fix L>0 and write

    bar G=(1/L) integral_0^L G(s,.)ds,
    b_L=[G(L,.)-G(0,.)]/(sigma L).

For the identities below assume sufficient classical regularity on
this finite logarithmic interval to justify Fubini of the full
velocity second differences. Local uniform C2 jets and the common
sub-stable receiving envelope suffice. This regularity is not
silently asserted for a viscosity blowup witness.

For each base and velocity mark put `a_s=delta_w^2G(s)` and
`bar a=delta_w^2 bar G`. Define the positive defect

    J_L=(Lambda-lambda)/2 integral
             [avg_s(a_s^+)-(bar a)^+] |w|^(-d-sigma)dw.
                                                        (LOA2)

The centered-generator normalization is the same as AHO. Both
extremal averaging defects are EXACTLY this one quantity:

    avg_s M^+G=M^+bar G+J_L,
    avg_s M^-G=M^-bar G-J_L.                    (LOA3)

Indeed `f_+(a)=lambda a+(Lambda-lambda)a^+` and
`f_-(a)=Lambda a-(Lambda-lambda)a^+`. Equivalently,

    J_L=(Lambda-lambda)/4 integral
                      [avg_s|a_s|-|bar a|] nu(dw),

or the integrand in LOA2 is `min(avg a_s^+,avg a_s^-)`. Thus J_L
measures cancellation between positive and negative velocity second
differences at different logarithmic times, at the SAME receiving
base and mark. It is not an actual-path martingale bracket.

Averaging LOA1 and using LOA3 yields the legal OU sandwich

    M^-bar G-J_L-avg|g_s|/sigma
       <=B bar G-(gamma/sigma)bar G+b_L
       <=M^+bar G+J_L+avg|g_s|/sigma.             (LOA4)

Consequently ERF's quantitative compact estimate gives

    osc_{C_R} bar G
       <=C_R[gamma N+N/L
                  +||rho^(-gamma)J_L||_infinity
                  +||rho^(-gamma)avg|g_s|/sigma||_infinity]. (LOA5)

For the bounded original source above, the last term is at most
`H_0/[L(sigma-gamma)]`. The signed endpoint term is genuinely paid
by boundedness. J_L and compact noncollapse are separate inputs.

## LOA3. The finer actual-row covariance

J_L is a sufficient extremal upper bound, not a necessary price
for every family. At each base and mark define `bar k=avg_s k_s`.
It is itself an allowed even multiplier. The actual linear identity is

    avg_s L_(k_s)G=L_(bar k)bar G+C_L,
    C_L=(1/2) integral avg_s[(k_s-bar k)(a_s-bar a)]nu(dw). (LOA6)

This signed covariance, together with b_L and the actual averaged
source, is the exact residual if one keeps that admissible averaged
row. If k_s is independent of s, C_L vanishes even when J_L is
positive. One may use a genuinely paid estimate of C_L instead of
J_L. Neither term is discarded by naming the average an effective
coefficient.

The failure of an unconditional averaging rule is concrete. For
strict contrast take a smooth nonconstant Schwartz function phi(v).
Let u_1 and u_2 evolve forward under the constant rows Lambda L_0
and lambda L_0 from phi and -phi. Their mean is zero initially,
but its initial time derivative is
`(Lambda-lambda)L_0 phi/2`, nonzero at a suitable base. At small
positive times its velocity second differences and extremals are
O(t), while this time derivative remains of order one. Hence the
mean does not satisfy any allowed zero-source sandwich there.
Each input is a genuine smooth allowed forward solution. This is
an averaging calibration, not an ancient target counterexample.

## LOA4. A bounded orbit does not supply a small derivative slice

The bound on G controls only the signed average
`[G(L)-G(0)]/L`. It gives no bound on
`avg ||partial_sG||` or on `inf_s ||partial_sG||` in a phase norm.
For example, choose two fixed smooth compactly supported profiles
a,b with disjoint supports and supremum one, and set

    G(s,.)=a cos s+b sin s.

This orbit is uniformly bounded and smooth, while
`||partial_sG(s)||_infinity=max(|sin s|,|cos s|)>=1/sqrt(2)`
at EVERY s. Its long averages converge to zero. This is a functional
diagnostic only; it is not asserted to satisfy LOA1 for an allowed row.
It shows why boundedness alone provides neither a low-derivative
slice nor preservation of a nonconstant pair under averaging.

There is also an actual order-of-limits constraint. For a FIXED
classical prelimit U, differentiable at its zero terminal anchor,
Taylor's estimate on each fixed compact gives

    |G(s,y,z)|<=C_(U,compact)
          exp(-(min(1,sigma)-gamma)s)

when gamma<min(1,sigma). Thus its compact averages necessarily
collapse as L tends to infinity. The constants may diverge along
the sharp family. One cannot send L to infinity for each fixed
classical approximant and then claim its normalized pair survives.

## LOA5. Exact remaining research action

The averaging route would become effective if one could choose
actual logarithmic intervals, with all source and receiving tails
retained, on which the averaged profile keeps a fixed compact
oscillation and either the full weighted J_L or the finer actual
covariance C_L tends to zero. LOA5 would then contradict gamma->0.
The same conclusion would follow from a genuine small-derivative
slice via ERF, but no such slice follows from a signed endpoint
budget.

The original sharp martingale and receiver traces control their own
actual physical occupations and event clocks. They have not been
shown to control LOA2 uniformly at every receiving base or to pay
LOA6 after logarithmic rescaling. This is the precise missing
comparison. The note supplies the exact reduction and two independent
noncollapse/defect obligations; it does not turn them into a proved
oscillation budget or close the unrestricted target.
