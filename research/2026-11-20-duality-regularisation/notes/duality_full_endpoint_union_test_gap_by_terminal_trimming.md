# Full-endpoint same-test union dual by trimming only the Taylor estimate

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **UET34**.
Status: exact ordered extension of UCO34. The objective and its actual
tests remain on the COMPLETE source horizon. Only the proof of the
Taylor remainder is split into an early interval and a short terminal
interval. The construction was suggested independently by `/root`;
`/root/native_challenge` and `/root/kinetic_mollification` supplied
complementary earlier-objective/return-swap checks.

Complete inputs: UCO34
**c4f8463fba3cdaf25e23a1486ad0afadf7c4086a**, SCV34
**d1428e7924750c3e4a340ed02be04f51b50b05ec**, NSW34
**6bc2fc1ac33733a9c7648e3db8fc3568e0d1b5c0**, and the complete stopped
source identities in those notes. The UCO earlier-horizon restriction
remains correct as stated in its immutable source; this note proves the
additional endpoint assertion rather than silently changing it.

## 1. An early mass floor follows from the same complete source

Fix alpha, a positive observation age e, the horizon T, allowance d,
and the expanding native source box D_j. Keep the full coercive field
F_i=H_i+P. Let every feasible actual law satisfy the stopped occupation
bound

    sum_i E int_0^T F_i(t wedge exit,Z_(t wedge exit))dt
                                             <=C_H,       (E1)

where C_H=d+C_0 includes the initial and bounded original-source terms.
The same bound follows from the complete weighted source constraint,
chi(t)=T-t. Suppose the literal receiving height at a source-box exit
satisfies F_i(exit)>=c R_j^beta for all sufficiently large j, as supplied
by the flight-frame coercive P. Constants below retain c.

For 0<h<T, E1 implies

    sum_i P(exit_i<=T-h)<=C C_H/(h R_j^beta).        (E2)

Indeed a history exiting by T-h contributes its frozen receiving height
for at least h to E1. No value of a clipped height at the boundary is
substituted for that actual receiving height.

Choose, for example,

    h_j=(C_H/R_j^beta)^(1/2),                       (E3)

once this is below T/2. Then h_j tends to zero and the right side of E2
is O(h_j). At fixed alpha the native box is enlarged until this is less
than half the smaller positive initial cohort mass. EVERY feasible
actual law then retains a uniform positive mass of each cohort on
[0,T-h_j]. This statement makes no lower-mass assertion on the last
interval [T-h_j,T].

## 2. Define the complete objective and complete actual tests

Use UCO's convex union of honest finite-control laws in D_j, the same
strict feasible reference, and the FULL objective

    J(mu)=int_0^T int M(K_t mu_0,K_t mu_1)dy dt,
    M(a_0,a_1)=a_0 a_1/(a_0+a_1).                  (E4)

The observer is the declared triangular stable family, or another
family having UCO's compact-shift comparison uniformly on this finite
time interval. Positivity of a Gaussian alone is not that property.
Choose an actual feasible finite law with

    J(mu)>=J_*(d)-eta.                              (E5)

Its actual quadratic tests are T_0=(a_1/a)^2 and T_1=(a_0/a)^2 when
a=a_0+a_1>0. If both populations are zero, choose T_0=T_1=1/4. This last
choice is a genuine supporting pair because M(b_0,b_1)<=(b_0+b_1)/4.
It preserves Euler equality at zero. Thus in all cases 0<=T_i<=1,
the backprojected tests f_i=K_t^*T_i are admissible on [0,T], and

    L(mu):=sum_i int_0^T <mu_i,f_i>dt=J(mu).         (E6)

No late-time test is omitted or replaced by the tests of a different
flow.

## 3. Split the remainder, not the experiment

Let mu' be ANY competing finite law in the same source box. On the
early interval, E2 and compact-shift comparison give exactly the UCO
Hessian bound. Hence for 0<=lambda<=1/2 the early Taylor deficit is at
most C_obs,j lambda^2. This constant is finite after j, e, and h_j are
fixed and is uniform over the competing upper row and annulus.

On the last interval use the global facts |D_i M|<=1 and

    |M(b)-M(a)|<=|b_0-a_0|+|b_1-a_1|.

Both population pairs have total mass at most one. Their observed
L1 difference is therefore at most two. The concavity deficit on one
time slice is nonnegative and at most 4 lambda. This remains true at
zero populations with the supporting tests specified above. Integrating
only over the terminal interval gives the exact sufficient estimate

    J((1-lambda)mu+lambda mu')
      >=J(mu)+lambda[L(mu')-J(mu)]
                          -C_obs,j lambda^2-4 lambda h_j. (E7)

The terminal error is proportional to lambda. Replacing it by an
error independent of lambda would lose the useful full-test conclusion.

If mu' is feasible, the mixture is feasible in the same convex union.
Near-optimality E5 and E7 therefore imply

    L(mu')-J(mu)<=eta/lambda+C_obs,j lambda+4 h_j.

With eta small enough for lambda=sqrt(eta/C_obs,j)<=1/2, set

    delta_j=2sqrt(C_obs,j eta)+4 h_j.                (E8)

Then the FULL constrained linear value for these actual FULL-horizon
tests lies between J(mu) and J(mu)+delta_j. All of UCO's scalar dual,
complementarity, and same-test finite-operation conclusions follow with
this delta_j. In particular there is tau_j>=0 such that

    sup_finite [L-tau_j C]-[J(mu)-tau_j C(mu)]<=delta_j,
    tau_j[d-C(mu)]<=delta_j,
    tau_j<=[J(mu)+delta_j]/[d-C_ref].                (E9)

## 4. The exact native order and nonlinear supporting line

At fixed alpha and e, choose j sufficiently large that h_j is smaller
than any declared positive accuracy. After j fixes C_obs,j, choose the
actual near-optimizer accuracy eta sufficiently small. Thus delta_j can
be made o(alpha), or any smaller prescribed accuracy, along the ordered
native sequence. Even when e is exponentially small in alpha, no
uniform bound for C_obs,j is asserted or needed.

The full nonlinear value satisfies J(nu)<=L(nu) for every competitor,
by the global supporting property of the actual tests. E9 then gives

    J(nu)-tau_j C(nu)
       <=J(mu)-tau_j C(mu)+delta_j
       <=J_*(d)-tau_j d+2 delta_j.                 (E10)

Consequently tau_j supplies a global approximate supporting line for
the full nonlinear value, with error at most 2 delta_j. This is the
additional premise explicitly retained in SCV section 6. Choosing
delta_j=o(alpha) before the alpha limit licenses SCV's secant and common
time-level estimates for these actual SAME-TEST full-endpoint union
multipliers, not only for abstract nonlinear value supergradients.

The common positive level is retained. This extension does not make the
Bellman source/receiving deficit vanish on a new carrier and does not
prove the target theorem.

