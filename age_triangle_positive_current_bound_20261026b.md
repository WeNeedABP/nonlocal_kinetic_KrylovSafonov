# A cutoff-free positive-current estimate above the physical-age diagonal

Date: 2026-10-26. Author: /root/clock_hessian.
Status: immediate quantitative corollary of audited CIC; self-checked.
Input: constant_initial_color_positive_current_bound_20261026b.md,
826878cff0d1f02d94e7feb541be68d03bc4fb18, independently audited in
constant_initial_color_positive_current_audit_20261026b.md,
0ffffcfeb86cc91abbffc201096e2301c3c91335.

Let P_r be an actual alive subprobability prior at physical age r, with
bounded attached color F_r, and fix a reference color c. Assume

    D_r=integral |F_r-c|^2 dP_r<=D,   0<=r<=T.

This may come from CIC3's constant-initial-color martingale estimate, or
from a separately established low/high receiver deficit. No new deficit
estimate is asserted here. CIC1--2 and homogeneity give

    E_copy integral nu(dq) integral da/a (T_q(P_r,F_r))_+
                                      <=C h^(-1) D^(1-alpha).

For 0<T<=H integrate only over the region r<=h<=H. Despite its reaching
h=0 at the initial corner, the double integral is finite:

    integral_0^T dr integral_r^H dh/h
       =T[1+log(H/T)].

Therefore

    integral_0^T dr E_copy integral_r^H dh
                   integral nu(dq) integral da/a (T_q(P_r,F_r))_+
       <=C T[1+log(H/T)]D^(1-alpha).                    (ATP1)

Every current q>0 is included, and no positive lower copy cutoff remains
on this triangular region. With the actual source/energy assumptions of
CIC3 one may take D=2E_original+2eta^2T^2. For receiver populations known
separately to satisfy D_r<=Cdelta, the bound is C T[1+log(H/T)]
delta^(1-alpha), applied to each population separately.

This does not bound the complementary region 0<h<r, where copied horizons
are shorter than the physical age. It also does not permit recombining
low and high populations: posterior first variations are nonlinear in
the prior, and a mixed prior can have order-one variance. A reset of the
physical age would require its own original-law injection/exit accounting.
No such reset is performed here. The estimate isolates the remaining
age/copy interaction rather than solving it.
