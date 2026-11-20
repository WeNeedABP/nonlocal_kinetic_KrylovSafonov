# One additional global birth constraint restores the full native tail action

Date: 20 November 2026. Author: `/root/native_challenge`, following `/root`'s global birth-constraint proposal.
Identifier: **GBC34**.
Status: exact aggregate birth source, finite two-penalty construction, integrated native feature fidelity, and the resulting SFT/SFS same-law tail transfer. The signed tail lower bound remains open. No individual subsolution, conditional source or arbitrary-stop resource is asserted.

Complete inputs read: ZBU32 **13364903477669cc33c67f721b252a011b191c57**, ZDH32 **5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78**, ODP32 **9edd85a43b8cd33bbb186cfeefc1c6de509875ac** and their audits; GST34 **fc831c5ac8fd45a437d35f9509c3c75beb07c7dd**; TGS34 **535263eb8f4bc47371140456200d4b1c759c6dad**; SFT34 **a78684d3e91389a9ccc6af7344cdf0954485da12**; SFS34 **a9c9753262eb1293720ed86f525a573c889c582e**; QFF34 and SWQ34. TGS's two-vector penalty proof and GST's compact positive mild map are the finite-stage realization dependencies below.

## 1. Fixed fields, cap and the exact new coefficient

Use the same actual live pair `M_i`, common total `M`, original comparison row `k_*`, controlled annulus and interval box as GST. The two globally nonnegative literal fields are fixed before constructing the row:

    H_i=[i+(1-2i)W_j+G_i+E_j]/alpha,
    H_0+H_1>=c_alpha/alpha,       c_alpha>=c_*>0,   (B1)

for all sufficiently small alpha, including every receiving phase. Own initial heights tend to zero in the first j limit. Fix a feature parameter `theta>0`, exponent `0<p<=1`, and finite cap M_cap, and put

    rho(H)=M_cap H/(M_cap+H),
    u(H)=1+theta rho(H),
    G(H)=u(H)^(-p),       g_i=G(H_i).               (B2)

The notation G for this scalar feature is separate from the literal barrier G_i. The feature is decreasing and convex. Its derivative satisfies `-p theta<=G'(H)<=0`. Its FULL height Bregman remainder is

    D_G(H',H)=G(H')-G(H)-G'(H)(H'-H)>=0.           (B3)

It includes the favorable concave-cap term; it is not only the inverse-power Bregman remainder in the variable u.

Let `L_u W_j=(1/2)int_A delta_w^2 W_j u_control nu` denote the controlled drift difference. Define the one additional GLOBAL constraint

    A_B(u_control)
       =-int_0^T_* int M_t(dz) b_B(t,z)L_u W_j dt <=d_B,
    b_B=(G'(H_0)-G'(H_1))/alpha,
    d_B>=0.                                         (B4)

This is unweighted in physical time because it is intended to pay the total original birth. The sum is over BOTH feature fields on the common unlabelled parent, not only the own feature of each labelled cohort. The coefficient b_B is a deterministic function of the fixed classical fields and finite native parameters. The actual label posterior does not enter it.

Together with B4, retain GST's occupation constraint

    A_H(u_control)
       =int_0^T_* (T_*-t)int M_t(1-2r_1)L_u W_j dt<=d_H. (B5)

Zero control is feasible for both inequalities. The two constraints are declared on the same live flow and original physical marks.

## 2. Exact actual-row birth identity

For every row in the original structural interval, the deterministic barrier calculation gives on live sources

    a_i^q:=(T+L_q)H_i
      <= A+epsilon_j/alpha+(1-2i)L_u W_j/alpha.      (B6)

The excluded-annulus and original equation errors are included in epsilon_j and made o_j(alpha) at fixed native parameters. There is no claim that a_i^q is bounded above independently of the selected control at each state.

The exact chain rule under the actual row is

    (T+L_q)g_i
      =G'(H_i)a_i^q
            +int q D_G(H_i(receiving),H_i(source))nu. (B7)

Since G' is nonpositive, B6 implies

    (T+L_q)g_i
      >=-p theta(A+epsilon_j/alpha)
          +G'(H_i)(1-2i)L_u W_j/alpha
          +int q D_G(H_i',H_i)nu.                  (B8)

The unused nonnegative drift slack may also be retained. In particular the Bregman term here is the actual full-row source on the actual parent; no proposal rate or Gaussian subchannel is substituted for it.

Sum over i=0,1, average against M, and stop only at the literal source-box exit. The controlled contribution is exactly `-A_B`, with the sign in B4. Thus, writing

    Birth=int_0^T_* int M_t sum_i int q D_G(H_i',H_i)nu dt,

the stopped identity gives

    Birth<=E[g_0+g_1](T_* wedge tau_j)
             -E[g_0+g_1](0)
             +2p theta(A+epsilon_j/alpha)T_*+d_B.   (B9)

Every actual crossing receiver is included in Birth and in the terminal value. The cap makes all feature values bounded, so this stopped Dynkin passage does not require an unbounded feature test.

## 3. The global terminal sum and the vanishing birth budget

The decreasing convex scalar function G satisfies

    G(x)+G(y)<=1+G(L)       whenever x,y>=0, x+y>=L. (B10)

Indeed reduce to the segment x+y=L using monotonicity and maximize the convex function `G(x)+G(L-x)` at an endpoint. With `L=c_alpha/alpha`, B1 therefore gives this bound at every source and every true receiving phase.

Choose `M_cap=alpha^(-K)` with fixed K>1 (or any cap satisfying `alpha M_cap->infinity`). Then `rho(c_alpha/alpha)>=c/alpha`, and

    g_0+g_1<=1+C_theta alpha^p.                    (B11)

The constant can be chosen uniformly for `0<p<=1`. At each initial own anchor, `g_I(0)->1` in the first j limit, so `E[g_0+g_1](0)>=1-o_j(1)`. No cancellation of the opposite initial feature is required. Consequently

    limsup_j Birth<=C_(theta,A,T_*)[p+alpha^p]+d_B. (B12)

This is deliberately the weaker, sufficient vanishing budget. It does not invoke VSB's sharper initial-sum cancellation or its original pointwise source law. The full D_G, including cap concavity, is paid exactly once.

## 4. Two global numbers and an actual law

At a fixed candidate live flow put

    b_H=(T_*-t)(1-2r_1)delta_w^2 W_j,
    b_birth=-b_B delta_w^2 W_j.                    (B13)

Then `(1/2)int M b_H u_control=A_H` and `(1/2)int M b_birth u_control=A_B`. For fixed finite eta,beta>0 maximize

    J_M(u_control)-(eta/2)int M r0 u_control^2
       -(beta/2){[A_H-d_H]_+^2+[A_B-d_B]_+^2}.     (B14)

This is exactly TGS's two-dimensional orthant-penalty construction. The selected common row is

    u_control=clip_[l,r_control]
       [(c_M-tau_H b_H-tau_B b_birth)/(2eta r0)],
    tau_H=beta[A_H-d_H]_+,
    tau_B=beta[A_B-d_B]_+,             tau_H,tau_B>=0. (B15)

The vector source map is monotone decreasing; adding `tau/beta` makes its orthant variational inequality strongly monotone. Hence the multiplier vector is unique, Borel and Lipschitz under the finite-parameter space-time L1 perturbations used in GST/TGS. The birth coefficient is independent of the source posterior, so its rate-measure continuity is simpler than TGS's quadratic-source coefficient. All coefficient bounds are finite at this stage; no uniform limit bound on the multipliers is assumed.

GST's positive immigration/exit compactness argument therefore supplies an actual live fixed point. Freezing the deterministic flow and the two numbers gives one Borel state-only row, realized by the killed constant baseline and finite proposals. The actual immutable label never appears in its pathwise acceptance rule.

Comparison with any exactly feasible pair of constraints gives the same linear-gain lower bound as TGS, up to `C eta T_*int r0 nu`. Zero control bounds both violations by `sqrt(2C_J/beta)`. Finite beta_j can make both o_j(alpha), and if necessary still smaller than any fixed cap/feature factor. Thus B9 and GST's occupation identity hold after the ordered first limit on this very law. The exact finite dual is the interval support integral of `c_M-tau_H b_H-tau_B b_birth`, plus `tau_H d_H+tau_B d_B`, minimized over two nonnegative global numbers. No attainment at a degenerate zero-slack limit is needed for the finite-penalty comparison.

## 5. Integrated feature/cohort fidelity on the same law

Let I be the immutable initial label, and let `e_g(t)` be the sum of the two feature/cohort L1 errors on a conservative continuation, with heights frozen at their literal exit values after the actual stop. These frozen latent heights create no later birth, while the conservative phase path and passive cohorts are unchanged.

On a live own source,

    1-g_I<=p theta H_I.                            (B16)

If `H_I<=c_alpha/(2alpha)`, B1 and the cap choice give `g_(1-I)<=C alpha^p`. On the complementary set, Markov's inequality bounds its mass by `C alpha E[1_live H_I]`. Thus

    e_g(t)<=C(p+alpha)E[1_live H_I(t)]
                    +C alpha^p+2P(tau_j<=t).       (B17)

The own-height constraint gives only an occupation estimate, which is sufficient here. Integrating B17 and using GST yields

    limsup_j int_0^T_* e_g(t)dt
       <=C{p+alpha^p+alpha+(p+alpha)d_H/alpha}.     (B18)

No supremum-in-time fidelity has been asserted. The true-exit contribution vanishes j-first under the unchanged uniform upper row.

## 6. Complete signed tail transfer uses these exact aggregate resources

Take zero allowances, or allowances whose explicit costs below vanish on the declared native diagonal. SFT's fixed-receiver-band estimate is pointwise in time with a coefficient depending only on the fixed ages, split and receiver band. Its time integral therefore needs `int e_g(t)dt`, not a supremum of e_g. Replacing the old uniform fidelity by B18 in that proof gives the same complete frozen-feature-to-passive signed tail transfer on the slower legal fine diagonal

    L=log(1/alpha), m=sqrt(log L),
    p=c_p log L/L, e=exp(-B m),
    delta=c_w log(m)/m, c_w B<1,
    kappa=c_* delta^(1/(4-2sigma)),                (B19)

with the actual tail and all original marks retained. For each fixed receiving cutoff V the inner error tends to zero; the outer receiving contribution is bounded by `C T_*H V^(-sigma)`, and V is sent to infinity only in the numeric limiting upper bound.

SFS's separate height-source freezing identity is algebraic on the same joint source/receiver law. It requires only the full D_G source and bounded quadratic first variations. Its weighted error is at most

    C kappa^(-sigma/2)sqrt(T_* H Birth)+C H Birth.   (B20)

Consequently B12 and B19 make that error vanish. Combining it with the just-established SFT passage identifies the complete native source-subtracted receiving-tail action with the passive TQB/SWQ tail, in the same weighted integrated limit. The source subtraction uses the full derivative `G'(H)delta H`; cap concavity has not been discarded or charged twice.

For nonzero allowances, retain all actual prices: the fine face needs `w(e)d_H/(alpha m)->0`; B18 contains `(p+alpha)d_H/alpha`; and B20 uses `Birth<=C(p+alpha^p)+d_B`. Those expressions, including any SFT age factors, must tend to zero. They cannot be replaced by an unspecified smallness assertion.

## 7. Scope of the restored resource

This two-global-number law has an aggregate occupation-height estimate, a full untested positive birth budget, and integrated feature/cohort fidelity. These suffice for the explicit signed tail transfers above. It has not been proved that the controlled linear source is favorable after multiplication by arbitrary posterior tests: B4 has only its declared untested global sign. Accordingly this note does not transplant the entire old tested native-feature rectangle or claim a second source reserve.

If full W square work is also needed, TGS's quadratic constraint may be added as a third global inequality. The same finite-vector monotonicity and compact positive-map proof applies, with its exact additional allowance and horizon retained. That optional extension is separate from the present two-number statement.

Neither version supplies a sign for the remaining reference current or a bounded global multiplier. The target theorem remains open at that precise source-compatible dual comparison.
