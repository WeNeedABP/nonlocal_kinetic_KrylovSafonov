# The high-moment inverse-cutoff route has an exact exponent obstruction

Date: 2026-10-26. Author: `/root/signed_transport`.
Status: algebraic diagnostic for one unsigned transport estimate.
This does not refute inverse entropies, a signed correction, or the target.

An arbitrarily large inverse-spread power appears at first to improve the
density coercivity of HKS. The following calculation tracks its transport
cost. It grants the desired inverse source and its endpoint passage; thus
it does not claim those separate interfaces have been proved here.

## ICT1. The high-moment transport absorption

Let b>0 be the inverse power, put s=b+sigma and r=s/sigma=1+b/sigma,
and suppose a local entropy contains m^gamma E R_epsilon^(-b).
At a positive spatial smoothing scale l, the usual absolute transport
estimate has terms of the form

    (C/l)m^gamma E[|V_1-vbar_pi|R_epsilon^(-b)]

and products (C/l)m^gamma E|V-vbar_pi| E R_epsilon^(-b).
Set B=E R_epsilon^(-s) and M_r=E|V-vbar_pi|^r. Holder and Jensen give

    E[|V_1-vbar_pi|R_epsilon^(-b)]<=B^(b/s) M_r^(1/r),
    E|V-vbar_pi| E R_epsilon^(-b)<=B^(b/s) M_r^(1/r).

Young therefore bounds either transport term by

    delta m^gamma B+C_delta l^(-r)m^gamma M_r.       (ICT1.1)

For a density cutoff m>=H>=1 and gamma<=1, finite global retained-law
velocity moments give

    integral_(m>=H)m^gamma M_r dxdt<=C_r H^(gamma-1).

A smooth cutoff transition can also be accommodated in this calculation
by choosing chi with |chi'|<=C chi^(b/s), keeping its derivative in the
transport identity. A standard flat cutoff has this property near its
zero endpoint. This observation is only about the displayed absolute
estimate; it does not supply an inverse entropy's generator or endpoint.

Thus the favorable hypothetical source bound resulting from this method
has a transport cost

    C l^(-r)H^(-zeta), zeta=1-gamma.                (ICT1.2)

## ICT2. Source-pressure coercivity and the incompatible thresholds

The existing same-law pressure exponent is p=1+beta with beta>p_0 and,
when sigma>1, beta>sigma-1. Consequently p>sigma for every 0<sigma<2.

Grant the source m^gamma D_p^(-s/p) and pressure m^2D_p. Their minimizing
mass exponent is

    q=[p gamma+2s]/(p+s),
    q-1=[s-p zeta]/(p+s).                          (ICT2.1)

In particular q>1 requires

    zeta<s/p=(b+sigma)/p.                          (ICT2.2)

Grant even the high-density estimate with uniformly bounded endpoints

    integral_(m_l>=2H)m_l^q<=C[1+l^(-r)H^(-zeta)].  (ICT2.3)

DCR's threshold argument H comparable to a/l would give the concentration
tail terms

    l^(q-1)a^(-q),
    l^(q+zeta-1-r)a^(-q-zeta).

The second term can yield a positive power as l decreases only if
q+zeta-1-r>0. Substituting s=b+sigma and r=s/sigma shows this is exactly

    zeta>(p+b)/sigma.                             (ICT2.4)

The intervals ICT2.2 and ICT2.4 intersect if and only if

    (p+b)/sigma<(b+sigma)/p,
    (p-sigma)(p+sigma+b)<0,
    p<sigma.                                      (ICT2.5)

That condition is opposite the available FDC range p>sigma. No choice
of inverse power b or mass degree gamma fixes this mismatch.

The same obstruction appears if one first optimizes a global smoothed
Lq estimate: its loss is
theta=r(q-1)/(q-1+zeta), and theta<q-1 requires precisely the same
q+zeta-1-r>0 condition.

This excludes only the proposed improvement obtained by absorbing
unsigned inverse-entropy transport with global high velocity moments.
The positive-power matched-pressure HKS proof is unaffected. Any useful
large-inverse-power refinement must improve that transport estimate,
use additional local information, or preserve a signed cancellation.
