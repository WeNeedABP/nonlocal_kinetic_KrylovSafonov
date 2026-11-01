# A square-summable Fourier budget excludes uniformly integrable weighted decoders

Date: 2026-11-01. Author: `/root/stable_diagnostic/audit_entropy`.
Status: auxiliary consequence of the audited RTA estimate; independent
audit requested. This extends the bounded Cesaro conclusion to weighted
decoders whose global occupation norm is controlled. It does not assume
that this norm control holds for an arbitrary Borel partial carrier.

## WDE1. Setup and quantitative smooth-test limit

Use RTA's actual-law assumptions and fix a finite compact positive-time
strip I. Let rho=dt Law(X_t,V_t) on I. For each j choose

    E_j(t,x)=exp(i k_j n_j.x) b_j(t),

where |n_j|=1, k_j>=1, and b_j is any deterministic measurable complex
function with |b_j|<=1. No temporal phase derivative is assumed.
Suppose

    sum_j k_j^(-2delta)<infinity,

where delta>0 is RTA's exponent. Geometric growth of k_j suffices.

Let alpha_j be arbitrary complex weights, and set

    D_N=sum_(j<=N)|alpha_j|^2 ->infinity,
    S_N=D_N^(-1) sum_(j<=N) conjugate(alpha_j) E_j.

Ignore finitely many indices for which D_N=0. RTA3 and Cauchy--Schwarz
in time give, for every fixed smooth compact phase-time test F,

    |integral F E_j d rho|<=C_F k_j^(-delta).

Therefore Cauchy--Schwarz in j gives the exact bound

    |integral F S_N d rho|
       <=C_F D_N^(-1/2)
                  (sum_(j<=N)k_j^(-2delta))^(1/2)
       ->0.                                          (WDE1)

This remains valid for varying spatial directions and completely
arbitrary deterministic temporal phases b_j. The normalization uses
the square sum of the weights, not their absolute sum.

## WDE2. The missing norm premise and the decoder conclusion

Assume in addition

    sup_N ||S_N||_(L2(rho))<infinity.                 (WDE2)

Smooth compact tests are dense in L2 of the finite Radon measure rho.
Combining their limit WDE1 with Cauchy--Schwarz and WDE2 proves

    S_N ->0 weakly in L2(rho).                       (WDE3)

Consequently S_N cannot converge in rho-probability on a positive
occupation set E to a nonzero function there. Indeed WDE2 gives
uniform integrability in L1, and Fatou gives an L2 limit on E along
any almost-everywhere convergent subsequence. Convergence in
probability plus uniform integrability gives convergence in L1 on E.
Testing WDE3 against bounded functions supported on E then forces
the limit to be zero rho-almost everywhere on E. The same argument
covers a pointwise limit.

In fact GLOBAL uniform integrability of S_N in L1(rho) suffices in
place of WDE2. To see this, approximate any bounded measurable test
by a smooth bounded test outside a set of arbitrarily small rho
measure (Lusin approximation followed by smooth approximation).
Uniform integrability pays the exceptional set, while its uniform
L1 bound pays the uniform approximation error. WDE1 then extends
to all bounded tests. Vitali convergence on E gives the same zero
limit. WDE2 is a convenient explicit sufficient condition.

The adjective GLOBAL is material: an L2 bound only on the proposed
partial carrier E does not control the approximation error outside
E in WDE1. That weaker premise is not used or proved here. One may
instead localize the entire statement with a fixed smooth positive
cutoff, provided RTA and the norm bound are both taken with that
same cutoff.

## WDE3. Natural weighted Riesz calibration

For clarity, consider the one-dimensional joint circle Riesz model
with factors

    1+epsilon_j cos(k_j x+theta_j(t)-v),

where 0<epsilon_j<=epsilon_*<1,
sum_j epsilon_j^2=infinity, and the spatial integers are sufficiently
dissociated. Put E_j=exp(i k_j x+i theta_j(t)), alpha_j=epsilon_j.
For its limiting joint Riesz law mu_t the exact digit identities are

    integral E_j exp(-iv) dmu_t=epsilon_j/2,
    integral E_j conjugate(E_l) dmu_t
                      =epsilon_j epsilon_l/4,  j!=l,
    integral |E_j|^2 dmu_t=1.

The time phases cancel in these identities; they may vary measurably
and arbitrarily with t. With D_N=sum epsilon_j^2,

    integral |S_N|^2 dmu_t
      =1/4+[D_N-(1/4)sum_(j<=N)epsilon_j^4]/D_N^2
      <=1/4+1/D_N,
    integral |S_N-(1/2)exp(iv)|^2 dmu_t
      <=1/D_N.                                       (WDE4)

Thus the familiar weighted decoder has both the natural uniform
L2 bound and a nonzero probability limit, even when epsilon_j
tends to zero. Its absolute-sum normalization would not have been
the correct decoder in that regime.

If the proposed actual WRAPPED joint phase laws were uniformly dominated
by these joint circle Riesz laws on a positive time strip (or had an
integrable time-dependent domination constant), WDE4 would
transfer both the global L2 bound and the nonzero limit. This
would contradict WDE1--3 for geometric spatial frequencies.
All decoder factors are periodic, so the norm identities for the
wrapped laws are exactly those for the real actual law; RTA tests
the latter and extends by its stated exhaustion argument.
Root RTA also excludes the literal persistent digit-moment model
directly; WDE abstracts the obstruction without requiring that
particular decoded velocity function or exact moment formulas.

This calibration does not identify an arbitrary conditional
occupation component with a Riesz law and does not manufacture
uniform integrability from a pointwise decoder assertion.

## Scope

A decaying-amplitude Riesz construction cannot evade RTA merely
by replacing the bounded Cesaro average with square-weighted
averages, if the resulting decoder has the stated global uniform
integrability. The unresolved possibilities include nonintegrable
decoder concentrations, frequency families without the square-sum
budget, spatially dependent rough phases outside RTA, and arbitrary
Borel carrier structure. No source-time averaged TGI cap or target
Holder estimate follows from this note alone.

