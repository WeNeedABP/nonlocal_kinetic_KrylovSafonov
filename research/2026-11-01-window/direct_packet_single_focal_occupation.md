# A single focal packet family has full spatial occupation regularity in d=1

Date: 2026-11-01. Author: `/root/direct_route`.
Status: complete candidate; independent audit requested. The packet
frequencies may be unbounded and dense. Their common fixed focal time
is essential. No conclusion for an arbitrary moving or multiple-focus
packet field is asserted.

Reconciliation: the inherited `focal_kernel_exact_holder.md`, blob
`b76783d4bd6fa256cbd3e6757b4735d948f180ff`, already proves the exact
Holder target for arbitrary Borel single-focal coefficients in every
dimension, without a Fourier variation hypothesis. Its projective
argument chooses a time interval away from the focus. That source
and `normal_focal_kernel_exact_holder.md` were read in full during
this derivation. The present result is not a new Holder regime. Its
additional conclusion is the explicit all-word frequency bound
approaching the focus and a quantitative occupation Sobolev bound
on an interval that includes the possible singular focal time.

## SFO1. Coefficient class and conclusion

Use the dense Fourier packet setting of PPM and FOP: d>=1,
0<sigma<2, a0>epsilon>0, q=epsilon/a0<1, and

    k(s,x,v,w)=a0+integral exp(i(n.x+m.v))
                                      Gamma_(s,w)(dn dm),
    ||Gamma_(s,w)||_TV<=epsilon.

The usual Hermitian frequency symmetry, increment evenness, and
measurability assumptions are retained. Fix one deterministic real
time tau. Assume the support condition

    m+(s-tau)n=0                                     (SFO1)

for almost every physical time and mark. Equivalently the perturbation
is a function of (s,x-(s-tau)v,w), with the stated Fourier variation
bound in its spatial variable. No bound on |n|, no finite spectrum,
and no relation between n and the physical mark w is required.

Let f(t,xi,eta) be the phase characteristic of an actual law from
any initial probability. For 0<a<=t<=T, uniformly for tau in a fixed
bounded interval, there are structural constants c,C>0 such that

    |f(t,xi,0)|<=min(1,C exp[-c |(t-tau)xi|^rho]),
    rho=sigma/(1+sigma).                            (SFO2)

In d=1, let beta>0 be an inherited PTC spatial projection exponent,
reduced if necessary to beta<1. Then for R>=2,

    integral_a^T integral_(R<=|xi|<=2R) |f(t,xi,0)|^2 dxi dt
          <=C R^(-beta)(1+log R)^(1/rho).             (SFO3)

Consequently the spatial occupation densities satisfy

    f_X in L2([a,T];H^b(R)),       0<=b<beta/2,        (SFO4)

with uniform bounds within this class. Here f_X denotes the spatial
density, whereas f(t,xi,eta) denotes the characteristic. In particular
the spatial marginal is absolutely continuous for almost every time.
One exceptional focal terminal time t=tau can still have a singular
marginal. SFO4 is consistent with the repository's fixed-terminal
focal counterdiagnostics.

## SFO2. Positive majorant and conserved oblique frequency

PPM replaces Gamma by its variation mu and the coefficient by

    k_*(s,z,w)=a0-integral cos(n.x+m.v)mu_(s,w)(dn dm).

This is one actual admissible law, started at the phase origin,
whose characteristic f_* is nonnegative and majorizes |f|. The
support condition SFO1 is retained. Its killed frequency process
has baseline event rate

    lambda(eta)=a0 c_(d,sigma)|eta|^sigma,

accepted Fourier jump rate J<=q lambda, and death rate at least
(1-q)lambda. Along backward free flights, physical time s decreases,
xi is constant, and eta increases with backward slope xi. Therefore

    zeta=eta+(s-tau)xi

is constant. At an accepted Fourier write it changes by
m+(s-tau)n, which vanishes by SFO1. Starting from terminal
(t,xi,0), its value is exactly

    zeta=(t-tau)xi.                                  (SFO5)

The free payoff at physical time zero is one because the positive
majorant starts at the phase origin. Thus f_* is the probability
that this frequency process survives until physical time zero.

## SFO3. Every finite history pays a coercive hazard

Put L=T+|tau|, which is positive and bounds both the physical horizon
and |s-tau|. On any free flight of length h, with spatial frequency
xi_j and M=|zeta|>0, project onto e=zeta/M. If

    |e.xi_j|<=M/(2L),

then |e.eta(s)|=|M-(s-tau)e.xi_j|>=M/2 throughout the flight. Since
h<=L, its integrated sigma-power is at least
2^(-sigma)(M/L)^sigma h^(1+sigma).

Otherwise its scalar affine slope has magnitude at least M/(2L).
The elementary affine coercivity bound

    integral_0^h |b+r A|^sigma dr
           >=[2^sigma(1+sigma)]^(-1)|A|^sigma h^(1+sigma)

gives the same conclusion with another structural constant. Hence
for every flight, regardless of its frequency writes,

    integral_flight |eta(s)|^sigma ds
                         >=c_sigma(M/L)^sigma h^(1+sigma). (SFO6)

If at most r accepted writes occur on the horizon t, there are at
most r+1 free intervals with total length t. Convexity yields

    integral_0^t lambda(eta(s))ds
       >=c a0 (M/L)^sigma t^(1+sigma)/(r+1)^sigma.    (SFO7)

This keeps all actual frequency histories and does not select an
independent optimizing shift at each terminal frequency.

## SFO4. Killing and accepted-count optimization

For every r, the probability of r accepted events before death is
at most q^r, because at each baseline event the conditional accepted
fraction is at most q. On paths with at most r accepted events,
remove killing after finite-count and frequency localization. The
remaining accepted-event path measure has total mass at most one;
its original survival factor includes

    exp[-integral death_rate ds]
       <=exp[-c(1-q)a0(M/L)^sigma t^(1+sigma)/(r+1)^sigma].

The accepted-only dynamics need not be constructed past a possible
explosion: the localized finite-count path measures suffice for this
inequality, and monotone localization covers every path in question.
Thus survival is bounded by the sum of that exponential and q^r.
Choosing r comparable to a0^(1/(1+sigma))t(M/L)^rho, and using
q^r<=exp[-(1-q)r], gives

    f_*(t,xi,0)<=C exp[-c(1-q)a0^(1/(1+sigma))
                                         t(M/L)^rho]. (SFO8)

For t>=a and bounded tau, this proves SFO2. At M=0 use the trivial
bound one. The constants deteriorate as q tends to one, as expected.

## SFO5. Original-law concentration pays the focal strip

The inherited theorem PTC5,
`../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
blob `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`, was read in full.
Applied directly to the original actual law, it gives in d=1

    sup_x P(|X_t-x|<=r)<=C_a r^beta,
    0<r<=1, t in [a,T].                              (SFO9)

Its exact hypotheses are the actual predictable increment-even
stable upper/lower bounds, X'=V, no continuous velocity martingale,
and zero symmetric-truncation drift. They hold for this law. PTC
requires no initial moments, phase density, or Markov regularity.

Here is the elementary Fourier consequence, included to avoid a
hidden density assumption. If mu is any probability satisfying
SFO9 and phi its characteristic, then

    integral_(|xi|<=2R)|phi(xi)|^2 dxi
       <=C integral exp[-xi^2/R^2]|phi(xi)|^2 dxi
       =C R integral exp[-R^2(x-y)^2/4]mu(dx)mu(dy)
       <=C R^(1-beta).                               (SFO10)

The last bound follows by partitioning |x-y| into the inner ball
1/R and the annuli [2^j/R,2^(j+1)/R], using SFO9 and Gaussian
decay. The far part |x-y|>1 is exponentially small. This argument
is valid for singular mu and directly bounds the original
characteristic's shell energy. The auxiliary majorant law is needed
only for the preceding off-focus domination, not for this use of PTC.

Set

    delta_R=R^(-1)(K log R)^(1/rho)

for a sufficiently large structural K. In the focal strip
|t-tau|<=delta_R, SFO10 bounds the integrated shell energy by
C delta_R R^(1-beta), which is the right side of SFO3.
Outside that strip, SFO2 and the shell length O(R) give

    C R integral_(|t-tau|>delta_R)
                  exp[-c(|t-tau|R)^rho]dt
       <=C integral_(u>(K log R)^(1/rho)) exp[-c u^rho]du.

Increasing K makes this at most C R^(-beta), after absorbing the
polynomial factor in the incomplete gamma tail. If the focal strip
covers the whole time interval, the same inner estimate remains
valid because its actual length is at most 2 delta_R. This proves
SFO3 uniformly in the location of the one fixed focus.

Summing dyadic shells with weight R^(2b) proves SFO4 for 2b<beta.
The bounded-frequency part uses |f|<=1. Plancherel then identifies
the spatial density for almost every time; this is a conclusion,
not an input to SFO10.

## SFO6. Exact limitations

The off-focus estimate SFO2 holds in every dimension, but the
PTC scalar exponent only gives the d-dimensional shell energy
O(R^(d-beta)). The same interpolation would yield
O(R^(d-1-beta) log^(1/rho)R), which need not decay for d>=2.
Thus the full occupation conclusion here is stated only in d=1.

If tau is replaced by a varying focus attached to each Fourier
write, zeta is no longer conserved. The arbitrary-packet problem
is precisely the need to count those compatible oblique resets
without discarding their common coefficient budget. SFO does not
supply that count. Likewise it does not directly resolve the
unrestricted Borel-kernel Holder target.
