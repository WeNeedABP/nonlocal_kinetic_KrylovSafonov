# Dual-integrability and density-only versions of the CDF label criterion

Date: 2026-10-28. Author: /root/label_rigidity.
Status: corollaries of the independently audited CBL proof. The frozen
CBL source `44a364c240f9dde9970d5954ee3ab927af48729e` is unchanged.

## CDI1. Dual exponents

In CBL1 replace rho,j in L2_loc by

    rho in L^p_loc, j in L^q_loc,
    2<=p<=infinity, 1/p+1/q=1.                         (CDI1.1)

All its other hypotheses and conclusions remain the same. Indeed its
tagged commutator is bounded by

    integral [rho |j-j_epsilon|+|j| |rho-rho_epsilon|],

which tends to zero by duality for finite p, and by the endpoint argument
in CRR3 for p=infinity,q=1. The path commutator additionally contains
B*rho*|rho-rho_epsilon| after localization on sup|V|<=B. It tends to zero
because rho in Lp_loc with p>=2 implies rho in L2_loc. These are the only
two uses of the L2 premise in CBL. The remaining rank-distribution,
absolute-continuity, full-support, quantile, and martingale arguments are
unchanged.

## CDI2. A density bound above L2 pays the current via velocity moments

Suppose p>2 and the whole spatial occupation density rho is locally Lp.
For m>1 let

    P_m(t,x) dx dt=E[|V_t|^m delta_(X_t)(dx)]dt.

This density exists because the mass occupation is absolutely continuous
and the weighted measure is absolutely continuous with respect to it.
Assume its integral is finite on compact time buffers; global finite
velocity moments suffice. Conditional Holder gives pointwise

    |j| <= rho^(1-1/m) P_m^(1/m).                       (CDI2.1)

Set q=p/(p-1). If

    m >= (p-1)/(p-2),

then m>q and q(m-1)/(m-q)<=p. Holder applied to the qth power of
(CDI2.1), on a compact time-space set, therefore proves j in Lq there:

    integral |j|^q
      <= [integral rho^[q(m-1)/(m-q)]]^[(m-q)/m]
                                    [integral P_m]^[q/m] <infinity.

Thus the density condition rho in L^(2+epsilon)_loc alone is sufficient
for CBL whenever all finite velocity moments are available. Actual
bounded-jump laws with compact initial phase data have those moments.

The endpoint rho in L2 alone does not follow from this argument: the
required moment order diverges as p decreases to 2. No density bound of
any of these strengths is inferred for the arbitrary LSP law. This
corollary reduces the sufficient premise to one spatial-density estimate;
it does not provide that estimate.
