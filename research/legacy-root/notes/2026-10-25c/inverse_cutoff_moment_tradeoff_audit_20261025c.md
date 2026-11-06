# Independent audit of the inverse-cutoff moment tradeoff

Date: 2026-10-26 UTC. Reviewer: /root/phase_selection/audit_pas/audit_cantor.

## Frozen source, provenance, and verdict

The complete source inverse_cutoff_moment_tradeoff_20261025c.md,
authored by /root/signed_transport, was independently read and
reconstructed at:

- Git blob: 704336deab455f6951d8a6fb4d1e1a70b29ff1aa.
- SHA256: cf59f02d3e7ce3ff2b1e99186bf2944315b93259993d330842a10dac23504ec1.

**Verdict: NO_GAP_FOUND, unchanged source, in its explicitly conditional
algebraic scope.**

The displayed unsigned transport estimate, absorbed using a global
high velocity moment, has exactly the stated spatial-scale loss.
The two required strict exponent inequalities are incompatible with
the available pressure exponent p>sigma, for every b>0.

This is a limitation of the specified estimate and bootstrap. The
inverse-power generator source, its correct sign, actual-law chain
rule, and uniformly bounded endpoints are granted assumptions here,
not results established by this source or this audit. No failure of
inverse entropies in general or of the target theorem follows.

The relevant formulas were checked against the previously audited
sources, at the following exact blobs:

- HKS, hard_killed_spread_cutoff_20261025c.md:
  2c8b37bbf8bc401880ead2b226c98d7458fcf44d.
- TWS, time_weighted_spread_cutoff_20261025c.md:
  b5e97d478923fbf4b42c854aaee74c0e3a6a1557.
- Revised DCR, direct_cutoff_concentration_refinement_20261025c.md:
  46df04e566ed6d3123a6fb68b26d12d855fe15c1.

The pressure range was also previously checked directly in pinned SVB,
blob 151c350cd656a8dbadee88bc50f1bc9d625b7c50, at upstream commit
d6bad21a0c0023af9102b8f5b9270936961c94df. Its sigma>1 choice satisfies
p_0>sigma-1. No source, checkpoint, shared index, or other audit was
edited. No numerical computation is needed for this diagnostic.

## 1. Holder, Jensen, and the precise transport loss

Let b>0, s=b+sigma, and r=s/sigma>1. The conjugate Holder exponents
are s/b and s/sigma=r. For the joint posterior configuration, the
first coordinate has marginal pi, so

    E[|V_1-vbar| R_epsilon^(-b)]
       <= (E R_epsilon^(-s))^(b/s)
                            (E|V_1-vbar|^r)^(1/r)
       = B^(b/s) M_r^(1/r).

No independence between V_1 and the spread is required. Separately,
Jensen gives E R_epsilon^(-b)<=B^(b/s), while
E|V-vbar|<=M_r^(1/r). This proves the same bound for the product
term in the source.

Since b/s+1/r=1, Young's inequality applied pointwise in m gives

    (C/l)m^gamma B^(b/s)M_r^(1/r)
       <= delta m^gamma B
                            + C_delta l^(-r)m^gamma M_r.

The exponent l^(-r), with r=1+b/sigma, is therefore exact for
this absorption; it is not l^(-1) and does not decrease when b grows.
All constants may depend on the fixed b,sigma,delta and moment bounds.

For a smoothed phase measure of spatial mass m and conditional
velocity law pi, Jensen about its conditional mean gives

    M_r <= C_r E_pi |V|^r,
    integral m M_r dxdt <= C_r integral |v|^r f_t(dx,dv)dt.

The smoothing kernel has integral one, so this is a global moment
on the same underlying law. On m>=H and gamma<=1,

    m^gamma <= H^(gamma-1)m.

The granted finite global retained-law moment thus pays the second
term by C_r l^(-r)H^(gamma-1). This step does not assert arbitrary
high moments for unrestricted full stable jump overshoots.

## 2. The smooth cutoff derivative

Let alpha=b/s in (0,1). Choose a smooth cutoff chi with chi=0 below
one, chi=1 above two, 0<=chi<=1, and

    |chi'| <= C chi^alpha.

Such a cutoff exists: a standard flat exponential transition has
chi'/chi^alpha tending to zero at its zero endpoint; elsewhere the
ratio is bounded. On the transition m/H lies in a fixed interval.
Consequently the coefficient chi+(m/H)|chi'| is at most C chi^alpha,
using chi<=chi^alpha.

The derivative transport term can therefore be bounded by

    (C/l)m^gamma (chi B)^alpha M_r^(1/r)
       <= delta m^gamma chi B
                            + C_delta l^(-r)m^gamma M_r.

Thus retaining the cutoff derivative produces the same stated loss,
with absorption into the correspondingly cut off source. This only
checks the displayed absolute estimate; it does not derive a genuine
inverse-entropy evolution identity.

## 3. The minimizing source-pressure exponent

Grant the nonnegative source m^gamma D^(-s/p) and the same-law pressure
m^2 D, with D=D_p>0. Balancing their two terms, or using weighted
Young's inequality in the reverse direction, gives

    m^gamma D^(-s/p)+m^2D >= c m^q,
    q=(p gamma+2s)/(p+s).

At D=0 the inverse term is interpreted by a limit; this algebra gives
no weaker requirement. Setting zeta=1-gamma>=0 yields

    q-1=(s-p zeta)/(p+s).

Therefore q>1 is equivalent to zeta<s/p.

The available pressure has p=1+beta. For sigma<=1, p>1>=sigma.
For sigma>1, the cited SVB/FDC selection beta>p_0>sigma-1 gives
p>sigma as well. This strict range is the one used in HKS and TWS;
the diagnostic does not declare every conceivable pressure estimate
to have that range.

## 4. Direct concentration thresholds

Grant the source's high-density estimate

    integral_(m_l>=2H) m_l^q <= C[1+l^(-r)H^(-zeta)].

At a time where a ball of radius l carries mass greater than a,
the positive smoothing kernel gives m_l>=c a/l on a spatial interval
of length comparable to l. Taking H comparable to a/l therefore
gives, in the range H>=1, the two tail terms

    C l^(q-1)a^(-q),
    C l^(q+zeta-1-r)a^(-q-zeta).

The first has positive spatial power precisely when q>1.
For this two-term upper bound to yield concentration decay, the
second must also have positive spatial power. Its exponent is exactly

    q+zeta-1-r
       = s(1+zeta)/(p+s)-s/sigma
       = s[sigma zeta-p-b]/[sigma(p+s)].

Thus the second strict condition is zeta>(p+b)/sigma. The two
open intervals intersect exactly when

    (p+b)/sigma < (b+sigma)/p
    iff p(p+b) < sigma(b+sigma)
    iff (p-sigma)(p+sigma+b) < 0
    iff p<sigma.

Here p,sigma,b are positive and the last factor is positive. The
lower zeta threshold is already positive, so zeta>=0 adds no
constraint. This equivalence allows all gamma<=1 as the source does.
If an application imposes an additional lower bound on gamma, that
can only shrink the feasible interval; it cannot repair the failure
when p>sigma.

At p=sigma the two bounds meet only at their excluded endpoints:
the concentration power and q-1 vanish there. Increasing b does not
change the sign obstruction. These facts prove the stated algebraic
diagnostic without any endpoint extrapolation.

## 5. Global Lq optimization gives the same obstruction

For q>1 the low-density part is bounded by C H^(q-1), using the
same-law total mass bound. Combining it with the granted high-density
estimate and optimizing H>=1 gives, up to a fixed additive constant,

    integral m_l^q <= C l^(-theta),
    theta=r(q-1)/(q-1+zeta).

A ball estimate from this global norm has power
(q-1-theta)/q. It is positive exactly when

    theta<q-1
    iff r<q-1+zeta
    iff q+zeta-1-r>0.

Thus optimizing globally does not remove the direct-threshold
incompatibility. The diagnostic only says that these particular
upper bounds fail to produce the desired improvement; it does not
deduce an actual nonconcentrating or concentrating example from that
failure.

The existing positive-power HKS estimate uses matched local pressure
and remains unaffected. A successful inverse-power refinement would
need information outside this granted-source plus unsigned-global-
moment absorption calculation, such as a better transport estimate
or a signed cancellation. No correction to the frozen source is
required within this exact scope.
