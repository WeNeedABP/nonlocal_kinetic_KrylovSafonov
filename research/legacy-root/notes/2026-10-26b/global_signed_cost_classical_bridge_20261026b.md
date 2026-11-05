# A global signed coupling cost would imply the classical target estimate

Date: 2026-10-26. Author: `/root/clock_hessian/general_prior_passive`.
Provenance: the author derived the lower-distance stopping argument and marginal-cutoff exit payment; `/root/clock_hessian` checked its parameter order and requested this separate probabilistic bridge. A direct doubled-maximum bridge is being investigated independently.
Input read fully: `signed_whole_remainder_classical_interface_20261026b.md`, `503c7a3cbdbb14f8e482ff176c6261210d97cf10` (SWI), and its full source chain including SCI, SK, CT, VCB and CB.
Status: **conditional implication**. No cost satisfying the global negative-margin hypothesis below has been established. The statement is scalar when supplied only with the currently scalar signed controls; an all-dimensional instance requires its own all-dimensional cost and control.

## GSC1. Exact sufficient hypotheses

Write sigma in (0,2) and define the kinetic separation

    rho(Y,W)=|W|+|Y|^(1/(1+sigma)).

Fix `0<beta<min(1,sigma)`. Suppose there is a nonnegative continuous cost G, zero only at the joint origin, locally C1 in Y and C2 in W away from that origin, satisfying

    c_G rho^beta<=G<=C_G rho^beta,
    G(a^(1+sigma)Y,aW)=a^beta G(Y,W).              (GSC1)

For every original admissible kernel pair at two sources of the SAME coefficient field, suppose a measurable joint control preserves both exact marginals and has the global formal inequality

    A_full G(Y,W)<=-c_* rho(Y,W)^(beta-sigma),
                                      (Y,W) not=(0,0).            (GSC2)

Here A includes the actual backward transport Y'=-W and all original jump contributions, with coordinate compensation. The strict constant c_* is independent of the measurable coefficient values and the sources.

Require the following actual implementation property, not merely formal generator algebra. For every `0<ell<R`, the control admits the finite SCI realization of SWI on the stopped region `ell<rho<R`, and for all sufficiently small eta relative to ell its cost satisfies

    A_eta G<=-(c_*/2)rho^(beta-sigma)              (GSC3)

there, up to an admitted compact physical-source stop. All exit-triggering jumps and their G-values are retained. A sufficient quantitative version is

    |(A_eta-A_full)G|<=C_* eta^(2-sigma)rho^(beta-2),               (GSC4)

with constant C_* independent of ell, eta and the sources, together with exact finite-band implementation for eta<=c_band ell. Indeed `(GSC4)/rho^(beta-sigma)<=C_*(eta/rho)^(2-sigma)`, so a fixed sufficiently small eta/ell implies (GSC3). Homogeneity and local velocity Hessian bounds give precisely this scaling for SWI's microscopic exterior error when the normalized finite-band policy is uniformly admissible. A candidate must verify that uniform admissibility; it is not inferred just from its sampled angles.

All structural constants in a target conclusion must depend only on the original parameters and the proved cost/control certificate. Fixed-cost constants are permitted in this conditional statement. No raw measurable infinite-activity coupling process or limiting pair is assumed.

## GSC2. Stop at a lower separation, an upper separation, or a physical failure

Take two starts z_0,z_1 at the same physical time t in a fixed target interior box. Choose a larger compact phase box Q still inside the classical equation region, with a fixed positive margin from the starts, and a deterministic backward horizon T>0 small enough to retain a fixed time margin. These choices are structural; for the target boxes, fixed position and velocity radii between 1/2 and 1 and T<1/8 suffice.

Fix a structural upper separation R>0 and assume `0<rho_0<R`; larger initial separations are handled by the trivial boundedness estimate. For `0<ell<rho_0`, choose eta after ell so that (GSC3) holds. Stop the actual finite pair at

    tau=min{T, first rho<=ell, first rho>=R,
                  first exit of either coordinate from Q}.      (GSC5)

The policy is extended outside the active region by a default exact-marginal policy as in SWI. The construction remains globally defined, but only its behavior up to tau is used. Simultaneous stop mechanisms are classified as a failure whenever there is a physical, upper-separation, or time-budget failure; this convention prevents a simultaneous lower hit from hiding an exit.

The localized jump formula, its smooth regularization, and the overshoot moment bounds of SWI5 give

    E G(Y_tau,W_tau)
       +(c_*/2) E integral_0^tau rho_r^(beta-sigma)dr
                                        <=G(Y_0,W_0).            (GSC6)

At every pre-stop time rho_r<R. Since beta<sigma,

    E tau<=C R^(sigma-beta)G(Y_0,W_0).             (GSC7)

This uses a LOWER bound for the dissipation: `rho^(beta-sigma)>=R^(beta-sigma)`. No lower-distance singular integral is discarded. From the nonnegative terminal cost and its global comparison in (GSC1),

    P(rho_tau>=R)<=G(Y_0,W_0)/(c_G R^beta).        (GSC8)

Thus a large separation overshoot is retained and paid by its actual cost. There is no replacement of the exiting value by its pre-jump boundary value.

## GSC3. Physical exits cost expected time

Choose a bounded smooth nonnegative function Phi on one physical phase space, zero on the fixed inner starting box and at least one whenever a coordinate exits Q. Its derivatives can be supported in a fixed interior enlargement in position; its velocity values extend smoothly and boundedly to all velocities. The original stable upper bound and bounded pre-stop velocities imply

    |(-v dot grad_x+L_(K^eta))Phi|<=C_Q            (GSC9)

at every active source, uniformly in eta and the kernel. For small increments use a uniform Hessian bound; for large increments use boundedness. Transport is bounded because pre-stop v remains in Q.

Each coordinate in SWI has the exact original SCI compensator in the joint filtration. Apply its martingale formula at the COMMON stop tau and add the two nonnegative terminal potentials. Since each starts where Phi=0,

    P(a physical exit occurs at tau)
       <=E[Phi(Z_(0,tau))+Phi(Z_(1,tau))]
       <=2C_Q E tau.                             (GSC10)

The lower-separation, upper-separation and time stops only stop the martingale earlier; nonnegativity permits their unused terminal potential to remain in the upper bound. Spatial exit points are continuous and still inside the original strip, while velocity overshoots have bounded Phi and retain their original values.

Also `P(tau=T)<=E tau/T`. Therefore the probability of the union F_fail of the three failure types is bounded by

    P(F_fail)<=C_(Q,R,T)G(Y_0,W_0).               (GSC11)

Neither a comparison of projected receiver laws nor a uniform endpoint density estimate is used.

## GSC4. Compare the actual classical solution and remove cutoffs in order

Let `M=||f||_(L infinity(D))` and `H=||h||_(L infinity(Q_original))` be the original ESSENTIAL norms. Use the standard classical convention of SCI: local C1 in t,x and C2 in v, continuous derivatives on compact interior sets, and bounded measurable exterior velocity values. Clip exterior representatives as in SCI without changing interior f. Exact marginal occupation absolute continuity and exact exterior exit correction then give, for i=0,1,

    |f(t,z_i)-E f(t-tau,Z_(i,tau))|
                            <=[H+e_f(eta)] E tau,                (GSC12)

where `e_f(eta)->0` is the individual compact small-jump consistency error. The finite pair is coadapted, so the common stopping time is admissible for both coordinate martingales. No optional-stopping assertion for an anticipative endpoint coupling is being made.

On the complement of F_fail, the stop is a lower-separation hit, both coordinates remain in the fixed physical compact, and their separation is at most ell. The individual solution's uniform continuity there supplies a deterministic modulus `omega_f(ell)->0` for their SAME-time difference. On a failed branch their clipped values differ by at most 2M. Subtract (GSC12), then use (GSC7) and (GSC11):

    |f(t,z_0)-f(t,z_1)|
       <=omega_f(ell)+C[M+H+e_f(eta)]G(Y_0,W_0).                  (GSC13)

For each fixed ell, eta is chosen sufficiently small for both (GSC3) and the individual source consistency. The constants in (GSC13) do not depend on ell or eta. Take eta to zero in this family of inequalities; no convergence of processes is needed. Then send ell to zero, using only omega_f(ell)->0. By (GSC1),

    |f(t,z_0)-f(t,z_1)|
       <=C(M+H)[|v_0-v_1|+|x_0-x_1|^(1/(1+sigma))]^beta.         (GSC14)

The modulus and Hessian of this individual solution disappear before the final estimate. This argument therefore avoids the unsupported inference that one fixed microscopic eta already has uniform contraction at every smaller separation. It also avoids an infinite shrinking-block pair construction.

## GSC5. Time modulus and the conditional conclusion

First establish the equal-time estimate (GSC14) on a SLIGHTLY LARGER compact than the final target, so that the earlier endpoint below is covered. For example run GSC2--4 for starting times in `(3/8,1)` and starting phases in `B_(2/3) times B_(2/3)`, with an ambient box of radius 3/4 and a backward horizon less than 1/8. All source times then remain above 1/4. The constants change only structurally. For the final time comparison, start in the target `B_(1/2) times B_(1/2)`, take h<=1/8, and stop at exit from `B_(5/8) times B_(5/8)`. On nonexit the earlier point lies in the region where this larger-box equal-time estimate is valid, even if t-h<1/2.

Apply one original SCI path backward for this duration h, with that own physical exit. Its exit probability is O(h), by the same smooth cutoff argument. Before exit its position displacement is at most C h. The stable upper bound gives the standard maximal estimate `P(sup_(r<=h)|V_r-v|>a)<=C h a^(-sigma)`; integration against the bounded beta power gives `E[min(1,|V_(h wedge exit)-v|^beta)]<=C h^(beta/sigma)` because beta<sigma. These estimates depend only on the original marginals and persist at every SCI cutoff.

Use (GSC14) at the common earlier time t-h on the nonexit branch, compare through the stopped one-process formula, and pay failed branches by 2M. The spatial displacement contributes at most `C h^(beta/(1+sigma))`; the velocity term, source h, and O(h) exit payment are smaller powers on h<=1. Let the individual SCI consistency parameter tend to zero. This yields

    |f(t,x,v)-f(t-h,x,v)|
                         <=C(M+H)h^(beta/(1+sigma)).              (GSC15)

Combining spatial and temporal increments, and using a fixed interior covering, gives the target-shaped Euclidean Holder estimate with exponent `alpha=beta/(1+sigma)`. If (GSC1)--(GSC4) and the admissible policy are proved in every target dimension with structural constants, this would resolve the target in the stated classical domain. With only scalar controls, it is a scalar conditional theorem.

The remaining mathematical obligation is the global all-angle negative margin with an implementable uniform policy and the stated cutoff error. CT and VCB prove only velocity-dominant portions; the signed rank/mass-box controls enlarge the admissible family but do not yet provide that missing global certificate.
