# Joint hinge loss: complete actual current, covariance copy and raw optimizer

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **HCC37**.
Status: proved finite-stage identities and exact sourcewise reduction;
independent audit requested. A joint convex receiving term is obtained,
but its comparison with the actual removed covariance copy is not proved.
The unrestricted target remains open.

## 1. Exact sources and the reason to change the objective

Read FBO37, `potential_filtered_brier_overlap_complete_current_and_endpoints.md`,
exact `166b2fe9a732d3364fcf53deaa3ccc0375588b5e`, and its audit
`ee5e61683cc9106571fe60f153240ece1652e315`; FSL37,
`836c321104cd17a642b13a2b1773b20de99a2913`; HSL37,
`potential_joint_hinge_actual_slo_law.md`, exact
`7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5`; ACK37,
`65edddc55ca7611ab0347c268f35e01bee519765`, with audit
`180f7bec6c85dc42b0d7a0f07577844bc0e0fd02`; and LCR37,
`44c7965836df1fca48009bf2cc528c8b69e82d26`.
The full inherited NFR35 source
`458d6c63c06528355ea2416674d9b95c0b6781ea` and matching audit
`dced7109b138086682bf3147b731bcb1a5807614` were read, as were RTO35
`b892602da21bb595d11a16dc13a3cc885e57455c` and audit
`caab12ddf955da4c6ca0d67e6c979a8bfb7967ba`, and SLO35
`4ffe43a1adbaaf37816e643bd8aa0240c35c258b` with audit
`21e5fcde59d9c83bca164248e8b13dd51f7f8cb8`.

The fixed-filter Brier loss in FBO has a product of a squared height
amplitude and a squared decision error. That product is not jointly
convex. Here the cutoff depends affinely on the decision BEFORE
squaring. The resulting loss is jointly convex in the actual heights
and the decision, while retaining compact low-height activity.

Only the unweighted Gaussian observer is used in the main statement.
No corrected-kernel product or mass current is silently omitted.

## 2. One actual law and one old decision

Fix a terminal T, positive observation-age band, classical native cap
stage, symmetric controlled annulus E, and source slack eta. Let

    h_i=f_i+u>=0, 0<=f_i<=H, max(f_0,f_1)=H,
    A_q h_i+delta_src J_i<=-eta,
    J_i=(1/2)int |delta_w^2 f_i|nu(dw).                  (H1)

The buffer is the genuine common future buffer. Choose u_0<L<H/2.
Let q_*=a+r_*1_E be the actual common row from HSL, with 0<a<b,
0<delta_src<=a and 0<=r_*<=Q=b-a. It is independent of realized
observer N, and optimizes the RAW averaged test below on its own
actual marginal mu_t. The full constant-a stable background remains.

Put s_0=1, s_1=-1 and, for theta in [-1,1], define

    x_i(h,theta)=1-h_i/L-s_i theta,
    p_i(h,theta)=(x_i(h,theta))_+,
    phi(h,theta)=p_0(h,theta)^2+p_1(h,theta)^2.           (H2)

Since H+u>2L, at most one slot can be active at any source, even
as theta varies over its entire interval. In particular 0<=phi<=4,
and

    phi_(h_i)=-2p_i/L, phi_theta=2(p_1-p_0).             (H3)

For one positive Gaussian K=K_Gamma from the actual RTO observer,
let theta(y) minimize int K(y-z)phi(h(z),theta)mu(dz). The actual
positive entrance masses of (1-h_i/L)_+^2 remain positive by HSL.
Consequently the minimizer is unique, interior, and obeys

    int K(y-z)[p_1(z,y)-p_0(z,y)]mu(dz)=0.               (H4)

Define

    F_Gamma=int dy int K(y-z)phi(h(z),theta(y))mu(dz),
    Psi_Gamma(z)=int K(y-z)phi(h(z),theta(y))dy,
    Abar(z,w)=E_N delta_w^2 Psi_Gamma(z).                (H5)

Every occurrence of a receiving height or shifted decision below is
literal. The same old theta is used until a finite observer-copy
adaptation is explicitly displayed. No posterior measure is declared
to be a physical law.

## 3. Exact full joint Bregman increment

For the scalar positive-part square define

    B_+(x',x)=(x'_+)^2-(x_+)^2-2x_+(x'-x).

An elementary complete identity, including threshold crossings, is

    B_+(x',x)=(x'_+-x_+)^2+2x_+(-x')_+>=0.              (H6)

Indeed, when x<=0 both the sender derivative and x_+ vanish; when
x>0, substitute x'=x'_+-(-x')_+. Thus no Taylor remainder or
uncontrolled large-height receiver is discarded.

For a physical mark w write L_t w for its translation in the common
free chart, h'=h(z+L_t w), theta'=theta(y+L_t w), and

    D_joint(z,y,w)=sum_i B_+(x_i(h',theta'),x_i(h,theta)). (H7)

The exact affine-chain identity is

    phi(h',theta')-phi(h,theta)
       =sum_i phi_(h_i)(h,theta)Delta h_i
                     +phi_theta(h,theta)Delta theta+D_joint. (H8)

All derivatives in H8 are at the SENDER. D_joint contains both the
nonnegative receiving hinge squares and the additional term incurred
when a positive sender hinge crosses into a negative raw receiver.

## 4. Complete physical current and the exact weighted decision term

Use output translation in each physical receiving term:

    Psi_Gamma(z+L_t w)
       =int K(y-z)phi(h(z+L_t w),theta(y+L_t w))dy.

The old decision's material variation drops out by H4. Applying H8
first on finite symmetric mark annuli proves

    Physical_current(q)
      =S_q+B_q+W_q,                                    (H9)

    S_q=-(2/L) int mu(dz)int K(y-z)
                                  sum_i p_i A_q h_i dy,
    B_q=int mu(dz)int K(y-z)dy int q(z,w)D_joint nu(dw),
    W_q=int mu(dz)int K(y-z)phi_theta(z,y)dy
                                           int q(z,w)Delta theta nu(dw).

The ordering in W_q is notation for the joint z,y,w integral: its
decision increment depends on y and w. Under the actual constraints,

    S_q >= (2/L) int mu(dz)int K(y-z)
                           sum_i p_i(eta+delta_src J_i)dy>=0. (H10)

The source coefficients in H10 are the first powers p_i, not fixed
filter squares or posterior probabilities substituted for them.

For a constant row a, the linear decision term in H9 vanishes
exactly by H4 at EACH output y and mark w. Consequently, for
q=a+r1_E,

    Physical_current(q)=S_q+a B_1+B_r+W_r,
    a B_1>=0, B_r>=0,                                 (H11)

where the remaining linear term has the legitimate paired form

    W_r=(1/2) int mu(dz)int K(y-z)phi_theta(z,y)dy
                                 int_E r(z,w)delta_w^2 theta(y)nu(dw). (H12)

The linear term cancels for a constant row, not for a source-dependent
row. It is not replaced by a posterior-resampled physical history.

For the constant floor, finite annuli give a nonnegative Bregman
representation and hence a monotone full-mark limit. At a fixed
classical stage and positive age, the raw backprojection has the
usual bounded source second differences: differentiating its
convolution in the source variable differentiates K and the bounded
C^{1,1} hinge composition, with the old theta held fixed. The full
stable current and the source term are therefore legitimate. This
identifies the full floor limit with H11. The controlled term W_r
is on the declared finite annulus. A later annular exhaustion must
retain the complete combined current; no separately uncompensated
small-mark linear integral is asserted to converge for sigma>=1.

## 5. Literal covariance removal and its favorable finite adaptation

For a positive variance addition b let K_b be the actual receiving
Gaussian and theta_b its new minimizing decision on the SAME prior
and heights. Set

    D_b=int dy int K_b(y-z)
                  [phi(h(z),theta(y))-phi(h(z),theta_b(y))]mu(dz).

The new decision's Euler equation implies the exact nonnegative form

    D_b=int dy int K_b(y-z)
                  sum_i B_+(x_i(h,theta),x_i(h,theta_b))mu(dz)>=0. (H13)

Thus

    F(K_b)-F(K)
       =int mu(dz)int [K_b-K](y-z)phi(h(z),theta(y))dy-D_b. (H14)

The loss is bounded by four, so |F(K_b)-F(K)|<=4||K_b-K||_1
and D_b<=8||K_b-K||_1. The usual Gaussian norm estimate
||K_b-K||_1<=C min(b kappa^2,1) makes the full sigma/2-stable
variance measure integrable at every positive age. Finite observer
truncations give the identity before this limit.

Let C_t be RTO's literal capped covariance-addition operator. Its
cap belongs to the boundary mark's own time, and no retained future
mark is resized. The complete averaged actual derivative is

    Fbar'(t)=E_N[S_q+B_q+W_q
                    -int mu(dz)int C_tK(y-z)phi(h,theta)dy+D_copy],
    D_copy=int variance_intensity(db) D_b>=0.            (H15)

All physical source terms, true receiver values, the entire removed
copy and its adaptation remain in H15.

## 6. The copy is bounded by the full frozen-height decision energy

Define the frozen-SENDER-height decision Bregman current

    P_theta=int mu(dz)int K(y-z)dy int nu(dw)
       sum_i B_+(x_i(h(z),theta(y+L_t w)),x_i(h(z),theta(y))). (H16)

This is nonnegative. Common Gaussian convolution increases F: at
each new output, minimization after mixing cannot beat the mixture
of separately minimized costs. Hence F is increasing in positive
covariance additions. The old decision, shifted by a centered
Gaussian mark W, is a legal trial for the enlarged experiment, so

    0<=F(Gamma+Cov(L_tW))-F(Gamma)
       <=int Law(W)(dw) int mu(dz)int K(y-z)
             [phi(h(z),theta(y+L_t w))-phi(h(z),theta(y))]dy. (H17)

The old Euler identity removes the linear decision increment on
the right. Positive Gaussian subordination therefore bounds the
UNCAPPED variance-addition current of intensity c by c P_theta.
For each variance mark the capped covariance addition is smaller
in the positive-semidefinite order, so the SAME upper bound holds
for the actual capped observer. This comparison is at fixed Gamma,
then averaged over its genuine independent law.

H17 is useful but does not show that a B_1 pays c P_theta. The
joint Bregman and the frozen-height decision Bregman are different.

## 7. A real missing reserve, not a consequence of joint convexity

In an active hinge region, its joint Bregman is exactly

    (Delta h_i/L+s_i Delta theta)^2.                    (H18)

The frozen-height decision Bregman there is (Delta theta)^2.
Taking Delta h_i/L=-s_i Delta theta makes H18 zero while the
decision increment remains nonzero. Opposite signed receiving
increments can have zero paired height curvature as well. Thus
there is no positive universal scalar constant kappa for

    D_joint >= kappa D_theta

under only the hinge algebra and height bands. This is a scalar
diagnostic, not a native-history counterexample and not an assertion
that the INTEGRATED actual source and copy fail to compare.

Any valid reserve proof must use additional source/receiver geometry,
the balanced derivative weights, actual history, or the constrained
optimizer. H11 alone establishes a nonnegative completed constant
floor, not a paid covariance copy or a near-full decision reserve.

## 8. Exact raw averaged knapsack and a color-preserving comparison

At a phase where some hinge can be active there is one cap i with
h_i<2L. Define the NONNEGATIVE averaged source price

    p=(2/L) E_N int K(y-z)p_i(z,y)dy,
    d(w)=delta_w^2 f_i(z),
    c=C+eta-delta_src J_i-Yf_i-aL_1 f_i,
    V(c)=sup_{0<=r<=Q, int_E r d dm<=c} int_E r Abar dm,
    m=nu/2 on E.                                      (H19)

The inactive cap constraint is automatic since delta_src<=a.
With u'=-C-2eta, exact material completion gives the physical
averaged current at this source as

    a int (Abar+p d)dm_full+p delta_src J_i+p eta+[p c+V(c)]. (H20)

The full-floor integral includes every physical mark; the controlled
value uses only E. Here the height price p was averaged BEFORE
optimization. The exact signed fractional-knapsack identity is

    p c+V(c)
      =sup_r {int_E r(Abar+p d)dm+p(c-int_E r d dm)}
      =inf_{rho>=p} {rho c+Q int_E(Abar+p d-rho d)_+dm}. (H21)

The signed p c term and the lower multiplier constraint rho>=p
must both be retained. HSL maximizes the raw Abar, not Abar+p d.
Neither covariancewise optimization nor a new physical law is used
in H20--H21.

The explicit feasible comparator is unchanged from LCR:

    r_c=0 if c>=0;
    r_c=(-c/N_E)1_{d<0} if c<0,
    N_E=int_{E,d<0}|d|dm.                              (H22)

Feasibility gives -Q N_E<=c, so H22 is defined, lies in the same
box, and saturates the active constraint when c<0. Raw actual
optimality compares the complete averaged current with q_c=a+r_c
on the SAME actual prior, keeping the material and copy fixed.
No Dynkin formula is applied to the comparator law.

If H>4L, every source with nonzero hinge price has f_i<2L<H/2.
On a selected negative-height mark,

    f_i(z+L_t w)+f_i(z-L_t w)<2f_i(z)<4L<H.             (H23)

Both receivers therefore have the same active cap i. The wrong
hinge remains zero at both receivers. The own hinge may cross its
decision-dependent threshold, and H6 retains that full crossing.

At a source where both h_i>=2L, phi and both height derivatives
vanish for every output decision. Psi(z)=0 and its raw receiving
second difference is nonnegative. Such sources contribute no
negative source term or negative sourcewise copy term; their true
incoming hinge births remain in the full current. They cannot be
discarded from the actual law or its feasibility constraints.

## 9. A strictly convex decision variant and its stated limitation

For a fixed epsilon>0 one may instead use the NEW source loss

    phi_epsilon(h,theta)=phi(h,theta)+epsilon theta^2

and subtract the constant epsilon from its integrated minimum.
This is a different objective and in general has a different law
and decision. Its scalar joint Bregman obeys

    D_joint,epsilon>=epsilon(Delta theta)^2,
    D_theta,epsilon<=(1+epsilon)(Delta theta)^2.         (H24)

The upper bound uses that at fixed sender heights at most one
hinge slot can ever be active on theta in [-1,1]; its derivative
is 2-Lipschitz. Thus this variant has the honest finite-mark
reserve fraction epsilon/(1+epsilon), and an observer intensity
no greater than a times this fraction is paid by its constant
floor using H17. No extra height curvature is assumed.

This does not finish the variable-row estimate. The positive loss
whose literal integral enters a crude Gaussian clock is now the
signed functional PLUS epsilon. In addition the balancing equation
becomes int K(p_0-p_1)dmu=epsilon theta int Kdmu; it is no longer
the exact derivative-mass balance H4. Taking epsilon small also
affects any observer chosen at the displayed reserve intensity.
No closing estimate or inheritance of the unregularized hinge law
is claimed for this optional variant.

## 10. Exact current frontier

The new functional has bounded decision, a localized true height
source, a nonnegative complete joint receiving Bregman, a favorable
literal finite-copy adaptation, and an actual raw averaged optimizer.
Its special Euler balance aligns both height-source weights with
the same opposite-label pair, as developed separately by the root.

The remaining obligation is to control the SUM of the weighted
decision term W_r and the actual removed copy by the retained
joint receiving/source terms and an admissible relative clock or
paid error. One cannot infer that comparison from joint convexity,
from a frozen-height copy bound alone, or from a posterior pair
treated as an actual kinetic history.
