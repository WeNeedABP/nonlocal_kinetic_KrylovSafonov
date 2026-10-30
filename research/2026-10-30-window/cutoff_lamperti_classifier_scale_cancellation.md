# The sharp classifier and scalar cutoff shrink by the same Lamperti factor

Date: 2026-10-30. Author: /root/fixed_cutoff.
Status: exact scale/interface calculation. It identifies a limitation
of the currently proved estimates, not an impossibility theorem for
actual decoder retention.

Inputs read: STE1/STE5 in
../../sharp_temporal_extension_of_same_time_profiles_20261027a.md;
OLU2 in ../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md;
AHB and NCF in the present window; SGM in
cutoff_kinetic_scale_gaussian_comparison.md.

## LSC1. The actual kinetic Lamperti coordinates

Write p=1+sigma. For a physical kinetic law X'=V, use

    t=e^s-1,       R_s=e^(s/sigma),
    xbar=R_s^(-p) X_t,       vbar=R_s^(-1)V_t.

The new phase has the deterministic OU drifts

    dxbar=(vbar-(1+1/sigma)xbar)ds,
    dvbar=-(1/sigma)vbar ds + rescaled jumps.

The time/mark Jacobians preserve the structural even stable bounds.
If the physical row is scalar outside a FIXED physical cutoff delta,
the rescaled row is scalar outside delta/R_s.

This does not itself make the rescaled law stationary. A log-time
averaging/compactness step and retention of its decoder are additional
obligations.

## LSC2. Exact same-time level separation

Suppose a common field has the sharp same-time modulus

    |G_alpha(t,x,v)-G_alpha(t,y,v)|
                   <=L_alpha |x-y|^(alpha/p),
    L_alpha=1+O(alpha).

At a fixed log time s, average the rescaled field over one fixed
bounded normalized receiving-velocity probability. Its spatial mean
m_(alpha,s) therefore satisfies

    |m_(alpha,s)(x)-m_(alpha,s)(y)|
              <=L_alpha R_s^alpha |x-y|^(alpha/p).  (LSC2.1)

For 0<epsilon<1/2, points in its low and high level sets

    m_(alpha,s)<=epsilon,
    m_(alpha,s)>=1-epsilon

have distance at least

    d_guaranteed
       =R_s^(-p)[(1-2epsilon)/L_alpha]^(p/alpha).     (LSC2.2)

For epsilon small, the bracket equals
exp[-O(1)-O(epsilon/alpha)], with exact baseline factor R_s^(-p).
This is a GUARANTEED LOWER separation used by the nearest-level-set
classifier, not an upper bound on the true separation.

If the receiving-mean deficit is bounded by D_alpha, Markov's inequality
pays the discarded level population by D_alpha/epsilon. Thus the
currently justified classifier uses noise h well below (LSC2.2),
together with D_alpha/epsilon small. The receiving estimate itself
still has to be paid; the formula does not replace OLU's count or
velocity-tail arguments.

## LSC3. The scalar-comparison scale has exactly the same factor

SGM compares an actual scalar-large-mark law with the free scalar law
after spatial Gaussian observation at scale h. At the rescaled cutoff
delta/R_s its analytic error is bounded by

    C[(delta/R_s)^p/h]^((2-sigma)/p).                 (LSC3.1)

The comparison therefore asks for h much larger than
delta^p R_s^(-p). Combining this with the classifier's certified
separation asks for a gap between

    delta^p R_s^(-p)
    and
    R_s^(-p)[(1-2epsilon)/L_alpha]^(p/alpha).

The Lamperti factor cancels EXACTLY. Their ratio is

    delta^(-p)[(1-2epsilon)/L_alpha]^(p/alpha),         (LSC3.2)

which contains no improvement from s or from a long physical horizon.

Even an optimistic receiving deficit D_alpha<=C alpha, uniform in
s, would need epsilon/alpha tending to infinity to make its supplied
Markov error tend to zero. At fixed delta, the guaranteed ratio in
(LSC3.2) then tends to zero. The actual sets could be farther apart
than their certified separation; this calculation does not rule out
a better information estimate.

AHB's directly paid near-bit/source quantity at t=e^s-1 is instead

    D_alpha(t) comparable, up to structural constants, to
                         alpha(1+s)e^(alpha s/sigma).

When alpha s is small, its debit divided by alpha grows linearly in s.
That makes the present receiver/classifier interface worse, not better.
An actual finite-cutoff likelihood transfer can add further horizon
costs; none are needed for the cancellation in (LSC3.2).

## LSC4. The two-time modulus still observes the time coordinate

On a bounded normalized phase region and for
l=|s-s'|+|xbar-ybar|<=1, direct substitution in STE's symmetric
kinetic gauge gives

    rho_physical
       <=C R_(max(s,s')) l^(1/p),

when normalized receiving velocities are paired in a bounded set.
Consequently the same guaranteed separation contains
R_(max(s,s'))^(-p) and the TIME DIFFERENCE remains inside l.

Thus STE's logarithmic near-meeting estimate applies to a
cross-population record only if that record also controls the
observation-time mismatch. A uniform density or lower common measure
after erasing time supplies spatial overlap, but supplies no such
near-synchronous record.

This is already the qualitative warning in STE5; the calculation here
makes its exact Lamperti scaling explicit. A proof of stationary
decoder retention must improve the receiving information, control
the temporal-reveal defect, or exploit additional actual-law/field
structure. Neither the new stationary upper/lower density estimates
nor the sharp modulus alone remove this requirement.
