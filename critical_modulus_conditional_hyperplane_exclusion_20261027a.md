# Conditional hyperplanes with a little-critical spatial modulus

Date: 2026-10-27. Author: `/root`.
Status: complete proper-class auxiliary candidate; independent reconstruction
requested. This refines RHE's strict Holder threshold. It supplies no regularity
for the arbitrary measurable conditional hyperplanes in the original target.

Inputs: the complete last-window proof of
`regular_conditional_hyperplane_exclusion_20261027a.md` (RHE), with TVB's
terminal-slab estimate and predictable-characteristic conventions as there;
and PWI's stated determinant-tail criterion. Write p=1+sigma and let
a in(0,1/2] be TVB's structural terminal-slab exponent. No time continuity
of the normal or center is assumed.

## CHE1. A general modulus and a sharp qualitative limit

Use RHE1's actual conservative kinetic law, fixed observation interval
tau<=t<=T<=1 and compact radius B. Let n(t,x) be a deterministic Borel unit
normal and c(t,x) a deterministic Borel center. Suppose, uniformly in t
and x,y in B_(B+1),

    |n(t,x)-n(t,y)|+|c(t,x)-c(t,y)| <= omega(|x-y|),
    omega(r)/r^(1/p) -> 0 as r decreases to zero.                (CHE1.1)

The function omega may be enlarged to be nondecreasing. It need not be
a power. For every fixed t in the observation interval,

    P(|X_t|<=B, |V_t|<=B, n(t,X_t).V_t=c(t,X_t))=0.              (CHE1.2)

The same holds after integrating physical time and after any stopping.
A fixed finite receiving-reset rate is allowed, with constants depending
on that fixed rate.

Here is a direct proof retaining the order of limits. At s=t-delta, freeze
the normal and center at the past-measurable point x_c=X_s+delta V_s.
As in RHE2, conditionally on the past,

    P(|X_t-x_c| > L delta^(p/sigma)) <= C L^(-sigma),
    P(|e.V_t-b|<w) <= C min(1,w^(sigma a)delta^(-a)),             (CHE1.3)

for L>=1, delta<=tau, a past-measurable unit e and real b. On the target
compact and on the first event's complement, provided L delta^(p/sigma)
is at most one, the normal/center freezing error is at most

    (B+1) omega(L delta^(p/sigma)).

Thus the probability of the radius-r hyperplane tube is at most

    C [(r+(B+1)omega(L delta^(p/sigma)))/delta^(1/sigma)]^(sigma a)
                        + C L^(-sigma) + q delta,               (CHE1.4)

with q=0 if no receiving resets were added. The default frozen values
outside B_(B+1) cause no issue on the retained event, exactly as in RHE2.
The q delta term follows from the same bounded no-reset likelihood on this
last window; the original stable component is not removed.

First let r decrease to zero in (CHE1.4). Next let delta decrease to zero
with L FIXED. Since

    omega(L delta^(p/sigma))/delta^(1/sigma)
      = L^(1/p) omega(L delta^(p/sigma))
                       /(L delta^(p/sigma))^(1/p),

the first term tends to zero by (CHE1.1), as does q delta. Finally let L
increase to infinity. This proves (CHE1.2). This order avoids assigning
an unproved quantitative rate to the little-critical modulus.

Consequently PSH's singular projected occupation cannot be carried by
a countable local cover of such little-critical normal/center fields.
The compact radius and positive initial time may be exhausted countably.
No Lusin argument is asserted to produce that cover from measurability.

## CHE2. Logarithmic improvement at the critical exponent

Suppose more quantitatively that for 0<r<=1,

    omega(r) <= H r^(1/p) [log(e/r)]^(-gamma), gamma>0.           (CHE2.1)

Put

    zeta_log = sigma a p gamma/(p+a)>0.                         (CHE2.2)

Then the compact hyperplane tube obeys, uniformly for tau<=t<=T,

    P(|X_t|<=B, |V_t|<=B,
                 |n(t,X_t).V_t-c(t,X_t)|<r)
                         <= C [log(e/r)]^(-zeta_log).           (CHE2.3)

To verify the powers, take delta=r^(sigma/2) and

    L=[log(e/r)]^b,       b=a p gamma/(p+a).

For sufficiently small r, delta<=tau and L delta^(p/sigma)<=1. Moreover
log(e/(L delta^(p/sigma))) is bounded below by a positive structural
multiple of log(e/r). The normalized slab width in (CHE1.4) is therefore
at most

    r^(1/2)+C [log(e/r)]^(b/p-gamma).

Raising to sigma a gives a logarithmic exponent
sigma a(gamma-b/p), while the excursion term has exponent b sigma.
Both equal zeta_log. The remaining powers of r, including the fixed-rate
reset term q r^(sigma/2), decay faster than this logarithm. Larger r are
paid by enlarging C. All constants are structural apart from the explicitly
stated B,tau,H,gamma and fixed q.

## CHE3. A logarithmic covariance-tail and occupation modulus

In RHE4's stopped |V|<=B geometry, let C_v(t,x) be the conditional velocity
covariance and E_kappa={det C_v<kappa}. Assume deterministic unit fields
n_kappa and centers c_kappa satisfy the SAME modulus (CHE2.1), uniformly
in kappa and the law, and on E_kappa satisfy

    c_kappa=E[n_kappa.V | t,x],
    E[|n_kappa.V-c_kappa|^2 | t,x] <= kappa^(1/d).                (CHE3.1)

All quantitative estimates in this section concern a fixed observation
region [tau,T] x B_B, with tau>0. The divergence bound in PWI is that of
the COMPLETE stopped occupation; its resulting density estimate is then
restricted to this region. No extra spatial cutoff trace is presumed.
Exhaustion toward time zero gives a qualitative conclusion after paying
the initial strip's mass; it does not preserve this fixed logarithmic rate.

These remain additional hypotheses about conditional directions. Conditional
Chebyshev and (CHE2.3), integrated in physical time, imply

    mu(E_kappa) <= C [log(e/r)]^(-zeta_log)
                              + T kappa^(1/d) r^(-2).

Choose r=kappa^(1/(4d)). Since T<=1, the second term is at most
kappa^(1/(2d)), and hence

    mu{det C_v<kappa} <= C [log(e/kappa)]^(-zeta_log).            (CHE3.2)

PWI4a and PWI5 now apply on the fixed stopped geometry. For a projected
spacetime set E with small volume s, choose kappa=s^(1/2) in PWI5's split.
Its nondegenerate term is C s^(1/(2(d+1))), while (CHE3.2) pays the other
part. In particular,

    mu(E) <= C [log(e/s)]^(-zeta_log),       0<s<1/2.            (CHE3.3)

Thus a uniform logarithmic improvement of the critical spatial modulus
already suffices for projected uniform integrability in this proper class;
a strict supercritical Holder power is unnecessary. The qualitative
little-critical version supplies a qualitative modulus through (CHE1.4)
when its modulus is uniform over the family.

The pure critical power omega(r)=H r^(1/p) does not make the normalized
freezing error vanish in this proof. Neither its exclusion nor its failure
is claimed. Most importantly, the original ellipticity hypotheses give no
such modulus or uniform conditional-eigenvector selection. The unrestricted
Holder target and arbitrary measurable moving partition remain unresolved.
