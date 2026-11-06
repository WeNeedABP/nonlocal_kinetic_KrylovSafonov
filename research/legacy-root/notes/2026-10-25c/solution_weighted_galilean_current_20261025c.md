# Actual solution energy pays the receiving-label current defect

Date: 2026-10-25. Author: /root/solution_overlap.
Status: auxiliary derivation, author checked; independent review requested.
Dependency: the exact SGC integrated-sign current, frozen source
7540ebce62b34e188d41aa0c0a4dadaff125c4c8 at derivation.

This is a source-specific extension of SGC. It uses the original solution
energy along its actual kinetic trajectory. It does not introduce the
shared-position auxiliary-U dynamics whose energy was missing in SPV.

Generator convention: every identity below is for the ORIGINAL K process
with its Cox survival factor, including a legitimate pre-reset cap stop.
It represents only the pre-first-reset component of the controlled law.
On that component its weighted energy is bounded by the full CLR energy.
No identity Gf=-h_solution is asserted for a tilted K+j generator with an
active added mechanism. Applying the formulas directly to such a generator
would require retaining its additional L_j product and drift terms.

## SWG1. The integrated observable has a uniform energy bound

Use SGC's backward physical clock S, bounded source, H, cutoff L, survival
factor xi, and stop tau<=T. Let F(s,y,u) be a smooth bounded test with
bounded first derivatives, and put

    A_F(s,x,v)=integral H(u)F(s,x-us,u)sign(v-u)du.

Then |A_F|<=||F||_infinity and

    |A_F(v+w)-A_F(v)|
            <=2||F||_infinity min(1,||H||_infinity |w|).

Consequently, uniformly in the source state,

    Gamma_K(A_F)<=C_sigma Lambda ||H||_infinity^sigma
                                             ||F||_infinity^2. (SWG1.1)

No derivative of F appears on the right. This follows from integrating
the stable upper bound below and above |w|=1/||H||_infinity.

For an actual bounded classical solution 0<=f<=1 with |h_solution|<=eta,
write its outgoing energy budget as

    E=E integral_0^tau xi_r Gamma_K(f)(S_r,X_r,V_r)dr.

The product-rule cross term is therefore bounded by

    E integral_0^tau xi_r |Gamma_K(f,A_F)|dr
                         <=C sqrt(T E)||F||_infinity. (SWG1.2)

This is the original outgoing Gamma. No regularity or density estimate
for a receiving velocity law is assumed.

## SWG2. Receiving replacement is also paid by outgoing Gamma

All interior current measures of SGC are integrals over the receiving u
with weights drawn from

    H(u)sign(v-u),    H(u)|v-u|,
    H(u)B_v(u-v),     S H(u)B_v(u-v),

where absolute values are used for the signed first weight. On |v|<R,
|u|<=r_*, each absolute weight is bounded by C K(s,x,v,u).
For the B weight, the useful elementary estimate is

    B_v(z)/K(s,x,v,v+z)<=C_sigma (Lambda/lambda)L^2,
                          0<|z|<L.                 (SWG2.1)

Indeed its upper bound is
2(Lambda/lambda)|z|^(1+sigma) integral_(|z|)^L
(w-|z|)w^(-1-sigma)dw; scaling by |z| or L bounds it by the displayed
constant. Outside |z|<L the numerator is zero. The H and |v-u| weights
use |v-u|<=D and the original stable lower bound.

The same domination holds for the H'-source and the retained large-jump
source in SGC, with constants depending on ||H'||_infinity and the fixed
source geometry. All these source weights have uniformly bounded total
mass at each pre-stop state.

Let J_f^out denote the three-coordinate SGC current in (s,y,u), with each
integrand multiplied by f(s,x,v). Let J_f^in replace that multiplier by
f(s,x,u). Cauchy--Schwarz, SWG2.1 and the bounded total current masses give

    ||J_f^in-J_f^out||_TV<=C sqrt(T E).              (SWG2.2)

Here the unweighted three-coordinate current is

    J=(C,M+Q_S,-Q),

where C has integrand H(u)sign(v-u), M has H(u)|v-u|, and Q has
H(u)B_v(u-v), all placed at (S_r,X_r-uS_r,u) with factor xi_r dr.
The current components are finite signed measures; SWG2.2 is a bound on
the sum of their total variations. This statement does not average away
the physical clock before comparing incoming and outgoing labels.

## SWG3. A weak current identity with actual boundary data

For the original backward generator G=-partial_s-v partial_x+L_K,
one has Gf=-h_solution. The exact product rule is

    G(f A_F)=f G A_F-A_F h_solution+Gamma_K(f,A_F).

In SGC's calculation, retaining the explicit s dependence of F adds
-H(u)sign(v-u)partial_s F to the transport term. Thus G A_F is minus
the pairing of the local three-current with grad_(s,y,u) F, plus SGC's
H'-source and retained large-jump source.

Define R_f^out(F) to consist of the initial minus stopped-terminal records
of xi f A_F, together with the time integral of those two interior sources
multiplied by the actual outgoing f, and the survival term -h_reset f A_F.
These are exactly specified finite boundary/source measures; the endpoint
uses the actual stopping record, including an exit overshoot. Stopped
Dynkin and SWG1.2 give

    |<J_f^out,grad F>-R_f^out(F)|
              <=[eta T+C sqrt(T E)]||F||_infinity.   (SWG3.1)

Combining with SWG2.2 yields the receiving-label version

    |<J_f^in,grad F>-R_f^out(F)|
       <=C sqrt(T E)||grad F||_infinity
          +[eta T+C sqrt(T E)]||F||_infinity.        (SWG3.2)

This is a controlled weak defect, not a total-variation bound on the
divergence of the receiving current. The gradient norm in SWG3.2 must not
be dropped. No endpoint receiving-label replacement is made: its energy
was not supplied by the integrated Gamma budget.

For a near-extremal actual law, the existing CLR/ESO bounds supply E and
the outgoing boundary gaps. Hence the right side is genuinely available
for that same law. The original residual jumps remain in both the actual
energy and every product-rule term.

## SWG4. What this does and does not close

The incoming factor is the physical Galilean solution
g(s,y,u)=f(s,y+us,u). The identity therefore gives a lawful weak relation
for the desired solution label in the enlarged clock-phase variables,
without estimating |Lf| on a deterministic ray and without assuming a
sector bound for the measurable kernel.

It does not itself remove s. The positive phase current of SGC is obtained
only after integrating over that coordinate, while g may still depend on
its conditional clock. Nor does SWG3.2 provide an observability/Poincare
inequality for these measure-valued currents. Such an estimate, preserving
their common microscopic provenance, is the next remaining obligation.
