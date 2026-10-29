# Independent relative clocks cannot close onto the focal principal row

Date: 2026-10-29. Author: `/root/coupling`.
Status: complete scoped algebraic obstruction; independent audit requested.
This rules out a particular exact or uniformly small-annular-error
transplant of the single-line focal construction to two independent
copies. It does not rule out independent-pair crossing mechanisms.

Sources: RCG, `coupling_reciprocal_clock_generator.md`,
`eb05e2790378d92ae58269a5194d84d2825a52e3`; SEC,
`trace_smooth_shell_endpoint_cone_carrier.md`,
`368f441dc47a034c7d94047e6997b9e4fa907087`; ASH,
`trace_all_orders_singular_line_hitting.md`,
`4c695d135f9940f65d825d140fac0874a66daa90`.
The exact formulas, including the focal clocks, were read again.
The separate independent terminal-difference construction IDC is
`coupling_independent_focal_difference_carrier.md`,
`9537a91f6c15ecbd1ba555b9fb70d34ce317f98e`; it does not identify an
actual meeting-time law.

## RSL1. The own-state sum in the relative generator

Let two independent d=1 actual kinetic processes have own-state even
rows k_i(t,x_i,v_i,w), i=0,1, with fixed stable bounds. Set

    S=X_1-X_0,       W=V_1-V_0,

and stop in a region W>0 bounded away from zero. In their joint actual
filtration the relative velocity row is

    K_rel(w)=k_1(t,x_1,v_1,w)+k_0(t,x_0,v_0,-w).

It is even. This identity follows directly by adding the independent
jump generators; simultaneous nonzero jumps have zero compensator.
The hidden center and the two individual velocities remain in its
state dependence.

Use S as clock and r=1/W as reciprocal velocity. RCG gives the
linearized principal reciprocal row

    a_pr(z)=r^(1+2sigma)
             [k_1(t,x_1,v_1,-z/r^2)+k_0(t,x_0,v_0,z/r^2)].

This is the principal row used in ASH, not an assertion that the exact
nonlinear reciprocal receiving row has no remainder. For this principal
row to equal a prescribed target a(S,t,r,z) POINTWISE on an open product
of the two original states, it is necessary that, for every raw mark w,

    k_1(t,x_1,v_1,w)+k_0(t,x_0,v_0,-w)
       =F_w(x_1-x_0,v_1-v_0),                         (RSL1.1)

    F_w(s,W)=W^(1+2sigma) a(s,t,1/W,-w/W^2).

The equality is required before any conditional averaging over a hidden
center. That restriction is the scope of this note.

## RSL2. Exact separability forces an affine difference function

Let B_i be nonempty open convex boxes in R^2. Suppose locally integrable
functions satisfy

    q_1(z_1)+q_0(z_0)=F(z_1-z_0)  a.e. on B_1 x B_0.  (RSL2.1)

Then F is affine almost everywhere on the open convex difference box
B_1-B_0. Moreover q_1 and q_0 are affine almost everywhere on their
boxes, with opposite linear parts.

Indeed every mixed derivative in a z_1 coordinate and a z_0 coordinate
annihilates the left side. On the right it is the negative of the
corresponding Hessian entry of F, pulled back by the difference map.
Its vanishing on the product implies its vanishing locally at each
difference point: choose a small product neighborhood realizing that
point and test in difference and center coordinates with a center
test of integral one. Thus D^2F=0 on the connected difference box.
A locally integrable distribution with zero Hessian there is affine.
Substitution in RSL2.1 and Fubini give the assertions for q_i.

An elementary quantitative version needs no derivatives. At four
corners obtained by changing only the first and only the second state,
the mixed rectangular difference of q_1+q_0 is exactly zero. Hence if
its uniform error from F is at most eta, then the corresponding mixed
rectangular difference of F has magnitude at most 4eta. The same
conclusion applies with an essential supremum whenever F is continuous
on the neighborhood used: Fubini supplies good corners, and limits
recover the desired ones.

Already a pure scalar reciprocal baseline a=a0 would demand
F_w(s,W)=a0 W^(1+2sigma), which is not affine on any positive W interval.
The next estimate is stronger: fine focal oscillations retain a fixed
annular mismatch on any fixed, however narrow, pair of velocity cones.

## RSL3. Fine focal shells have an order-one rectangular defect

Use SEC's fixed smooth nonnegative even rho, nonzero on some positive
interval, and its scales

    n_j=N0 B^j,       M_j=n_j^(1/(1+sigma)),
    tau_j=M_j^(-sigma),       Q=M_(j+1)/M_j>2,
    m_j(s)=n_j[tau_j-((s-H) mod tau_j)].

Fix a physical time t, any open position intervals for x_0 and x_1,
and any open bounded velocity intervals I_0,I_1 with all differences
W=v_1-v_0 in a fixed compact positive interval. All constants below
may depend on fixed interior subintervals, a0, epsilon, and rho, but
not on j. The desired principal-row inverse is

    F_w(s,W)=W^b [a0+epsilon sum_l
            cos(n_l t+m_l(s)/W)rho(M_l w/W^2)],
    b=1+2sigma.                                      (RSL3.1)

Choose an interior difference position s_j at the middle of a j-cycle,
so m_j(s_j)=M_j/2. Such choices lie in any fixed open difference-position
interval for all large j because tau_j tends to zero. Choose compatible
individual positions with room inside their intervals. Fix an interior
velocity difference W_* with compatible individual velocities.

There exists W_j=W_*+O(M_j^(-1)) such that

    n_j t+m_j(s_j)/W_j is in 2pi Z.

To see this, choose the integer nearest
(n_j t+m_j(s_j)/W_*)/(2pi) and solve for W_j. The denominator differs
from m_j(s_j)/W_* by at most pi and remains positive for large j.
Put

    h_j=pi W_j^2/m_j(s_j)=O(M_j^(-1)).

Choose individual velocities with difference W_j, and increase EACH
of them separately by h_j. The four relative differences are

    W_j,       W_j+h_j,       W_j-h_j,       W_j.

All four individual states stay inside their fixed intervals for
large j. At the shifted differences the j-phase changes by

    m_j/(W_j+h_j)-m_j/W_j=-pi+O(M_j^(-1)),
    m_j/(W_j-h_j)-m_j/W_j= pi+O(M_j^(-1)).

Its central cosine is one and both shifted cosines are
-1+O(M_j^(-2)).

Choose a fixed compact interval [zeta_a,zeta_b] inside (1,2) where
rho>=rho_*>0, and use the whole raw-mark subannulus

    E_j={w=zeta W_j^2/M_j : zeta_a<=zeta<=zeta_b}.

At the shifted velocity differences the profile argument is
zeta W_j^2/(W_j+-h_j)^2=zeta+O(M_j^(-1)), uniformly on this interval.
No other shell is active there for large j, since Q>2. The baseline
central second difference is O(M_j^(-2)). Consequently, uniformly for
w in E_j,

    2F_w(s_j,W_j)-F_w(s_j,W_j+h_j)-F_w(s_j,W_j-h_j)
       =4epsilon W_j^b rho(zeta)+O(M_j^(-1))
       >=c epsilon>0                                  (RSL3.2)

for all sufficiently large j. The constants in the final inequality
are fixed after the cones and profile are fixed. No numerical probe
or unproved asymptotic sign is used here.

## RSL4. Uniform and annular L1 approximation consequences

For ANY pair of own-state rows, even if chosen separately for each j,
let error(w) at a pair of states be its sum in RSL1.1 minus F_w. The
own-state sum has zero mixed rectangular difference. RSL3.2 therefore
implies

    sum_(four corners) |error(w)| >= c epsilon,
                         every w in E_j.              (RSL4.1)

In particular the uniform coefficient error on this fixed product
of cones cannot tend to zero with the shell index. This remains true
however narrow the fixed open cones were chosen in advance.

The stable mark mass of the whole subannulus is comparable to M_j^sigma:

    int_(E_j) |w|^(-1-sigma)dw
       =(M_j/W_j^2)^sigma
                       int_(zeta_a)^(zeta_b) zeta^(-1-sigma)dz.

Integration of RSL4.1 gives

    max_(four corners) int_(E_j)|error(w)|nu(dw)
                            >=c epsilon M_j^sigma.    (RSL4.2)

Thus the normalized annular L1 error, multiplied by M_j^(-sigma),
is bounded below. This prevents paying this particular transplant by
a uniform vanishing absolute mark-error bound over one microscopic
focal cycle. It is not a lower bound for the response of every smooth
test, which would require controlling cancellation separately.

The same conclusions hold for essential uniform bounds in state/mark.
To verify this without selecting exceptional representatives, vary
s_j in a small interval where m_j is between, for example, M_j/3 and
2M_j/3; choose a nearby phase and h_j so the strict defect in RSL3.2
persists. Vary the position and velocity lifts in interior intervals.
The defect then holds on an open set of these parameters. Fubini
allows all four sampled state/mark corners to avoid any prescribed
product null exceptional set simultaneously. Integrating first in
marks gives the essential version of RSL4.2.

## RSL5. What remains possible

The obstruction concerns exact closure, or uniformly vanishing annular
L1 approximation, of the specified reciprocal focal principal row by
two independent own-state kernels on an open product. It allows the
two kernels to be different; requiring one common original kernel
does not remove the obstruction.

It does NOT exclude a useful conditional relative generator obtained
by averaging hidden center variables, a process that retains those
variables, a different target row, a test-specific cancellation, or a
nonclosed independent-pair crossing construction. Nor does it turn
the independently singular terminal-time differences in IDC into a
meeting-time conclusion. No failure of the authoritative Holder
estimate follows from this algebraic result.
