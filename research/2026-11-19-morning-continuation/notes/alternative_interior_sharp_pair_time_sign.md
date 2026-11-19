# Interior sharp-pair time differentiation has the opposite bound

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **ITS32**, version 1.
Status: exact sign audit of a proposed repair of QAF32. No additional
normalization or original-equation conclusion is asserted.

QAF32, blob `dd612080a9f6c85355ad096caeb410f610eb2e4b`, retains the
mixed zero-age entrance coefficient
`S/alpha=(A^k/k)q^(N-k)p cos(angle(xi,zeta))`. At a zero-age boundary
maximum, this coefficient is nonnegative. One possible repair was to
place the sharp pair at an interior physical time and use the equation
to bound S from above. The available one-sided inequalities give the
opposite bound.

Use the research-time convention of ZBU32 and CPB:

    (partial_t+v.grad_x)W+L_k W=0.

Suppose, at an interior time, the classical function

    W(t,x_1,v_1)-W(t,x_0,v_0)-Phi(x_1-x_0,v_1-v_0)

has a maximum zero, where Phi agrees with the sharp majorant at the
pair. Write xi=x_1-x_0, zeta=v_1-v_0, and

    S=zeta.grad_xi Phi(xi,zeta).

The spatial first derivatives at both anchors equal `grad_xi Phi`.
The same-time derivative of the numerator is zero. Therefore

    S=-(L_(k_1)W(z_1)-L_(k_0)W(z_0)).                (ITS1)

The single-anchor sharp comparisons say, for every full velocity mark,

    delta_w^2 W(z_1)<=delta_w^2 Phi(xi,zeta),
    delta_w^2 W(z_0)>=-delta_w^2 Phi(xi,zeta).        (ITS2)

The second inequality uses the opposite-anchor comparison with the
low anchor perturbed; its sign is essential. If the smoothed comparison
barrier has full absolute stable action at most C alpha, as in the
fixed focused geometry under discussion, ellipticity gives

    L_(k_1)W(z_1)<=C alpha,
    L_(k_0)W(z_0)>=-C alpha.

Consequently ITS1 yields only

                            S>=-2C alpha.            (ITS3)

It supplies no upper bound on the nonnegative QAF coefficient.
Large negative diffusion at the high anchor and large positive
diffusion at the low anchor are both compatible with ITS2 and produce
large positive S in ITS1. An absolute bound on either original
diffusion action would require additional information.

With a bounded equation error, ITS1 gains the difference of the two
errors and ITS3 gains their absolute bound. The direction does not
change. A smooth time weight similarly contributes its actual signed
derivative, not a second diffusion inequality.

In the original forward-time convention `T f-L_k f=h`, the same
calculation has the opposite transport sign. The reflection and time
reversal used to obtain the research law also reverse the relevant
velocity difference, so this does not repair ITS3. A physical-time
extension or removal of a terminal maximizing point cannot by itself
turn the one-sided bounds into absolute diffusion bounds.

The large original curvatures are real receiving/source terms and may
still be useful in a joint doubled argument. This note only excludes
the proposed scalar inference `S<=C alpha` from an interior time
maximum and the individual sharp barriers.
