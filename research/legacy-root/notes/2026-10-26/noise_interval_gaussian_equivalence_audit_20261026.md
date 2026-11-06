# Scoped whole-source audit of middle-noise Gaussian equivalence

Date: 2026-10-26. Reviewer: `/root/fresh_target_attack/parabolic_fiber`.
Frozen source: `noise_interval_gaussian_equivalence_20261026.md`,
Git blob `d930cca9111275abd19c4a2246816a9e77b59b35`.

**Verdict: NO_GAP_FOUND for NGE1--NGE3 in the stated fixed-parameter,
pre-exit convention. No mathematical repair is required.**

Provenance: the reviewer originated the conditional receiving-kernel
observation used in NGE1. This is a separate reconstruction of the complete
measure statement, constants, and equivalences written by the parent; it
is not independent discovery of NGE1.

## NGIA1. Exact inputs and scope read

The complete frozen NGE source was read. The reviewer also read the complete
NIO source `noise_interval_spatial_occupation_20261026.md`, hash
`0463684605013f478169c7e77ce8ca2997d985d6`, including the triggering-interval
convention and Palm warnings. GCL, hash
`9e69ce2157cc3677fbb8d8bc6279f5c324a11623`, had already been read and audited
in full by this reviewer. Its needed inputs are the actual SCI marked law,
conditional Gaussian innovation, and the frozen odd bi-Lipschitz tail map.

The constants R_0,R,q_0,Q,theta_0,theta_1,ell,L and the physical horizon
are fixed across any family in NGE3. In particular R>0 and q_0>0 are
material, not parameters sent to zero in the equivalence.

## NGIA2. Conditional density and explicit constants

For 0<s<q, heat convolution preserves oddness and the derivative interval
[ell,L]. Thus `h=P_(q-s)T` is smooth, strictly increasing, onto R, satisfies
h(0)=0, and

    |y-v|/L <= |h^(-1)(y-v)| <= |y-v|/ell.

The change-of-variables density is exactly
`phi_s(h^(-1)(y-v))/h'(h^(-1)(y-v))`. Applying the inverse bounds to the
Gaussian exponential and the derivative bounds to the Jacobian gives
both inequalities in NGE1.1 with the stated orientation.

Set `s_min=theta_0 q_0` and `s_max=theta_1 Q`. On the selected interval,
`s_min<=s<=s_max`. For |v|<=R_0 and |y|<=R one has |y-v|<=R+R_0. Hence

    K=1/[ell sqrt(2pi s_min)],
    k_R=exp[-(R+R_0)^2/(2ell^2 s_min)]
                                  /[L sqrt(2pi s_max)]

are valid positive finite bounds. For the lower estimate, the exponential
is bounded using s>=s_min while the denominator is bounded using
s<=s_max; these are compatible separate bounds. No smoothness in the
source state is involved.

## NGIA3. Predictable pre-exit compensation

For a nonnegative Borel test H(r,x,y) supported on |y|<=R, conditioning on
the predictable prestate and the current q gives the middle-interval
receiving measure

    integral_(theta_0 q)^(theta_1 q)
                    integral H(r,X_r,y)j_(Hpre,q,s)(y)dy ds.

The bound |V_(r-)|<=R_0 holds on the admitted pre-exit record. The process
`1_(r<=tau)` is predictable: it is the left-continuous pre-exit indicator.
It admits the exit-triggering jump without conditioning on that jump's
receiving mark or on later survival. Its Lebesgue-time integral is the same
as that of `1_(r<tau)`.

Apply the bounds k_R,K before averaging the Gaussian mark and bridge.
The current q has compensator nu(dq)dr independently of the predictable
source state, in the precise relative-filtration sense established by GCL.
The q,s integral of the bounds is

    c_mid=(theta_1-theta_0)integral_[q_0,Q]q nu(dq).

Compensation therefore gives exactly NGE2.2, with no missing occupation
or interval-length factor. Position is frozen throughout the inserted
interval and continuous at the physical jump. The whole triggering
interval is retained, as NIO specifies; stopping its Brownian interpolation
at an additional velocity exit would describe a different measure.

This is an unconditional expected-measure identity/inequality. Given the
clock, physical event ages remain atomic. Neither NGE2.2 nor this proof
asserts a pathwise change of variables from inserted noise time to dr.

## NGIA4. Absolute continuity, UI and exact Lp constants

Write `c_-=k_R c_mid`, `c_+=K c_mid`, and let B be the fixed finite
age-position region. Then

    c_- (mu|_B) tensor dy <= N_mid|_(B x [-R,R])
                           <=c_+ (mu|_B) tensor dy.             (NGIA4.1)

Thus absolute continuity of either measure in its respective ambient
Lebesgue space implies that of the other. For the reverse direction,
apply the lower bound to a null age-position set times [-R,R].
Once densities exist, (NGIA4.1) gives

    c_- m(r,x)<=n(r,x,y)<=c_+ m(r,x)

almost everywhere in the product region. In particular, for every p>=1,

    (2R)c_-^p ||m||_p^p <= ||n||_p^p
                          <=(2R)c_+^p ||m||_p^p.                (NGIA4.2)

These give the asserted fixed-p equivalence, including the exact factor
from the finite receiving interval.

For UI from n to m, use product target sets and the lower bound. For UI
from m to n, for every product-space Borel E and every M>0,

    integral_E n <=c_+[M |E|+2R integral_(m>M)m].                (NGIA4.3)

The second term is uniformly small for large M, and then the first is
small for small |E|. The total physical masses are at most the fixed
horizon; the noise masses are at most c_mid times that bound. Thus all
bounded-mass assumptions needed for the stated measure-UI equivalence
are present.

## NGIA5. Positive entropy comparison

Let `Phi(z)=z log_+ z`. The elementary inequality

    Phi(cz)<=c Phi(z)+c log_+(c) z,  c>0,

and monotonicity of Phi imply

    integral n log_+ n
       <=(2R)c_+ [integral m log_+m
                              +log_+(c_+) integral m],

and, using `m<=n/c_-` and integrating in y,

    integral m log_+ m
       <=[1/(2R c_-)] [integral n log_+n
                              +log_+(1/c_-) integral n].        (NGIA5.1)

Hence finiteness and uniform boundedness of the positive LlogL quantities
are equivalent up to the fixed constants and bounded masses, exactly as
claimed. No assertion about an uncontrolled negative entropy on an infinite
age-position domain is needed.

## Conclusion

NGE is a valid two-sided comparison of middle-noise occupation with the
original projected spatial occupation. It confirms that current-interval
Gaussian velocity regularization alone cannot establish new spatial UI,
Lp or positive-entropy bounds. A bound obtained using additional stable
dynamics would transfer through these comparisons, but none is proved
in the reviewed source or this audit.
