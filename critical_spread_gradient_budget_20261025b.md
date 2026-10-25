# Critical spread gradients: a paid collision cost and the exact group-transport defect

Date: 2026-10-25. Author: `/root/signed_transport`.
Status: auxiliary estimates and identities, author checked; separate review
requested. No compensating transport functional or target theorem is claimed.

## CSG1. Uniform absolute generator bound

Fix N>=2, 0<sigma<2, scalar velocities V=(V_1,...,V_N), and e>0. Put

    U_i=V_i-Vbar,
    R_e=(e^2+sum_i U_i^2)^(1/2),
    G_i(V)=partial_(V_i)R_e^sigma=sigma U_i R_e^(sigma-2).

For any coordinate-jump generator with even kernels bounded above by
Lambda|w|^(-1-sigma),

    |L G_i(V)|<=C_(N,sigma)Lambda R_e^(-1).       (CSG1.1)

In fact the absolute integral of every centered coordinate increment has
the same bound. No lower ellipticity is needed, and the coefficients may
depend on the entire current configuration. This concerns fixed coordinate
jumps; simultaneous clock events require their own calculation.

Proof. A jump in coordinate j changes the centered vector U by a fixed
vector of norm a_N|w|, where a_N=sqrt(1-1/N). Derivatives of G_i satisfy
|D^k G_i|<=C R_e^(sigma-1-k) away from the regularized origin. For
a_N|w|<=R_e/4, all receiving radii are at least 3R_e/4. The centered
increment is at most C R_e^(sigma-3)|w|^2, whose stable integral is
C R_e^(-1).

For R_e/4<=a_N|w|<=4R_e, write rho=|U| and t=a_N|w|/R_e. If sigma>=1,
all receiving |G_i| are bounded by C R_e^(sigma-1). If sigma<1, use

    |G_i(V+/-e_jw)|<=C R_e^(sigma-1)|t-rho/R_e|^(sigma-1).

The majorant is allowed to be infinite at its single resonance. Its
integral on t in [1/4,4] is uniformly finite because sigma-1>-1.
This follows from the reverse triangle bound for the receiving radius
and the negative exponent. The middle-range integral is again C/R_e.

For a_N|w|>=4R_e, the receiving radii are comparable to |w|. The receiving
terms are bounded by C|w|^(sigma-1), and the central term by
C R_e^(sigma-1). Integrating against |w|^(-1-sigma) gives C/R_e for both.
Sum the coordinate bounds and use evenness to write the generator as half
the centered integral. QED.

This bound has an integrable receiving-state cusp even when sigma<1.
It must not be confused with testing the inverse pair power |V_1-V_2|^(-1),
whose receiving-line singularity is a different and nonintegrable object.

## CSG2. A concrete weighted mixed-posterior collision estimate

Let X(a), W_h(a), and the localized symmetric secant weight K_h(a,c) be
as in SRE. At bases a,c draw k velocities from pi_a and N-k from pi_c,
independently. For any q>1, CSG1 and SRE3 imply

    integral_(a<c) K_h(a,c)
            E_(pi_a^k tensor pi_c^(N-k)) |L G_i| da dc
       <=C h integral_0^M [1+E_(pi_a^N)R_e^(-q)]da. (CSG2.1)

All constants are uniform in e,h and the posteriors. Indeed CSG1 reduces
the integrand to a whole-N inverse first power. The Gaussian product Young
inequality reduces the mixed posterior to same-base inverse powers. The
exponential row estimate then pays its weighted F log(1+F) cost by the
strictly higher q power. This is the exact content of CSG2.1; no inverse
moment of one selected pair was substituted.

Thus, if an actual entropy balance contains the displayed same-base
q-power dissipation, a small structural h can absorb this particular
collision contribution. CTT supplies appropriate collision dissipation
for enough iid copies in its stated scope, but the entropy's physical
transport still needs a separate argument.

For sigma>1, the corresponding secant-interaction endpoint is also
uniformly O(h) under a suitable global velocity moment. Since
|G_i|<=C sum_j(1+|V_j|^(sigma-1)), SRE2 bounds its weighted endpoint by

    C h integral [1+E_pi_a |V|^(sigma-1)
                           log(2+E_pi_a |V|^(sigma-1))] da,

which is bounded by any slightly higher finite global velocity moment
via conditional Jensen. Bounded-jump reference laws started at bounded
velocity have such moments. When sigma=1, |G_i|=|U_i|/R_e<=1, so the
endpoint is directly O(h) without a velocity moment. For 0<sigma<1 the
endpoint is an inverse-spread quantity instead; no
uniform initial-time bound for it is asserted here.

## CSG3. The transport identity that a grouped primitive must retain

The estimate above motivates grouping several posterior samples at one
mass label. This does not turn them into one conserved kinetic particle.
Here is the exact issue, in the smooth mass-conserving setting of SBN.

Let pi_a(v) satisfy

    partial_t pi_a+partial_a[c_a(v)pi_a]=L_a^*pi_a,
    c_a(v)=m_a(v-b_a), E_pi_a c_a=0.

For k posterior samples at the SAME label a put

    P_a(v_1,...,v_k)=product_i pi_a(v_i),
    C_a(V)=sum_i c_a(v_i).

Ignoring collisions only for this exact transport calculation,

    partial_t P_a+partial_a(C_a P_a)
       =sum_(i!=j) c_a(v_i) [partial_a pi_a(v_j)]
                                      product_(l!=j) pi_a(v_l). (CSG3.1)

The formula follows by differentiating the product: the conservative
derivative with summed speed contains all cross derivatives i!=j, which
are absent from the original product evolution. Their total mass is zero,
but their pairing with a coupled spread test need not vanish. Where a
logarithmic score is defined, the right side is

    P_a sum_(i!=j) c_a(v_i)partial_a log pi_a(v_j). (CSG3.2)

One may also keep CSG3.1 directly for measure-valued derivatives instead
of dividing by pi. An additive velocity test has zero pairing with this
defect by E c=0 and integral partial_a pi=0. A many-copy spread gradient
is coupled and does not have that automatic cancellation.

Consequently a two-base primitive with pi_a^k pi_c^(N-k) has additional
internal posterior-circulation terms at both bases. CSG2 pays its genuine
collision cost but does not pay those transport terms. Treating each
posterior block as if it had one scalar advection speed would omit exactly
the unresolved contribution. Centered-posterior versions must likewise
derive their extra moving-center terms rather than assume them away.

## Continuation point

CSG1--2 and SRE remove a specific critical collision obstruction for a
properly constructed N-copy spatial interaction. The next action is to
construct a primitive whose full transport, including CSG3.1, cancels or
controls the centered-posterior circulation of the compression-cancelled
entropy. Its endpoint and collision estimates are now available in the
stated scopes. No such cancellation is established in this note.
