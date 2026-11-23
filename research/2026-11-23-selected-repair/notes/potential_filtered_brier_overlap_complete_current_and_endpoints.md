# Filtered Brier overlap: positive loss, exact copy and native endpoints

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **FBO37**.
Status: proved finite-stage current identities and endpoint estimates;
independent audit requested. The full localized feature/kernel receiving
cross remains unpaid. No target estimate is claimed.

## 1. One actual law and the new positive functional

The root proposed replacing the signed local covariance by a concave
overlap of two filtered cap features. This note carries out that new
calculation. Read LPC37,
`repair_local_covariance_complete_phase_current.md`, exact
`68a39aa6dc9f1b8708ee3823716861ecd25128eb`; LCF37,
`root_localized_covariance_coarse_fine_interfaces.md`, exact
`b9aa6e0f0c52ce09ce37b638e8cd2526ecbe0df2`, and its independent audit
`db509f0adad0bb1d4bb107e352dac71dcccff5f3`; the full NCF35 source
`6e9d78fadc0ca0422e358a267e57f2a5f27a593c` and matching audit
`e86f8b7ccf840c61fc87d7c53d02d7b594bcae86`; QRC37,
`6087ed009d4a9b09f7e37628c709143ababd3f6b`; and USP/PMI as recorded
in LPC. The actual RTO/PGC source ledgers remain unchanged.

Let h_i=f_i+u, with the genuine common future buffer, so

    A_q h_i+delta_src J_i<=-eta,
    0<=f_i<=H, max(f_0,f_1)=H.

Choose u_0<L<H/2 before constructing any new optimizer and put

    a_i=(1-h_i/L)_+, g_i=a_i^2, G=g_0+g_1<=1.           (F1)

The two feature supports are disjoint, and every source with g_i>0
has the corresponding original cap active. The functions g_i are
C^{1,1}; a_i is used only in finite receiving squares, not assigned
a pointwise generator at its kink.

For one actual kernel k_N=K_(Gamma_N)w_N, either w_N=1 or USP's
unnormalized w_N=exp(-gamma P_N^epsilon), define

    b_i(y)=int k_N(y-z)g_i(z)mu(dz),
    p=b_0+b_1, r=b_1/p,
    F_N=int b_0 b_1/(b_0+b_1)dy.                        (F2)

At the native entrance each feature has positive mass; the favorable
feature sources below preserve that fact, so p>0 for the positive
kernel. Equivalently, with d_0(r)=r and d_1(r)=1-r,

    F_N=inf_v int mu(dz)int k_N(y-z)
                            sum_i g_i(z)d_i(v(y))^2dy,
    ell_N(z,y)=sum_i g_i(z)d_i(r(y))^2>=0.              (F3)

The actual old Euler equation is b_0 r-b_1(1-r)=0. The filtered
carrier G mu is used only as a representation of these literal arrays.
It is not declared to be the physical law, and no source constraint
is moved to a normalized filtered process.

## 2. Exact kernel variation and favorable actual finite copy

The quadratic Euler identity gives

    D_k F[dk]=int mu(dz)int dk(y-z)ell_N(z,y)dy.          (F4)

For any positive receiving kernel k_b, let p_b,r_b be its ACTUAL
filtered arrays on the same original mu and fields. Completing the
quadratic trial decision gives the finite identity

    F(k_b)-F(k)
      =int mu(dz)int [k_b-k](y-z)ell_N(z,y)dy
                            -int p_b(y)[r_b-r]^2dy.    (F5)

The last term is nonpositive. Unlike the signed covariance in LPC,
this is a genuine adaptation square.

For USP's corrected kernel a current boundary variance addition
leaves P_N(t,e) unchanged. Its receiving kernel is literally
`k_b=w_N(K_Gamma*G_b)`. Thus the removed-copy contribution is

    -Copy(F)=-int mu(dz)int w_N C_tK_Gamma ell_N dy+D_copy,
    D_copy=int variance_intensity(db)int p_b(r_b-r)^2dy>=0. (F6)

No convolution of the already weighted kernel is substituted. Since
0<=ell_N<=G<=1, the variational formula gives
`|F(k_b)-F(k)|<=||k_b-k||_1`; the adaptation square is at most twice
that norm. The actual norm is bounded by C min(b kappa_t^2,1), so
the full capped variance integral is legitimate at every positive
age. These statements can first be used at finite observer truncations.

## 3. Complete physical current and its exact retained terms

Freeze r by its Euler equation. For every actual full row q,
the complete source/kernel product identity is

    Fbar'(t)
       =E_N int mu(dz)int ell_N G_(q,N)dy
          +sum_i E_N int mu(dz)int d_i(r)^2
                                  [k_N A_q g_i+Gamma_q(k_N,g_i)]dy
          +E_N D_copy,                                (F7)

where

    G_(q,N)=K_Gamma partial_t w_N+L_(q,z)(K_Gamma w_N)
                                               -w_N C_tK_Gamma. (F8)

The displayed ordinary derivative is the potential-time derivative;
Gaussian covariance evolution is counted once through C_t. For w=1,
G_(q,N)=L_(q,z)K-C_tK. Every physical receiving mark is retained.

The convex cutoff-square remainder gives, without differentiating
the kink of a_i,

    A_q g_i>=(2a_i/L)(eta+delta_src J_i)+Gamma_q(a_i).   (F9)

For example convexity of a(h) gives
`g(h')-g(h)-g'(h)(h'-h)>=(a(h')-a(h))^2`, including a=0.
Combining F9 with the literal product increment proves

    Fbar' >= E int mu int ell_N G_(q,N)+E D_copy+S_loc
       +sum_i E int mu int dy d_i(r)^2
            int q(w)[k_N'(Delta a_i)^2
                               +2a_i Delta k_N Delta a_i]nu(dw),

    S_loc=(2/L)sum_i E int mu int dy
                          k_N d_i(r)^2 a_i(eta+delta_src J_i)>=0. (F10)

Here k_N'=k_N(y-z-L_t w). The receiving square and the local source
are nonnegative. The remaining cross has not been discarded or
estimated by an untracked physical action. At an inactive source
a_i=0 it vanishes, while its incoming square remains favorable.

The original feature ledger also gives

    E int sum_i Gamma_q(a_i)dt
       <=1-E G(0,Z_0)<=2(E D(0,Z_0)+u_0)/L.             (F11)

This is an O(1/L) budget on the unchanged actual law. Applying an
unweighted Cauchy--Schwarz product estimate down to exp(-C L) age
would therefore give an order-one error; that shortcut does not
close F10.

## 4. What the square source does not automatically prove

For a constant physical floor, output translation and the Euler
identity are available exactly as for any positive convolution kernel.
However a pointwise near-full frozen-decision reserve is not supplied
merely by calling F3 quadratic. Its joint feature/decision factor is
`a^2 d^2`, whose joint first-order Bregman remainder need not be positive.

For example at a=d=1/2 take a'=1/2+epsilon and d'=1/2-epsilon,
0<epsilon<1/2. The exact remainder after subtracting both linear
first variations is

    (a'd')^2-(ad)^2-2ad^2(a'-a)-2a^2d(d'-d)
                                     =-epsilon^2/2+epsilon^4<0. (F12)

The opposite receiving choice a''=1/2-epsilon,
d''=1/2+epsilon has the same remainder and zero paired change of
the affine height corresponding to a. Thus positivity is not an
algebraic consequence of the displayed square source and a zero
paired height curvature. This is a local algebraic diagnostic, not
a constructed posterior or native-law counterexample.

Likewise a naive Young estimate of the last term in F10 by the
receiving square produces `(Delta k)^2/k'`. For a Gaussian its
output integral grows exponentially in the squared physical mark,
whose full stable tail is not integrable. The genuine receiving and
decision structure has to be used before such a tail estimate.

The favorable finite-copy square in F6 is a concrete improvement over
LPC. It is not, by itself, a completed comparison of F10 with a retained
physical floor. No reserve from an older functional is imported.

## 5. Coarse entrance and a fine bound with no phase-label error

Let chi be the actual active label, and let J_k be its binary Gaussian
or corrected-kernel risk. Because F3 simply removes own-label weight
1-G from that binary experiment,

    J_k-m E(1-G)<=F_N<=J_k,
    F_N>=J_k-(2m/L)(E D+u).                            (F13)

The lower inequality follows by comparing the two objectives before
their respective infima and using that each Brier loss is at most one.
It does not require the same minimizing decision for the two risks.
The native coarse Gaussian gap, or its USP/PAT relative comparison,
therefore gives a positive structural averaged entrance for sufficiently
large L and the legal later classical stage.

For the fine estimate form the literal filtered posterior on (z,i):

    pi_y^G(dz,i)=k_N(y-z)g_i(z)mu(dz)/p(y).

Its ordered opposite-pair measure has mass EXACTLY F_N. Each positive
slot has h_i<L and hence the original cap active. NCF's exact native
pair-height inequality implies

    d_0(z_0,z_1)>=r_(2L),
    r_(2L)=exp(-(2L+C_*)/b_*), b_*=c_phi/(2log 2).      (F14)

The filtered one-slot marginal is exactly g_i(z)mu(dz)k_N(y-z)dy.
Since g_i<=1, G<=1 and k_N<=K_N, the same two-noise exponential
bound and CFC positive covariance exponential moment used in LCF
apply without change. The full kinetic metric obeys
`d_0<=C h^(1/sigma)(1+Q_N+|N_0|^2+|N_1|^2)`.
Consequently

    0<Fbar(t)<=C exp[-c exp(-C_2 L)h^(-1/sigma)],
    C_2=2/b_*.                                         (F15)

There is NO O(1/H) active-label replacement in F15: the new functional
is built directly from the smooth filtered cap features. The posterior
carrier is a subprobability, which only improves its noise-moment bound.
This is an actual-posterior estimate, not one for independent particles.

## 6. A precise conditional closing consequence

Suppose, as an additional UNPROVED premise on this same new actual-law
candidate, that its continuous complete current satisfies

    dFbar>=-gamma Fbar/h dt
                -C H^(-delta)(log H)^b h^(-m)nu_H(dt),
    nu_H([0,T))<=1,

with fixed finite gamma,m>=0 and delta>0, uniformly in L=ell log H
and the later classical stage. Choose a>0,ell>0 with

    a(gamma+m)<delta, ell<a/(sigma C_2).

At h=H^(-a), F15 times the integrating factor h^(-gamma) tends to
zero, and the integrated error is
`O(H^(-delta+a(gamma+m))(log H)^b)`, also tending to zero. This
contradicts the positive coarse entrance. The functional is positive
for positive kernels and positive feature masses, so no signed first
zero complication occurs. A current with no additive error and fixed
gamma would already contradict F15 at fixed legal L by taking h to zero.

These are implications of an explicitly missing complete-current
estimate. F7--F10 retain the exact term that still prevents invoking it.

## 7. Law and comparison with the square-root alternative

The raw marginal Euler test for F2 is
`Psi(z)=E_N int k_N(y-z)ell_N(z,y)dy`, bounded between zero and one.
On priors with each filtered feature mass bounded below, the positive
kernel and bounded continuous fields give the same local weak-marginal
continuity argument as QKO. The actual source-feasible law has this
positive-mass property, since F9 preserves each positive entrance mass.

There is an extra selector detail here: on ARBITRARY trial priors both
filtered masses can vanish, so the denominator is not globally positive
merely because k is. One may not cite the older globally positive-feature
objective unchanged. A construction can regularize both filtered arrays
by fixed positive output densities, then verify passage on the actual
positive-mass histories; that passage and the lagged-prior convention
must be checked in the new SLO implementation. No such new optimizer
is asserted by the current identities alone. Any optimizer must be for
THIS phase objective under the original cap constraints. Neither an
older covariance optimizer nor a normalized filtered law is substituted.

The alternative Hellinger overlap `2int sqrt(b_0 b_1)` is also concave
and has a favorable exact copy Bregman term. Its fine bound follows
from Cauchy--Schwarz:
`2int sqrt(b_0 b_1)<=2sqrt((int p) F_N)<=2sqrt(F_N)`.
It therefore has the same superalgebraic endpoint type and a positive
coarse face. Its exponential old-decision ratios can be unbounded,
however; a full receiving-tail comparison cannot simply borrow the
bounded-r calculation above. FBO establishes the bounded Brier version
and leaves both variants' full current/reserve comparison open.
