# A singular source forces superlogarithmic age-integrated transport production

Date: 2026-10-30. Author: /root/label_geometry.
Status: complete auxiliary implication; independent reconstruction requested.
This sharpens the necessary analytic debt in RSE/RAD. It is not an upper
bound and does not exclude the singular source without an additional
renormalization estimate.

## EPD1. Exact source and regularized age equation

Use RTE/RAD's actual finite Gaussian-born population, with a retained finite
birth window and positive remaining age horizon b0. Let m be its base
occupation, J its base velocity flux, n_h its normalized age-in-(0,h)
base cohort and K_h the cohort flux. Assume the exact bounded self-source
condition lambda0<=A0 m. This is available for the population USP with
mu=E[(2-W)delta_Z] and A0<=q||h_receiver||infinity/2.

The source equations, with all physical time endpoints retained, are

    partial_t m+div J=lambda,
    (partial_t+partial_h)n_h+div K_h=(lambda0-n_h)/h.

Here lambda>=0, n_h<=m/h and the admitted local masses are finite. Apply
one common nonnegative spacetime convolution and the equal static positive
background of RAD2. Write m_e,n_(h,e),J_e,K_(h,e) for the resulting smooth
quantities, including the background corrections in the source equation.
The regularization parameter e includes the smoothing width and a
background tending to zero. Fix A>=max(1,A0), and put

    r=n_(h,e)/m_e,
    phi_A(r)=r log(r/A)-r+A for r>A, and zero for r<=A,
    E_(h,e)=m_e phi_A(r),
    C_(h,e)=K_(h,e)-r J_e,
    F_(h,e)=phi_A'(r)K_(h,e)
                        +[phi_A(r)-r phi_A'(r)]J_e.

RAD3 gives the exact one-sided entropy balance

    (partial_t+partial_h)E_(h,e)+div F_(h,e)
               <=C_(h,e).grad phi_A'(r)-E_(h,e)/h.     (EPD1.1)

No Borel normal field is differentiated in this calculation.

## EPD2. Local entropy and the physical boundary terms

Let psi>=0 be a compact smooth cutoff in physical time and position,
supported strictly inside the admitted physical-time strip. Define

    H_e(h)=integral psi E_(h,e),
    P_e(h)=integral psi C_(h,e).grad phi_A'(r),
    B_e(h)=integral F_(h,e).grad_x psi,
    T_e(h)=integral E_(h,e)partial_t psi.

Integration of (EPD1.1), with the indicated signs, yields

    H_e'(h)+H_e(h)/h <=P_e(h)+B_e(h)+T_e(h).           (EPD2.1)

Thus P is the signed transport commutator, B is the retained spatial
boundary flux, and T is the retained physical-time cutoff term. None is
discarded by restricting a current to a singular carrier.

On 0<h<min(1,b0), the mass/cap bound gives, uniformly through the common
regularization,

    0<=H_e(h)<=L log(1/h)+A M,
    |T_e(h)|<=C[1+log(1/h)],                           (EPD2.2)

for finite constants determined by the relevant slightly larger cutoff
and finite masses. In particular integral_0^b |T_e(h)|dh is bounded
uniformly for each b<b0. The physical-time term is integrable in age.

LFX pays the local absolute velocity-flux prerequisite. The existing
bound h|F_(h,e)|<=[1+log(1/h)]V_e, for a fixed local flux majorant V_e,
pays weighted age integration but does NOT make B integrable uniformly
at h=0. That distinction is retained below.

## EPD3. Removing the common smoothing at a fixed positive age

Let

    H(h)=integral psi m phi_A(dn_h/dm).

For every fixed h>0, H_e(h)->H(h). A direct justification uses the convex
perspective Phi(m,n)=m phi_A(n/m). Since n_h<=m/h, the ratio lies in one
fixed compact interval at this age. Jensen's inequality for convolution
gives the upper bound by the convolution of Phi(m,n_h). Adding the same
positive background to both measures adds a vector of ratio one, whose
Phi cost is zero because A>=1. Hence it cannot spoil that upper bound.
The lower bound is lower semicontinuity of the convex perspective under
weak convergence of the two finite measures. This lower semicontinuity
also follows directly by representing phi_A as the supremum of its
affine supporting lines and approximating the bounded ratio relative to
m by continuous functions. The smooth cutoff can be carried through
both estimates. These arguments establish convergence, not merely a
one-sided entropy estimate.

On every fixed age interval [a,b] with a>0, (EPD2.2) is a uniform
integrable bound. Consequently

    integral_a^b H_e(h)/h dh -> integral_a^b H(h)/h dh.

All limits below take smoothing to zero at FIXED positive age cutoffs
before sending the lower age cutoff to zero.

## EPD4. RSE supplies a divergent local entropy

Suppose a positive retained Gaussian source charges a PSH conditional
affine-velocity-hyperplane component. Choose a compact subset of that
source of positive measure, and choose psi equal to one on a neighborhood
of this compact set, with compact support inside the admitted strip.
The local version of RSE then gives

    H(h)->infinity as h->0.                           (EPD4.1)

For completeness, choose the RSE null normal supported on the compact
subset and approximate it by continuous vectors supported where psi=1.
Exactly the RSE moment comparison yields a fixed positive mass c of n_h
in Borel sets B, contained where psi=1, whose m mass can be arbitrarily
small, with B fixed before h tends to zero. Jensen on B gives

    integral_B m phi_A(dn_h/dm)
                 >=m(B)phi_A(n_h(B)/m(B)).

For n_h(B)>=c this becomes arbitrarily large as m(B) tends to zero.
This proves (EPD4.1) for the LOCAL cutoff entropy without requiring a
quantitative modulus for the Borel normal. No numerical divergence rate
for H is asserted. The upper bound H(h)<=L log(1/h)+AM still holds.

## EPD5. The signed production must exceed every logarithmic age budget

Fix any b<min(1,b0). Integrate (EPD2.1) from a to b, retain the boundary
values, use the uniform age integrability of T, and then remove smoothing.
One obtains

    liminf_(e->0) integral_a^b [P_e(h)+B_e(h)]dh
      >=H(b)-H(a)+integral_a^b H(h)/h dh-C_b,          (EPD5.1)

where C_b is finite and independent of a. In particular, under (EPD4.1),

    lim_(a->0) {1/log(b/a)}
       liminf_(e->0) integral_a^b [P_e(h)+B_e(h)]dh
                                                   =+infinity. (EPD5.2)

To prove this last statement, the upper cap gives
H(a)/log(b/a)<=L+o(1). On the other hand, H(h)->infinity implies

    [integral_a^b H(h)dh/h]/log(b/a)->infinity:

given N, choose b_N<b with H(h)>=N for h<b_N, and integrate from a
to b_N before letting a decrease to zero. Since N is arbitrary, the
claim follows. The fixed finite H(b), C_b do not affect the limit.

Thus a singular source is incompatible with an O(log(1/a)) upper bound
for this SIGNED age-integrated commutator plus spatial boundary flux.
It is also incompatible with any age-integrable positive majorant.
An upper bound of that size has not been established for the target law.

The conclusion is stronger than the bare statement that one microscopic
commutator fails to vanish. Its normalization and its order of limits are
essential. It does not bound the integrand below pointwise in h, and it
does not assert a numerical rate for the original entropy divergence.

## EPD6. Pure-commutator and weighted variants with their exact scope

If spatial integration is global and the actual populations have finite
global absolute velocity flux on the physical time strip, take psi=psi(t)
and exhaust space. The flux majorant then justifies this exhaustion at
every fixed positive age. There is no spatial boundary term, so (EPD5.2)
holds for P_e alone. This global first-moment condition is automatic for
full stable laws with sigma>1 and suitable finite initial moments; it is
NOT supplied at all orders by LFX's local bound. Alternatively any other
paid argument making the spatial cutoff term uniformly age-integrable
has the same consequence. No such localization is silently assumed.

The weighted RAD equation also gives, at each fixed regularization,

    delta H_e(delta)
       <=integral_0^delta h[P_e(h)+B_e(h)+T_e(h)]dh,

because the weighted zero-age trace is zero. The physical-time term,
after division by delta, is O(delta[1+log(1/delta)]). Whenever the
weighted commutator/flux integral is defined by the paid RAD/LFX
regularization, fixed-delta entropy convergence therefore implies

    liminf_(e->0) (1/delta)integral_0^delta h[P_e+B_e]dh
       >=H(delta)-O(delta[1+log(1/delta)]).            (EPD6.1)

Its right side diverges as delta tends to zero under the singular-source
premise. The weighted spatial boundary term may itself be as large as
O(log(1/delta)) under the currently available bound; (EPD6.1) must not be
read as a pure-commutator conclusion without paying that term.

## Exact remaining obligation

To contradict RSE through this route, prove an at-most-logarithmic
age-integrated upper bound in (EPD5.2), or a uniform upper bound in
(EPD6.1), for the ACTUAL source system and the SAME smoothing. Keep the
spatial boundary flux or give a valid exhaustion/localization argument.
These estimates are currently missing. The calculation identifies a
necessary signed production debt; it does not establish that the debt
is impossible and does not resolve spatial communication or the target.

Sources read in full: scalar_recent_source_entropy_concentration.md
(RSE), scalar_recent_base_transport_entropy_identity.md (RTE), and
current_recent_cohort_age_direction_identity.md (RAD), in the previous
window; USP is geometry_bounded_source_uniform_prior.md in this window.
