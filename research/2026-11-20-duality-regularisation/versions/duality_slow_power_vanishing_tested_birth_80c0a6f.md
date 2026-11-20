# A slower power diagonal makes the full tested native birth vanish

Date: 20 November 2026. Author: `/root/duality_bridge`.
Identifier: **VSB34**.
Status: an actual-source estimate and a compatible parameter diagonal.
It does not bound the finite physical Gaussian action without its
centre-shift term, and does not close the matrix history.

Exact inputs read: ZDH32,
`research/2026-11-19-morning-continuation/notes/native_zero_birth_drift_preserving_exponential_history.md`,
blob **5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78**; ODP32,
blob **9edd85a43b8cd33bbb186cfeefc1c6de509875ac**; the actual height
bridge M12--15, blob **9bfb5918afe47d56e99dd4c26581d91708f5ecf4**;
and SDH34, blob **d2c569d5d0622621d0c4516cbcb1de83b7d81be5**.

## 1. Full original scalar birth, once on the physical law

Work at one finite classical stage on the actual original ODP law.
Let H_i>=0 be the literal native heights, with

    H_0+H_1>=S_alpha=s_alpha/alpha,
    (material+L_q)H_i<=A_j,
    E H_I(0,Z_0)=o_j(1),                            (VSB1)

before the true source exit. Keep the complete crossing mark and its
true receiving heights. Set

    u_i=1+tau rho_M(H_i),  rho_M(h)=Mh/(M+h),
    F(u)=u^(-p),  U=1+tau M,
    epsilon_(alpha,p,M)=[1+tau rho_M(S_alpha)]^(-p). (VSB2)

The capped height's actual drift a_i obeys `a_i<=tau A_j`; all
receiver values remain genuine. On the stopped original trajectory,
the exact chain can be organized as

    dF(u_i)=dN_i-p tau A_j u_i^(-p-1)dt+dD_i,
    dD_i=p u_i^(-p-1)(tau A_j-a_i)dt+dB_i>=dB_i.   (VSB3)

The time factors are restricted to the live source interval. B_i is
the full positive original convex jump remainder (and any continuous
curvature if the representation has one). D_i also retains the
favorable capped-height/source deficit. Localize first, then remove
localization using the inherited original moment bounds and the cap.

The feature sum is at most `1+epsilon_(alpha,p,M)` at every literal
terminal point. The initial sum is at least the own feature, whose
expectation tends to one as j tends to infinity at fixed alpha,p,M.
Integrating VSB3 therefore gives

    limsup_j E sum_i D_i([0,T])
       <=epsilon_(alpha,p,M)+2p tau A T,
    limsup_j E sum_i B_i([0,T])
       <=epsilon_(alpha,p,M)+2p tau A T.             (VSB4)

The factor 2 is harmless and explicit. No original jump is counted
at every later observer age in VSB4; this is the once-paid physical
source. The same bound follows for one coherent terminal height
martingale from CAG4, with its slightly different O(p) own-mean term.

## 2. Bounded common-carrier tests and actual bridge disintegration

For ANY common positive observation K of one common carrier mu, and
any two features lying in `[U^(-p),1]`, the populations satisfy

    U^(-p)<=n_0/n_1<=U^p,
    0<T_i=partial_i sqrt(n_0 n_1)<=U^(p/2)/2.        (VSB5)

The statement is unchanged by retaining actual clock/source tags or
by averaging them. It requires the common carrier; two unrelated
measures do not give VSB5 merely because the Gaussian kernel agrees.

At an original marked jump let m_i be the genuine conditional mean
of u_i,post. M12 gives the exact unweighted split

    E D_F(u_i,post,u_i,pre)
       =D_F(m_i,u_i,pre)+E B_i,bridge(total).        (VSB6)

It includes the initial germ, orthogonal bracket, and revelation
jumps. Thus all positive actual bridge births and scalar entrance
remainders, summed with the original Palm measure, are paid by VSB4.

The joint-height entrance Bregman is bounded above by its scalar
linearized birth under the old test, because population Hellinger is
concave:

    0<=J_C(m)-J_C(u)-DJ_C(u)[m-u]
       <=sum_i int T_i(pre) K[D_F(m_i,u_i)mu].       (VSB7)

At positive-density revelation atoms, use the exact secant integral.
Both endpoints and their population interpolation lie in the same
bounded common-carrier cone, so the same bound VSB5 holds along it.

Consequently, if an observer age weight has finite deterministic mass
`W=int_epsilon^R w(r)dr` and physical weight at most one, then

    tested bridge birth + joint-height entrance reserve
       <=(W/2)U^(p/2) E sum_i B_i([0,T]).            (VSB8)

One may retain a subset of source fractions or ages. The actual
source/clock tags stay attached throughout. This is an absolute
upper bound for already matched sources; it does not identify an
unrelated physical action with them.

## 3. A diagonal stronger than the original power choice

Let `L=log(1/alpha)` and choose constants

    1<K<2,   0<c<2/K,
    M_alpha=alpha^(-K),
    p_alpha=c log L/L.                              (VSB9)

Then `p_alpha L=c log L->infinity` and
`p_alpha^2 log(1+tau M_alpha)->0`. Hence SDH/CTA's full incoming heat
absorption remains valid, with its coefficient tending to one. The
actual cap lies above the native height scale because K>1.

More precisely, for fixed structural tau and S_alpha comparable to
1/alpha,

    U_alpha^(p_alpha/2)=L^(cK/2+o(1)),
    epsilon_(alpha,p_alpha,M_alpha)=L^(-c+o(1)),
    U_alpha^(p_alpha/2)
       [p_alpha+epsilon_(alpha,p_alpha,M_alpha)]
      =O(log L L^(cK/2-1+o(1)))
         +L^(-c(1-K/2)+o(1)) ->0.                  (VSB10)

Thus the COMPLETE matched Hellinger-tested original birth and bridge
entrance in VSB8 vanish, for fixed W, on this diagonal. This gain was
not available from the earlier choice `p=L^(-beta)` with fixed
beta in (1/2,1), whose crude cap-test factor can grow too quickly.

SDH's true fine scale remains legal: take
`delta_alpha=exp(-ell/alpha)` and
`epsilon_fine=exp(-L_f/alpha)`, L_f>sigma ell. The near-pair fine
factor is `O(L^(-c/2+o(1)))`; the genuine observation-noise tail is
exponentially small in 1/alpha. Own-feature masses tend to one,
physical source p tau A tends to zero, and fixed-R coarse mass stays
positive. Take j first at each alpha,p_alpha,M_alpha and positive
fine scale; cap-dependent true exits disappear in that order.

The CWT age weight may still be used with
`delta_weight=c_w alpha p_alpha L=c_w c alpha log L`.
Then `int_epsilon^R (R/r)^delta_weight dr` stays bounded, and a
sufficiently small c_w leaves the weighted fine face tending to zero.
VSB8 remains valid with that exact finite weight mass.

## 4. The physical Gaussian action has an additional centre term

For clarity, VSB8 does NOT establish that the entire FCH finite
physical Gaussian action tends to zero. At one common Gaussian jump
write A_i(z)=K_C^*T_i(pre)(z), and let u_i'=u_i(z+D w). Its actual
postpopulation uses both the true receiving height AND the moved
observation centre. Concavity gives only

    A_G^finite
      <=sum_i int mu(dz) G(dw) A_i(z)D_F(u_i',u_i)
        +sum_i int mu(dz) G(dw) F(u_i')
                                  [A_i(z+D w)-A_i(z)]. (VSB11)

The first term is a matched scalar birth; the second is the complete
physical centre-shift term. It has no supplied sign and must not be
deleted. In particular, VSB10 alone does not make FCH's B_G+C_G
vanish, and does not pay the actual residual matrix history.

The useful new facts are the legal slower diagonal and the vanishing
of every already-matched bounded-cap Hellinger source/entrance. A
source-sensitive treatment of VSB11's last term, or a direct original-
state kinetic communication estimate, is still needed.
