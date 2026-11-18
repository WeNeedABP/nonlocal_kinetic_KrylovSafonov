# The raw receiver equation pays finite marks but leaves a genuine inner-mark defect

Date: 18 November 2026 UTC. Author: `/root/alternative`.
Identifier: **RRT31**, version 1.
Status: proved source-sensitive finite-mark reduction and an explicit
pointwise diagnostic. The native spatial covariance remains open.

This tests the raw compact-velocity averaging route suggested by RSD31.
It keeps the ORIGINAL equation row at every receiving velocity. The
finite receiving marks are paid by the actual sender's absolute paired
curvature. Arbitrarily small marks at those receivers are not paid by
that argument; an explicit smooth velocity test shows why a uniform
pointwise extension would be false even with a balanced sender equation.

## 1. Exact equation and the two different rows

The source inputs are RSD31 v2,
`alternative_raw_spatial_decoder_curvature_payment.md`,
`7b16e55cb77dec90364c72eb79e4cc06d76b359c`, and NFC31 v1,
`native_common_fold_strict_curvature_near_cap.md`,
`56d129073524b79e267918b34ce2af341689fe97`.
The complete STE source used below is
`research/legacy-root/notes/2026-10-27a/sharp_temporal_extension_of_same_time_profiles_20261027a.md`,
`a1de247bcedcfc1a67087f94cacc7252ab3a76b2`.

At an original classical reflected-profile stage write

    (T+L_k)W=e_j,  T=partial_t+c.grad_x,
    L_k W(t,x,c)=1/2 integral k(t,x,c,w)delta_w^2 W(t,x,c)nu(dw),
    k(t,x,c,w)=k(t,x,c,-w),   lambda<=k<=Lambda.          (RRT1)

Here k is the ORIGINAL equation row, evaluated at receiving velocity c.
The original actual CPB/NFC sender law has its own common sign-control
row q and pays the sender work `A_W(t,X,V)`. No source estimate on that
law is assigned to the point `(t,X,c)` merely because c is a receiver.

For a fixed smooth compact velocity probability chi put

    g_raw=integral chi(c)W(c)dc,
    m_chi=integral c chi(c)W(c)dc,
    R_chi=integral chi(c)L_k W(c)dc.

Direct integration of the unchanged equation gives

             partial_t g_raw+div_x m_chi=-R_chi+e_chi,
             e_chi=integral chi(c)e_j(t,x,c)dc.           (RRT2)

At each fixed classical stage these are literal identities, with the
full original receiving operator and its actual residual. The outer
nonlinear clipping of RSD is not differentiated in this formula.

For a live fixed-M sender, RSD's raw pairing also gives

    |g_raw-I|+|m_chi-(integral c chi(c)dc)I|
      <=C_(M,chi)[A_W(t,x,v)+|W(t,x,v)-I|+alpha]+o_j(1).
                                                            (RRT3)

In particular a centered chi makes the raw flux itself small on the
ACTUAL source occupation. This is a value bound, not a bound on its
spatial derivative or on `R_chi`.

## 2. A receiving L1 bound on every fixed compact

Fix a compact receiving ball B_R and a live sender `|v|<=M`. The raw
compact range of RSD applies to all c in B_R and their reflections
`2v-c`. For either original bit I it gives

    |W(c)-I| <= |delta_(c-v)^2 W(v)|
                  +2|W(v)-I|+C_(M,R)alpha+o_j(1).

After integration, the lower bound of the stable weight on this fixed
receiving region gives

    integral_(B_R)|W(c)-I|dc
       <=C_(M,R)[A_W(v)+|W(v)-I|+alpha]+o_j(1).         (RRT4)

All variables t,x are the original sender's physical t,x. The estimate
does not integrate against a receiving law or assume a receiving
equation estimate.

Let `0<epsilon<=1` and `L>=1` be fixed, and restrict the receiving
operator in RRT1 to `epsilon<=|w|<=L`. Since chi is compact, every c
and c+-w in this integral lies in one fixed ball B_R. Positivity,
`k<=Lambda`, and Tonelli give

    |R_chi^[epsilon,L](t,x)|
       <=C_(M,chi,L) epsilon^(-sigma)
             [A_W(t,x,v)+|W(t,x,v)-I|+alpha]+o_j(1).
                                                            (RRT5)

For example, the receiving term after changing variables to u=c+w
has density

    integral chi(c) 1_(epsilon<=|u-c|<=L)|u-c|^(-d-sigma)dc
                           <=C_chi epsilon^(-sigma),

and is supported in B_R. The two other terms are bounded in the same
way. There is no derivative of the rough receiving row k.

Integrating RRT5 over the original NFC law stopped at RSD's fixed-M
exit, its actual curvature and clipped-bit budgets yield

    E integral_alive |R_chi^[epsilon,L](t,X_t)|dt
                   <=C_(M,chi,L) alpha epsilon^(-sigma)+o_j(1).
                                                            (RRT6)

One first sends j to infinity for fixed alpha, epsilon, L, M. In
particular `epsilon=alpha^gamma`, `0<gamma sigma<1`, pays every fixed
outer receiving range with a vanishing error. This is a genuine
same-source estimate; it does not replace k by q or change the law.

## 3. Exact full-tail version under the inherited global range

For completeness, the far-tail interface can be stated exactly.
Suppose the actual field at the use point has the global STE6 range
on the fixed physical compact,

    dist(W(t,x,c),[0,1])
      <=C_M alpha [1+log(2+|c|)](2+|c|)^alpha,
    0<alpha<=alpha_0<sigma.                              (RRT7)

This is the exact sharp-profile statement of STE6. At a finite
classical stage it may be used only with its actually retained global
range/cutoff error, not merely with local convergence on compacts.

Put `omega_v(c)=(1+|c-v|)^(-d-sigma)`. Applying the raw pair estimate
with the two range debits at c and 2v-c and integrating gives

    integral omega_v(c)|W(c)-I|dc
           <=C_M[A_W(v)+|W(v)-I|+alpha].                (RRT8)

The curvature term is bounded because `omega_v(c)<=|c-v|^(-d-sigma)`.
Both range terms are integrable uniformly for alpha in a fixed range
strictly below sigma. This explicitly pays the reflected remote tail.

The truncated stable kernel obeys the elementary convolution bound

    integral chi(c)1_(|u-c|>=epsilon)|u-c|^(-d-sigma)dc
       <=C_(chi,M)(1+epsilon^(-sigma))omega_v(u).       (RRT9)

On a compact u region use the total truncated mark mass; outside twice
the receiving support use comparability to `|u-v|^(-d-sigma)`.
Hence, under RRT7, (RRT5)--(RRT6) hold with L=infinity and constants
independent of an outer cutoff. This is the exact condition under which
the positive reduction leaves only the receiving marks `|w|<epsilon`.
No unverified global tail estimate is inferred from a compact native
limit. The fixed-L statement of Section 2 needs no such extra passage.

## 4. Small receiving marks cannot be paid pointwise by sender curvature

Here is a direct diagnostic at one time and one spatial point, in d=1.
Fix any strict contrast `0<lambda<Lambda` and any `0<sigma<2`.
Take a smooth nonnegative bump b supported in (2,4), equal to one
on a neighborhood of a fixed interval J. Take a nonnegative smooth
probability chi compactly supported in J, positive on a subinterval.
Take another nonnegative nonzero bump a supported in (5,6). Define

    c_N = [integral b(v)(1+cos(Nv)) |v|^(-1-sigma)dv]
                /[integral a(v)|v|^(-1-sigma)dv],
    W_(epsilon,N)(v)
       =epsilon[b(v)(1+cos(Nv))-c_N a(v)].             (RRT10)

The constants c_N remain bounded and positive for large N. This is a
smooth compactly supported field with `W(0)=0`, `|W|<=C epsilon`,
and

    integral W(w)|w|^(-1-sigma)dw=0,
    A_W(0)<=C epsilon.                                 (RRT11)

Thus the constant original row gives the EXACT balanced equation
`L_k W(0)=0` at the sender; the field can be taken stationary in t,x
there. Its absolute paired work at that sender is small.

Write `kbar=(lambda+Lambda)/2` and `delta=(Lambda-lambda)/2`. At all
receivers c other than zero choose

    k(c,w)=kbar+delta sign(delta_w^2 W(c)),
    k(0,w)=kbar.                                       (RRT12)

The row is Borel, increment-even, and lies in the SAME fixed interval
`[lambda,Lambda]`. It keeps the sender balance in RRT11. Nevertheless

    integral chi(c)L_k W(c)dc
      = kbar integral W(c)L_1 chi(c)dc
                   +(delta/2) integral chi(c)A_W(c)dc
      >=c delta epsilon N^sigma-C epsilon.             (RRT13)

The constant-row term is `O(epsilon)` by its symmetric integration by
parts against the fixed smooth chi. For the positive term restrict to
`pi/(2N)<=|w|<=pi/N`, with c in an inner part of J. There b=1 and a=0,
so

         delta_w^2 W(c)=2epsilon cos(Nc)[cos(Nw)-1].

The receiving-mark integral is at least
`c epsilon N^sigma |cos(Nc)|`; integration on the fixed positive
chi region gives the claimed lower bound for all large N.

This diagnostic can also retain a coefficient-one velocity sharp
modulus for a vanishing native exponent. Uniformly for small alpha,

    [W_(epsilon,N)]_(C^alpha_v)<=C epsilon(1+N^alpha).

Set `epsilon=alpha` and take integers `N` comparable to
`alpha^(-1/(2alpha))`. Then that seminorm is at most `C sqrt(alpha)`,
hence at most one for small alpha, while
`alpha N^sigma` diverges. The raw compact range, sender balance, and
sender absolute-curvature bound all remain as above.

Consequently a bound of the form

    |R_chi(t,x)|<=C[A_W(t,x,v)+|W(t,x,v)-I|+alpha]

cannot follow from just these pointwise data, even with a balanced
sender equation and the velocity sharp modulus. The positive response
comes from receiving marks of size `1/N`; this is precisely the region
removed by RRT5.

This is NOT a native full profile, an ancient solution, a common
two-anchor construction, or an actual kinetic-law counterexample.
In particular it does not satisfy the unchanged equation at every
receiving velocity. A successful use of that full equation could still
rule out its mechanism; it must use the missing receiving evolution,
not infer the false pointwise domination.

## 5. Remaining executable interface

The raw equation offers a small actual-source flux and a paid finite
receiving-mark term. The remaining inner receiving response may have
arbitrarily large instantaneous size under the pointwise constraints.
Integrating RRT2 against the rough actual spatial occupation does not
automatically fix this: integration by parts also differentiates that
occupation. A smooth observer test does not remove the additional
measure multiplier. A new argument must exploit the true receiver
evolution, or retain and estimate that exact joint transport term.
