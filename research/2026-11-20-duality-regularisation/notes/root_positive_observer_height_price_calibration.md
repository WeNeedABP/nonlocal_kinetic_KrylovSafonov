# Positive-observer calibration of the remaining common costate level

Date: 20 November 2026. Author: `/root`.
Identifier: **POC34**.
Status: exact algebraic calibration with an actual strictly positive observation kernel and its actual quadratic posterior tests. This is not a forward kinetic law or a counterexample to the target. It isolates why convolution injectivity does not eliminate the nonnegative Bellman defect left by the current duality route.

Complete inputs read: GOC34 `b6a1c46483001788ec0759b01f75c2ca90599b78`, CHR34 `4adc29c90fbab037f825ed741000e789417ba582`, SHM34 `b59e8052e8ea0154f106f08572b0ac8d742162dd`, UCO34 `c4f8463fba3cdaf25e23a1486ad0afadf7c4086a`, and THP34 `042dd676027b30b7c0c62b00fcb8f6c738ca06fe`. Their exact source/law scopes remain in force. THP omitted a continuous positive observer; this note retains one and shows exactly where the possible inference still fails.

## 1. A common positive observation and two genuine posterior populations

Let K be a strictly positive smooth convolution probability density on a Euclidean phase space, with every derivative used below in L1 (as for the Gaussian and established positive-age kinetic stable observers), and let K^* denote its adjoint action on tests. Take two nonnegative finite measures nu_0, nu_1, each of mass 1/2. Write

    b_i=K*nu_i, b=b_0+b_1, r=b_1/b,
    E=int b r(1-r).

Strict positivity makes 0<r<1 everywhere. Fix 0<theta<1/2 and put c=1-2theta. Define the actual observed populations from the actual source measures

    mu_0=(1-theta)nu_0+theta nu_1,
    mu_1=theta nu_0+(1-theta)nu_1.

Their sum is nu_0+nu_1, and their actual output posterior of label 1 is

    pi=K*mu_1/b=theta+c r.                         (P1)

Thus this posterior is not an arbitrarily assigned function which might fail to arise from positive convolution. Define the quadratic first variations exactly as in GOC:

    f_0=K^*(pi^2), f_1=K^*((1-pi)^2).              (P2)

The source measures, kernel, posterior, and tests in P1--2 are all the same experiment.

## 2. Nonnegative complementary heights and an exact positive defect

For any L>0 define

    F_0=L K^*r, F_1=L K^*(1-r), tau=c/L.           (P3)

These are bounded smooth nonnegative fields with F_0+F_1=L exactly. The elementary scalar identities

    (theta+c r)^2-c r=theta^2-c^2 r(1-r),
    (1-theta-c r)^2-c(1-r)=theta^2-c^2 r(1-r)

give the SAME identity for both colours:

    f_i-tau F_i=theta^2-P,
    P=c^2 K^*[r(1-r)]>=0.                         (P4)

For the phase-independent gauge

    psi_i(t,z)=(T-t)theta^2,

we consequently have the exact algebraic balance

    partial_t psi_i+f_i-tau F_i+P=0.               (P5)

Its spatial and velocity derivatives vanish. P is ordinarily phase dependent and strictly positive. Equation P5 is a calibration of a possible limiting Bellman slack; it is NOT an assertion that this P equals the positive-increment penalty of a finite-U control problem with this exactly constant psi. At finite U that latter penalty would be zero. CHR permits a nonzero defect in a singular limit even when its weak costate is phase flat, and P5 shows why such a defect must be identified before equality is used.

The bound tau L=c<1 is strict. Neither that strict inequality nor exact phase flatness removes the common time level theta^2.

## 3. The exact height cost and quadratic objective

Adjointness returns all quantities to the same output measure. For the constant-in-time allocation above, its total height occupation is

    C_H=T sum_i int F_i dmu_i
       =LT int b[(1-pi)r+pi(1-r)]
       =LT[theta+2c E].                           (P6)

The quadratic overlap is

    J=T int b pi(1-pi)
      =T[theta(1-theta)+c^2 E].                   (P7)

Their difference therefore retains a positive common-level term:

    J-tau C_H=T[theta^2-c^2 E].                   (P8)

Also, since the total source measure is nu_0+nu_1,

    sum_i int P dmu_i=c^2 E.                      (P9)

Thus the two-state calibration is approached when E tends to zero, and the precise error is the original observer's base overlap. No discrepancy has been hidden in a change of source measure, posterior, or test.

These formulas do not assert that the allocation is the exact constrained optimum for the full continuous control problem. They establish compatibility of the algebraic observations used in the attempted argument, and explicitly quantify its contact defect on the actual source carrier.

## 4. Strict positivity does not stop E from becoming arbitrarily small

For example take nu_i=(1/2)delta_(z_i), with two distinct fixed points, and let K_e be a smooth strictly positive approximate-identity family, including the established kinetic stable family as e tends to zero. Let B_0,B_1 be disjoint neighborhoods of the two points. Then

    E_e=int b_0 b_1/(b_0+b_1)
       <=int min(b_0,b_1)
       <=int_(B_0^c) b_0+int_(B_0) b_1 ->0.        (P10)

The last convergence follows from concentration of K_e at zero and disjointness. Every individual e remains positive and every posterior remains smooth and strictly between zero and one.

At the original pure source anchors, the total initial own-height value is also exactly

    sum_i int F_i dnu_i=2L E_e.                   (P11)

Hence for any fixed L and theta one can choose a positive e so that E_e is smaller than any prescribed tolerance, including o(theta^2) or o(1/L). This example does not require replacing the observation by a zero-noise discrete channel.

## 5. What convolution injectivity would and would not give

For an observation whose Fourier transform never vanishes, an EXACT global equality

    K^*[pi(1-pi)]=constant

would imply that pi(1-pi) is constant, in the appropriate bounded-distribution sense. Smoothness and connectedness would then force pi itself to choose one constant branch. This observation can be useful if such an equality has actually been established.

It is not the consequence of CHR's phase-flat costate. The limiting balance has the nonnegative penalty defect. Summing the two colour equations only controls the sum of the posterior ambiguity and that defect. In P4 the defect is exactly c^2 K^*[r(1-r)], which varies in phase and allows a perfectly smooth transition. The actual source contact defect P9 can simultaneously tend to zero.

Therefore removing the defect, or proving its equality/contact on a sufficiently covering carrier, is a distinct mathematical obligation. Positive convolution, pointwise phase flatness, a strict subunit multiplier and small actual-source defect do not by themselves discharge it.

## 6. The original kinetic source is the missing hypothesis

No bounded-source estimate

    |(partial_t+v.grad_x+L_k)F_i|<=A

with A independent of L and the observation scale has been proved or assumed for P3. Typically it fails precisely at the transition required by the two populations. Nor are the constant allocations above asserted to solve the kinetic forward equation with a fixed nondegenerate lower row. The construction is therefore NOT a refutation of the original Hölder theorem, of GOC, or of any source-preserving regularization result.

Its use is diagnostic: a successful continuation must exploit the original kinetic source and its contact/receiving dynamics to control the Bellman defect or the common time level. Improving phase trace convergence alone is not a complete resolution. The current exact candidate for that next step is a source-matched contact inequality involving the ORIGINAL k-row and the actual costate penalty, with all time-level, receiving, and exit terms retained.

