# Ballistic velocity-contact laws pay full curvature and material variation

Date: 22 November 2026. Author: `/root/contact_envelope`.
The full negative-curvature reserve and weighted material calculation were
independently identified by `/root`; the ballistic variant was suggested
by `/root/original_communication`.
Identifier: **BCR35-contact**.
Status: **written auxiliary finite-law theorem; independent audit requested**.

This retains the actual native field along an explicitly declared law. It
does not assert common spatial occupation. The separate source law, exact
receiving tails, coefficient representative issue, and mesh order are part
of the statement.

## 1. Inputs and the stronger pointwise inequality

Use VCR35-contact
`contact_velocity_only_reference_resets.md`, exact
`dad8a999edbd182351d28f9c40f3757328e8672c`, including its bounded field
0<G<=1, native parameter alpha, finite classical stage, source region O,
velocity-only convex envelope, attained Borel contact kernels and true
reset exits. Write

    Y=partial_r+epsilon v dot grad_x,
    P=(1/2) int (delta_w^2 G)_+ nu(dw),
    N=(1/2) int (delta_w^2 G)_- nu(dw),
    Gamma_lambda(G)=lambda int |G(v+w)-G(v)|^2 nu(dw).

All integrals here are full. There are two precise source versions.

**Pointwise native version.** If the actual original inequality

    (Y+L_k)G>=B_G-A alpha

holds pointwise, then ellipticity gives

    YG>=B_G+lambda N-A alpha-Lambda P.              (B1)

Indeed L_kG<=Lambda P-lambda N. This retains the full original birth
and the complete negative paired curvature at the same sources.

**Almost-everywhere native version.** If that source inequality holds
only almost everywhere, assume its native birth satisfies
Gamma_k(G)<=4B_G, as for the original exponential. Then almost everywhere

    YG>=Gamma_lambda(G)/4+lambda N-A alpha-Lambda P. (B2)

The constant-row quantities in B2 can be made pointwise with a literal
receiving-tail debit; no representative of the original k or h is silently
evaluated along a singular ballistic trajectory.

For this purpose fix R>2 sqrt(2/q_0)+1 as in VCR's contact-attainment
repair. Suppose the finite source-plus-receiver region |w|<=R is classical.
Let P^R,N^R,Gamma_lambda^R denote these three truncated integrals. They are
continuous on the source compact. Boundedness of G gives

    0<=P-P^R<=C R^(-sigma),
    0<=N-N^R<=C R^(-sigma),
    0<=Gamma_lambda-Gamma_lambda^R<=C lambda R^(-sigma).

First drop the nonnegative exterior parts of Gamma_lambda and N in B2,
and bound the exterior P by its displayed size. The resulting inequality

    YG>=Gamma_lambda^R/4+lambda N^R
                   -A alpha-Lambda P^R-C Lambda R^(-sigma)

has only continuous terms and holds almost everywhere, hence everywhere
on the source interior. Restore the full Gamma_lambda and N using their
tail bounds. We obtain the POINTWISE inequality

    YG>=H-A alpha-Lambda P^R-epsilon_R,
    H=Gamma_lambda(G)/4+lambda N,
    epsilon_R=C_(d,sigma)(Lambda+lambda)R^(-sigma). (B3)

This has full original-order receiving energy and full negative curvature;
only the row-comparison price is truncated and its omitted tail is paid.
Since Gamma_k<= (Lambda/lambda)Gamma_lambda, it also controls the complete
original jump energy, up to the stated ellipticity ratio.

In the pointwise version one may instead take H=B_G+lambda N, with
epsilon_R=C Lambda R^(-sigma), directly from B1. If full receiving
continuity is available and no tail split is needed, use P in place of
P^R and epsilon_R=0. These versions must not be conflated: the a.e.
repair does not preserve an arbitrary pointwise representative of B_G.

## 2. The actual ballistic hybrid and its deterministic mesh error

At arbitrary finitely many deterministic mesh times, including the initial
time, apply the same complete VELOCITY contact kernel as VCR. Between them
evolve by the PURE ballistic flow

    dX=epsilon V dr,     dV=0.

Stop at the actual source exit or T, with all real receiver values retained.
The finite process is constructed by the Borel reset kernels and deterministic
flow; no stochastic original continuation or reference density is required.
Use B1 or the pointwise repaired B3 along those actual paths.

Put beta=sigma/2, gamma=1-beta. At each post-reset contact,

    P^R<=P<=C q(r)^beta[1-G]^gamma.                 (B4)

On a live mesh interval the velocity is constant and the position changes
by at most R_src Delta. Uniform continuity of G and P^R on the fixed finite
classical region therefore gives

    E int_0^tau
       [P^R-C q(r)^beta(1-G)^gamma]_+ dr
       <=e_Delta^R ->0,                            (B5)

for every fixed field, q range and receiving radius. An explicit bound is
T times omega_(P^R)((1+R_src)Delta)
+C q_f^beta omega_G((1+R_src)Delta)^gamma. There is no bad-stable-increment
term in this ballistic variant. B5 also holds with any extra stopping time
inserted, since the same nonnegative integral has only been restricted.

## 3. A normalized ledger with the full curvature reserve

Choose the growing schedule

    q(r)=q_f exp[-l+(l/T)r],    q_0=q_f exp(-l),
    v_q=l/T,     a=(1-G)/q.

Let D_0=E[1-G(0,Z_(0-))]. Define

    C0=C_(d,sigma) Lambda,
    K=beta C0^(1/beta) gamma^(gamma/beta),
    I_q=int_0^T dr/q(r)=(1-exp(-l))/(q_0 v_q),
    E_B=D_0/q_0+(A alpha+epsilon_R)I_q
                 +K T^(1/beta)l^(-gamma/beta)
                 +Lambda e_Delta^R/q_0.           (B6)

The coefficient difference Lambda-lambda in VCR is replaced by Lambda:
we have removed the entire original collision, rather than only its excess
over the constant reference. Between resets, B3 yields

    Y a <=(A alpha+epsilon_R)/q
                +C0 a^gamma-v_q a-H/q
                +the positive error paid in B5.

The scalar maximum of C0 a^gamma-v_q a is K v_q^(-gamma/beta).
At each complete contact reset the conditional normalized deficit drops by
W/q+(1/2)E[|Delta V|^2|before]. Therefore, at EVERY bounded stopping
horizon rho<=tau,

    E[(1-G(rho,Z_rho))/q(rho)]
      +E int_0^rho H/q dr
      +E sum_(performed resets before rho)
                    [W/q+(1/2)|Delta V|^2]
       <=E_B.                                     (B7)

An exit reset is included without conditioning on its receiver. Freeze the
actual q(rho)-normalized field at a true exit. This is the same literal
stopped ledger as VCR, now with the stronger H and a deterministic mesh
error. The convention for a reset exactly at a stopping time is to include
that sampled reset and its actual receiving value when it causes the stop.

## 4. Full absolute velocity curvature on this actual law

At every deterministic horizon, B7 gives E[1_live a]<=E_B. Since gamma<1,
Jensen for the live subprobability and B5 give

    E int_0^tau P/q dr
       <=C T E_B^gamma+e_Delta^R/q_0
                             +C T R^(-sigma)/q_0
       =: Pi_B.                                   (B8)

The full last term is the literal positive-curvature tail, and is omitted
only in the full-continuity/no-truncation version. Since H>=lambda N,

    E int_0^tau (P+N)/q dr <=Pi_B+E_B/lambda.       (B9)

Thus on the ACTUAL ballistic hybrid,

    E int_0^tau [|L_kG|+|(L_k-L_lambda)G|]/q dr
       <=C_(lambda,Lambda)[Pi_B+E_B].              (B10)

These are full paired-absolute-curvature estimates, including all large
receivers and both signs. No smooth sender density or derivative of a
contact selection is assumed. In the a.e. branch, B7 also gives
int Gamma_lambda(G)/q<=4E_B and hence
int Gamma_k(G)/q<=4(Lambda/lambda)E_B. In the pointwise branch the original
birth and Gamma_k(G)<=4B_G give the stronger original constant 4E_B.

## 5. Full absolute material variation

The exact first-order chain between resets, including all mean reset gains
g_j=W+V_q, gives

    E int_0^tau YG/q dr
      =D_0/q_0-E[(1-G(tau,Z_tau))/q(tau)]
          -v_q E int_0^tau (1-G)/q dr
          -E sum_j g_j/q(r_j)
      <=D_0/q_0.                                  (B11)

The normalization term and reset means BOTH have the favorable sign.
From B3, (YG)_-<=A alpha+epsilon_R+Lambda P. Consequently

    E int_0^tau |YG|/q dr
       <=D_0/q_0+2(A alpha+epsilon_R)I_q
                                      +2Lambda Pi_B. (B12)

Multiplication by q_f gives an unweighted absolute material-action bound.
The corresponding unweighted signed identity gives the simpler direct
estimate

    E int_0^tau |YG| dr
       <=D_0+2(A alpha+epsilon_R)T
                                      +2Lambda E int_0^tau P dr.

Thus the ballistic carrier pays the complete original curvature and the
absolute original material derivative, rather than merely their signed
combination.

## 6. Reset feature squares and maximal pathwise tag retention

The ballistic chain Y(G^2)=2G YG and the exact reset identity

    E[G_after^2-G_before^2 | before]
       =2G_before g_j+E[|G_after-G_before|^2 | before]

give, by normalizing 1-G^2 and repeating the scalar bound with 2C0,

    E sum_j |G_after-G_before|^2/q(r_j) <=E_B^(2),   (B13)

where E_B^(2) is B6 with D_0,A alpha+epsilon_R and the mesh coefficient
doubled, and K replaced by beta(2C0)^(1/beta)gamma^(gamma/beta).
No diffusion-chain energy is invented for the ballistic segments; the
original jump energy was already paid by B7--10.

For any 0<zeta<1, stop B7 at the first own-feature loss 1-G>=zeta,
or at the honest source/time stop. Since q<=q_f,

    P(sup_(r<=tau) [1-G(r,Z_r)]>=zeta)
                      <=q_f E_B/zeta.            (B14)

The statement can first be obtained for strict threshold crossings and then
by monotone thresholds; equivalently use the nonnegative supermartingale
formed by adding the conditional remaining positive source/error budget to
a. B5 is uniform under this additional stop. The same maximal statement
holds for VCR with its own E_alpha+err_Delta.

If e=q_f E_B<1, integrating min(1,e/zeta) gives

    E sup_(r<=tau)(1-G)<=e[1+log(1/e)].             (B15)

Thus the same own exponential is retained along the ENTIRE actual path
with high probability. This is stronger than an ordinary-time purity
bound. On a compact where the native complementary product is uniformly
close to exp(-1/2), the CMF common feature is consequently close to its
own distinct constant along the full live path, by its explicit smooth
ratio formula. No claim is made about that product at an unbounded exit
receiver without its own floor/tail check.

## 7. The reference path and contact vertical gradients

The reset increments have conditional mean zero. Their total expected
square is at most 2E_B by B7, so the same Doob calculation as VCR gives

    E sup_(r<=tau)|sum_(r_j<=r)Delta V_j|^2<=8E_B.

The actual path is therefore exactly a straight ballistic path plus this
velocity martingale and its time integral. Position is continuous.
This is an explicit comparison to a deterministic free flight from the
initial state; it is not an identification with the original rough row.

There is also a direct contact-gradient bound. A supporting affine function
to q|v|^2/2-G gives at a smooth velocity contact v a global upper parabola

    G(u)<=G(v)+grad_v G(v) dot (u-v)+(q/2)|u-v|^2.

Because G>=0 globally, the minimum of this parabola must be nonnegative.
Hence

    |grad_v G(v)|^2<=2q G(v)<=2q.                  (B16)

Uniform continuity of grad_v G on the fixed classical source compact and
the deterministic near-contact mesh bound extend this to the actual
ballistic occupation, with a mesh error tending to zero. In particular,
when q_f tends to zero, its integrated squared vertical gradient tends to
zero after that error is paid. B16 does not itself bound spatial derivatives
or permit an unpaid commutator substitution along nearby paths.

## 8. Native scale and what remains

Choose q_f=alpha^(r_*), l=c log(1/alpha), r_*>=0, c>0, r_*+c<1,
and initial D_0<=C_H alpha/2. First choose the finite receiving radius
large enough for contact attainment and with T R^(-sigma)/q_0 tending to
zero at the desired rate. Then choose a classical stage containing that
finite receiving box, and finally a sufficiently fine finite mesh.

With these literal errors paid, E_B and E_B^(2) tend to zero at the same
inverse-log scale as GQL/VCR, and Pi_B tends to zero as well. All full
weighted curvature, material-action, reset-variance and reset-feature-square
conclusions above therefore vanish. For r_*>0, B16 gives the additional
vanishing contact/near-contact vertical gradient.

The next obligation is a communication theorem using these SAME actual
ballistic contact laws, their full curvature/material resources and their
maximal native tag, or a concrete source-paid comparison that identifies
their native field with a common carrier. Small velocity reset variance
alone is insufficient, as the independently audited FLR/FLV same-clock
lattice examples show. Those examples do not supply the native full-source,
curvature, material-action, and genuine-contact package proved here.
