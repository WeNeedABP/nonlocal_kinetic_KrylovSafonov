# Compact spatial support does not remove the frozen signed-current obstruction

Date: 2026-10-26. Author:
`/root/clock_hessian/general_prior_passive`.
Status: exact scaling corollary; independent audit requested.

Inputs: ACT `all_current_sizes_canonical_transfer_20261026b.md`
(96a09052429b31d7728bf2a2615fd8f106c8db1d) and PMS
`periodic_multiscale_signed_passive_obstruction_20261026b.md`
(4d94a4a2f1ec40cecd62c046b9c170425386baba).
The latter supplies the positive periodic family required by ACT.

## CPR1. Exact kinetic rescaling of a frozen experiment

Let sigma=2alpha. Start from any compactly supported common-velocity
real prior (Y,0), bounded attached color F(Y), canonical maps T_y, and
finite positive q/h rectangle. For a scale rho>0 define

    D_rho=diag(rho^(1+sigma),rho),
    Y_new=rho^(1+sigma)Y,
    F_new(y)=F(y/rho^(1+sigma)),
    T_new,y(b)=rho T_(y/rho^(1+sigma))(b/rho).             (CPR1.1)

The new map is odd and has exactly the same derivative bounds as the
old map. Put q_new=rho^2 q and h_new=rho^sigma h. Brownian scaling and
the stable kinetic covariance scaling give

    T_new,Ynew(B_(q_new)) law=rho T_Y(B_q),
    C_(h_new) law=D_rho C_h D_rho^T.                      (CPR1.2)

The copied Gaussian observation experiment is therefore the invertible
linear image D_rho of the original one. The posterior and every bounded
first-variation expectation are invariant under that observation change:

    E_copy T_new(q_new,h_new,a)=E_copy T_old(q,h,a).       (CPR1.3)

Meanwhile the parameter measure is unchanged:

    dh_new nu(dq_new)
       =rho^sigma rho^(-2alpha) dh nu(dq)
       =dh nu(dq).                                      (CPR1.4)

Thus the complete signed budget on the correspondingly rescaled finite
rectangle is EXACTLY the original budget.

## CPR2. Kernel comparability and canonical status are retained

If K_y is the original stable-comparable Levy density, the new map pushes
the same reference stable density to

    K_new,y(w)=rho^(-1-sigma)
                 K_(y/rho^(1+sigma))(w/rho).             (CPR2.1)

Consequently the same constants lambda,Lambda satisfy
lambda|w|^(-1-sigma)<=K_new,y(w)<=Lambda|w|^(-1-sigma).
The positive-tail identity, or direct monotone pushforward uniqueness,
shows that T_new is again the canonical map of this kernel. No change
of ellipticity or tail-map normalization is hidden in the rescaling.

## CPR3. Compact-support consequence

ACT produces real uniform interval probability priors of finite length.
Apply the above scaling with rho small enough to place the entire spatial
interval inside (-1/4,1/4). It can simultaneously make the upper copied
horizon and upper current size at most one. The initial velocity is still
zero. Therefore for every R>0 the PMS+ACT frozen obstruction has an
example with

    supp(P) subset (-1/4,1/4) x {0},
    0<h_-<h_+<=1,  0<q_-<q_+<=1,
    integral_(h_-)^(h_+) dh integral_(q_-)^(q_+) nu(dq)
                      integral da/a E_copy T_q > R,

with the same fixed canonical map bounds and kernel ellipticity.
The parameters h_-,q_- may tend to zero across the family. This corollary
does not give a large current on one fixed positive-h rectangle; RCI's
C log(h_+/h_-) estimate is consistent with it.

The construction remains frozen. A compact supported prior and bounded
labels do not supply a classical bounded-source physical solution, and
no conclusion about the repository's target follows from this scaling.
