# The remaining power transport production must diverge

Date: 2026-10-30. Author: /root/label_geometry.
Status: precise consequence of the audited PCE and TSE estimates;
independent reconstruction requested. This states a sufficient closing
estimate and the exact lower bound it must contradict. It does not
provide that upper bound.

## WPP1. One fixed transverse source and one structural power

Use TSE's FIXED positive actual transverse source S0=lambda_tr B_tr,
supported over the compact Lusin base carrier E. Keep the whole USP/GMS
denominator population mu and its whole source. Let nu_h be the actual
normalized recent cohort, of mass L>0. Its properties are

    h nu_h<=mu,
    nu_h ->S0 weakly as h down to 0,
    N_h(E)<=C h,
    S0 perpendicular to mu.                        (WPP1)

The last assertion is exact: mu over E is supported in its old velocity
hyperplane, whereas every receiving velocity in the retained source has
a fixed positive normal gap. It is not an assertion of phase density.

Choose the one fixed p=1+eta from PCE, with 0<eta<1, small enough for
the polynomial tails, source envelope and collision absorption. Put

    kappa=p/2,        R(h)=h^(1/sigma).

Reduce h0 so R(h)<=1 and every retained source birth has its full future
interval of length h0 inside the working horizon.

Fix a smooth nonnegative physical-time cutoff psi that equals one on
the source birth-time strip and on all those future intervals, and is
compactly supported inside the working physical-time horizon. No spatial
cutoff is kept in the final formula; GMS moments pay its exhaustion at
each fixed positive age interval.

After velocity observation alone define

    m_h=p_(R(h))*_v mu,       n_h=p_(R(h))*_v nu_h,
    H(h)=integral psi(t) m_h(n_h/m_h)^p.

The recent measure is supported where psi=1. Thus its mass remains L,
and the exact inverse-age cap gives

    H(h)<=L h^(-eta),       h^kappa H(h)->0.          (WPP2)

## WPP2. This phase power entropy diverges at every vanishing observation

Both observed priors are finite measures after multiplication by psi.
As h decreases, their joint weak limit is (psi mu,S0): the velocity
observation vanishes, the original denominator is fixed, and the actual
newborn source limit in (WPP1) is tight. The convex perspective

    (m,n) -> integral n^p m^(1-p)

is weakly lower semicontinuous, with infinite value if the nonzero
numerator has a component singular with respect to the denominator.
Consequently

    H(h)->infinity as h down to 0.                   (WPP3)

This part in fact holds for ANY velocity scale tending to zero. It also
holds if a common base observation tends to zero jointly with age, by
the same weak-limit argument. The latter observation is only a lower
bound; it does not move any source estimate to that joint trajectory.

## WPP3. Definition of the regularized transport and order of cutoffs

At a fixed positive base-observation width e, use the common positive
regularization of PCE/HSC. Write m_e,h,n_e,h for the observed priors,
r_e,h=n_e,h/m_e,h, and J_e,h,K_e,h for their ORIGINAL velocity currents.
The signed spatial transport production is

    P_e(h)=p(p-1) integral psi(t)
        (K_e,h-r_e,h J_e,h) r_e,h^(p-1)
                                      .grad_x log r_e,h.       (WPP4)

The displayed observed velocity is not substituted for either current.
All formulas first retain the usual physical-time/background terms.
For every fixed 0<a<b<h0, proceed in this order:

1. Exhaust spatial cutoffs at the fixed observation and fixed age interval.
2. Remove the common base observation on [a,b], retaining the velocity
   scale R(h)>0 and using HSC's source limit.
3. Only then let a decrease to zero.

The power flux is integrable at step 1: its two terms are bounded by
fixed powers of 1/a times the old/recent first moments. At step 2,
PCE's entropy endpoints converge at each fixed age by the capped
posterior approximation. TSE/HSC pass the power birth test and bound it
by C h^eta. The physical-time trace tends to zero: the raw entropy has
numerator support where psi'=0, and the fixed-interval cap controls
the vanishing observation leakage. Any initial/terminal regularization
terms are likewise kept until this fixed-parameter limit. No equation
is restricted to E.

## WPP4. Exact necessary lower bound

PCE gives the damping kappa H_e(h)/h after collision absorption. TSE
pays the remaining positive birth contribution by C h^(eta-1) AFTER
the fixed-parameter source limit. Multiplying the regularized inequality
by h^kappa and integrating over [a,b] therefore proves

    liminf_(e down to 0) integral_a^b h^kappa P_e(h)dh
      >=b^kappa H(b)-a^kappa H(a)
                          -C[b^(kappa+eta)-a^(kappa+eta)].    (WPP5)

The constant includes the harmless factor 1/(kappa+eta). Step 2 has
already removed the physical-time trace as described above. If a
different compact time cutoff is used, its retained trace instead
contributes O(b^(kappa+1-eta)), which has the same vanishing normalized
limit because eta<1.

Define the ordered, possibly extended, quantity

    I(b)=liminf_(a down to 0) liminf_(e down to 0)
                           integral_a^b h^kappa P_e(h)dh.

The zero weighted trace in (WPP2) now gives

    I(b)>=b^kappa H(b)-C b^(kappa+eta).             (WPP6)

Combining with (WPP3),

    lim_(b down to 0) b^(-kappa) I(b)=+infinity.     (WPP7)

No absolute convergence of the signed integral at age zero is asserted.
The two lower limits and the stated cutoff order are part of the theorem.

## WPP5. The precise closing estimate still required

An upper bound

    I(b)<=C b^kappa                                (WPP8)

for all sufficiently small b would contradict (WPP7), and therefore
exclude the positive singular-base source. A suitable stronger bound
would do the same. PCE and TSE pay the small-power collisions, the
positive source, and the weighted initial trace; they do not prove
(WPP8). A covariance coefficient without its spatial gradient, or an
estimate valid only with a retained base blur, is not (WPP8).

The conclusion of such a future contradiction would be the singular-
source exclusion used by RSE. Any additional step from that exclusion
to the complete physical-time label/Holder target must still be supplied
under its own exact hypotheses; this note does not identify them.

Reviewed dependencies: PCE at blob
9049a156642f66b28d3d985ee4168bdec4721153, independently checked in
geometry_audit_small_power_collision.md; TSE at blob
b91e31ae31e83f6eafd7db70bee6a8b3f3575cb4, independently checked in
geometry_audit_transverse_source_escape.md. HSC supplies the fixed-age
observation passage; GMS supplies the actual source and global moments.
