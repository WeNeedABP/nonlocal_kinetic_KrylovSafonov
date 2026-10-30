# The exact Hardy debit in a fine-scale local-matrix rectangle

Date: 2026-10-30. Author: /root/fractional_flux.
Status: proved scale bookkeeping and a conditional-estimate diagnostic.
This does not rule out a more precise SIGNED rectangle argument.

The reference is PEA's actual factorized-coefficient rectangle,
research/2026-10-29-window/root_factorized_power_occupation.md, especially
PEA4.3--5.3. There its auxiliary integration produces only a posterior
POTENTIAL ENDPOINT, bounded by a small multiple of the desired power.
A remainder integrated with d tau/tau is a materially different term.

## FHD1. A fixed velocity observation would suffice for RSE

Let mu be the whole old population and nu_h the actual recent cohort
from a fixed transverse source on E, with N_h(E)->0 and weak base limit
lambda0 supported on E of positive mass. Fix any velocity probability
observation P_(R0), with R0>0 independent of h, and leave the base exact.
Suppose for some fixed p>1,

    sup_h int [d(P_(R0)*nu_h)/d(P_(R0)*mu)]^p
                                      d(P_(R0)*mu)<infinity.   (FHD1)

Data processing under the projection that discards observed velocity
gives the SAME power bound for dN_h/dm, where m is the old base measure.
This contradicts RSE/TSE's source concentration. One direct proof is to
choose neighborhoods U_j of the compact carrier with
m(U_j minus E)->0. Weak convergence gives a fixed positive recent mass
in U_j for small h, while N_h(E)->0. Holder and (FHD1) instead force
that mass in U_j minus E to tend uniformly to zero as j increases.

Thus a uniform fixed-R0 relative power estimate is enough. The fact
that the velocity-observed source itself is absolutely continuous
relative to the velocity-observed old population does not remove this
BASE uniform-integrability contradiction. Weak phase convergence alone
would not prove the contradiction; RSE/TSE and data processing do.

## FHD2. Matching the small-mark matrix to a fine Gaussian scale

Consider a prospective local-matrix rectangle at fine auxiliary
parameter tau. Let r be its actual Taylor cutoff and R_obs the velocity
radius of the observation controlling four kernel derivatives. Match
the local matrix diffusion over parameter tau by

    R_obs^2 is comparable to tau r^(2-sigma),
    r=delta R_obs,                0<delta<=1.                  (FHD2)

These two relations imply, up to fixed constants,

    r=delta^(2/sigma)tau^(1/sigma),
    R_obs=delta^((2-sigma)/sigma)tau^(1/sigma).                 (FHD3)

SMR's pointwise fourth-order Taylor remainder therefore has coefficient

    delta^(4-sigma)R_obs^(-sigma)=delta^2/tau.                  (FHD4)

For example delta(tau)=[log(e/tau)]^(-b), b>1/2, makes this coefficient
integrable in tau at zero. If the corresponding entropy is monotone
under the auxiliary observation, the integrated Taylor term on a short
fixed auxiliary interval can then be bounded by an arbitrarily small
multiple of the left entropy endpoint. This observation pays THIS
specific Taylor debit, subject to the stated common-observation
monotonicity; it pays no other term automatically.

In contrast the unfactored tail estimate furnished by OCE/PCE remains

    C(p-1)R_obs^(-sigma)H_p
      =C(p-1)delta^(-(2-sigma))H_p/tau.                        (FHD5)

The centered small-w estimate is why this is better than the crude
tail counting rate r^(-sigma)=delta^(-2)/tau, but it is still at least
a logarithmic Hardy coefficient. Letting delta decrease makes (FHD5)
larger, not integrable. A variable cutoff cannot simultaneously turn
both (FHD4) and this presently available tail bound into endpoint costs.

For the GHO kernel, the extra logarithmic and shifted-kernel factors
must be included as in GHO10a. They do not improve the lower-scale
Hardy issue identified here.

## FHD3. A measurable-cutoff posterior has another explicit scale debit

At a fixed latent physical state/history write

    A0(r)=(1/2)int_(|w|<=r) w tensor w k(w)|w|^(-d-sigma)dw,
    B(r)=r^(sigma-2)A0(r).

For almost every r>0, polar integration gives

    r partial_r B(r)
      =(sigma-2)B(r)
          +(1/2)int_(S^(d-1))theta tensor theta k(r theta)dtheta. (FHD6)

Thus B is bounded and locally absolutely continuous in log r, and its
logarithmic derivative is structurally bounded. For the matching
r(tau) in (FHD3),

    partial_tau B=(r'/r)[r partial_r B],
    r'/r=(1/sigma)/tau+(2/sigma)delta'/delta.                  (FHD7)

A slowly varying logarithmic delta leaves r'/r comparable to 1/tau.

If g_tau=P_tau(B(r(tau))mu), its auxiliary equation contains BOTH the
common smoothing generator and P_tau((partial_tau B)mu). The latter
is not a smoothing derivative and has no automatic dissipative sign.
Bounding it absolutely in a bounded-coefficient perspective potential
produces an H_p/tau debit, multiplied by whatever exact p-1 factor
the physical potential comparison supplies. That debit must be kept.

Formula (FHD6) is an upper bound and bookkeeping identity, not a claim
that every actual coefficient incurs that full cost. For example a
state-independent oscillating radial row has no posterior spatial
gradient at all, despite a possibly oscillating B(r). A sharper signed
identity or a different fixed-label representation may avoid this
overestimate. Such an identity has not been obtained for the arbitrary
rows here.

## FHD4. Why a logarithmic average is not an endpoint bound

Suppose a proposed reconstruction reaches only

    F(tau0)<=C+theta F(tau0)
               +kappa(p-1)int_(tau0)^1 F(tau)dtau/tau,
    theta<1.                                                   (FHD8)

The last term cannot be discarded or replaced by a structural small
multiple of F(tau0). For a nonnegative monotone F, the available estimate
is at best F(tau0)log(1/tau0), whose coefficient is unbounded as tau0
decreases. Even the differential inequality

    -F'(tau)<=kappa(p-1)F(tau)/tau

permits unbounded functions F(tau)=tau^(-beta) for every
0<beta<=kappa(p-1), and permits arbitrarily slow logarithmic divergence
on a sufficiently small interval. Its Gronwall conclusion is a power
loss, not the uniform bound required in (FHD1).

Likewise logarithmic Cesaro averaging does not make a genuine
F(tau)/tau term vanish: it averages F itself against logarithmic measure.
A fixed positive lower mass already gives a nonzero average; an
unbounded F can have an unbounded logarithmic average.

HSC's fixed-parameter source convergence DOES pass a logarithmic
Cesaro average of a bounded source test at fixed h,R0. That useful fact
does not change the independent coefficient/remainder terms
(FHD5)--(FHD8). The source limit and the Hardy debit are different
mathematical obligations.

## Remaining concrete option

A successful fixed-coarse-velocity rectangle must improve the tail
contribution, retain a signed cancellation involving the changing
small-mark matrix, or provide a separate negative term which genuinely
absorbs the Hardy integral. Merely shrinking the Taylor radius,
invoking a bounded logarithmic matrix derivative, or averaging over
a logarithmic rectangle does not supply that payment.

The actual age damping can absorb an O(H_p/h) term when this fine scale
is tied to the recent age. But that move returns to a joint observation
of the source, and AJO shows that the source estimate then requires
substantive stable-lower/noise information. Neither alternative is
silently declared closed here.
